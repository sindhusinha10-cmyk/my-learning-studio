"""Unit, adversarial, and integration tests for Spec-Kit 003 + Spec 05."""

from __future__ import annotations

import asyncio
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

STEP0_DIR = Path(__file__).resolve().parents[1] / 'step0'
ROUTERS_DIR = STEP0_DIR / 'routers'
TOOLS_DIR = Path(__file__).resolve().parents[2] / 'tools'
for d in (STEP0_DIR, ROUTERS_DIR, TOOLS_DIR):
    if str(d) not in sys.path:
        sys.path.insert(0, str(d))

import db_store  # noqa: E402
import db_snapshot_push  # noqa: E402
import factory_v2  # noqa: E402


class TestFactoryDBStore(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name)
        self.db_path = self.repo / 'paper new nov' / 'runtime' / 'factory.db'
        self.store = db_store.FactoryDBStore(
            repo_root=self.repo,
            sqlite_path=self.db_path,
            postgres_url='',
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_single_active_db_defaults_to_sqlite_wal(self) -> None:
        self.assertEqual(self.store.backend, 'sqlite')
        self.assertTrue(self.db_path.is_file())

    def test_strict_slug_validation_blocks_traversal(self) -> None:
        for bad in ('../etc/passwd', 'Polity', 'modern history', 'a/b', '', 'x' * 70):
            with self.assertRaises(ValueError):
                db_store.validate_subject_slug(bad)
        self.assertEqual(db_store.validate_subject_slug('modern-history'), 'modern-history')
        self.assertEqual(db_store.validate_subject_slug('current_affairs'), 'current_affairs')

    def test_posix_relative_path_normalization_strips_host_prefixes(self) -> None:
        rel = db_store.to_repo_relative_posix(
            '/working_dir/c_123/work/subjects/economy/books/eco_res_01/book.md',
            self.repo,
        )
        self.assertEqual(rel, 'work/subjects/economy/books/eco_res_01/book.md')
        rel_win = db_store.to_repo_relative_posix(
            r'C:\Users\Akshat\mppsc\work\subjects\polity\books\pol_res_01\book.md',
            self.repo,
        )
        self.assertEqual(rel_win, 'work/subjects/polity/books/pol_res_01/book.md')
        with self.assertRaises(ValueError):
            db_store.to_repo_relative_posix('/etc/passwd', self.repo)

    def test_atomic_record_step_bundle_and_sha256_stale_detection(self) -> None:
        self.store.upsert_subject('economy', label='Indian Economy', domain_profile='exam_psc')
        self.store.upsert_book(
            subject_slug='economy',
            book_id='eco_res_01',
            title='Union Budget 2024-2026',
            source_type='md_research',
            md_path='work/subjects/economy/books/eco_res_01/book.md',
            sha256='abc123',
            pages_count=12,
            linked_subjects=['polity', 'economy'],
        )
        res = self.store.record_step_bundle(
            subject_slug='economy',
            step='step0',
            implementation={'status': 'PASS', 'checks_passed': 3, 'checks_total': 3, 'books': 1},
            testing={'status': 'PASS', 'checks_passed': 18, 'checks_total': 18},
            validation={'status': 'PASS', 'checks_passed': 17, 'checks_total': 17, 'coverage_pct': 100.0},
            input_sha256='in_hash_v1',
            output_sha256='out_hash_v1',
            summary={'books_total': 1, 'coverage_pct': 100.0},
        )
        self.assertEqual(res['verdict'], 'PASS')
        self.assertFalse(res['is_stale'])
        self.assertEqual(res['acceptance'], 'PENDING_M4_REVIEW')

        # Upstream SHA drift automatically flips PASS -> STALE
        stale_view = self.store.get_step_reports('economy', 'step0', expected_input_sha256='in_hash_v2')
        self.assertEqual(stale_view['verdict'], 'STALE')
        self.assertTrue(stale_view['is_stale'])

        mirror_dir = self.repo / 'work' / 'subjects' / 'economy' / 'reports' / 'step0'
        for kind in ('implementation', 'testing', 'validation'):
            data = json.loads((mirror_dir / f'{kind}.json').read_text(encoding='utf-8'))
            self.assertEqual(data['input_sha256'], 'in_hash_v1')

    def test_owner_gates_cannot_be_auto_accepted(self) -> None:
        self.store.upsert_subject('polity')
        with self.assertRaises(PermissionError):
            self.store.set_owner_gate(
                'polity',
                'step1_accept_toc',
                'ACCEPTED',
                accepted_by='bot',
                explicit_owner_action=False,
            )
        gate = self.store.set_owner_gate(
            'polity',
            'step1_accept_toc',
            'ACCEPTED',
            accepted_by='Owner',
            artifact_sha256='deadbeef',
            explicit_owner_action=True,
        )
        self.assertEqual(gate['status'], 'ACCEPTED')

    def test_per_subject_step_mutex_lock_blocks_race_allows_parallel_subjects(self) -> None:
        self.store.upsert_subject('economy')
        self.store.upsert_subject('polity')
        j1 = self.store.create_job('economy', 'step1_build', step='step1')
        # Parallel subject succeeds
        j2 = self.store.create_job('polity', 'step1_build', step='step1')
        self.assertNotEqual(j1['job_id'], j2['job_id'])
        # Duplicate mutating job on same (subject, step) raises JobLockConflictError
        with self.assertRaises(db_store.JobLockConflictError):
            self.store.create_job('economy', 'step1_build', step='step1')
        # Cancelling releases the lock
        self.store.cancel_job(j1['job_id'])
        j3 = self.store.create_job('economy', 'step1_build', step='step1')
        self.assertEqual(j3['status'], 'RUNNING')

    def test_zombie_job_recovery_transitions_stale_running_to_interrupted(self) -> None:
        self.store.upsert_subject('modern-history')
        j = self.store.create_job('modern-history', 'step3_write', step='step3')
        # Force stale heartbeat recovery with 0s threshold
        recovered = self.store.recover_interrupted_jobs(stale_after_seconds=0)
        self.assertEqual(len(recovered), 1)
        self.assertEqual(recovered[0]['job_id'], j['job_id'])
        self.assertEqual(recovered[0]['status'], 'INTERRUPTED')
        # Lock must also be released so resume can start
        j_resume = self.store.create_job('modern-history', 'step3_resume', step='step3')
        self.assertEqual(j_resume['status'], 'RUNNING')

    def test_linked_subjects_needs_delta_rebuild_fanout(self) -> None:
        self.store.upsert_subject('polity', domain_profile='exam_psc')
        self.store.upsert_subject('economy', domain_profile='exam_psc')
        self.store.upsert_subject('python-guide', domain_profile='technical')
        self.store.upsert_subject('current_affairs', domain_profile='current_affairs')
        marked = self.store.flag_linked_subjects_for_rebuild(['polity', 'economy'], reason='ca_04 updated')
        self.assertEqual(len(marked), 8)
        pol = self.store.get_subject_summary('polity')
        tech = self.store.get_subject_summary('python-guide')
        self.assertEqual(pol['sync_status'], 'NEEDS_DELTA_REBUILD')
        self.assertEqual(pol['steps']['step2']['verdict'], 'STALE')
        self.assertEqual(tech['domain_profile'], 'technical')
        self.assertEqual(tech['sync_status'], 'SYNCED')

    def test_sse_stream_generator_replay_and_terminal_frame(self) -> None:
        self.store.upsert_subject('polity')
        job = self.store.create_job('polity', 'step1_build', step='step1')
        self.store.emit_job_event(job['job_id'], 'polity', 'step1', '1A_parse_toc', status='RUNNING', progress_pct=40)
        self.store.emit_job_event(job['job_id'], 'polity', 'step1', '1F_reports', status='DONE', progress_pct=100)

        async def _collect():
            frames = []
            async for frame in factory_v2.stream_job_events_sse(self.store, job['job_id'], after_seq=1, poll_interval_s=0.01):
                frames.append(frame)
            return frames

        frames = asyncio.run(_collect())
        self.assertEqual(len(frames), 2)  # 1 replayed event (seq 2) + 1 terminal event
        self.assertIn('id: 2', frames[0])
        self.assertIn('event: terminal', frames[1])
        self.assertEqual(len(self.store.list_global_events(limit=10)), 2)

    def test_prune_deleted_work_books_and_pending_pdfs_and_latency(self) -> None:
        self.store.upsert_subject('geography')
        self.store.upsert_book('geography', 'pdf_01', 'NCERT Geo', source_type='pdf')
        self.store.upsert_book('geography', 'geo_deleted', 'Deleted MD', source_type='md_research')
        removed = self.store.prune_missing_work_books('geography', active_book_ids=[])
        self.assertEqual(removed, ['geo_deleted'])

        pdf_dir = self.repo / 'work' / 'subjects' / 'geography' / 'books' / 'raw_geo'
        pdf_dir.mkdir(parents=True, exist_ok=True)
        (pdf_dir / 'ncert_geo.pdf').write_bytes(b'%PDF-1.4')
        self.assertEqual(self.store.detect_pending_pdfs('geography'), ['work/subjects/geography/books/raw_geo/ncert_geo.pdf'])

        t0 = time.perf_counter()
        items = self.store.list_subjects_fast()
        self.assertLess((time.perf_counter() - t0) * 1000.0, 50.0)
        self.assertEqual(len(items), 1)

    def test_db_snapshot_push_dry_run(self) -> None:
        self.store.upsert_subject('science')
        counts = db_snapshot_push.push_snapshot(self.db_path, neon_url='', apply=False)
        self.assertEqual(counts['subjects'], 1)
        self.assertEqual(counts['owner_gates'], 4)


if __name__ == '__main__':
    unittest.main()
