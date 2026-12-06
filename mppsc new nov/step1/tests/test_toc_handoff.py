"""Step 1 merge / Owner accept: the accepted-TOC handoff must be readable by Step 2's gate."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
# Step 1 and Step 2 both ship a module named 'service'. Load each one by path so the
# first sys.path entry cannot decide which station is under test.
sys.path.insert(0, str(PROJECT / 'step2'))
sys.path.insert(0, str(PROJECT / 'step1'))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


step1_service = _load('step1_service_under_test', PROJECT / 'step1' / 'service.py')
Step1Service = step1_service.Step1Service


class TocHandoffTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / 'runtime' / 'step1'
        self.root.mkdir(parents=True)
        step1_service.set_db_path_override(Path(self.tmp.name) / 'step1.db')
        self.svc = Step1Service(None, root=self.root)
        # These tests cover the merge/accept handoff, not the C1 evidence gate. A
        # synthetic book has no index entry, so stub the checklist to all PASS and
        # leave the gate itself to test_accept_toc_blocks_on_failing_c1_verdict.
        self.svc._c1_checklist = lambda *args, **kwargs: [
            {'id': 'C1-' + str(index).zfill(2), 'verdict': 'PASS'} for index in range(1, 13)
        ]

    def tearDown(self):
        step1_service.dispose_db_engine()
        step1_service.set_db_path_override(None)
        self.tmp.cleanup()

    def test_merge_then_accept_writes_handoff_and_requires_accepted_by(self):
        self.svc.save_toc_nodes('toc-book-a', [
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'page_start': 1, 'page_end': 9},
        ])
        consolidated_id = self.svc.merge_toc(['toc-book-a'])
        self.assertIsNotNone(consolidated_id)
        pending = self.svc.load_consolidated_toc(consolidated_id)
        self.assertFalse(pending['is_accepted'])

        with self.assertRaises(ValueError):
            self.svc.accept_toc(accepted_by='   ', consolidated_id=consolidated_id)

        handoff = self.svc.accept_toc(accepted_by='Owner', consolidated_id=consolidated_id)
        self.assertEqual(handoff['acceptance_status'], 'ACCEPTED_M4')
        self.assertIs(handoff['is_accepted_toc'], True)
        path = self.root / 'accepted' / handoff['toc_sha256'] / 'acceptance.json'
        self.assertTrue(path.is_file())
        self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['accepted_by'], 'Owner')

    def test_accept_toc_blocks_on_failing_c1_verdict(self):
        self.svc.save_toc_nodes('toc-book-c', [
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'page_start': 1, 'page_end': 9},
        ])
        consolidated_id = self.svc.merge_toc(['toc-book-c'])
        for verdict in ('FAIL', 'NOT_RUN', 'BLOCKED'):
            self.svc._c1_checklist = lambda *args, **kwargs: [
                {'id': 'C1-02', 'verdict': verdict, 'evidence': 'edition absent'},
            ]
            with self.assertRaises(ValueError) as caught:
                self.svc.accept_toc(accepted_by='Owner', consolidated_id=consolidated_id)
            self.assertIn('C1-02:' + verdict, str(caught.exception))

    def test_accept_toc_reads_status_when_verdict_is_missing(self):
        self.svc.save_toc_nodes('toc-book-d', [
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'page_start': 1, 'page_end': 9},
        ])
        consolidated_id = self.svc.merge_toc(['toc-book-d'])
        self.svc._c1_checklist = lambda *args, **kwargs: [{'id': 'C1-01', 'status': 'FAIL'}]
        with self.assertRaises(ValueError) as caught:
            self.svc.accept_toc(accepted_by='Owner', consolidated_id=consolidated_id)
        self.assertIn('C1-01:FAIL', str(caught.exception))

    def test_step2_gate_reads_the_handoff(self):
        step2_mod = _load('step2_service_under_test', PROJECT / 'step2' / 'service.py')
        workspace = Path(self.tmp.name)
        gate = step2_mod.Step2Service(workspace)
        # check_gate returns (ok, reason); _require_gate is the raising variant used by
        # the Step 2 build path. Both are asserted so the handoff contract is covered.
        ok, reason = gate.check_gate()
        self.assertFalse(ok)
        self.assertIn('STEP1_NOT_ACCEPTED', reason)
        with self.assertRaises(step2_mod.GateError):
            gate._require_gate()
        self.svc.save_toc_nodes('toc-book-b', [
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'page_start': 1, 'page_end': 9},
        ])
        cid = self.svc.merge_toc(['toc-book-b'])
        self.svc.accept_toc(accepted_by='Owner', consolidated_id=cid)
        ok, reason = gate.check_gate()
        self.assertTrue(ok, reason)
        gate._require_gate()  # must not raise once the handoff exists


if __name__ == '__main__':
    unittest.main()
