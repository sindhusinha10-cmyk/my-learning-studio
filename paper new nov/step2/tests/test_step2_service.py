"""Tests for Step 2 Stage 2B service layer.

Standard library only. No network, no subprocess. Deterministic fixtures.
free_model_router is patched so no network call happens in tests.

No em-dash (U+2014) or en-dash (U+2013) characters appear in this file.
"""

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

import service  # noqa: E402
from service import (  # noqa: E402
    ACCEPTED_STATUS,
    BusyError,
    GateError,
    Step2Service,
    StationState,
    csrf_check,
)


def _write_accepted_station(root: Path) -> None:
    station = root / 'runtime' / 'step1'
    station.mkdir(parents=True, exist_ok=True)
    (station / 'skeleton.json').write_text(
        json.dumps(dict(schema_version='step1.skeleton.v1',
                        acceptance_status=ACCEPTED_STATUS,
                        is_accepted_toc=True), ensure_ascii=False, indent=2),
        encoding='utf-8')


def _free_options(models):
    return dict(models=models, configured=True, reason='')


def _routed_ok():
    return dict(status='ok', provider='openrouter', model_used='free-model-1',
                text='{"summary":"ok","differences":[]}', reason='')


class Step2ServiceTests(unittest.TestCase):

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix='step2-test-'))
        self.svc = Step2Service(self.root)

    # 1. Step2Service initialization
    def test_initialization(self):
        self.assertIsInstance(self.svc, Step2Service)
        self.assertIsNotNone(self.svc._lock)
        state = StationState(book_id='book-1')
        self.assertEqual(state.book_id, 'book-1')
        self.assertEqual(state.status, 'IDLE')
        self.assertEqual(state.current_step, '')
        self.assertEqual(state.total_passages, 0)
        self.assertEqual(state.total_claims, 0)
        self.assertEqual(state.total_conflicts, 0)
        self.assertEqual(state.total_omissions, 0)
        self.assertEqual(state.acceptance, False)
        self.assertEqual(state.step3_status, 'HELD')

    # 2. check_gate returns False when no accepted station
    def test_check_gate_false_when_no_accepted_station(self):
        ok, reason = self.svc.check_gate()
        self.assertFalse(ok)
        self.assertIsInstance(reason, str)
        self.assertTrue(reason.startswith('STEP1_NOT_ACCEPTED'), reason)

    def test_check_gate_true_when_station_accepted(self):
        _write_accepted_station(self.root)
        ok, reason = self.svc.check_gate()
        self.assertTrue(ok)
        self.assertEqual(reason, '')

    # 3. start_build creates a build and returns build_id
    def test_start_build_creates_build_and_returns_id(self):
        _write_accepted_station(self.root)
        build_id = self.svc.start_build('book-1')
        self.assertIsInstance(build_id, str)
        self.assertTrue(build_id.startswith('build_'))
        state = self.svc.get_state('book-1')
        self.assertEqual(state['status'], 'RUNNING')
        self.assertEqual(state['current_step'], 'build')

    # 4. start_build returns 409 equivalent when already building (BusyError)
    def test_start_build_busy_when_already_building(self):
        _write_accepted_station(self.root)
        self.svc._lock.acquire()
        try:
            with self.assertRaises(BusyError):
                self.svc.start_build('book-1')
        finally:
            self.svc._lock.release()

    def test_start_build_blocked_without_gate(self):
        with self.assertRaises(GateError):
            self.svc.start_build('book-1')

    # 5. get_state returns correct structure without exposing paths
    def test_get_state_structure_without_paths(self):
        _write_accepted_station(self.root)
        self.svc.start_build('book-1')
        state = self.svc.get_state('book-1')
        expected_keys = {'book_id', 'status', 'current_step', 'total_passages',
                         'total_claims', 'total_conflicts', 'total_omissions',
                         'acceptance', 'step3_status'}
        actual = set(state.keys())
        self.assertTrue(expected_keys <= actual, f'missing keys: {expected_keys - actual}')
        self.assertIn('c2_checklist', actual)
        self.assertIn('validation', actual)
        self.assertIn('testing', actual)
        self.assertEqual(state['book_id'], 'book-1')
        self.assertEqual(state['status'], 'RUNNING')
        self.assertEqual(state['acceptance'], False)
        self.assertEqual(state['step3_status'], 'HELD')
        for key in state.keys():
            self.assertNotIn('path', key.lower())
            self.assertNotIn('secret', key.lower())
        for key in ('total_passages', 'total_claims', 'total_conflicts', 'total_omissions'):
            self.assertIsInstance(state[key], int)

    # 6. run_ai_map rejects non-free models (Lane A free-only)
    def test_run_ai_map_rejects_non_free_models(self):
        _write_accepted_station(self.root)
        with patch('service.ai_lane.run_lane_a') as mock_run_a:
            mock_run_a.return_value = dict(
                proposal_id='prop_test123', book_id='book-1', lane='A',
                provider='', model_used='', status='rejected',
                reason='model is not in the verified zero-cost pool',
                proposal=None, created_at='2026-01-01T00:00:00Z',
                applied=False, acceptance=False, step3_status='HELD'
            )
            proposal = self.svc.run_ai_map('book-1', 'A',
                                           'MODEL: paid::paid-model-9\n\ncompare this',
                                           disclosure_approved=True)
        self.assertEqual(proposal['status'], 'rejected')
        self.assertIn('zero-cost pool', proposal['reason'])
        self.assertIsNone(proposal.get('proposal'))

    # happy path for Lane A
    def test_run_ai_map_lane_a_accepted_model(self):
        _write_accepted_station(self.root)
        with patch('service.ai_lane.run_lane_a') as mock_run_a:
            mock_run_a.return_value = dict(
                proposal_id='prop_abcdef123456', book_id='book-1', lane='A',
                provider='openrouter', model_used='free-model-1', status='ok',
                reason='', proposal=dict(summary='ok', differences=[]),
                created_at='2026-01-01T00:00:00Z',
                applied=False, acceptance=False, step3_status='HELD'
            )
            proposal = self.svc.run_ai_map('book-1', 'A',
                                           'MODEL: openrouter::free-model-1\n\ncompare this',
                                           disclosure_approved=True)
        self.assertEqual(proposal['status'], 'ok')
        self.assertEqual(proposal['provider'], 'openrouter')
        self.assertEqual(proposal['model_used'], 'free-model-1')
        self.assertTrue(re.match(r'^prop_[0-9a-f]+$', proposal['proposal_id']))
        self.assertFalse(proposal.get('applied'))
        self.assertEqual(proposal['acceptance'], False)
        self.assertEqual(proposal['step3_status'], 'HELD')

    def test_run_ai_map_blocked_without_gate(self):
        with self.assertRaises(GateError):
            self.svc.run_ai_map('book-1', 'A', 'compare this', disclosure_approved=True)

    # 9. run_ai_map rejects unknown model names
    def test_run_ai_map_rejects_unknown_model_name(self):
        _write_accepted_station(self.root)
        with patch('service.ai_lane.run_lane_a') as mock_run_a:
            mock_run_a.return_value = dict(
                proposal_id='prop_test123', book_id='book-1', lane='A',
                provider='', model_used='', status='rejected',
                reason='invalid model selector',
                proposal=None, created_at='2026-01-01T00:00:00Z',
                applied=False, acceptance=False, step3_status='HELD'
            )
            proposal = self.svc.run_ai_map('book-1', 'A',
                                           'MODEL: not-a-selector\n\ncompare this',
                                           disclosure_approved=True)
        self.assertEqual(proposal['status'], 'rejected')
        self.assertIn('invalid model selector', proposal['reason'])

    # 10. apply_ai_map rejects unknown proposal IDs
    def test_apply_ai_map_rejects_unknown_proposal_id(self):
        _write_accepted_station(self.root)
        self.assertFalse(self.svc.apply_ai_map('book-1', 'prop-unknown'))
        self.assertFalse(self.svc.apply_ai_map('book-1', ''))

    def test_apply_ai_map_rejects_invalid_and_applies_valid(self):
        _write_accepted_station(self.root)
        with patch('service.ai_lane.run_lane_b') as mock_run_b:
            mock_run_b.return_value = dict(
                proposal_id='prop_error', book_id='book-1', lane='B',
                provider='', model_used='', status='error',
                reason='router down', proposal=None,
                created_at='2026-01-01T00:00:00Z',
                applied=False, acceptance=False, step3_status='HELD'
            )
            proposal = self.svc.run_ai_map('book-1', 'B', 'compare this')
        self.assertEqual(proposal['status'], 'error')
        self.assertFalse(self.svc.apply_ai_map('book-1', proposal['proposal_id']))

        with patch('service.ai_lane.run_lane_a') as mock_run_a:
            mock_run_a.return_value = dict(
                proposal_id='prop_ok123', book_id='book-1', lane='A',
                provider='openrouter', model_used='free-model-1', status='ok',
                reason='', proposal=dict(summary='ok', differences=[]),
                created_at='2026-01-01T00:00:00Z',
                applied=False, acceptance=False, step3_status='HELD'
            )
            proposal_ok = self.svc.run_ai_map('book-1', 'A',
                                              'MODEL: openrouter::free-model-1\n\ncompare this',
                                              disclosure_approved=True)
        self.assertTrue(self.svc.apply_ai_map('book-1', proposal_ok['proposal_id']))
        self.assertFalse(self.svc.apply_ai_map('book-1', proposal_ok['proposal_id']))

    # 11. export_station returns bytes
    def test_export_station_returns_bytes(self):
        _write_accepted_station(self.root)
        self.svc.start_build('book-1')
        data = self.svc.export_station('book-1')
        self.assertIsInstance(data, bytes)
        self.assertTrue(len(data) > 0)
        packet = json.loads(data.decode('utf-8'))
        self.assertEqual(packet['acceptance'], False)
        self.assertEqual(packet['step3_status'], 'HELD')
        self.assertEqual(packet['state']['acceptance'], False)
        self.assertEqual(packet['state']['step3_status'], 'HELD')
        self.assertIsInstance(packet['conflicts'], list)
        self.assertIsInstance(packet['omissions'], list)

    def test_export_station_busy_when_building(self):
        _write_accepted_station(self.root)
        self.svc.start_build('book-1')
        self.svc._lock.acquire()
        try:
            with self.assertRaises(BusyError):
                self.svc.export_station('book-1')
        finally:
            self.svc._lock.release()

    def test_export_station_blocked_without_gate(self):
        with self.assertRaises(GateError):
            self.svc.export_station('book-1')

    # 12. get_conflicts returns list
    def test_get_conflicts_returns_list(self):
        _write_accepted_station(self.root)
        result = self.svc.get_conflicts('book-1')
        self.assertIsInstance(result, list)
        self.assertEqual(result, [])

    # 13. get_omissions returns list
    def test_get_omissions_returns_list(self):
        _write_accepted_station(self.root)
        result = self.svc.get_omissions('book-1')
        self.assertIsInstance(result, list)
        self.assertEqual(result, [])

    def test_csrf_check_same_origin_and_token(self):
        headers = {'Origin': 'http://localhost:8090', 'Host': 'localhost:8090',
                   'X-Step0-Token': 'abc123'}
        self.assertTrue(csrf_check(headers, 'abc123'))

    def test_csrf_check_rejects_cross_origin(self):
        headers = {'Origin': 'http://evil.example', 'Host': 'localhost:8090',
                   'X-Step0-Token': 'abc123'}
        self.assertFalse(csrf_check(headers, 'abc123'))

    def test_csrf_check_rejects_wrong_token(self):
        headers = {'Origin': 'http://localhost:8090', 'Host': 'localhost:8090',
                   'X-Step0-Token': 'wrong'}
        self.assertFalse(csrf_check(headers, 'abc123'))

    # 14. Zero-dash compliance test on source file
    def test_zero_dash_compliance_on_source_file(self):
        service_path = Path(service.__file__).resolve()
        source = service_path.read_text(encoding='utf-8')
        self.assertNotIn('\u2014', source)
        self.assertNotIn('\u2013', source)


if __name__ == '__main__':
    unittest.main()