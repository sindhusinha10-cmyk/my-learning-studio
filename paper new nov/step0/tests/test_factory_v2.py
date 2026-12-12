"""Contract tests for the factory_v2 router (Wave 1, lane/deepai-backend).

Complements test_factory_v2_story_seed.py (story seed + errata) by covering:
- GET  /api/v2/health
- GET  /api/v2/subjects (+ active_only filter)
- GET  /api/v2/subjects/{slug}/steps/{step}/reports (valid + invalid slug)
- GET  /api/v2/jobs/{job_id} and POST /api/v2/jobs/{job_id}/cancel
- POST /api/v2/jobs/events (live event ingest; job auto-created)
- GET  /api/v2/jobs/{job_id}/stream (SSE headers, terminal job)
- GET  /api/v2/events/stream (SSE ping frame)
- GET  /api/v2/subjects/{slug}/suggestions (+ step/status filters)
- POST /api/v2/suggestions/{id}/{action} (apply, dismiss, invalid, missing)
- GET  /api/v2/locks, POST /api/v2/locks/claim (acquired, conflict 409), POST /api/v2/locks/release
- GET  /api/v2/subjects/{slug}/quarantine (+ status filter)

Every test runs against a throwaway SQLite file under pytest tmp_path, so the
real runtime/factory.db is never touched.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

# step0 on sys.path so db_store / routers import without packaging the tree.
STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402


@pytest.fixture()
def store(tmp_path, monkeypatch):
    """Isolated SQLite store; env is cleared so no Postgres backend is picked up."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture()
def client(store, tmp_path):
    """TestClient over the real v2 router, with the isolated store injected."""
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from routers.factory_v2 import build_fastapi_v2_router

    app = FastAPI()
    app.include_router(build_fastapi_v2_router(tmp_path, store=store))
    return TestClient(app)


# --------------------------------------------------------------------------
# Health
# --------------------------------------------------------------------------
def test_health_endpoint(client):
    data = client.get('/api/v2/health').json()
    assert data == {'ok': True, 'service': 'factory-v2', 'status': 'healthy'}


# --------------------------------------------------------------------------
# Subjects
# --------------------------------------------------------------------------
def test_list_subjects_and_active_filter(client, store):
    store.upsert_subject('economy', is_active=True)
    store.upsert_subject('polity', is_active=False)

    active = client.get('/api/v2/subjects').json()
    assert active['ok'] is True
    slugs = {s['slug'] for s in active['subjects']}
    assert slugs == {'economy'}

    everything = client.get('/api/v2/subjects', params={'active_only': False}).json()
    assert {s['slug'] for s in everything['subjects']} == {'economy', 'polity'}


# --------------------------------------------------------------------------
# Step reports
# --------------------------------------------------------------------------
def test_step_reports_valid_and_invalid_slug(client, store):
    store.upsert_subject('economy')
    ok = client.get('/api/v2/subjects/economy/steps/step2/reports')
    assert ok.status_code == 200
    body = ok.json()
    assert body['subject'] == 'economy'
    assert body['step'] == 'step2'

    bad = client.get('/api/v2/subjects/INVALID SLUG/steps/step2/reports')
    assert bad.status_code == 400


# --------------------------------------------------------------------------
# Step 1 evidence (read-only TOC linkage + coverage + CA tagging)
# --------------------------------------------------------------------------
def test_step1_evidence_links_nodes_to_books_and_coverage(client, tmp_path):
    import json

    step1_dir = tmp_path / 'paper new nov' / 'runtime' / 'step1' / 'modern-history'
    step1_dir.mkdir(parents=True)
    (step1_dir / 'toc.json').write_text(json.dumps({
        'generated_at': '2026-12-12T00:00:00Z',
        'books': [{'book_id': 'book_a', 'title': 'Modern India'}],
        'toc': [{'id': 'toc-1', 'book_id': 'book_a', 'title': 'Wars', 'sources': [{'book_id': 'book_a'}]}],
    }), encoding='utf-8')
    (step1_dir / 'skeleton.json').write_text(json.dumps({
        'acceptance_status': 'PENDING_M4_REVIEW',
        'nodes': [
            {'id': 'n-1', 'parent_id': None, 'level': 1, 'title': 'Wars',
             'source_map': [{'book_id': 'book_a', 'sheet_start': 4, 'sheet_end': 9}]},
            {'id': 'n-2', 'parent_id': 'n-1', 'level': 2, 'title': 'Doctrine of Lapse',
             'source_map': [{'book_id': 'book_a', 'sheet_start': 10, 'sheet_end': 12}]},
        ],
    }), encoding='utf-8')
    (step1_dir / 'coverage.json').write_text(json.dumps({
        'totals': {'units': 1, 'covered_real': 1, 'partial': 0, 'gap': 0, 'topic_coverage_pct': 100.0},
        'rows': [{'unit_id': 't-1-s1', 'topic': 'Wars', 'subtopic': 'Doctrine of Lapse',
                  'status': 'COVERED', 'verdict': 'FULL', 'counts_as_coverage': True,
                  'matched_row_id': 'toc-1', 'matched_row_title': 'Wars',
                  'evidence': [{'book_id': 'book_a', 'sheet_start': 10, 'sheet_end': 12}]}],
    }), encoding='utf-8')
    (step1_dir / 'validation.json').write_text(json.dumps({
        'ok': True,
        'checks': [{'check': 'toc_nodes_complete', 'ok': True, 'detail': 'fine'}],
    }), encoding='utf-8')
    ca_dir = tmp_path / 'paper new nov' / 'work' / 'subjects' / 'modern-history' / 'blueprints'
    ca_dir.mkdir(parents=True)
    (ca_dir / 'blueprint-ca-tagging.json').write_text(json.dumps({
        'totals': {'units': 1, 'ca_applicable': 1},
        'units': [{'unit_id': 't-1-s1', 'title': 'Wars', 'ca_applicable': True, 'reason': 'chronology'}],
    }), encoding='utf-8')

    resp = client.get('/api/v2/subjects/modern-history/step1/evidence')
    assert resp.status_code == 200
    body = resp.json()
    assert body['ok'] is True
    assert body['subject'] == 'modern-history'
    assert body['node_count'] == 2
    assert body['books'] == [{'book_id': 'book_a', 'title': 'Modern India'}]
    top = body['tree'][0]
    assert top['id'] == 'n-1'
    assert top['child_count'] == 1
    assert top['passages'][0]['book_title'] == 'Modern India'
    assert top['coverage_units'][0]['unit_id'] == 't-1-s1'
    assert top['ca_applicable'] is True
    assert top['children'][0]['id'] == 'n-2'
    assert body['coverage']['totals']['topic_coverage_pct'] == 100.0
    assert body['validation']['passed'] == 1
    assert body['ca_tagging']['totals']['ca_applicable'] == 1


def test_step1_evidence_missing_artifacts_are_reported_not_invented(client, tmp_path):
    resp = client.get('/api/v2/subjects/modern-history/step1/evidence')
    assert resp.status_code == 200
    body = resp.json()
    assert body['tree'] == []
    assert body['coverage']['source'] == 'missing'
    assert body['validation']['source'] == 'missing'
    assert body['ca_tagging']['source'] == 'missing'

    bad = client.get('/api/v2/subjects/INVALID SLUG/step1/evidence')
    assert bad.status_code == 400


# --------------------------------------------------------------------------
# Jobs: cancel
# --------------------------------------------------------------------------
def test_cancel_job(client, store):
    job = store.create_job('economy', 'webapp:step2', step='step2')
    resp = client.post(f"/api/v2/jobs/{job['job_id']}/cancel")
    assert resp.status_code == 200
    body = resp.json()
    assert body['ok'] is True
    assert body['status'] == 'CANCELLED'
    assert store.get_job(job['job_id'])['status'] == 'CANCELLED'


# --------------------------------------------------------------------------
# Live event ingest
# --------------------------------------------------------------------------
def test_ingest_live_event_creates_job(client, store):
    resp = client.post('/api/v2/jobs/events', json={
        'job_id': 'live_1', 'subject': 'economy', 'step': 'step2', 'substep': 's1',
        'status': 'RUNNING', 'progress_pct': 25, 'message': 'working',
    })
    assert resp.status_code == 200
    ev = resp.json()['event']
    assert ev['job_id'] == 'live_1'
    assert ev['progress_pct'] == 25
    assert store.get_job('live_1') is not None
    assert len(store.list_job_events('live_1')) == 1


def test_ingest_live_event_requires_job_id(client):
    resp = client.post('/api/v2/jobs/events', json={'status': 'RUNNING'})
    assert resp.status_code == 400


# --------------------------------------------------------------------------
# SSE streams
# --------------------------------------------------------------------------
def test_job_stream_terminal_job_has_sse_content_type(client, store):
    job = store.create_job('economy', 'webapp:step2', step='step2')
    store.cancel_job(job['job_id'])
    resp = client.get(f"/api/v2/jobs/{job['job_id']}/stream")
    assert resp.status_code == 200
    assert resp.headers['content-type'].startswith('text/event-stream')


def test_global_events_stream_emits_ping(client, store):
    job = store.create_job('economy', 'webapp:step2', step='step2')
    store.emit_job_event(job['job_id'], 'economy', 'step2', 'substep1', progress_pct=10)
    resp = client.get('/api/v2/events/stream')
    assert resp.status_code == 200
    assert resp.headers['content-type'].startswith('text/event-stream')
    assert ': ping' in resp.text


# --------------------------------------------------------------------------
# Suggestions
# --------------------------------------------------------------------------
def test_list_suggestions_filters(client, store):
    store.upsert_subject('economy')
    store.record_suggestion('economy', 'step2', 'gap', {'note': 'a'}, suggestion_id='sug_a')
    store.record_suggestion('economy', 'step3', 'gap', {'note': 'b'}, suggestion_id='sug_b')

    assert client.get('/api/v2/subjects/economy/suggestions').json()['count'] == 2
    step2 = client.get('/api/v2/subjects/economy/suggestions', params={'step': 'step2'}).json()
    assert [s['id'] for s in step2['suggestions']] == ['sug_a']
    open_only = client.get('/api/v2/subjects/economy/suggestions', params={'status': 'OPEN'}).json()
    assert open_only['count'] == 2


def test_resolve_suggestion_apply_and_dismiss(client, store):
    store.record_suggestion('economy', 'step2', 'gap', {}, suggestion_id='sug_a')
    store.record_suggestion('economy', 'step2', 'gap', {}, suggestion_id='sug_b')

    applied = client.post('/api/v2/suggestions/sug_a/apply').json()
    assert applied['suggestion']['status'] == 'APPLIED'
    dismissed = client.post('/api/v2/suggestions/sug_b/dismiss').json()
    assert dismissed['suggestion']['status'] == 'DISMISSED'


def test_resolve_suggestion_invalid_action_and_missing(client, store):
    store.record_suggestion('economy', 'step2', 'gap', {}, suggestion_id='sug_a')
    assert client.post('/api/v2/suggestions/sug_a/explode').status_code == 400
    assert client.post('/api/v2/suggestions/missing/apply').status_code == 404


# --------------------------------------------------------------------------
# active_locks
# --------------------------------------------------------------------------
def test_lock_claim_list_release(client, store):
    claimed = client.post('/api/v2/locks/claim', json={
        'resource_id': 'res-1', 'agent_name': 'agent-a', 'ttl_seconds': 900,
        'subject': 'economy', 'step': 'step2',
    }).json()
    assert claimed['ok'] is True
    assert claimed['acquired'] is True

    listed = client.get('/api/v2/locks').json()
    assert listed['count'] == 1
    assert listed['locks'][0]['resource_id'] == 'res-1'
    assert client.get('/api/v2/locks', params={'subject': 'economy'}).json()['count'] == 1
    assert client.get('/api/v2/locks', params={'subject': 'polity'}).json()['count'] == 0

    released = client.post('/api/v2/locks/release', json={
        'resource_id': 'res-1', 'agent_name': 'agent-a',
    }).json()
    assert released['ok'] is True
    assert client.get('/api/v2/locks').json()['count'] == 0


def test_lock_claim_conflict_returns_409(client, store):
    store.claim_lock(resource_id='res-1', owner_agent='agent-a')
    resp = client.post('/api/v2/locks/claim', json={
        'resource_id': 'res-1', 'agent_name': 'agent-b',
    })
    assert resp.status_code == 409


# --------------------------------------------------------------------------
# Quarantine inbox
# --------------------------------------------------------------------------
def test_list_quarantine_tickets(client, store):
    store.upsert_subject('economy')
    store.create_quarantine_ticket('economy', 'work/books/x.pdf', 'BROKEN_CMAP', detail='garbage')
    resp = client.get('/api/v2/subjects/economy/quarantine')
    assert resp.status_code == 200
    body = resp.json()
    assert body['count'] == 1
    assert body['tickets'][0]['reason_code'] == 'BROKEN_CMAP'
    open_only = client.get('/api/v2/subjects/economy/quarantine', params={'status': 'OPEN'})
    assert open_only.json()['count'] == 1


# --------------------------------------------------------------------------
# Pipeline manifest (Spec 13 Level 2 breadcrumb)
# --------------------------------------------------------------------------
def test_pipeline_manifest_all_profiles(client, store):
    """Each profile resolves to its manifest with the full 7-step ladder."""
    cases = [
        ('economy', 'exam_psc', 'exam_psc'),
        ('tech', 'technical', 'technical_comic'),
        ('ca', 'current_affairs', 'current_affairs'),
        ('gen', 'general', 'general'),
    ]
    for slug, db_profile, api_profile in cases:
        store.upsert_subject(slug, domain_profile=db_profile)
        resp = client.get(f'/api/v2/books/{slug}/pipeline-manifest')
        assert resp.status_code == 200, slug
        body = resp.json()
        assert body['ok'] is True
        assert body['slug'] == slug
        assert body['profile'] == api_profile
        ids = [s['id'] for s in body['steps']]
        assert ids == ['home', '0', '1', '2', '2.5', '3-4', '5']


def test_pipeline_manifest_unregistered_slug_falls_back_to_general(client):
    """A book known on disk but not in the registry still renders navigation."""
    resp = client.get('/api/v2/books/not-yet-registered/pipeline-manifest')
    assert resp.status_code == 200
    body = resp.json()
    assert body['profile'] == 'general'
    assert len(body['steps']) == 7


def test_pipeline_manifest_rejects_invalid_slug(client):
    resp = client.get('/api/v2/books/Bad%20Slug/pipeline-manifest')
    assert resp.status_code == 400
