"""Tests for Step 1 DB persistence.

Standard library only. No network, no subprocess. Deterministic fixtures.
"""

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from step1.service import Step1Service, _get_db_models, set_db_path_override


class Step1DBPersistenceTests(unittest.TestCase):

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix='step1-db-test-'))
        self.runtime_step1 = self.root / 'runtime' / 'step1'
        self.runtime_step1.mkdir(parents=True)
        # Set DB path override for this test
        self.db_file = self.runtime_step1 / 'step1.db'
        set_db_path_override(self.db_file)

        # Create a mock store
        class MockStore:
            def __init__(self):
                self.jobs = {}
                self.catalog = {}
                self.max_books = 2

            def read(self, path, fallback=None):
                try:
                    return json.loads(Path(path).read_text(encoding='utf-8'))
                except (OSError, ValueError):
                    return fallback

            def secrets_snapshot(self):
                return {}

        self.store = MockStore()

    def tearDown(self):
        set_db_path_override(None)
        if self.db_file.exists():
            self.db_file.unlink()

    def _make_service(self):
        return Step1Service(self.store, root=self.runtime_step1)

    def test_save_and_load_toc_nodes(self):
        svc = self._make_service()
        book_id = 'test-book-1'
        nodes = [
            {'id': 'node-1', 'title': 'Chapter 1', 'level': 1, 'page_start': 1, 'page_end': 10,
             'parent_id': None, 'sheet_start': 1, 'sheet_end': 10, 'is_ai_draft': False},
            {'id': 'node-2', 'title': 'Section 1.1', 'level': 2, 'page_start': 2, 'page_end': 5,
             'parent_id': 'node-1', 'sheet_start': 2, 'sheet_end': 5, 'is_ai_draft': True},
        ]
        svc.save_toc_nodes(book_id, nodes)
        loaded = svc.load_toc_nodes(book_id)
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded[0]['id'], 'node-1')
        self.assertEqual(loaded[1]['is_ai_draft'], True)

    def test_save_and_load_consolidated_toc(self):
        svc = self._make_service()
        toc = {
            'schema_version': 'step1.toc.v1',
            'books': [{'book_id': 'b1', 'title': 'Book 1'}, {'book_id': 'b2', 'title': 'Book 2'}],
            'nodes': [{'id': 'n1', 'title': 'Topic 1', 'level': 1}],
        }
        books = ['b1', 'b2']
        source_sha = hashlib.sha256(json.dumps(toc, sort_keys=True).encode()).hexdigest()
        consolidated_id = svc.save_consolidated_toc(toc, books, source_sha)
        self.assertIsInstance(consolidated_id, int)
        loaded = svc.load_latest_consolidated_toc()
        self.assertIsNotNone(loaded)
        self.assertEqual(loaded['id'], consolidated_id)
        self.assertEqual(loaded['books_included'], books)
        self.assertEqual(loaded['source_toc_sha256'], source_sha)

    def test_accept_consolidated_toc(self):
        svc = self._make_service()
        toc = {'books': [{'book_id': 'b1'}], 'nodes': []}
        books = ['b1']
        source_sha = hashlib.sha256(json.dumps(toc, sort_keys=True).encode()).hexdigest()
        consolidated_id = svc.save_consolidated_toc(toc, books, source_sha)

        # Accept with four-hash binding
        svc.accept_consolidated_toc(
            consolidated_toc_id=consolidated_id,
            accepted_by='Owner',
            skeleton_sha256='a' * 64,
            toc_sha256='b' * 64,
            skeleton_json_sha256='c' * 64,
            toc_json_sha256='d' * 64,
            manifest_sha256='e' * 64,
            toc_evidence_sha256='f' * 64,
        )

        # Verify acceptance status
        status = svc.get_acceptance_status()
        self.assertTrue(status['has_consolidated'])
        self.assertTrue(status['is_accepted'])
        self.assertEqual(status['accepted_by'], 'Owner')
        self.assertEqual(status['acceptance_status'], 'ACCEPTED_M4')
        self.assertTrue(status['has_acceptance_record'])

    def test_get_acceptance_status_before_accept(self):
        svc = self._make_service()
        toc = {'books': [{'book_id': 'b1'}], 'nodes': []}
        books = ['b1']
        source_sha = hashlib.sha256(json.dumps(toc, sort_keys=True).encode()).hexdigest()
        svc.save_consolidated_toc(toc, books, source_sha)

        status = svc.get_acceptance_status()
        self.assertTrue(status['has_consolidated'])
        self.assertFalse(status['is_accepted'])
        self.assertEqual(status['acceptance_status'], 'PENDING_M4_REVIEW')
        self.assertFalse(status['has_acceptance_record'])

    def test_no_consolidated_toc(self):
        svc = self._make_service()
        status = svc.get_acceptance_status()
        self.assertFalse(status['has_consolidated'])
        self.assertFalse(status['is_accepted'])
        self.assertEqual(status['status'], 'NO_TOC')


if __name__ == '__main__':
    unittest.main(verbosity=2)