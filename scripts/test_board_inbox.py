import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import board_inbox as inbox


class InboxTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.apps = self.root / "applications"
        self.jobs = self.root / "inbox/job-descriptions"
        self.processed = self.root / "inbox/processed"
        for folder in (self.apps, self.jobs, self.processed):
            folder.mkdir(parents=True)
        self.enterContext(patch.object(inbox, "ROOT", self.root))

    def drop(self, name, text):
        path = self.jobs / name
        path.write_bytes(text.encode())
        return path

    def packet(self, name, url):
        folder = self.apps / name
        folder.mkdir(parents=True)
        (folder / "job-description.md").write_text(f"## Existing role\n\nURL: {url}\n", encoding="utf-8")
        return folder

    def test_summary_remains_a_lead(self):
        text = (
            "Title: ผู้จัดการคุณภาพ\n"
            "Source: https://th.jobsdb.com/th/job/79912381?ref=tracking\n"
            "Summary: Looks promising; obtain the full posting before drafting.\n"
        )
        path = self.drop("lead.MD", text)
        self.assertIn("1 lead(s), 0 full", inbox.process_inbox())
        self.assertFalse(path.exists())
        self.assertEqual((self.processed / path.name).read_bytes(), text.encode())
        packet, = self.apps.iterdir()
        desc = (packet / "job-description.md").read_text()
        self.assertIn("## ผู้จัดการคุณภาพ", desc)
        self.assertIn("URL: https://th.jobsdb.com/job/79912381\n", desc)
        self.assertIn(text, desc)
        self.assertIn("not independently verified", desc)
        self.assertFalse((packet / "full-posting.txt").exists())
        self.assertIn("0 lead(s), 0 full", inbox.process_inbox())

    def test_full_posting_maps_to_existing_packet_without_altering_prior_data(self):
        packet = self.packet("original", "https://th.linkedin.com/jobs/view/old-title-4490234298?x=1")
        desc = (packet / "job-description.md").read_bytes()
        (packet / "resume.md").write_bytes(b"User resume edits")
        (packet / "notes.md").write_bytes(b"Notes for the user")
        body = "  Manage quality.  \r\nรายงานประจำวัน\r\n\r\n"
        text = "Source: <https://www.linkedin.com/jobs/view/4490234298/>\r\n\r\n## Full posting\r\n" + body
        path = self.drop("posting.txt", text)
        self.assertIn("0 lead(s), 1 full", inbox.process_inbox())
        self.assertEqual(list(self.apps.iterdir()), [packet])
        self.assertEqual((packet / "job-description.md").read_bytes(), desc)
        self.assertEqual((packet / "resume.md").read_bytes(), b"User resume edits")
        self.assertEqual((packet / "notes.md").read_bytes(), b"Notes for the user")
        self.assertEqual((packet / "full-posting.txt").read_bytes(), body.encode())
        source, = packet.glob("inbox-source-*.md")
        self.assertTrue(source.read_bytes().endswith(text.encode()))
        self.assertFalse(path.exists())

    def test_existing_jobthai_lead_saved_separately_and_processed_collision_preserved(self):
        packet = self.packet("existing", "https://www.jobthai.com/th/company/job/1931084?ref=old")
        desc = (packet / "job-description.md").read_bytes()
        (packet / "full-posting.txt").write_bytes(b"Existing full posting")
        (self.processed / "job.md").write_bytes(b"Do not overwrite")
        path = self.drop("job.md", "https://www.jobthai.com/en/job/1931084\nPartial source only.\n")
        text = path.read_bytes()
        self.assertIn("1 lead(s), 0 full", inbox.process_inbox())
        self.assertEqual((packet / "job-description.md").read_bytes(), desc)
        self.assertEqual((packet / "full-posting.txt").read_bytes(), b"Existing full posting")
        evidence, = packet.glob("inbox-lead-*.md")
        self.assertTrue(evidence.read_bytes().endswith(text))
        self.assertEqual((self.processed / "job.md").read_bytes(), b"Do not overwrite")
        self.assertEqual((self.processed / "1-job.md").read_bytes(), text)

    def test_full_text_requires_an_unambiguous_marker_and_source(self):
        for job_id, text in enumerate((
            "https://www.linkedin.com/jobs/view/{id}\nFull posting:\nNo explicit source.",
            "URL: https://www.linkedin.com/jobs/view/{id}\nFull posting on request.\nOnly a summary.",
            "Source: https://www.linkedin.com/jobs/view/{id}\nThis is a summary.\nFull posting:\nSnippet.",
            "Source: https://www.linkedin.com/jobs/view/{id}\nFull posting:\nSummary: A few highlights.",
            "Source: https://www.linkedin.com/jobs/view/{id}\nFull posting:\n",
        ), 10001):
            self.drop(f"{job_id}.md", text.format(id=job_id))
        self.assertIn("5 lead(s), 0 full", inbox.process_inbox())
        self.assertEqual(len(list(self.apps.iterdir())), 5)
        self.assertEqual(list(self.apps.glob("*/full-posting.txt")), [])

    def test_new_full_creates_board_visible_packet(self):
        self.drop("new.md", "Source: https://th.jobsdb.com/job/12345678?ref=copy\n\n"
                            "Full job description:\nVerbatim responsibilities.\n")
        self.assertIn("0 lead(s), 1 full", inbox.process_inbox())
        packet, = self.apps.iterdir()
        description = (packet / "job-description.md").read_text()
        self.assertIn("URL: https://th.jobsdb.com/job/12345678\n", description)
        self.assertIn("not independently verified", description)
        self.assertEqual((packet / "full-posting.txt").read_bytes(), b"Verbatim responsibilities.\n")

    def test_manual_only_and_unsupported_entries_are_neither_moved_nor_merged(self):
        for name in ("notes", "resumes"):
            (self.root / "inbox" / name).mkdir()
            (self.root / "inbox" / name / "also-a-link.txt").write_text(
                "https://www.linkedin.com/jobs/view/4490234298"
            )
        unsupported = [
            self.drop("pdf.pdf", "https://www.linkedin.com/jobs/view/4490234298"),
            self.drop("spoof.md", "https://linkedin.com.example.org/jobs/view/4490234298"),
            self.drop("search.txt", "https://www.linkedin.com/jobs/search/?currentJobId=4490234298"),
            self.drop("ambiguous.txt", "https://www.linkedin.com/jobs/view/4490234298\n"
                                      "https://th.jobsdb.com/job/4490234298"),
            self.drop("invalid.txt", ""),
            self.jobs / "do-not-follow.md",
            self.jobs / "pipe.txt",
        ]
        unsupported[4].write_bytes(b"\xff")
        unsupported[5].symlink_to(self.root / "inbox/notes/also-a-link.txt")
        os.mkfifo(unsupported[6])
        profile = self.root / "source-profile"
        profile.mkdir()
        (profile / "facts.md").write_text("No applicant changes.")
        status = inbox.process_inbox()
        self.assertIn("1 notes", status)
        self.assertIn("1 résumé", status)
        self.assertIn("7 unsupported", status)
        self.assertTrue(all(p.exists() for p in unsupported))
        self.assertEqual(list(self.apps.iterdir()), [])
        self.assertEqual(list(self.processed.iterdir()), [])
        self.assertEqual((profile / "facts.md").read_text(), "No applicant changes.")

    def test_conflicts_stay_in_inbox(self):
        packet = self.packet("original", "https://www.linkedin.com/jobs/view/12345")
        (packet / "full-posting.txt").write_bytes(b"User's posting")
        self.packet("archive/closed", "https://www.linkedin.com/jobs/view/56789")
        self.packet("first", "https://www.linkedin.com/jobs/view/67890")
        self.packet("duplicate", "https://www.linkedin.com/jobs/view/67890")
        path = self.drop("conflict.md", "Source: https://www.linkedin.com/jobs/view/12345\n"
                                        "Full posting:\nImported posting.\n")
        closed = self.drop("closed.txt", "https://www.linkedin.com/jobs/view/56789")
        duplicate = self.drop("duplicate.txt", "https://www.linkedin.com/jobs/view/67890")
        status = inbox.process_inbox()
        self.assertIn("1 job files with conflicting evidence", status)
        self.assertIn("2 job files matching closed or ambiguous packets", status)
        self.assertTrue(all(p.exists() for p in (path, closed, duplicate)))
        self.assertEqual((packet / "full-posting.txt").read_bytes(), b"User's posting")
        self.assertEqual(list(self.processed.iterdir()), [])

    def test_verified_write_required_and_failed_import_can_retry(self):
        path = self.drop("job.md", "https://th.jobsdb.com/job/87654321")
        real_read = inbox._read

        def fail_read_back(file, limit):
            if file.name == "job-description.md":
                raise OSError("simulated read-back failure")
            return real_read(file, limit)

        with patch.object(inbox, "_read", side_effect=fail_read_back):
            self.assertIn("unverified job files", inbox.process_inbox())
        self.assertTrue(path.exists())
        self.assertEqual(list(self.processed.iterdir()), [])
        self.assertIn("1 lead(s), 0 full", inbox.process_inbox())
        self.assertEqual(list(self.apps.glob("*/inbox-lead-*")), [])

    def test_outside_directories_are_not_used(self):
        path = self.drop("job.md", "https://th.jobsdb.com/job/87654321")
        outside = self.root / "elsewhere"
        outside.mkdir()
        self.processed.rmdir()
        self.processed.symlink_to(outside)
        self.assertIn("Manual review", inbox.process_inbox())
        self.assertTrue(path.exists())
        self.assertEqual(list(outside.iterdir()), [])
        self.assertEqual(list(self.apps.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
