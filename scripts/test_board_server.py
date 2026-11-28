import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("BOARD_EMAILS", "test@example.org")
import board_server as s


class BoardTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        apps = Path(tmp.name)
        (apps / "role").mkdir()
        (apps / "role/job-description.md").write_text("## Example role\nDescription")
        self.enterContext(patch.object(s, "APPS", apps))
        self.enterContext(patch.object(s, "USERS", {"test@example.org"}))
        self.server = s.ThreadingHTTPServer(("127.0.0.1", 0), s.Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def req(self, path, data=None, user="test@example.org", **headers):
        c = http.client.HTTPConnection(*self.server.server_address)
        c.request("POST" if data is not None else "GET", path, json.dumps(data) if data is not None else None,
                  {"X-ExeDev-Email": user, "Content-Type": "application/json", **headers})
        r = c.getresponse()
        body = json.loads(r.read())
        c.close()
        return r.status, body

    def test_access(self):
        self.assertEqual(self.req("/api/board", user="other@example.org")[0], 403)
        self.assertEqual(self.req("/.git/config")[0], 404)
        self.assertEqual(self.req("/api/process", {}, Origin="https://elsewhere.example")[0], 403)

    def test_documents(self):
        for field, path in [("resume", "save"), ("posting", "posting")]:
            payload = {"id": "role", field: "new text", "original": None}
            self.assertEqual(self.req("/api/" + path, payload)[0], 200)
            self.assertEqual(self.req("/api/" + path, payload)[0], 409)
            self.assertEqual(self.req("/api/board")[1]["jobs"][0][field], "new text")

    def test_traversal(self):
        self.assertEqual(self.req("/api/save", {"id": "../", "resume": "x", "original": None})[0], 404)

    def test_download(self):
        self.req("/api/save", {"id": "role", "resume": "My updated résumé", "original": None})
        self.assertEqual(self.req("/api/download/role", user="")[0], 403)
        c = http.client.HTTPConnection(*self.server.server_address)
        c.request("GET", "/api/download/role", headers={"X-ExeDev-Email": "test@example.org"})
        r = c.getresponse()
        self.assertEqual(r.status, 200)
        self.assertIn("attachment", r.getheader("Content-Disposition"))
        self.assertEqual(r.read().decode("utf-8-sig"), "My updated résumé")
        c.close()


if __name__ == "__main__":
    unittest.main()
