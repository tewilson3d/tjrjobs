import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import board_export as exports
import board_worker as worker


class BoardExportTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'applications').mkdir()
        (self.root / 'resume-master.md').write_text('# Fixture Applicant\n', encoding='utf-8')
        for module in (exports, worker):
            p = patch.object(module, 'ROOT', self.root)
            p.start()
            self.addCleanup(p.stop)

    def packet(self, name, resume=None):
        packet = self.root / 'applications' / f'2026-11-28-{name}'
        packet.mkdir()
        (packet / 'job-description.md').write_text('# Fixture job\n')
        if resume is not None:
            (packet / 'resume.md').write_text(resume, encoding='utf-8')
        return packet

    def test_hand_draft_without_posting_and_digest_invalidation(self):
        packet = self.packet('manual', '# Fixture Applicant\n\nEdited summary.\n')
        résumé = packet / 'resume.md'
        with patch.object(worker, 'prepare_selected') as draft:
            status = exports.export_selected([packet.name])
        draft.assert_not_called()
        self.assertIn('1 of 1', status)
        self.assertEqual(['docx', 'pdf'], exports.formats(packet))
        self.assertTrue(exports.file_path(packet.name, 'docx').read_bytes().startswith(b'PK'))
        self.assertTrue(exports.file_path(packet, 'pdf').read_bytes().startswith(b'%PDF'))
        stamp = résumé.stat()
        résumé.write_text('# Fixture Applicant\n\nEdited SUMMARY.\n')
        os.utime(résumé, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
        self.assertEqual([], exports.formats(packet))
        self.assertIsNone(exports.file_path(packet, 'pdf'))

    def test_selected_only_multiple_and_partial_success(self):
        good = [self.packet(f'job-{i}') for i in range(5)]
        missing = self.packet('missing')
        unselected = self.packet('unselected')
        statuses = []

        def draft(key):
            packet = self.root / 'applications' / key
            statuses.append(key)
            if packet == missing:
                raise worker.WorkerError('Paste the full current detail-page posting before generating a résumé.')
            (packet / 'resume.md').write_text('# Fixture Applicant\n\nRésumé for role.\n')
            return True

        ids = [missing.name, *(p.name for p in good)]
        with patch.object(worker, 'prepare_selected', side_effect=draft):
            status = exports.export_selected(ids + [good[0].name])
        self.assertIn('5 of 6', status)
        self.assertIn('Paste the full current', status)
        self.assertEqual(statuses, ids)
        self.assertFalse((unselected / 'resume.md').exists())
        self.assertEqual([], exports.formats(unselected))

    def test_actual_worker_reports_missing_posting_without_gpt(self):
        packet = self.packet('waiting')
        status = exports.export_selected([packet.name])
        self.assertIn('Paste the full current detail-page posting', status)
        self.assertFalse((packet / 'resume.md').exists())

    def test_thai_docx_preserves_text_pdf_unavailable_without_garuda(self):
        import docx
        packet = self.packet('thai', '# Fixture Applicant\n\nการจัดการคุณภาพ\n')
        with patch.object(exports, 'GARUDA', self.root / 'missing.ttf'):
            status = exports.export_selected([packet.name])
        self.assertIn('Thai PDF requires local', status)
        self.assertEqual(['docx'], exports.formats(packet))
        document = docx.Document(exports.file_path(packet, 'docx'))
        self.assertIn('การจัดการคุณภาพ', [p.text for p in document.paragraphs])

    def test_thai_pdf_extracts_unicode_and_escapes_html(self):
        try:
            import weasyprint  # noqa: F401
        except ImportError:
            self.skipTest('WeasyPrint unavailable')
        if not exports.GARUDA.is_file() or not shutil.which('pdftotext'):
            self.skipTest('Garuda fonts or pdftotext unavailable')
        packet = self.packet('thai', '# Fixture Applicant\n\n## งาน\n\nการจัดการคุณภาพ\n\n'
                             '- ดูแลระบบ & <img src="https://invalid.example/foo">\n')
        status = exports.export_selected([packet.name])
        self.assertIn('DOCX, PDF', status)
        pdf = exports.file_path(packet, 'pdf')
        result = subprocess.run(['pdftotext', str(pdf), '-'], check=True, capture_output=True)
        self.assertIn('การจัดการคุณภาพ', result.stdout.decode('utf-8'))
        self.assertIn('<img src=', result.stdout.decode('utf-8'))

    def test_no_path_traversal_or_submitted_link(self):
        packet = self.packet('external', '# Fixture Applicant\n\nResume facts.\n')
        outside = self.root / 'outside'
        outside.mkdir()
        (packet / 'submitted').symlink_to(outside)
        self.assertIn('storage is unavailable', exports.export_selected([packet.name]))
        self.assertIsNone(exports.file_path(packet, 'pdf'))
        self.assertIsNone(exports.file_path('../outside', 'pdf'))
        self.assertEqual([], list(outside.iterdir()))


if __name__ == '__main__':
    unittest.main()
