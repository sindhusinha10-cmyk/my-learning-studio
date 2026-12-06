"""Tests for step0/book_index_loader.py and step0/validation_runner.py.

Standard library only. No network, no subprocess. Deterministic fixtures.
No em-dash (U+2014) or en-dash (U+2013) characters appear in this file.
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import book_index_loader  # noqa: E402
import validation_runner  # noqa: E402


def _write_index(root: Path, books, non_completed=None):
    runtime = root / 'runtime' / 'step0'
    runtime.mkdir(parents=True, exist_ok=True)
    payload = {
        'total_books': len(books) + len(non_completed or []),
        'linked_md_count': len(books),
        'non_completed_count': len(non_completed or []),
        'books': books,
        'non_completed': non_completed or [],
    }
    (runtime / 'book_md_index.json').write_text(json.dumps(payload), encoding='utf-8')
    return runtime


class BookIndexLoaderTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self._orig_index = book_index_loader.INDEX_PATH
        self._orig_jobs = book_index_loader.JOBS_PATH
        self._orig_catalog = book_index_loader.CATALOG_PATH

    def tearDown(self):
        book_index_loader.INDEX_PATH = self._orig_index
        book_index_loader.JOBS_PATH = self._orig_jobs
        book_index_loader.CATALOG_PATH = self._orig_catalog
        self.temp.cleanup()

    def test_load_index_from_file(self):
        runtime = _write_index(self.root, [
            {'book_id': 'b1', 'title': 'Book One', 'subject': 'history/modern',
             'relative_path': 'history/modern/a.pdf', 'md_ready': True,
             'md_path': str(self.root / 'b1.md'), 'md_sha256': 'abc', 'status': 'COMPLETED'},
        ])
        book_index_loader.INDEX_PATH = runtime / 'book_md_index.json'
        index = book_index_loader.load_book_md_index()
        self.assertEqual(index['linked_md_count'], 1)
        self.assertEqual(len(index['books']), 1)
        entry = book_index_loader.get_book_md('b1')
        self.assertIsNotNone(entry)
        self.assertEqual(entry['title'], 'Book One')
        self.assertIsNone(book_index_loader.get_book_md('missing'))

    def test_fallback_to_jobs(self):
        runtime = self.root / 'runtime' / 'step0'
        runtime.mkdir(parents=True, exist_ok=True)
        book_index_loader.INDEX_PATH = runtime / 'book_md_index.json'  # missing
        run_dir = self.root / 'run1'
        run_dir.mkdir()
        (run_dir / 'book.md').write_text('## PDF sheet 1\nbody\n', encoding='utf-8')
        (run_dir / 'pages.json').write_text(json.dumps({'page_count': 1, 'pages': [{'page': 1}]}), encoding='utf-8')
        jobs = {'j1': {'id': 'j1', 'book_id': 'b1', 'status': 'COMPLETED',
                       'run_dir': str(run_dir), 'created_at': '2026-01-01'}}
        book_index_loader.JOBS_PATH = runtime / 'jobs.json'
        (runtime / 'jobs.json').write_text(json.dumps(jobs), encoding='utf-8')
        book_index_loader.CATALOG_PATH = runtime / 'catalog.json'
        (runtime / 'catalog.json').write_text(json.dumps(
            {'b1': {'title': 'Book One', 'relative_path': 'history/modern/a.pdf'}}), encoding='utf-8')
        index = book_index_loader.load_book_md_index()
        self.assertEqual(index['source'], 'jobs.json')
        self.assertEqual(index['linked_md_count'], 1)
        self.assertEqual(index['books'][0]['book_id'], 'b1')


class ValidationRunnerTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self._orig_reports = validation_runner.REPORTS_DIR
        self._orig_project = validation_runner.PROJECT
        self._orig_index = book_index_loader.INDEX_PATH
        self._orig_jobs = book_index_loader.JOBS_PATH
        self._orig_catalog = book_index_loader.CATALOG_PATH
        validation_runner.REPORTS_DIR = self.root / 'reports'

    def tearDown(self):
        validation_runner.REPORTS_DIR = self._orig_reports
        validation_runner.PROJECT = self._orig_project
        book_index_loader.INDEX_PATH = self._orig_index
        book_index_loader.JOBS_PATH = self._orig_jobs
        book_index_loader.CATALOG_PATH = self._orig_catalog
        self.temp.cleanup()

    def _make_book(self, book_id, subject='history/modern', sheets=3, with_figures=False):
        run = self.root / 'runs' / book_id
        run.mkdir(parents=True, exist_ok=True)
        lines = ['# Test Book', '', 'Status: GENERATED_UNREVIEWED', '',
                 'Source SHA-256: ' + ('a' * 64), 'PDF sheets: ' + str(sheets), '']
        for i in range(1, sheets + 1):
            lines.append('<!-- source:' + ('a' * 64) + ' sheet:' + str(i) + ' -->')
            lines.append('## PDF sheet ' + str(i))
            lines.append('Body text for sheet ' + str(i) + ' with enough characters.')
            if with_figures:
                lines.append('[FIGURE: figures/page_00' + str(i) + '.png]')
            lines.append('')
        md = run / 'book.md'
        md.write_text('\n'.join(lines), encoding='utf-8')
        pages = {'page_count': sheets, 'pages': [{'page': i, 'printed_label': str(i)} for i in range(1, sheets + 1)]}
        (run / 'pages.json').write_text(json.dumps(pages), encoding='utf-8')
        state = {'status': 'COMPLETED', 'md_ready': True, 'backup_verified': True,
                 'md_backup_verified': True, 'page_count': sheets}
        (run / 'state.json').write_text(json.dumps(state), encoding='utf-8')
        if with_figures:
            fig = run / 'figures'
            fig.mkdir()
            for i in range(1, sheets + 1):
                (fig / ('page_00' + str(i) + '.png')).write_bytes(b'png')
        import hashlib
        sha = hashlib.sha256(md.read_bytes()).hexdigest()
        return {'book_id': book_id, 'title': 'Test ' + book_id, 'subject': subject,
                'relative_path': subject + '/' + book_id + '.pdf', 'md_ready': True,
                'md_path': str(md), 'md_sha256': sha, 'status': 'COMPLETED'}

    def test_validate_ready_book(self):
        entry = self._make_book('b1', sheets=3)
        report = validation_runner.validate_book(entry)
        self.assertEqual(report['verdict'], 'READY')
        self.assertGreaterEqual(report['total_score'], 85)
        self.assertEqual(set(report['scores'].keys()), set(validation_runner.DIMENSIONS))

    def test_validate_encrypted_blocked(self):
        # Regression guard: the guarded id must be the real catalog id of the encrypted source.
        self.assertIn('c38db46907ebdd9b78be7d9d', validation_runner.ENCRYPTED_BOOK_IDS)
        guarded = sorted(validation_runner.ENCRYPTED_BOOK_IDS)[0]
        # A COMPLETED entry with a real md file still must not pass: encryption alone blocks it.
        entry = self._make_book(guarded, sheets=2)
        report = validation_runner.validate_book(entry)
        self.assertEqual(report['verdict'], 'BLOCKED')
        self.assertEqual(report['total_score'], 0)
        self.assertEqual(report['blocked_reason'], 'ENCRYPTED')
        self.assertTrue(report['encrypted'])

    def test_validate_hash_mismatch_needs_review(self):
        entry = self._make_book('b2', sheets=2)
        entry['md_sha256'] = 'deadbeef'
        report = validation_runner.validate_book(entry)
        self.assertNotEqual(report['verdict'], 'READY')
        self.assertFalse(report['deterministic']['hash_match'])

    def test_run_modern_validation_writes_reports(self):
        e1 = self._make_book('m1', sheets=2)
        e2 = self._make_book('m2', sheets=2, with_figures=True)
        _write_index(self.root, [e1, e2])
        runtime = self.root / 'runtime' / 'step0'
        book_index_loader.INDEX_PATH = runtime / 'book_md_index.json'
        book_index_loader.JOBS_PATH = runtime / 'jobs.json'
        book_index_loader.CATALOG_PATH = runtime / 'catalog.json'
        original_loader = validation_runner.load_book_md_index
        validation_runner.load_book_md_index = book_index_loader.load_book_md_index
        try:
            summary = validation_runner.run_modern_validation()
        finally:
            validation_runner.load_book_md_index = original_loader
        self.assertEqual(summary['total_books'], 2)
        self.assertEqual(summary['ready_count'], 2)
        self.assertTrue((self.root / 'reports' / 'modern_validation_summary.json').is_file())
        self.assertTrue((self.root / 'reports' / 'm1.json').is_file())

    def test_no_dash_in_source(self):
        for module in (book_index_loader, validation_runner):
            source = Path(module.__file__).read_text(encoding='utf-8')
            self.assertNotIn('\u2014', source)
            self.assertNotIn('\u2013', source)


if __name__ == '__main__':
    unittest.main()