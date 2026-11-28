"""Local-only intake for the board, separate from profile and tracker edits."""

import hashlib
import os
import re
import stat
import tempfile
import threading
from collections import Counter, defaultdict
from contextlib import suppress
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
MAX_INPUT = 512_000
MAX_EVIDENCE = MAX_INPUT + 4096
_LOCK = threading.Lock()
_URL = re.compile(r"""(?<![\w/@])https?://[^\s<>()\[\]"'`]+""", re.I)
_SOURCE = re.compile(r"^(?:source(?: url)?|url):[ \t]*(.+?)[ \t]*$", re.I)
_FULL = re.compile(r"^(?:#{1,6}[ \t]+)?full (?:posting|job description)(?: \(verbatim\))?:?$", re.I)
_NOT_FULL = re.compile(r"^(?:#{1,6}[ \t]+)?(?:summary|snippet|excerpt|partial)(?:\b|:)", re.I)
_HOST = re.compile(r"(?:[a-z0-9-]+\.)*(linkedin\.com|jobsdb\.com|jobthai\.com)")
_PLATFORM = {
    "linkedin.com": ("LinkedIn", "https://www.linkedin.com/jobs/view/{}",
                     r"/jobs/view/(?:[^/]+-)?([0-9]{1,20})/?"),
    "jobsdb.com": ("JobsDB", "https://th.jobsdb.com/job/{}",
                   r"/(?:th/)?job/(?:[^/]+-)?([0-9]{1,20})/?"),
    "jobthai.com": ("JobThai", "https://www.jobthai.com/th/job/{}",
                    r"/(?:(?:th|en)/)?(?:company/)?job/([0-9]{1,20})/?"),
}


class _Review(Exception):
    """No automatic action is safe for this item."""


def _listing(url):
    try:
        parts = urlsplit(url)
        # Only direct platform hosts (no credentials, custom ports or redirects).
        host = _HOST.fullmatch(parts.netloc.lower())
        if parts.scheme not in {"http", "https"} or not host:
            return None
    except ValueError:
        return None
    domain = host[1]
    if domain == "jobsdb.com" and parts.netloc.lower() != "th.jobsdb.com":
        return None
    match = re.fullmatch(_PLATFORM[domain][2], parts.path)
    if match and int(match[1]):
        return domain, str(int(match[1]))
    return None


def _listings(text):
    return {key for m in _URL.finditer(text)
            if (key := _listing(m[0].rstrip(".,;:!")))}


def _parse(text):
    listings = _listings(text)
    if len(listings) != 1:
        raise _Review("unsupported or ambiguous job files")
    key = listings.pop()
    title = None
    source = None
    lines = text.splitlines(keepends=True)
    # A full posting requires an explicit header, not an incidental phrase in
    # a summary. Only blank lines, Title, and a single Source may precede it.
    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        if _FULL.fullmatch(line):
            body = "".join(lines[i + 1:])
            content = [s.strip() for s in lines[i + 1:] if s.strip()]
            if (source and _listing(source) == key and content
                    and not _NOT_FULL.match(content[0])
                    and any(not _URL.fullmatch(s.strip("<>")) for s in content)):
                return key, title, body
            break
        if title is None and line.lower().startswith("title:"):
            title = line.partition(":")[2].strip()[:150] or None
        elif source is None and (match := _SOURCE.fullmatch(line)):
            value = match[1]
            if value.startswith("<") and value.endswith(">"):
                value = value[1:-1]
            if not _URL.fullmatch(value):
                break
            source = value
        else:
            break
    return key, title, None


def _is_dir(path):
    return not path.is_symlink() and path.is_dir()


def _read(path, limit):
    # Do not follow symlinks or block on FIFOs, even if a file is replaced
    # between directory enumeration and open.
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as f:
        before = os.fstat(f.fileno())
        if not stat.S_ISREG(before.st_mode) or before.st_size > limit:
            raise _Review("unsupported or ambiguous job files")
        data = f.read(limit + 1)
        if len(data) > limit or _fingerprint(before) != _fingerprint(os.fstat(f.fileno())):
            raise _Review("unverified job files")
    return data, before


def _fingerprint(info):
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns


def _write_verified(path, data):
    """Publish complete files atomically without replacing an existing name."""
    if not _is_dir(path.parent):
        raise _Review("unverified job files")
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".inbox-", delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
            try:
                os.link(tmp, path)
            except FileExistsError:
                # Identical evidence from an interrupted intake is reusable.
                pass
            if _read(path, MAX_EVIDENCE)[0] != data:
                raise _Review("job files with conflicting evidence")
        finally:
            tmp.unlink()


def _archive(path, processed, data, original):
    # Link first (no-clobber), verify the archived original, then unlink inbox
    # entry. A pre-existing name, even an identical file, is never replaced.
    if not _is_dir(processed):
        raise _Review("unverified job files")
    if _fingerprint(path.lstat()) != _fingerprint(original):
        raise _Review("unverified job files")
    for i in range(1000):
        name = path.name if i == 0 else f"{i}-{path.name}"
        target = processed / name
        try:
            os.link(path, target, follow_symlinks=False)
        except FileExistsError:
            # Resume an interrupted move only when both names are the same inode.
            if _fingerprint(target.lstat()) != _fingerprint(original):
                continue
        archived, info = _read(target, MAX_INPUT)
        if (archived == data and _fingerprint(info) == _fingerprint(original)
                and _fingerprint(path.lstat()) == _fingerprint(original)):
            path.unlink()
            return
        raise _Review("unverified job files")
    raise _Review("unverified job files")


def _packet_index(apps):
    packets = defaultdict(set)
    for base in (apps, apps / "applied", apps / "archive"):
        if not _is_dir(base):
            continue
        for folder in base.iterdir():
            if not _is_dir(folder) or folder.name in {"applied", "archive"}:
                continue
            try:
                data, _ = _read(folder / "job-description.md", MAX_EVIDENCE)
                desc = data.decode("utf-8-sig")
            except (OSError, UnicodeError, _Review):
                continue
            declared = set()
            for line in desc.splitlines():
                if m := _SOURCE.fullmatch(line):
                    declared.update(_listings(m[1]))
            for key in declared or _listings(desc):
                packets[key].add(folder)
    return packets


def _save_item(path, data, apps, packets):
    text = data.decode("utf-8-sig")
    if not text.strip() or "\0" in text:
        raise _Review("unsupported or ambiguous job files")
    key, title, full = _parse(text)
    matches = packets[key]
    if len(matches) > 1 or (matches and next(iter(matches)).parent != apps):
        raise _Review("job files matching closed or ambiguous packets")
    domain, job_id = key
    platform, canonical, _ = _PLATFORM[domain]
    title = title or f"{platform} {job_id}"
    # Include the original intake and the exact canonical identity without
    # claiming to have checked the source or listing status.
    intake_name = ascii(path.name)
    source = f"URL: {canonical.format(job_id)}\n\n"
    provenance = f"> Local inbox intake {intake_name}; listing not independently verified.\n\n"
    folder = next(iter(matches), None)
    new = folder is None
    if new:
        folder = apps / f"{date.today()}-{platform.lower()}-{job_id}"
        folder.mkdir()  # An unrelated folder occupying this name is a conflict.
    elif not _is_dir(folder):
        raise _Review("unverified job files")
    if full is not None:
        posting = folder / "full-posting.txt"
        posting_data = full.encode("utf-8")
        if os.path.lexists(posting) and _read(posting, MAX_EVIDENCE)[0] != posting_data:
            raise _Review("job files with conflicting evidence")
    lead = (f"# Job description (inbox lead)\n\n## {title}\n\n{source}{provenance}"
            + (text if full is None else "> Full text was explicitly supplied separately.\n")).encode("utf-8")
    description = folder / "job-description.md"
    if new:
        try:
            _write_verified(description, lead)
        except (OSError, _Review):
            with suppress(OSError):
                folder.rmdir()  # Recover from failed writes only if still empty.
            raise
        matches.add(folder)
    if full is not None or (not new and _read(description, MAX_EVIDENCE)[0] != lead):
        # Sidecars preserve additional evidence without editing previous research.
        kind = "lead" if full is None else "source"
        digest = hashlib.sha256(os.fsencode(path.name) + b"\0" + data).hexdigest()
        evidence = f"# Inbox {kind}\n\n{source}{provenance}".encode("utf-8") + data
        _write_verified(folder / f"inbox-{kind}-{digest}.md", evidence)
    if full is not None:
        _write_verified(posting, posting_data)
    return full is not None


def _entries(folder):
    if not _is_dir(folder):
        return [folder] if os.path.lexists(folder) else []
    return sorted(p for p in folder.iterdir() if p.name != ".gitkeep")


def process_inbox() -> str:
    """Import safe local job evidence and report items still needing review."""
    with _LOCK:
        inbox, apps = ROOT / "inbox", ROOT / "applications"
        if not _is_dir(inbox):
            return "Inbox unavailable for safe import."
        counts = Counter()
        leads = full = 0
        try:
            for folder, label in (("notes", "notes entries"), ("resumes", "résumé entries")):
                counts[label] = len(_entries(inbox / folder))
            counts["other inbox entries"] = sum(p.name not in {
                "README.md", "notes", "resumes", "processed", "job-descriptions"
            } for p in _entries(inbox))
            jobs, processed = inbox / "job-descriptions", inbox / "processed"
            entries = _entries(jobs)
            safe = _is_dir(jobs) and _is_dir(apps)
            if entries and safe:
                processed.mkdir(exist_ok=True)
                safe = _is_dir(processed)
            packets = _packet_index(apps) if entries and safe else {}
            for path in entries:
                if not safe or path.suffix.lower() not in {".txt", ".md"} or path.is_symlink():
                    counts["unsupported or ambiguous job files"] += 1
                    continue
                try:
                    data, original = _read(path, MAX_INPUT)
                    is_full = _save_item(path, data, apps, packets)
                    _archive(path, processed, data, original)
                    if is_full:
                        full += 1
                    else:
                        leads += 1
                except _Review as exc:
                    counts[str(exc)] += 1
                except UnicodeError:
                    counts["unsupported or ambiguous job files"] += 1
                except OSError:
                    counts["unverified job files"] += 1
        except OSError:
            counts["unreadable inbox entries"] += 1
        saved = f"Inbox: {leads} lead(s), {full} full posting(s) imported."
        remaining = ", ".join(f"{n} {label}" for label, n in counts.items() if n)
        return f"{saved} Manual review: {remaining}." if remaining else saved
