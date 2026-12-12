"""Contract tests for db_store.FactoryDBStore (Wave 1, lane/deepai-backend).

Covers the parts of the singular active DB that the v2 API and the migration
depend on:

* SQLite/Postgres dialect translation and the repo-relative POSIX path guard
* the Drive-sync boot refusal and its FACTORY_ALLOW_DRIVE_SYNC override
* subject/book upserts and the /api/subjects ready-count aggregate
* the 3-report step bundle, staleness detection and Owner gate seeding/refusal
* per-(subject, step) mutex locks and the full job lifecycle (events, cancel,
  restart recovery)
* unified active_locks claim/renew/conflict/release/reap
* proactive suggestions OPEN -> APPLIED | DISMISSED
* Step 0D fan-out (linked-subject rebuild flags) and work-book pruning

Every test runs against a throwaway SQLite file under pytest tmp_path, so the
real runtime/factory.db is never touched and no network backend is required.
"""
from __future__ import annotations

import sqlite3

import pytest

from db_store import (
    FactoryDBStore,
    JobLockConflictError,
    to_repo_relative_posix,
    utc_now,
    validate_subject_slug,
)


@pytest.fixture()
def store(tmp_path, monkeypatch):
    """Isolated SQLite store; env is cleared so no Postgres backend is picked up."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


def _reports(status='PASS', passed=3, total=3):
    return {'status': status, 'checks_passed': passed, 'checks_total': total}


# ----------------------------------------------------------------------
# Dialect translation and path normalization
# ----------------------------------------------------------------------
def test_sql_translation_is_dialect_specific():
    stmt = 'SELECT 1 FROM t WHERE a = ? AND b = ?'
    pg = object.__new__(FactoryDBStore)
    pg.backend = 'postgres'
    assert pg._sql(stmt) == 'SELECT 1 FROM t WHERE a = %s AND b = %s'
    sq = object.__new__(FactoryDBStore)
    sq.backend = 'sqlite'
    assert sq._sql(stmt) == stmt


def test_validate_subject_slug_accepts_and_rejects():
    assert validate_subject_slug('modern-history') == 'modern-history'
    assert validate_subject_slug(' current_affairs ') == 'current_affairs'
    for bad in ('', 'Modern-History', '-leading', 'has space', 'x' * 65):
        with pytest.raises(ValueError):
            validate_subject_slug(bad)


def test_to_repo_relative_posix_keeps_relative_and_strips_host_prefix(tmp_path):
    assert to_repo_relative_posix('work/subjects/eco/book.md', tmp_path) == 'work/subjects/eco/book.md'
    assert to_repo_relative_posix('work\\subjects\\eco\\book.md', tmp_path) == 'work/subjects/eco/book.md'
    outside = str(tmp_path.parent / 'elsewhere' / 'book.md')
    with pytest.raises(ValueError):
        to_repo_relative_posix(outside, tmp_path)


def test_to_repo_relative_posix_anchors_foreign_host_path(tmp_path):
    # A stale absolute path from another host layout is re-anchored on the
    # first known repo anchor it contains instead of leaking the host prefix.
    foreign = 'D:/other-host/runtime/step0/jobs/abc/book.md'.replace('/runtime/', '/paper new nov/runtime/')
    assert to_repo_relative_posix(foreign, tmp_path) == 'paper new nov/runtime/step0/jobs/abc/book.md'
    # With no known anchor there is nothing safe to store: refuse rather than
    # write a foreign absolute path into the canonical DB.
    with pytest.raises(ValueError):
        to_repo_relative_posix('D:/other-host/runtime/step0/jobs/abc/book.md', tmp_path)


def test_absolute_path_inside_repo_becomes_relative(tmp_path):
    inside = tmp_path / 'work' / 'subjects' / 'eco' / 'book.md'
    inside.parent.mkdir(parents=True)
    inside.write_text('x', encoding='utf-8')
    assert to_repo_relative_posix(str(inside), tmp_path) == 'work/subjects/eco/book.md'


# ----------------------------------------------------------------------
# Boot guards
# ----------------------------------------------------------------------
def test_drive_sync_boot_refused_then_overridable(tmp_path, monkeypatch):
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    risky = tmp_path / 'Google Drive' / 'My Drive' / 'factory.db'
    with pytest.raises(RuntimeError) as exc:
        FactoryDBStore(repo_root=tmp_path, sqlite_path=risky)
    assert 'cloud sync' in str(exc.value)

    monkeypatch.setenv('FACTORY_ALLOW_DRIVE_SYNC', '1')
    ok = FactoryDBStore(repo_root=tmp_path, sqlite_path=risky)
    assert ok.backend == 'sqlite'


def test_schema_boot_creates_control_plane_tables(store):
    with sqlite3.connect(str(store.sqlite_path)) as conn:
        names = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    for table in ('subjects', 'books', 'step_runs', 'step_reports', 'owner_gates',
                  'jobs', 'job_locks', 'job_events', 'active_locks', 'suggestions'):
        assert table in names
    # Migration 003 column upgrades applied idempotently.
    with sqlite3.connect(str(store.sqlite_path)) as conn:
        subject_cols = {row[1] for row in conn.execute('PRAGMA table_info(subjects)')}
    assert {'series_id', 'code_repo_links_json'} <= subject_cols


# ----------------------------------------------------------------------
# Subjects & books
# ----------------------------------------------------------------------
def test_upsert_subject_seeds_four_owner_gates(store):
    summary = store.upsert_subject('economy')
    assert summary['slug'] == 'economy'
    assert set(summary['gates']) == {'step0_accept', 'step1_accept_toc', 'pilot_calibration', 'step5_signoff'}
    assert all(g['status'] == 'PENDING_M4_REVIEW' for g in summary['gates'].values())


def test_upsert_subject_rejects_bad_domain_profile(store):
    with pytest.raises(ValueError):
        store.upsert_subject('economy', domain_profile='nonsense')


def test_upsert_book_is_idempotent_and_normalizes_paths(store):
    store.upsert_subject('economy')
    first = store.upsert_book('economy', 'b1', 'Budget 2024',
                              md_path='work\\subjects\\economy\\book.md',
                              sha256='a' * 64, pages_count=12, status='READY')
    assert first['md_path'] == 'work/subjects/economy/book.md'
    second = store.upsert_book('economy', 'b1', 'Budget 2024 v2', pages_count=14)
    assert second['title'] == 'Budget 2024 v2'
    summary = store.get_subject_summary('economy')
    assert summary['books_total'] == 1
    assert summary['books_ready'] == 1


def test_list_subjects_fast_counts_and_active_filter(store):
    store.upsert_subject('economy')
    store.upsert_subject('history-retired', is_active=False)
    store.upsert_book('economy', 'b1', 'A', status='READY')
    store.upsert_book('economy', 'b2', 'B', status='NEEDS_OCR')
    store.upsert_book('economy', 'b3', 'C', status='STUB')

    active = {s['slug']: s for s in store.list_subjects_fast(active_only=True)}
    assert set(active) == {'economy'}
    assert active['economy']['books_total'] == 3
    assert active['economy']['books_ready'] == 1
    assert active['economy']['books_by_status'] == {'READY': 1, 'NEEDS_OCR': 1, 'STUB': 1}

    everyone = {s['slug'] for s in store.list_subjects_fast(active_only=False)}
    assert 'history-retired' in everyone


def test_prune_missing_work_books_only_touches_work_sources(store):
    store.upsert_subject('economy')
    store.upsert_book('economy', 'keep', 'K', source_type='md_research')
    store.upsert_book('economy', 'drop', 'D', source_type='current_affairs')
    store.upsert_book('economy', 'pdf', 'P', source_type='pdf')
    removed = store.prune_missing_work_books('economy', ['keep'])
    assert removed == ['drop']
    assert store.get_subject_summary('economy')['books_total'] == 2


# ----------------------------------------------------------------------
# Step bundles, staleness and Owner gates
# ----------------------------------------------------------------------
def test_record_step_bundle_returns_all_three_reports(store):
    store.upsert_subject('economy')
    result = store.record_step_bundle(
        'economy', 'step2',
        _reports(passed=4, total=4), _reports(), _reports(status='FAIL'),
        input_sha256='in1', output_sha256='out1', mirror_json=False,
    )
    assert result['verdict'] == 'FAIL'
    assert result['has_implementation'] and result['has_testing'] and result['has_validation']
    assert result['implementation']['checks_passed'] == 4
    assert result['validation']['status'] == 'FAIL'
    assert result['acceptance'] == 'PENDING_M4_REVIEW'


def test_record_step_bundle_requires_all_reports_and_valid_step(store):
    store.upsert_subject('economy')
    with pytest.raises(ValueError):
        store.record_step_bundle('economy', 'step2', _reports(), {}, _reports(), mirror_json=False)
    with pytest.raises(ValueError):
        store.record_step_bundle('economy', 'step9', _reports(), _reports(), _reports(), mirror_json=False)


def test_get_step_reports_marks_stale_when_input_hash_moves(store):
    store.upsert_subject('economy')
    store.record_step_bundle('economy', 'step1', _reports(), _reports(), _reports(),
                             input_sha256='old-hash', mirror_json=False)
    same = store.get_step_reports('economy', 'step1', expected_input_sha256='old-hash')
    assert same['verdict'] == 'PASS' and same['is_stale'] is False
    moved = store.get_step_reports('economy', 'step1', expected_input_sha256='new-hash')
    assert moved['verdict'] == 'STALE' and moved['is_stale'] is True


def test_missing_reports_return_not_run(store):
    store.upsert_subject('economy')
    result = store.get_step_reports('economy', 'step3')
    assert result['verdict'] == 'NOT_RUN'
    assert result['run_id'] is None
    assert not result['has_implementation']


def test_record_step_bundle_mirrors_json_when_asked(store):
    store.upsert_subject('economy')
    store.record_step_bundle('economy', 'step2', _reports(), _reports(), _reports(), mirror_json=True)
    mirrored = store.repo_root / 'work' / 'subjects' / 'economy' / 'reports' / 'step2'
    for kind in ('implementation', 'testing', 'validation'):
        assert (mirrored / f'{kind}.json').is_file()


def test_owner_gate_refuses_auto_accept(store):
    store.upsert_subject('economy')
    with pytest.raises(PermissionError):
        store.set_owner_gate('economy', 'step0_accept', 'ACCEPTED', accepted_by='owner')
    with pytest.raises(ValueError):
        store.set_owner_gate('economy', 'step0_accept', 'ACCEPTED', accepted_by='',
                             explicit_owner_action=True)
    with pytest.raises(ValueError):
        store.set_owner_gate('economy', 'not_a_gate', 'REJECTED', accepted_by='owner')


def test_owner_gate_accept_with_explicit_action_surfaces_in_reports(store):
    store.upsert_subject('economy')
    gate = store.set_owner_gate('economy', 'step0_accept', 'ACCEPTED', accepted_by='owner',
                                artifact_sha256='abc', explicit_owner_action=True)
    assert gate['status'] == 'ACCEPTED' and gate['accepted_at']
    assert store.get_step_reports('economy', 'step0')['acceptance'] == 'ACCEPTED'
    assert store.get_subject_summary('economy')['gates']['step0_accept']['status'] == 'ACCEPTED'


def test_owner_gate_reject_needs_no_owner_action(store):
    store.upsert_subject('economy')
    gate = store.set_owner_gate('economy', 'step5_signoff', 'REJECTED', accepted_by='owner',
                                notes='needs rework')
    assert gate['status'] == 'REJECTED' and gate['accepted_at'] == ''


# ----------------------------------------------------------------------
# Per-(subject, step) mutex locks
# ----------------------------------------------------------------------
def test_step_lock_conflicts_with_a_different_job(store):
    store.upsert_subject('economy')
    store.acquire_step_lock('economy', 'step2', 'job_a')
    with pytest.raises(JobLockConflictError):
        store.acquire_step_lock('economy', 'step2', 'job_b')
    # Same owner may re-enter; another (subject, step) is independent.
    store.acquire_step_lock('economy', 'step2', 'job_a')
    store.acquire_step_lock('economy', 'step3', 'job_b')
    store.release_step_lock('economy', 'step2', 'job_a')
    store.acquire_step_lock('economy', 'step2', 'job_b')


# ----------------------------------------------------------------------
# Jobs, events and crash recovery
# ----------------------------------------------------------------------
def test_create_job_takes_lock_and_blocks_a_second_job(store):
    store.upsert_subject('economy')
    job = store.create_job('economy', 'webapp:step2', step='step2')
    assert job['status'] == 'RUNNING' and job['job_id']
    with pytest.raises(JobLockConflictError):
        store.create_job('economy', 'webapp:step2', step='step2')


def test_emit_events_done_releases_lock(store):
    store.upsert_subject('economy')
    job = store.create_job('economy', 'webapp:step2', step='step2')
    jid = job['job_id']
    store.emit_job_event(jid, 'economy', 'step2', 'chapters', progress_pct=40, detail='half')
    store.emit_job_event(jid, 'economy', 'step2', 'chapters', status='DONE', progress_pct=100)
    assert store.get_job(jid)['status'] == 'DONE'
    events = store.list_job_events(jid)
    assert [e['seq'] for e in events] == [1, 2]
    assert store.list_job_events(jid, after_seq=1)[0]['seq'] == 2
    # lock released on DONE
    store.create_job('economy', 'webapp:step2', step='step2')


def test_emit_failed_marks_job_failed(store):
    store.upsert_subject('economy')
    jid = store.create_job('economy', 'webapp:step2', step='step2')['job_id']
    store.emit_job_event(jid, 'economy', 'step2', 'chapters', status='GATE_FAIL', progress_pct=60)
    assert store.get_job(jid)['status'] == 'FAILED'


def test_cancel_job_releases_lock(store):
    store.upsert_subject('economy')
    jid = store.create_job('economy', 'webapp:step2', step='step2')['job_id']
    out = store.cancel_job(jid)
    assert out['status'] == 'CANCELLED'
    assert store.get_job(jid)['status'] == 'CANCELLED'
    store.create_job('economy', 'webapp:step2', step='step2')


def test_list_global_events_returns_chronological_order(store):
    store.upsert_subject('economy')
    jid = store.create_job('economy', 'webapp:step2', step='step2')['job_id']
    for i in range(3):
        store.emit_job_event(jid, 'economy', 'step2', 's%d' % i, progress_pct=10 * (i + 1))
    events = store.list_global_events(limit=10)
    assert [e['substep'] for e in events] == ['s0', 's1', 's2']


def test_recover_interrupted_jobs_only_reaps_stale_heartbeats(store):
    store.upsert_subject('economy')
    stale = store.create_job('economy', 'webapp:step2', step='step2')['job_id']
    fresh = store.create_job('economy', 'webapp:step3', step='step3')['job_id']
    with sqlite3.connect(str(store.sqlite_path)) as conn:
        conn.execute("UPDATE jobs SET heartbeat_at = '2000-01-01T00:00:00Z', updated_at = '2000-01-01T00:00:00Z' WHERE job_id = ?", (stale,))
        conn.commit()
    recovered = store.recover_interrupted_jobs(stale_after_seconds=45)
    assert [r['job_id'] for r in recovered] == [stale]
    assert store.get_job(stale)['status'] == 'INTERRUPTED'
    assert store.get_job(fresh)['status'] == 'RUNNING'
    # The stale job's mutex is gone, so a new job can take that step.
    store.create_job('economy', 'webapp:step2', step='step2')


# ----------------------------------------------------------------------
# Unified active_locks
# ----------------------------------------------------------------------
def test_claim_lock_renew_conflict_and_release(store):
    first = store.claim_lock('subject:economy', 'agent-a', subject_slug='economy')
    assert first['acquired'] is True and first['renewed'] is False
    renewed = store.claim_lock('subject:economy', 'agent-a', subject_slug='economy')
    assert renewed['acquired'] is True and renewed['renewed'] is True
    blocked = store.claim_lock('subject:economy', 'agent-b', subject_slug='economy')
    assert blocked['acquired'] is False and blocked['conflict'] is True
    assert blocked['owner_agent'] == 'agent-a'

    locks = store.list_active_locks(subject_slug='economy')
    assert len(locks) == 1 and locks[0]['resource_id'] == 'subject:economy'

    wrong = store.release_lock('subject:economy', 'agent-b')
    assert wrong['released'] is False
    assert store.release_lock('subject:economy', 'agent-a')['released'] is True
    assert store.list_active_locks() == []


def test_claim_lock_requires_resource_id(store):
    with pytest.raises(ValueError):
        store.claim_lock('', 'agent-a')


def test_reap_expired_locks(store):
    store.claim_lock('stale:resource', 'agent-a', ttl_seconds=900)
    with sqlite3.connect(str(store.sqlite_path)) as conn:
        conn.execute("UPDATE active_locks SET expires_at = '2000-01-01T00:00:00Z' WHERE resource_id = 'stale:resource'")
        conn.commit()
    assert store.reap_expired_locks() == 1
    assert store.list_active_locks() == []


# ----------------------------------------------------------------------
# Proactive suggestions
# ----------------------------------------------------------------------
def test_suggestion_lifecycle(store):
    created = store.record_suggestion('economy', 'step2', 'gap', {'chapter': '5'})
    assert created['status'] == 'OPEN'
    listed = store.list_suggestions(subject_slug='economy', status='OPEN')
    assert len(listed) == 1 and listed[0]['payload'] == {'chapter': '5'}

    applied = store.resolve_suggestion(created['id'], 'apply')
    assert applied['status'] == 'APPLIED' and applied['resolved_at']
    assert store.list_suggestions(subject_slug='economy', status='OPEN') == []

    other = store.record_suggestion('economy', 'step3', 'style', {})
    assert store.resolve_suggestion(other['id'], 'dismiss')['status'] == 'DISMISSED'

    with pytest.raises(ValueError):
        store.resolve_suggestion(created['id'], 'explode')
    with pytest.raises(KeyError):
        store.resolve_suggestion('sug_missing', 'apply')


def test_list_suggestions_filters(store):
    store.record_suggestion('economy', 'step2', 'gap', {})
    store.record_suggestion('polity', 'step2', 'gap', {})
    store.record_suggestion('economy', 'step4', 'gap', {})
    assert len(store.list_suggestions()) == 3
    assert len(store.list_suggestions(subject_slug='economy')) == 2
    assert len(store.list_suggestions(step='step2')) == 2
    assert len(store.list_suggestions(subject_slug='economy', step='step4')) == 1


# ----------------------------------------------------------------------
# Step 0D fan-out
# ----------------------------------------------------------------------
def test_flag_linked_subjects_marks_downstream_stale(store):
    store.upsert_subject('polity')
    marked = store.flag_linked_subjects_for_rebuild(['polity'], reason='source changed')
    assert {m['step'] for m in marked} == {'step2', 'step3', 'step4', 'step5'}
    assert all(m['verdict'] == 'STALE' for m in marked)
    summary = store.get_subject_summary('polity')
    assert summary['sync_status'] == 'NEEDS_DELTA_REBUILD'
    for step in ('step2', 'step3', 'step4', 'step5'):
        assert summary['steps'][step]['verdict'] == 'STALE'


def test_flag_linked_subjects_skips_unknown_and_validates_from_step(store):
    store.upsert_subject('polity')
    assert store.flag_linked_subjects_for_rebuild(['absent-subject'], from_step='step3') == []
    with pytest.raises(ValueError):
        store.flag_linked_subjects_for_rebuild(['polity'], from_step='step8')


def test_mark_downstream_stale_is_flag_alias(store):
    store.upsert_subject('polity')
    marked = store.mark_downstream_stale(['polity'], from_step='step4')
    assert {m['step'] for m in marked} == {'step4', 'step5'}


def test_utc_now_shape():
    ts = utc_now()
    assert len(ts) == 20 and ts.endswith('Z') and ts[10] == 'T'
