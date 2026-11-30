"""Single-applicant Job Desk. Run only behind the exe.dev authenticating proxy."""
import json
import os
import re
import tempfile
import threading
import io
import zipfile
from urllib.parse import unquote, parse_qs, urlsplit
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import board_worker
import board_export
from board_inbox import process_inbox

ROOT = Path(__file__).resolve().parent
APPS = ROOT / "applications"
USERS = {x.strip().casefold() for x in os.environ["BOARD_EMAILS"].split(",") if x.strip()}
lock = threading.Lock()
busy = False
status = "Ready."


def packets():
    return {p.name: p for p in APPS.iterdir() if not p.is_symlink() and
            p.is_dir() and (p / "job-description.md").is_file() and
            not (p / "job-description.md").is_symlink()}


def read(p):
    return p.read_text() if p.is_file() and not p.is_symlink() else None


def job(p):
    desc = read(p / "job-description.md")
    match = re.search(r"^## (.+)$", desc, re.M)
    url = re.search(r"https://(?:[a-z0-9-]+\.)*(?:linkedin\.com|jobsdb\.com|jobthai\.com)/[^\s<>()\]]+", desc, re.I)
    return dict(id=p.name, title=match[1] if match else p.name, description=desc,
                sourceUrl=url[0].rstrip(".,;") if url else None,
                notes="\n\n".join(filter(None, (read(p / "notes.md"), read(p / "draft-review.md")))),
                exports=board_export.formats(p), resume=read(p / "resume.md"), posting=read(p / "full-posting.txt"))


def run(action, ids=None):
    global status, busy
    try:
        if action == "inbox":
            result = process_inbox()
        elif action == "export":
            result = board_export.export_selected(ids)
        else:
            result = board_worker.run(action)
    except Exception:
        result = "The task could not finish. Your saved work is unchanged unless a completed packet was saved."
    with lock:
        status, busy = result, False


class Handler(BaseHTTPRequestHandler):
    def attachment(self, data, filename, mime):
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def reply(self, code, value, html=False):
        data = value if html else json.dumps(value, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", ("text/html" if html else "application/json") + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(data)

    def msg(self, code, text):
        self.reply(code, {"message": text})

    def authorized(self):
        if self.headers.get("X-ExeDev-Email", "").strip().casefold() in USERS:
            return True
        self.msg(403, "Sign in with an invited account to open Job Desk.")
        return False

    def do_GET(self):
        if not self.authorized():
            return
        if self.path == "/":
            self.reply(200, (ROOT / "board.html").read_bytes(), True)
        elif self.path.startswith("/api/download/"):
            folder = packets().get(unquote(self.path[len("/api/download/"):]))
            draft = read(folder / "resume.md") if folder else None
            if not draft:
                return self.msg(404, "Save a résumé first.")
            data = draft.encode("utf-8-sig")
            self.send_response(200)
            filename = re.sub("[^a-zA-Z0-9_-]", "-", folder.name)[:96]
            self.send_header("Content-Disposition", f'attachment; filename="{filename}-resume.txt"')
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        elif self.path.startswith("/api/file/"):
            parts = self.path.split("/")
            folder = packets().get(unquote(parts[3])) if len(parts) == 5 else None
            fmt = parts[-1]
            path = board_export.file_path(folder, fmt) if folder and fmt in ("pdf", "docx") else None
            if not path:
                return self.msg(404, "Export the current résumé first.")
            stem = re.sub("[^a-zA-Z0-9_-]", "-", folder.name)[:96]
            mime = "application/pdf" if fmt == "pdf" else "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            self.attachment(path.read_bytes(), f"{stem}-resume.{fmt}", mime)
        elif urlsplit(self.path).path == "/api/bundle":
            ids = parse_qs(urlsplit(self.path).query).get("ids", [""])[0].split(",")
            lookup = packets()
            if len(ids) > len(lookup) or len(ids) != len(set(ids)) or any(i not in lookup for i in ids):
                return self.msg(400, "Invalid job selection.")
            out = io.BytesIO()
            with zipfile.ZipFile(out, "w") as archive:
                for n, i in enumerate(ids, 1):
                    stem = re.sub("[^a-zA-Z0-9_-]", "-", i)[:96]
                    for fmt in ("docx", "pdf"):
                        path = board_export.file_path(lookup[i], fmt)
                        if not path:
                            return self.msg(409, "Export the selected résumés first.")
                        archive.write(path, f"{n}-{stem}/resume.{fmt}")
            self.attachment(out.getvalue(), "selected-resumes.zip", "application/zip")
        elif self.path == "/api/board":
            with lock:
                self.reply(200, dict(jobs=[job(p) for p in sorted(packets().values())],
                                     configured=board_worker.configured(), busy=busy, status=status))
        else:
            self.msg(404, "Not found.")

    def do_POST(self):
        global busy, status
        if not self.authorized():
            return
        if self.headers.get("Origin") not in (None, "https://tj-jobs.exe.xyz") or self.headers.get_content_type() != "application/json":
            return self.msg(403, "Invalid request.")
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 512000:
                return self.msg(413, "Content is empty or too large.")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError()
        except (ValueError, UnicodeError):
            return self.msg(400, "Invalid input.")
        with lock:
            if busy:
                return self.msg(409, "A task is already running.")
            if self.path in ("/api/inbox", "/api/scan", "/api/export"):
                action = self.path.split("/")[-1]
                ids = data.get("ids")
                if action == "export":
                    lookup = packets()
                    if not isinstance(ids, list) or not ids or len(ids) > len(lookup) or not all(isinstance(i, str) and i in lookup for i in ids) or len(set(ids)) != len(ids):
                        return self.msg(400, "Select one or more listed jobs.")
                busy, status = True, f"Running {action}…"
                threading.Thread(target=run, args=(action, ids), daemon=True).start()
                return self.msg(202, status)
            if self.path not in ("/api/save", "/api/posting"):
                return self.msg(404, "Not found.")
            folder = packets().get(str(data.get("id")))
            if not folder:
                return self.msg(404, "Job not found.")
            field, name = ("resume", "resume.md") if self.path == "/api/save" else ("posting", "full-posting.txt")
            path, value = folder / name, data.get(field)
            if not isinstance(value, str) or not value.strip() or len(value) > 100000:
                return self.msg(400, "Enter between 1 and 100,000 characters.")
            if "original" not in data or read(path) != data["original"]:
                return self.msg(409, "This document changed. Copy your edits, then reload to compare.")
            with tempfile.NamedTemporaryFile(mode="w", dir=folder, encoding="utf-8", delete=False) as tmp:
                tmp.write(value)
            os.replace(tmp.name, path)
            self.msg(200, "Saved to your workspace.")


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", 8000))), Handler).serve_forever()
