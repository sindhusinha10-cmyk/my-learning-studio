"""Tests for Migration 005: work inbox, agent presence, prune, and secrets.env.

Every test runs against a throwaway SQLite file under pytest tmp_path, so the
real runtime/factory.db is never touched.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore, load_secrets_env, parse_secrets_env  # noqa: E402
from presence_and_inbox_mixin import _utc_before  # noqa: E402


@pytest.fixture()
def store(tmp_path, monkeypatch):
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture()
def client(store, tmp_path):
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from routers.factory_v2 import build_fastapi_v2_router

    app = FastAPI()
    app.include_router(build_fastapi_v2_router(tmp_path, store=store))
    return TestClient(app)


# --------------------------------------------------------------------------
# Presence
# --------------------------------------------------------------------------
def test_presence_heartbeat_upserts_and_lists(store):
    store.heartbeat_presence('claude-cli', 'pc-1', subject_slug='polity', step='step2', current_action='reading TOC')
    store.heartbeat_presence('claude-cli', 'pc-1', subject_slug='polity', step='step2', current_action='editing chapter 3')
    rows = store.list_presence(subject_slug='polity')
    assert len(rows) == 1
    assert rows[0]['current_action'] == 'editing chapter 3'
    assert rows[0]['effective_status'] == 'ACTIVE'


def test_presence_stale_heartbeat_reports_offline(store):
    row = store.heartbeat_presence('kilo', 'pc-2', status='ACTIVE')
    old = _utc_before(3600)
    with store._connect() as conn:
        conn.execute("UPDATE agent_presence SET last_heartbeat_at = ? WHERE agent_name = 'kilo'", (old,))
    rows = store.list_presence()
    assert rows[0]['agent_name'] == row['agent_name']
    assert rows[0]['is_stale'] is True
    assert rows[0]['effective_status'] == 'OFFLINE'


def test_presence_requires_identity_and_valid_status(store):
    with pytest.raises(ValueError):
        store.heartbeat_presence('', 'pc-1')
    with pytest.raises(ValueError):
        store.heartbeat_presence('kilo', '')
    with pytest.raises(ValueError):
        store.heartbeat_presence('kilo', 'pc-1', status='SLEEPING')


def test_presence_http_endpoints(client):
    res = client.post('/api/v2/presence/heartbeat', json={
        'agent_name': 'deepai', 'machine_id': 'pc-3', 'subject': 'economy', 'current_action': 'converting map',
    })
    assert res.status_code == 200
    assert res.json()['presence']['agent_name'] == 'deepai'
    listing = client.get('/api/v2/presence?subject=economy').json()
    assert listing['count'] == 1


# --------------------------------------------------------------------------
# Work Inbox lifecycle
# --------------------------------------------------------------------------
def _make_item(store, **kw):
    base = dict(subject_slug='polity', task_type='FIX_FACT', target_type='paragraph', target_id='ch3:p12', owner_note='Fix the 1975 date')
    base.update(kw)
    return store.create_work_item(**base)


def test_work_item_full_lifecycle(store):
    item = _make_item(store)
    assert item['status'] == 'OPEN'

    claimed = store.claim_work_item(item['id'], 'claude-cli')
    assert claimed['claimed'] is True
    assert store.get_work_item(item['id'])['status'] == 'CLAIMED'

    started = store.start_work_item(item['id'], 'claude-cli')
    assert started['started'] is True

    done = store.complete_work_item(item['id'], 'claude-cli', 'Corrected date to 1975', changed_files=['work/subjects/polity/step3/ch3.md'])
    assert done['completed'] is True
    assert done['item']['status'] == 'DONE'
    assert done['item']['changed_files'] == ['work/subjects/polity/step3/ch3.md']
    assert store.list_active_locks() == []

    verified = store.verify_work_item(item['id'], 'owner', action='VERIFY')
    assert verified['verified'] is True
    assert verified['item']['status'] == 'VERIFIED'


def test_work_item_claim_conflict_is_409_over_http(client, store):
    item = _make_item(store)
    first = client.post(f"/api/v2/work-inbox/{item['id']}/claim", json={'agent_name': 'agent-a'})
    assert first.status_code == 200
    second = client.post(f"/api/v2/work-inbox/{item['id']}/claim", json={'agent_name': 'agent-b'})
    assert second.status_code == 409


def test_work_item_start_over_http(client, store):
    item = _make_item(store)
    claimed = client.post(f"/api/v2/work-inbox/{item['id']}/claim", json={'agent_name': 'agent-a'})
    assert claimed.status_code == 200
    started = client.post(f"/api/v2/work-inbox/{item['id']}/start", json={'agent_name': 'agent-a'})
    assert started.status_code == 200
    assert started.json()['started'] is True
    assert started.json()['item']['status'] == 'IN_PROGRESS'
    again = client.post(f"/api/v2/work-inbox/{item['id']}/start", json={'agent_name': 'agent-a'})
    assert again.status_code == 409


def test_work_item_complete_by_wrong_agent_is_409(store):
    item = _make_item(store)
    store.claim_work_item(item['id'], 'agent-a')
    res = store.complete_work_item(item['id'], 'agent-b', 'not mine')
    assert res['completed'] is False
    assert store.get_work_item(item['id'])['status'] == 'CLAIMED'


def test_work_item_validation(store):
    with pytest.raises(ValueError):
        _make_item(store, task_type='MAKE_COFFEE')
    with pytest.raises(ValueError):
        _make_item(store, target_type='spaceship')
    with pytest.raises(ValueError):
        _make_item(store, subject_slug='Bad Slug!')
    with pytest.raises(ValueError):
        store.list_work_inbox(status='NONSENSE')


def test_work_inbox_http_create_and_verify(client):
    created = client.post('/api/v2/work-inbox', json={
        'subject': 'economy', 'task_type': 'CONVERT_TO_VISUAL', 'target_type': 'svg',
        'target_id': 'fig-2', 'owner_note': 'Convert this paragraph to a timeline SVG',
    })
    assert created.status_code == 200
    item_id = created.json()['item']['id']
    listing = client.get('/api/v2/work-inbox?subject=economy&status=OPEN').json()
    assert listing['count'] == 1
    verified = client.post(f'/api/v2/work-inbox/{item_id}/verify', json={'owner_name': 'owner', 'action': 'DISMISS'})
    assert verified.status_code == 200
    assert verified.json()['item']['status'] == 'DISMISSED'


def test_work_inbox_broadcasts_to_global_event_feed(client, store):
    created = client.post('/api/v2/work-inbox', json={
        'subject': 'polity', 'task_type': 'FIX_FACT', 'target_type': 'paragraph',
        'target_id': 'ch3:p12', 'owner_note': 'Fix the 1975 date',
    })
    item_id = created.json()['item']['id']
    events = store.list_global_events(limit=20)
    assert any('NEW FIX_FACT' in str(e.get('detail')) and item_id in str(e.get('detail')) for e in events)


# --------------------------------------------------------------------------
# 30-day smart prune
# --------------------------------------------------------------------------
def test_prune_dry_run_deletes_nothing(store):
    item = _make_item(store)
    store.claim_work_item(item['id'], 'agent-a')
    store.complete_work_item(item['id'], 'agent-a', 'done long ago')
    with store._connect() as conn:
        conn.execute("UPDATE work_inbox SET resolved_at = ?, updated_at = ? WHERE id = ?", (_utc_before(40 * 86400), _utc_before(40 * 86400), item['id']))
    res = store.prune_expired_data(retention_days=30, dry_run=True)
    assert res['dry_run'] is True
    assert res['pruned']['work_inbox'] == 1
    assert store.get_work_item(item['id'])['status'] == 'DONE'


def test_prune_removes_only_disposable_noise(store):
    # Old terminal inbox item -> pruned.
    old_done = _make_item(store)
    store.claim_work_item(old_done['id'], 'agent-a')
    store.complete_work_item(old_done['id'], 'agent-a', 'old fix')
    # Fresh OPEN item -> kept.
    fresh_open = _make_item(store, target_id='ch9:p1')
    # Old still-CLAIMED item -> kept (unresolved work is never deleted).
    old_claimed = _make_item(store, target_id='ch9:p2')
    store.claim_work_item(old_claimed['id'], 'agent-b')
    old_ts = _utc_before(40 * 86400)
    with store._connect() as conn:
        conn.execute("UPDATE work_inbox SET resolved_at = ?, updated_at = ? WHERE id = ?", (old_ts, old_ts, old_done['id']))
        conn.execute("UPDATE work_inbox SET created_at = ?, updated_at = ? WHERE id = ?", (old_ts, old_ts, old_claimed['id']))
        conn.execute("UPDATE agent_presence SET last_heartbeat_at = ?", (old_ts,))
    store.heartbeat_presence('kilo', 'pc-9')
    # Old job event -> pruned; old suggestion -> pruned; expired lock -> pruned.
    store.broadcast_event('presence', detail='ancient event')
    with store._connect() as conn:
        conn.execute("UPDATE job_events SET created_at = ?", (old_ts,))
    sug = store.record_suggestion('polity', 'step3', 'STYLE', {'note': 'x'})
    store.resolve_suggestion(sug['id'], 'dismiss')
    with store._connect() as conn:
        conn.execute("UPDATE suggestions SET resolved_at = ?, created_at = ?", (old_ts, old_ts))
    store.claim_lock('subject:polity:step3', 'agent-x', ttl_seconds=1)
    with store._connect() as conn:
        conn.execute("UPDATE active_locks SET expires_at = ? WHERE resource_id = 'subject:polity:step3'", (old_ts,))

    res = store.prune_expired_data(retention_days=30)
    assert res['pruned']['work_inbox'] == 1
    assert res['pruned']['suggestions'] == 1
    assert res['pruned']['active_locks'] == 1
    assert res['pruned']['job_events'] >= 1
    assert store.get_work_item(fresh_open['id'])['status'] == 'OPEN'
    assert store.get_work_item(old_claimed['id'])['status'] == 'CLAIMED'
    with pytest.raises(KeyError):
        store.get_work_item(old_done['id'])


def test_prune_never_touches_owner_gates_or_checkpoints(store):
    store.upsert_subject('polity', domain_profile='exam_psc')
    store.set_owner_gate('polity', 'step1_accept_toc', 'ACCEPTED', 'Owner', explicit_owner_action=True)
    store.save_chapter_checkpoint('polity', 'step3', 'ch1', status='DONE', human_locked=True)
    with store._connect() as conn:
        conn.execute("UPDATE owner_gates SET updated_at = ?", (_utc_before(400 * 86400),))
        conn.execute("UPDATE chapter_checkpoints SET updated_at = ?", (_utc_before(400 * 86400),))
    store.prune_expired_data(retention_days=30)
    summary = store.get_subject_summary('polity')
    assert summary['gates']['step1_accept_toc']['status'] == 'ACCEPTED'
    checkpoints = store.list_chapter_checkpoints('polity', 'step3')
    assert len(checkpoints) == 1 and bool(checkpoints[0]['human_locked'])


# --------------------------------------------------------------------------
# secrets.env (zero-leak per-PC config)
# --------------------------------------------------------------------------
def test_parse_secrets_env_handles_comments_quotes_and_export():
    parsed = parse_secrets_env(
        '# comment\nAGENT_NAME=kilo\nMACHINE_ID="pc-7"\nexport NEON_DATABASE_URL=\nBAD_LINE\n'
    )
    assert parsed == {'AGENT_NAME': 'kilo', 'MACHINE_ID': 'pc-7', 'NEON_DATABASE_URL': ''}


def test_load_secrets_env_does_not_override_real_env(tmp_path, monkeypatch):
    (tmp_path / 'secrets.env').write_text('AGENT_NAME=from-file\nMACHINE_ID=pc-file\n', encoding='utf-8')
    monkeypatch.setenv('AGENT_NAME', 'already-set')
    monkeypatch.delenv('MACHINE_ID', raising=False)
    load_secrets_env(tmp_path)
    assert os.environ['AGENT_NAME'] == 'already-set'
    assert os.environ['MACHINE_ID'] == 'pc-file'


def test_missing_secrets_env_falls_back_to_sqlite(tmp_path, monkeypatch):
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    monkeypatch.setenv('STUDIO_SECRETS_ENV', str(tmp_path / 'does-not-exist.env'))
    store = FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')
    assert store.backend == 'sqlite'
