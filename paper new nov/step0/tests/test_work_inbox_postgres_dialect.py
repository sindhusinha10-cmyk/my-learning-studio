"""Postgres dialect coverage for Migration 005 (work inbox, presence, prune).

Uses the same fake-connection harness as test_db_store_postgres_dialect.py:
no live Postgres server, just the SQL text and parameter style the postgres
backend would emit.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore, DEFAULT_MIGRATION_PATH  # noqa: E402
from tests.test_db_store_postgres_dialect import FakeConnection  # noqa: E402


@pytest.fixture()
def fake_pg_store(tmp_path, monkeypatch):
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    store = object.__new__(FactoryDBStore)
    store.repo_root = tmp_path
    store.postgres_url = 'postgresql://fake:fake@localhost/fake'
    store.backend = 'postgres'
    store.sqlite_path = None
    store.migration_path = DEFAULT_MIGRATION_PATH
    store._fake_conn = FakeConnection()
    store._connect = lambda: store._fake_conn  # type: ignore
    store.ensure_schema = lambda: None  # type: ignore
    return store


def _executed(store):
    return store._fake_conn.cursor_obj.executed


def test_postgres_presence_upsert_uses_pct_placeholders_and_on_conflict(fake_pg_store):
    fake_pg_store.heartbeat_presence('kilo', 'pc-1', subject_slug='polity', step='step2')
    stmts = [e for e in _executed(fake_pg_store) if 'INSERT INTO agent_presence' in e['sql']]
    assert len(stmts) == 1
    sql = stmts[0]['sql']
    assert 'ON CONFLICT(agent_name, machine_id) DO UPDATE' in sql
    assert '?' not in sql
    assert '%s' in sql


def test_postgres_work_item_insert_is_portable(fake_pg_store):
    # get_work_item() follows the INSERT with a SELECT: queue one full row for it.
    cols = (
        'id', 'subject_slug', 'task_type', 'target_type', 'target_id', 'selected_text',
        'owner_note', 'assigned_agent', 'status', 'claimed_by', 'result_summary',
        'changed_files_json', 'created_at', 'updated_at', 'resolved_at',
    )
    fake_pg_store._fake_conn.cursor_obj.set_rows(
        [('wi_x', 'polity', 'FIX_FACT', 'paragraph', 'ch1:p2', '', '', 'auto', 'OPEN', '', '', '[]', 't', 't', '')],
        description=[(c,) for c in cols],
    )
    fake_pg_store.create_work_item('polity', 'FIX_FACT', 'paragraph', target_id='ch1:p2')
    stmts = [e for e in _executed(fake_pg_store) if 'INSERT INTO work_inbox' in e['sql']]
    assert len(stmts) == 1
    sql = stmts[0]['sql']
    assert '?' not in sql and '%s' in sql
    assert "'OPEN'" in sql


def test_postgres_prune_dry_run_uses_count_queries(fake_pg_store):
    fake_pg_store._fake_conn.cursor_obj.set_rows([(3,)], description=[('n',)])
    res = fake_pg_store.prune_expired_data(retention_days=30, dry_run=True)
    counts = [e['sql'] for e in _executed(fake_pg_store) if e['sql'].lstrip().startswith('SELECT COUNT')]
    assert len(counts) == 5
    assert all('?' not in sql for sql in counts)
    assert all('DELETE' not in sql for sql in counts)
    assert res['dry_run'] is True


def test_postgres_prune_executes_delete_only_on_disposable_tables(fake_pg_store):
    fake_pg_store.prune_expired_data(retention_days=30)
    deletes = [e['sql'] for e in _executed(fake_pg_store) if e['sql'].lstrip().startswith('DELETE')]
    assert len(deletes) == 5
    joined = ' '.join(deletes)
    for table in ('job_events', 'agent_presence', 'work_inbox', 'suggestions', 'active_locks'):
        assert 'DELETE FROM ' + table in joined
    for protected in ('chapter_checkpoints', 'owner_gates', 'signoff_ledger', 'quarantine_tickets', 'media_assets', 'step_runs'):
        assert protected not in joined
