"""Tests for server.py v2 native handler paths: 409 LOCK_CONFLICT and 423 HUMAN_LOCKED.

Exercises _v2_native_handle directly with a temp DB (no FastAPI/httpx required).
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

import pytest

# step0 on sys.path so server / db_store import without packaging the tree.
STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402
from server import _v2_native_handle, _factory_store, _FACTORY_CACHE, _V2_CACHE_LOCK, REPO  # noqa: E402


@pytest.fixture()
def store(tmp_path, monkeypatch):
    """Isolated SQLite store; env is cleared so no Postgres backend is picked up."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture(autouse=True)
def clear_factory_cache():
    """Clear the process-wide factory store cache between tests."""
    with _V2_CACHE_LOCK:
        _FACTORY_CACHE.clear()
    yield
    with _V2_CACHE_LOCK:
        _FACTORY_CACHE.clear()


def _call(method, path, query='', body=None, store=None):
    """Helper to call _v2_native_handle with JSON body.
    If store is provided, inject it into the factory cache so the handler uses it.
    """
    body_bytes = json.dumps(body).encode('utf-8') if body is not None else b''
    if store is not None:
        # Inject the test store into the process-wide cache using the server's REPO key
        with _V2_CACHE_LOCK:
            _FACTORY_CACHE[str(REPO.resolve())] = store
    return _v2_native_handle(method, path, query, body_bytes)


def test_v2_native_lock_claim_conflict_returns_409(store, tmp_path):
    """POST /api/v2/locks/claim returns 409 when lock is held by another agent."""
    # Pre-seed a lock via the store directly
    store.claim_lock(resource_id='subject:economy:step2', owner_agent='agent-a', subject_slug='economy', step='step2')

    # Now try to claim the same lock with a different agent via the handler
    status, payload = _call('POST', '/api/v2/locks/claim', '', {
        'resource_id': 'subject:economy:step2',
        'agent_name': 'agent-b',
        'subject': 'economy',
        'step': 'step2',
    }, store=store)

    assert status == 409
    assert payload['ok'] is False
    assert payload['code'] == 'LOCK_CONFLICT'
    assert 'Lock held by another agent' in payload['error']


def test_v2_native_lock_claim_acquired_returns_200(store, tmp_path):
    """POST /api/v2/locks/claim returns 200 when lock is acquired."""
    status, payload = _call('POST', '/api/v2/locks/claim', '', {
        'resource_id': 'subject:economy:step3',
        'agent_name': 'agent-a',
        'subject': 'economy',
        'step': 'step3',
    }, store=store)

    assert status == 200
    assert payload['ok'] is True
    assert payload['acquired'] is True
    assert payload['resource_id'] == 'subject:economy:step3'


def test_v2_native_lock_claim_renew_returns_200_with_renewed(store, tmp_path):
    """POST /api/v2/locks/claim returns 200 with renewed=True when same agent re-claims."""
    # First claim
    _call('POST', '/api/v2/locks/claim', '', {
        'resource_id': 'subject:economy:step4',
        'agent_name': 'agent-a',
        'subject': 'economy',
        'step': 'step4',
    }, store=store)

    # Renew by same agent
    status, payload = _call('POST', '/api/v2/locks/claim', '', {
        'resource_id': 'subject:economy:step4',
        'agent_name': 'agent-a',
        'subject': 'economy',
        'step': 'step4',
    }, store=store)

    assert status == 200
    assert payload['ok'] is True
    assert payload['acquired'] is True
    assert payload['renewed'] is True


def test_v2_native_lock_release_returns_200(store, tmp_path):
    """POST /api/v2/locks/release returns 200 and releases the lock."""
    # Claim first
    _call('POST', '/api/v2/locks/claim', '', {
        'resource_id': 'subject:economy:step5',
        'agent_name': 'agent-a',
        'subject': 'economy',
        'step': 'step5',
    }, store=store)

    # Release
    status, payload = _call('POST', '/api/v2/locks/release', '', {
        'resource_id': 'subject:economy:step5',
        'agent_name': 'agent-a',
    }, store=store)

    assert status == 200
    assert payload['ok'] is True
    assert payload['released'] is True


def test_v2_native_human_locked_returns_423_on_claim(store, tmp_path):
    """POST /api/v2/locks/claim returns 423 HUMAN_LOCKED when chapter checkpoint is human_locked."""
    # First, create a subject and upsert a book to have a chapter
    store.upsert_subject('economy')
    store.upsert_book('economy', 'b1', 'Test Book', status='READY')

    # Insert a chapter checkpoint with human_locked=1
    with store._connect() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO chapter_checkpoints (subject_slug, step, chapter_id, status, human_locked, updated_at)
            VALUES (?, ?, ?, 'PENDING', 1, ?)
            ON CONFLICT(subject_slug, step, chapter_id) DO UPDATE SET human_locked=1
            """,
            ('economy', 'step2', 'ch1', '2025-01-01T00:00:00Z'),
        )

    # Now try to claim a lock for that chapter - should get 423
    status, payload = _call('POST', '/api/v2/locks/claim', '', {
        'resource_id': 'chapter:economy:step2:ch1',
        'agent_name': 'agent-a',
        'subject': 'economy',
        'step': 'step2',
    }, store=store)

    assert status == 423
    assert payload['ok'] is False
    assert payload['code'] == 'HUMAN_LOCKED'
    assert 'human_locked' in payload['error'].lower()


def test_v2_native_human_locked_returns_423_on_job_events(store, tmp_path):
    """POST /api/v2/jobs/events returns 423 HUMAN_LOCKED when trying to create job for human_locked chapter."""
    # First, create a subject and upsert a book to have a chapter
    store.upsert_subject('economy')
    store.upsert_book('economy', 'b1', 'Test Book', status='READY')

    # Insert a chapter checkpoint with human_locked=1
    with store._connect() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO chapter_checkpoints (subject_slug, step, chapter_id, status, human_locked, updated_at)
            VALUES (?, ?, ?, 'PENDING', 1, ?)
            ON CONFLICT(subject_slug, step, chapter_id) DO UPDATE SET human_locked=1
            """,
            ('economy', 'step2', 'ch2', '2025-01-01T00:00:00Z'),
        )

    # Try to create a job event for that human_locked chapter - should get 423
    status, payload = _call('POST', '/api/v2/jobs/events', '', {
        'job_id': 'job_test_1',
        'subject': 'economy',
        'step': 'step2',
        'substep': 'ch2',
        'status': 'RUNNING',
        'progress_pct': 10,
    }, store=store)

    assert status == 423
    assert payload['ok'] is False
    assert payload['code'] == 'HUMAN_LOCKED'
    assert 'human_locked' in payload['error'].lower()


def test_v2_native_job_lock_conflict_returns_409(store, tmp_path):
    """POST /api/v2/jobs/events returns 409 when job tries to acquire already-held step lock."""
    store.upsert_subject('economy')

    # First create a job that acquires the lock
    store.create_job('economy', 'webapp:step2', step='step2', job_id='job_first')

    # Try to create another job for the same (subject, step) - should get 409
    status, payload = _call('POST', '/api/v2/jobs/events', '', {
        'job_id': 'job_second',
        'subject': 'economy',
        'step': 'step2',
        'substep': 'ch1',
        'status': 'RUNNING',
        'progress_pct': 10,
    }, store=store)

    assert status == 409
    assert payload['ok'] is False
    assert payload['code'] == 'LOCK_CONFLICT'
    assert 'already active' in payload['error'].lower() or 'lock conflict' in payload['error'].lower()


def test_v2_native_get_subjects_returns_200(store, tmp_path):
    """GET /api/v2/subjects returns 200 with subject list."""
    store.upsert_subject('economy', is_active=True)
    store.upsert_subject('polity', is_active=False)

    status, payload = _call('GET', '/api/v2/subjects', 'active_only=true', store=store)

    assert status == 200
    assert payload['ok'] is True
    assert payload['count'] == 1
    assert payload['subjects'][0]['slug'] == 'economy'

    status_all, payload_all = _call('GET', '/api/v2/subjects', 'active_only=false', store=store)
    assert status_all == 200
    assert payload_all['count'] == 2
    slugs = {s['slug'] for s in payload_all['subjects']}
    assert slugs == {'economy', 'polity'}


def test_v2_native_get_step_reports_returns_200(store, tmp_path):
    """GET /api/v2/subjects/{slug}/steps/{step}/reports returns 200."""
    store.upsert_subject('economy')

    status, payload = _call('GET', '/api/v2/subjects/economy/steps/step2/reports', '', store=store)

    assert status == 200
    assert payload['ok'] is True
    assert payload['subject'] == 'economy'
    assert payload['step'] == 'step2'


def test_v2_native_get_step_reports_invalid_slug_returns_400(store, tmp_path):
    """GET with invalid slug returns 400."""
    status, payload = _call('GET', '/api/v2/subjects/INVALID SLUG/steps/step2/reports', '', store=store)

    assert status == 400
    assert payload['ok'] is False


def test_v2_native_get_locks_returns_200(store, tmp_path):
    """GET /api/v2/locks returns 200 with active locks list."""
    store.claim_lock('res-1', 'agent-a', subject_slug='economy', step='step2')

    status, payload = _call('GET', '/api/v2/locks', 'subject=economy', store=store)

    assert status == 200
    assert payload['ok'] is True
    assert payload['count'] == 1
    assert payload['locks'][0]['resource_id'] == 'res-1'


def test_v2_native_suggestions_lifecycle(store, tmp_path):
    """Suggestions: list, apply, dismiss via native handler."""
    store.upsert_subject('economy')

    # Create a suggestion
    sug = store.record_suggestion('economy', 'step2', 'gap', {'chapter': '5'})

    # List suggestions
    status, payload = _call('GET', '/api/v2/subjects/economy/suggestions', '', store=store)
    assert status == 200
    assert payload['count'] == 1

    # Apply suggestion
    status, payload = _call('POST', '/api/v2/suggestions/' + sug['id'] + '/apply', '', {}, store=store)
    assert status == 200
    assert payload['suggestion']['status'] == 'APPLIED'

    # Create another and dismiss
    sug2 = store.record_suggestion('economy', 'step2', 'style', {})
    status, payload = _call('POST', '/api/v2/suggestions/' + sug2['id'] + '/dismiss', '', {}, store=store)
    assert status == 200
    assert payload['suggestion']['status'] == 'DISMISSED'
