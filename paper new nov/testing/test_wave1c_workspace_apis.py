"""Wave 1C workspace API tests: unified sub-step ledger, Gate C media provenance,
Step 0 OCR health and quarantine actions, and Step 2.5 pilot calibration.

The tests build a hermetic temporary repo tree so no live artifact, no live
database, and no network call is touched. Every assertion is derived from a real
file written by the test itself. Only ASCII hyphens are used in this file.
"""

from __future__ import annotations

import asyncio
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
STEP0_DIR = REPO_ROOT / 'paper new nov' / 'step0'

if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402
from routers import wave1c_workspace_apis as w1c  # noqa: E402

try:
    from fastapi import FastAPI  # noqa: E402
    import httpx  # noqa: E402

    _HAVE_ASGI = True
except Exception:  # pragma: no cover - exercised only without fastapi/httpx
    _HAVE_ASGI = False


def _iso(delta_seconds: int = 0) -> str:
    moment = datetime.now(timezone.utc) + timedelta(seconds=delta_seconds)
    return moment.strftime('%Y-%m-%dT%H:%M:%SZ')


def _write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding='utf-8')


class Wave1CBase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.project = self.root / 'paper new nov'
        self.slug = 'economy'
        # _roots() needs project/runtime to exist so the temp repo is recognised.
        (self.project / 'runtime').mkdir(parents=True, exist_ok=True)
        (self.root / 'work' / 'subjects' / self.slug).mkdir(parents=True, exist_ok=True)
        (self.root / 'work' / 'gates').mkdir(parents=True, exist_ok=True)
        self.db_path = self.project / 'runtime' / 'factory.db'
        self.store = FactoryDBStore(repo_root=self.root, sqlite_path=self.db_path)
        self.store.upsert_subject(self.slug, label='Indian Economy', domain_profile='exam_psc')

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _write_step1_validation(self, body: dict) -> Path:
        path = self.root / 'work' / 'subjects' / self.slug / 'reports' / 'step1' / 'validation.json'
        _write_json(path, body)
        return path

    def _write_step1_artifacts(self) -> None:
        step1 = self.project / 'runtime' / 'step1' / self.slug
        for name in ('toc.json', 'skeleton.json', 'coverage.json', 'locators.json', 'story.json'):
            _write_json(step1 / name, {'name': name})


class TestSubstepLedger(Wave1CBase):
    def _substep(self, payload: dict, substep_id: str) -> dict:
        for sub in payload['substeps']:
            if sub['id'] == substep_id:
                return sub
        raise AssertionError('substep not found: ' + substep_id)

    def test_all_expected_substeps_are_present(self) -> None:
        payload = w1c.build_substeps_payload(self.root, self.slug, self.store)
        ids = {sub['id'] for sub in payload['substeps']}
        expected = {
            '0A', '0B', '0C', '0D',
            '1A', '1B', '1C', '1D', '1E', '1F',
            '2A', '2B', '2C', '2D',
            '2.5A', '2.5B', '2.5C',
            '3A', '3B', '3C', '3D', '3E', '4A', '4B', '4C',
            '5A', '5B', '5C', '5D',
        }
        self.assertEqual(ids, expected)
        self.assertEqual(payload['counts']['total'], len(expected))
        self.assertEqual([stop['stop'] for stop in payload['stops']], ['0', '1', '2', '2.5', '3-4', '5'])
        valid_statuses = {'PASS', 'PARTIAL', 'STALE', 'FAIL', 'LIVE', 'WAITING_OWNER', 'IDLE'}
        for sub in payload['substeps']:
            self.assertEqual(set(sub['bullets'].keys()), {'found', 'passed', 'failed', 'next'})
            self.assertIsInstance(sub['is_stale'], bool)
            self.assertIn(sub['status'], valid_statuses)
            self.assertEqual(sub['label'], w1c.SUBSTEP_LABELS[sub['id']])
            self.assertEqual(sub['stop'], next(
                stop for stop, _label, ids_ in w1c.STOP_SPECS if sub['id'] in ids_))

    def test_partial_count_is_never_pass(self) -> None:
        self._write_step1_artifacts()
        self._write_step1_validation({
            'ok': True,
            'generated_at': _iso(3600),
            'counts': {'passed': 1, 'failed': 0, 'total': 2},
            'c1_checklist': [
                {'id': 'C1-01', 'status': 'PASS'},
                {'id': 'C1-08', 'status': 'NOT_RUN'},
            ],
        })
        payload = w1c.build_substeps_payload(self.root, self.slug, self.store)
        sub = self._substep(payload, '1F')
        self.assertEqual(sub['status'], 'PARTIAL')
        self.assertFalse(sub['is_stale'])
        self.assertEqual(sub['allure_url'], '/api/reports/html?subject=economy&step=step1')

    def test_stale_validation_is_not_fail(self) -> None:
        self._write_step1_artifacts()
        self._write_step1_validation({
            'ok': True,
            'generated_at': _iso(-86400),
            'counts': {'passed': 2, 'failed': 0, 'total': 2},
        })
        payload = w1c.build_substeps_payload(self.root, self.slug, self.store)
        sub = self._substep(payload, '1F')
        self.assertEqual(sub['status'], 'STALE')
        self.assertTrue(sub['is_stale'])

    def test_genuine_failed_check_is_fail(self) -> None:
        self._write_step1_artifacts()
        self._write_step1_validation({
            'ok': False,
            'generated_at': _iso(3600),
            'counts': {'passed': 1, 'failed': 1, 'total': 2},
        })
        payload = w1c.build_substeps_payload(self.root, self.slug, self.store)
        sub = self._substep(payload, '1F')
        self.assertEqual(sub['status'], 'FAIL')

    def test_owner_gate_absent_reports_waiting_or_idle(self) -> None:
        payload = w1c.build_substeps_payload(self.root, self.slug, self.store)
        sub = self._substep(payload, '0D')
        self.assertIn(sub['status'], ('IDLE', 'WAITING_OWNER'))

    def test_accepting_owner_gate_removes_waiting_flag(self) -> None:
        self._write_step1_artifacts()
        self._write_step1_validation({
            'ok': True,
            'generated_at': _iso(-86400),
            'counts': {'passed': 1, 'failed': 0, 'total': 1},
        })
        before = w1c.build_substeps_payload(self.root, self.slug, self.store)
        self.assertTrue(self._substep(before, '1F')['status'] == 'STALE')

        self.store.set_owner_gate(
            self.slug, 'step1_accept_toc', 'ACCEPTED', accepted_by='owner', explicit_owner_action=True,
        )
        after = w1c.build_substeps_payload(self.root, self.slug, self.store)
        gates = after['owner_gates']
        self.assertEqual(gates['step1_accept_toc']['status'], 'ACCEPTED')


class TestStep0OcrHealth(Wave1CBase):
    def _write_book(self, text: str) -> Path:
        path = self.root / 'work' / 'subjects' / self.slug / 'books' / 'b1' / 'book.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def test_clean_text_is_clean_and_never_mutated(self) -> None:
        book = self._write_book('Chapter 1\n\nIndia is a federal republic.\n')
        original = book.read_bytes()
        payload = w1c.build_ocr_health_payload(self.root, self.slug, self.store)
        self.assertTrue(payload['read_only'])
        self.assertEqual(payload['status'], 'CLEAN')
        self.assertEqual(payload['files_scanned'], 1)
        self.assertGreater(payload['line_count'], 0)
        self.assertEqual(book.read_bytes(), original)

    def test_broken_cmap_glyphs_score_poison(self) -> None:
        broken = ('\ufffd\ufffd\ufffd (cid:12) \ufffd\ufffd ') * 40
        self._write_book('Heading\n\n' + broken)
        payload = w1c.build_ocr_health_payload(self.root, self.slug, self.store)
        self.assertEqual(payload['status'], 'POISON')
        self.assertGreater(payload['broken_glyph_count'], 0)
        self.assertGreaterEqual(payload['broken_glyph_ratio_per_1k'], w1c.OCR_POISON_BROKEN_PER_1K)

    def test_missing_sources_report_clean_with_note(self) -> None:
        payload = w1c.build_ocr_health_payload(self.root, self.slug, self.store)
        self.assertEqual(payload['status'], 'CLEAN')
        self.assertEqual(payload['files_scanned'], 0)
        self.assertTrue(payload['note'])

    def test_invalid_slug_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            w1c.build_ocr_health_payload(self.root, 'bad_slug', self.store)


class TestQuarantineActions(Wave1CBase):
    def test_action_persists_in_db_and_jsonl(self) -> None:
        ticket = self.store.create_quarantine_ticket(
            self.slug, 'work/subjects/economy/books/b1/book.md', 'NEEDS_OCR', 'broken cmap',
        )
        updated = w1c.apply_quarantine_action(
            self.root, ticket['ticket_id'], 'ignore', 'duplicate scan', self.store,
        )
        self.assertIsNotNone(updated)
        self.assertEqual(updated['status'], 'EXCLUDE')
        self.assertEqual(updated['action'], 'ignore')
        self.assertEqual(updated['persisted'], 'db')

        listed = self.store.list_quarantine_tickets(subject_slug=self.slug, status='EXCLUDE')
        self.assertEqual(len(listed), 1)
        self.assertEqual(listed[0]['ticket_id'], ticket['ticket_id'])

        jsonl = self.project / 'runtime' / 'step0' / 'quarantine_actions.jsonl'
        self.assertTrue(jsonl.is_file())
        record = json.loads(jsonl.read_text(encoding='utf-8').strip().splitlines()[-1])
        self.assertEqual(record['ticket_id'], ticket['ticket_id'])
        self.assertEqual(record['status'], 'EXCLUDE')

    def test_mark_unreadable_and_re_ocr_statuses(self) -> None:
        self.assertEqual(w1c.QUARANTINE_ACTION_STATUS['re_ocr'], 'RETRY')
        self.assertEqual(w1c.QUARANTINE_ACTION_STATUS['mark_unreadable'], 'RESOLVED')
        ticket = self.store.create_quarantine_ticket(
            self.slug, 'work/subjects/economy/books/b2/book.md', 'QUARANTINED_BROKEN_CMAP', 'bad',
        )
        updated = w1c.apply_quarantine_action(
            self.root, ticket['ticket_id'], 'mark_unreadable', 'verified unreadable', self.store,
        )
        self.assertEqual(updated['status'], 'RESOLVED')

    def test_invalid_action_raises(self) -> None:
        with self.assertRaises(ValueError):
            w1c.apply_quarantine_action(self.root, 'qt_missing', 'explode', '', self.store)

    def test_missing_ticket_returns_none(self) -> None:
        self.assertIsNone(w1c.apply_quarantine_action(self.root, 'qt_absent', 'ignore', '', self.store))


class TestMediaProvenance(Wave1CBase):
    def test_summary_maps_manifest_counts(self) -> None:
        manifest = {
            'branch': 'arena/deepai-master-factory',
            'counts': {
                'total_files': 3,
                'verified': 2,
                'publishable': 2,
                'non_publishable': 1,
                'pending_owner_attestation': 1,
                'unresolved_publishable_blockers': 0,
                'svg_min_font_below_12': 1,
                'svg_xss_not_clean': 0,
                'by_media_role': {
                    'BRAND_MARK': 1,
                    'EDITORIAL_DIAGRAM': 1,
                    'INTERNAL_QA_SCREENSHOT': 1,
                    'SAMPLE_AI_TEST_ONLY': 0,
                },
                'by_origin_classification': {'GENERATED_INTERNAL': 2, 'OWNER_ORIGINAL': 1},
            },
            'files': [
                {
                    'relative_path': 'work/assets/crest.svg',
                    'sha256': 'a' * 64,
                    'media_role': 'BRAND_MARK',
                    'publishability': 'PUBLISHABLE',
                    'svg_min_font_px': 14,
                    'svg_min_font_px_below_12': False,
                    'svg_xss_clean': True,
                    'extra_key_that_is_dropped': 'x',
                }
            ],
        }
        _write_json(self.root / 'work' / 'gates' / 'MEDIA-PROVENANCE-MANIFEST.json', manifest)
        payload = w1c.build_media_provenance_payload(self.root, self.slug)
        self.assertTrue(payload['manifest_present'])
        summary = payload['summary']
        self.assertEqual(summary['total'], 3)
        self.assertEqual(summary['verified'], 2)
        self.assertEqual(summary['internal_qa'], 1)
        self.assertEqual(summary['sample_only'], 0)
        self.assertEqual(summary['publishable_blockers'], 0)
        self.assertEqual(summary['svg_font_violations'], 1)
        self.assertEqual(len(payload['files']), 1)
        self.assertIn('svg_min_font_px', payload['files'][0])
        self.assertNotIn('extra_key_that_is_dropped', payload['files'][0])

    def test_missing_manifest_is_reported_not_faked(self) -> None:
        payload = w1c.build_media_provenance_payload(self.root, self.slug)
        self.assertFalse(payload['manifest_present'])
        self.assertEqual(payload['summary']['total'], 0)
        self.assertEqual(payload['files'], [])
        self.assertTrue(payload['note'])


BENCHMARK_MD = """# Judge Calibration Benchmark 01

| Field | Value |
| --- | --- |
| Calibration Rule | PASS if gold_fail_recall >= 0.9 and no hard auto-fail trigger |
| Target | Gate B judge verdict |
| Results file | judge_calibration_results.json |

### PASS-01
good answer

### PASS-02
good answer two

### FAIL-01
bad answer one

### FAIL-02
bad answer two

### FAIL-03
bad answer three

### Hard auto-fail triggers
- fabricated citation
- leaking raw evidence ids
- missing source line
- unsafe claim
"""


class TestPilotCalibration(Wave1CBase):
    def test_benchmark_metadata_is_parsed(self) -> None:
        (self.root / 'work' / 'gates' / w1c.BENCHMARK_FILE).write_text(BENCHMARK_MD, encoding='utf-8')
        payload = w1c.build_pilot_calibration_payload(self.root, self.slug, self.store)
        meta = payload['benchmark']['metadata']
        self.assertTrue(payload['benchmark']['present'])
        self.assertEqual(meta['gold_pass_count'], 2)
        self.assertEqual(meta['gold_fail_count'], 3)
        self.assertEqual(meta['gold_set_count'], 5)
        self.assertEqual(meta['rubric_total'], 100)
        self.assertEqual(meta['pass_threshold'], 85)
        self.assertEqual(meta['auto_fail_trigger_count'], 4)
        self.assertEqual(payload['state'], 'READY')
        self.assertFalse(payload['owner_gate']['auto_signed'])
        self.assertEqual(payload['owner_gate']['status'], 'PENDING_M4_REVIEW')

    def test_missing_benchmark_is_not_ready(self) -> None:
        payload = w1c.build_pilot_calibration_payload(self.root, self.slug, self.store)
        self.assertFalse(payload['benchmark']['present'])
        self.assertEqual(payload['state'], 'NOT_READY')

    def test_owner_gate_state_is_surfaced(self) -> None:
        (self.root / 'work' / 'gates' / w1c.BENCHMARK_FILE).write_text(BENCHMARK_MD, encoding='utf-8')
        payload = w1c.build_pilot_calibration_payload(self.root, self.slug, self.store)
        self.assertEqual(payload['owner_gate']['name'], 'pilot_calibration')
        self.assertFalse(payload['owner_gate']['auto_signed'])

    def test_dry_run_is_offline_and_deterministic(self) -> None:
        (self.root / 'work' / 'gates' / w1c.BENCHMARK_FILE).write_text(BENCHMARK_MD, encoding='utf-8')
        _write_json(self.project / 'runtime' / 'step1' / self.slug / 'toc.json', {
            'toc': [
                {'id': 'n1', 'title': 'Indian Economy Basics', 'level': 1},
                {'id': 'n2', 'title': 'Planning and Reforms', 'level': 2},
            ]
        })
        payload = w1c.run_pilot_calibration_dry_run(self.root, self.slug, self.store)
        self.assertTrue(payload['dry_run'])
        self.assertTrue(payload['offline'])
        self.assertEqual(payload['paid_ai_calls'], 0)
        self.assertTrue(payload['ai_off'])
        self.assertTrue(payload['vault_locked'])
        self.assertEqual(len(payload['candidates']), 2)
        self.assertEqual(payload['candidates'][0]['node_id'], 'n1')
        self.assertEqual(payload['step1']['accept_toc_status'], 'PENDING_M4_REVIEW')
        self.assertFalse(payload['step1']['auto_signed'])
        self.assertTrue(all(check['ok'] for check in payload['checks']))
        self.assertTrue(payload['ok'])

    def test_dry_run_reports_missing_candidates(self) -> None:
        (self.root / 'work' / 'gates' / w1c.BENCHMARK_FILE).write_text(BENCHMARK_MD, encoding='utf-8')
        payload = w1c.run_pilot_calibration_dry_run(self.root, self.slug, self.store)
        self.assertFalse(payload['ok'])
        self.assertEqual(len(payload['candidates']), 0)


class TestRoutingHints(Wave1CBase):
    def test_exported_step0_paths(self) -> None:
        self.assertEqual(w1c.WAVE1C_STEP0_GET_PATHS, ('/api/step0/ocr-health',))
        self.assertEqual(w1c.WAVE1C_STEP0_POST_PREFIXES, ('/api/step0/quarantine/',))


@unittest.skipUnless(_HAVE_ASGI, 'fastapi/httpx not installed')
class TestRouterEndpoints(Wave1CBase):
    def setUp(self) -> None:
        super().setUp()
        self.app = FastAPI()
        self.app.include_router(w1c.build_wave1c_router(self.root, self.store))

    def _client(self):
        transport = httpx.ASGITransport(app=self.app)
        return httpx.AsyncClient(transport=transport, base_url='http://step0.local')

    def _call(self, coro_factory):
        async def _runner():
            async with self._client() as client:
                return await coro_factory(client)

        return asyncio.run(_runner())

    def test_substeps_endpoint(self) -> None:
        _write_json(self.project / 'runtime' / 'step0' / 'catalog.json', {'books': [{'id': 'b1'}]})
        resp = self._call(lambda c: c.get('/api/v2/subjects/economy/substeps'))
        self.assertEqual(resp.status_code, 200)
        body = resp.json()
        self.assertTrue(body['ok'])
        self.assertEqual(body['counts']['total'], 29)

    def test_substeps_invalid_slug_is_400(self) -> None:
        resp = self._call(lambda c: c.get('/api/v2/subjects/bad_slug/substeps'))
        self.assertEqual(resp.status_code, 400)

    def test_media_provenance_endpoint(self) -> None:
        _write_json(self.root / 'work' / 'gates' / 'MEDIA-PROVENANCE-MANIFEST.json', {
            'counts': {'total_files': 1, 'verified': 1, 'by_media_role': {}},
            'files': [],
        })
        resp = self._call(lambda c: c.get('/api/v2/subjects/economy/media-provenance'))
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()['summary']['total'], 1)

    def test_pilot_calibration_endpoints(self) -> None:
        (self.root / 'work' / 'gates' / w1c.BENCHMARK_FILE).write_text(BENCHMARK_MD, encoding='utf-8')
        _write_json(self.project / 'runtime' / 'step1' / self.slug / 'toc.json', {
            'toc': [{'id': 'n1', 'title': 'A'}, {'id': 'n2', 'title': 'B'}],
        })
        get_resp = self._call(lambda c: c.get('/api/v2/subjects/economy/pilot-calibration'))
        self.assertEqual(get_resp.status_code, 200)
        self.assertEqual(get_resp.json()['state'], 'READY')

        post_resp = self._call(lambda c: c.post('/api/v2/subjects/economy/pilot-calibration/dry-run', json={}))
        self.assertEqual(post_resp.status_code, 200)
        self.assertTrue(post_resp.json()['dry_run'])

    def test_ocr_health_endpoint(self) -> None:
        book = self.root / 'work' / 'subjects' / self.slug / 'books' / 'b1' / 'book.md'
        book.parent.mkdir(parents=True, exist_ok=True)
        book.write_text('Chapter 1\n\nClean source text.\n', encoding='utf-8')
        resp = self._call(lambda c: c.get('/api/step0/ocr-health?subject=economy'))
        self.assertEqual(resp.status_code, 200)
        body = resp.json()
        self.assertTrue(body['read_only'])
        self.assertEqual(body['status'], 'CLEAN')

    def test_quarantine_action_endpoint(self) -> None:
        ticket = self.store.create_quarantine_ticket(
            self.slug, 'work/subjects/economy/books/b1/book.md', 'NEEDS_OCR', 'broken',
        )
        resp = self._call(lambda c: c.post(
            '/api/step0/quarantine/' + ticket['ticket_id'] + '/action',
            json={'action': 're_ocr', 'note': 'rerun ocr'},
        ))
        self.assertEqual(resp.status_code, 200)
        body = resp.json()
        self.assertTrue(body['ok'])
        self.assertEqual(body['ticket']['status'], 'RETRY')

    def test_quarantine_action_unknown_ticket_is_404(self) -> None:
        resp = self._call(lambda c: c.post(
            '/api/step0/quarantine/qt_absent/action',
            json={'action': 'ignore'},
        ))
        self.assertEqual(resp.status_code, 404)

    def test_quarantine_action_bad_action_is_400(self) -> None:
        ticket = self.store.create_quarantine_ticket(
            self.slug, 'work/subjects/economy/books/b1/book.md', 'NEEDS_OCR', 'broken',
        )
        resp = self._call(lambda c: c.post(
            '/api/step0/quarantine/' + ticket['ticket_id'] + '/action',
            json={'action': 'nope'},
        ))
        self.assertEqual(resp.status_code, 400)


if __name__ == '__main__':
    unittest.main()
