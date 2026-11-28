"""Regression checks for applicant identity in document exports.

Run with: python3 -B -m unittest discover -s scripts -p 'test_*.py'
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import docx

from export_doc import parse, resolve_applicant_name


class ExportIdentityTests(unittest.TestCase):
    def test_master_name_and_explicit_override(self):
        with tempfile.TemporaryDirectory() as directory:
            master = Path(directory) / "resume-master.md"
            master.write_text("# Thitirat Supakditnont\n\n## Experience\n", encoding="utf-8")
            self.assertEqual(resolve_applicant_name(master_path=master), "Thitirat Supakditnont")
            self.assertEqual(resolve_applicant_name("Other Applicant", master), "Other Applicant")

    def test_missing_identity_requires_explicit_name(self):
        with tempfile.TemporaryDirectory() as directory:
            master = Path(directory) / "resume-master.md"
            with self.assertRaisesRegex(ValueError, "provide --name"):
                resolve_applicant_name(master_path=master)
            master.write_text("## Experience\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "provide --name"):
                resolve_applicant_name(master_path=master)
            self.assertEqual(resolve_applicant_name("Applicant Name", master), "Applicant Name")

    def test_identity_cannot_change_output_directory(self):
        for name in ("", "../Another Applicant", "folder\\Applicant", "Applicant\nName"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                resolve_applicant_name(name)

    def test_cli_uses_same_identity_for_both_filenames_and_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            packet = Path(directory) / "2026-11-24-example-role"
            packet.mkdir()
            source = packet / "resume.md"
            source.write_text("# Example Applicant\n\nExecutive Assistant\n\n## Experience\n- Coordinated schedules.\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-B", str(Path(__file__).with_name("export_doc.py")),
                 str(source), "--name", "Example Applicant", "--company", "Example Company"],
                text=True, capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = packet / "submitted"
            stem = "Example Applicant - Resume - Example Company"
            self.assertEqual({p.name for p in output.iterdir()}, {stem + ".docx", stem + ".pdf"})
            properties = docx.Document(output / (stem + ".docx")).core_properties
            self.assertEqual(properties.author, "Example Applicant")
            self.assertEqual(properties.last_modified_by, "Example Applicant")
            self.assertEqual(properties.title, stem)
            self.assertIn(b"/Author (Example Applicant)", (output / (stem + ".pdf")).read_bytes())

    def test_editorial_notes_are_excluded_and_unresolved_claims_block_export(self):
        blocks = parse("# Example Applicant\n\n> Internal review only\n\n- Coordinated schedules.\n")
        self.assertFalse(any("Internal review" in text for _, text in blocks))
        with self.assertRaisesRegex(SystemExit, "DIRTY CONTENT"):
            parse("# Example Applicant\n\n- Coordinated [NEED count] schedules.\n")


if __name__ == "__main__":
    unittest.main()
