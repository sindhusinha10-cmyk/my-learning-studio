"""Owner rejection of the prepared Step 1 TOC.

Step 1 acceptance is an Owner gate, so a rejected TOC has to stay rejected until
it is rebuilt. The rejection binds to the exact prepared TOC hash, which means a
rebuilt artifact (new hash) is reviewable again without deleting evidence.
"""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
sys.path.insert(0, str(PROJECT / 'step1'))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


step1_service = _load('step1_service_reject_under_test', PROJECT / 'step1' / 'service.py')
Step1Service = step1_service.Step1Service


class PreparedTocRejectTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / 'runtime' / 'step1' / 'modern-history'
        self.root.mkdir(parents=True)
        step1_service.set_db_path_override(Path(self.tmp.name) / 'step1.db')
        self.svc = Step1Service(None, root=self.root)
        self._write_toc([
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'book_id': 'toc-book-a'},
        ])

    def tearDown(self):
        step1_service.dispose_db_engine()
        step1_service.set_db_path_override(None)
        self.tmp.cleanup()

    def _write_toc(self, entries):
        (self.root / 'toc.json').write_text(json.dumps({'toc': entries}), encoding='utf-8')

    def test_reject_requires_actor_and_reason(self):
        with self.assertRaises(ValueError):
            self.svc.reject_prepared_toc(rejected_by='', reject_reason='bad toc')
        with self.assertRaises(ValueError):
            self.svc.reject_prepared_toc(rejected_by='Owner', reject_reason='   ')
        self.assertFalse((self.root / 'rejected').exists())

    def test_reject_refuses_automated_actor(self):
        with self.assertRaises(ValueError):
            self.svc.reject_prepared_toc(rejected_by='auto-runner', reject_reason='x')

    def test_reject_records_hash_bound_evidence(self):
        record = self.svc.reject_prepared_toc(rejected_by='Owner', reject_reason='Chapter 3 is missing')
        self.assertFalse(record['accepted'])
        self.assertEqual(record['node_count'], 1)
        self.assertEqual(record['subject_slug'], self.svc.subject_slug)
        path = self.root / 'rejected' / (record['prepared_toc_sha256'] + '.json')
        self.assertTrue(path.exists())
        stored = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(stored['reject_reason'], 'Chapter 3 is missing')
        self.assertEqual(stored['rejected_by'], 'Owner')

    def test_rejection_blocks_acceptance_until_rebuild(self):
        self.svc.reject_prepared_toc(rejected_by='Owner', reject_reason='Missing chapters')
        with self.assertRaises(ValueError) as ctx:
            self.svc.accept_prepared_toc(accepted_by='Owner')
        self.assertIn('rejected', str(ctx.exception).lower())
        self.assertIn('Missing chapters', str(ctx.exception))
        # A rebuilt TOC has a different hash, so the old rejection no longer applies.
        self._write_toc([
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'book_id': 'toc-book-a'},
            {'id': 'n2', 'title': 'Unit 2', 'level': 1, 'book_id': 'toc-book-a'},
        ])
        self.assertIsNone(self.svc.prepared_toc_rejection())

    def test_reject_without_prepared_toc_is_refused(self):
        (self.root / 'toc.json').unlink()
        with self.assertRaises(ValueError):
            self.svc.reject_prepared_toc(rejected_by='Owner', reject_reason='nothing to reject')


if __name__ == '__main__':
    unittest.main()
