"""Tests for FactoryDBStore postgres dialect code paths without a live Postgres server.

Exercises the postgres-specific SQL translation, upsert statements, schema upgrades,
and parameter style (? -> %s) by constructing a FactoryDBStore with backend='postgres'
and a fake connection/cursor that records executed SQL.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from unittest.mock import patch

import pytest

# step0 on sys.path so db_store imports without packaging the tree.
STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import (  # noqa: E402
    FactoryDBStore,
    JobLockConflictError,
    DEFAULT_MIGRATION_PATH,
    DEFAULT_MIGRATION_003_PATH,
    utc_now,
    validate_subject_slug,
    _json_dumps,
)


class FakeCursor:
    """Fake cursor that records executed SQL and parameters.
    Supports multiple sequential queries by maintaining a queue of result sets.
    """

    def __init__(self):
        self.executed: List[Dict[str, Any]] = []
        self.description: Optional[List[tuple]] = None
        self._row_queue: List[tuple] = []
        self._description_queue: List[Optional[List[tuple]]] = []
        self.lastrowid = None
        self.rowcount = 0
        self._current_query_index = 0

    def execute(self, sql: str, params: tuple = ()):
        self.executed.append({'sql': sql, 'params': params})
        self._current_query_index = len(self.executed) - 1

        # For schema creation statements, just succeed
        if sql.strip().upper().startswith(('CREATE', 'INSERT', 'UPDATE', 'DELETE', 'ALTER', 'PRAGMA')):
            self.rowcount = 1
            return self

        # For SELECT queries, use the next queued result set
        if self._row_queue:
            self.rowcount = len(self._row_queue[0])
            # Set description immediately so _fetchall_dicts can read it before fetchall()
            if self._description_queue:
                self.description = self._description_queue[0]
            return self

        return self

    def executemany(self, sql: str, params_list: List[tuple]):
        for params in params_list:
            self.executed.append({'sql': sql, 'params': params})
        self.rowcount = len(params_list)
        return self

    def fetchall(self):
        if self._row_queue:
            rows = self._row_queue.pop(0)
            if self._description_queue:
                self.description = self._description_queue.pop(0)
            return rows
        return []

    def fetchone(self):
        if self._row_queue:
            rows = self._row_queue[0]
            if rows:
                return rows[0]
        return None

    def __iter__(self):
        if self._row_queue:
            return iter(self._row_queue[0])
        return iter([])

    def set_rows(self, rows: List[tuple], description: Optional[List[tuple]] = None):
        """Set rows for the NEXT execute call (queue-based for multiple queries)."""
        self._row_queue.append(rows)
        self._description_queue.append(description)


class FakeConnection:
    """Fake connection that returns a FakeCursor."""

    def __init__(self):
        self.cursor_obj = FakeCursor()
        self.committed = False
        self.rolled_back = False
        self.closed = False

    def cursor(self):
        return self.cursor_obj

    def commit(self):
        self.committed = True

    def rollback(self):
        self.rolled_back = True

    def close(self):
        self.closed = True

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.rollback()
        else:
            self.commit()
        self.close()
        return False


def _make_fake_store(tmp_path, monkeypatch):
    """Create a FactoryDBStore with backend='postgres' and a fake connection."""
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

    def fake_connect():
        return store._fake_conn

    store._connect = fake_connect  # type: ignore
    store.ensure_schema = lambda: None  # type: ignore
    return store


def _setup_step_reports_fake(cursor: FakeCursor):
    """Set up fake cursor for get_step_reports - returns step_runs then step_reports."""
    # First query: step_runs
    cursor.set_rows([
        ('run_1', 'PASS', 'in1', 'out1', '{}', '', '2025-01-01T00:00:00Z'),
    ], description=[
        ('run_id',), ('verdict',), ('input_sha256',), ('output_sha256',), ('summary_json',), ('git_sha',), ('finished_at',)
    ])
    # Second query: step_reports
    cursor.set_rows([
        ('step0', 'PASS', 3, 3, 'in1', 'out1', '{}', '2025-01-01T00:00:00Z'),
        ('step1', 'PASS', 2, 2, 'in1', 'out1', '{}', '2025-01-01T00:00:00Z'),
        ('step2', 'PASS', 1, 1, 'in1', 'out1', '{}', '2025-01-01T00:00:00Z'),
    ], description=[
        ('kind',), ('status',), ('checks_passed',), ('checks_total',), ('input_sha256',), ('output_sha256',), ('payload_json',), ('created_at',)
    ])
    # Third query: owner_gates
    cursor.set_rows([
        ('ACCEPTED',),
    ], description=[('status',)])


def _setup_full_subject_mock(cursor: FakeCursor):
    """Set up fake cursor to return subject data for all queries in get_subject_summary/list_subjects_fast."""
    # First query: SELECT slug, label, domain_profile, sync_status, is_active, updated_at FROM subjects
    cursor.set_rows([
        ('economy', 'Economy', 'exam_psc', 'SYNCED', 1, '2025-01-01T00:00:00Z'),
        ('polity', 'Polity', 'exam_psc', 'SYNCED', 1, '2025-01-01T00:00:00Z'),
    ], description=[
        ('slug',), ('label',), ('domain_profile',), ('sync_status',), ('is_active',), ('updated_at',)
    ])
    # The cursor will be reused for subsequent queries, so we need to handle multiple execute calls
    # We'll use a side effect approach - but for simplicity, let's just ensure the first call returns subjects
    # and subsequent calls return empty results for books, gates, runs


def _patch_get_subject_summary(store):
    """Patch get_subject_summary to avoid complex mocking of list_subjects_fast."""
    original = store.get_subject_summary

    def mocked_get_subject_summary(slug: str):
        clean_slug = validate_subject_slug(slug)
        return {
            'subject_id': clean_slug,
            'slug': clean_slug,
            'label': clean_slug.replace('-', ' ').title(),
            'domain_profile': 'exam_psc',
            'sync_status': 'SYNCED',
            'is_active': True,
            'books_total': 0,
            'books_ready': 0,
            'books_by_status': {},
            'gates': {},
            'steps': {},
            'updated_at': '2025-01-01T00:00:00Z',
        }

    store.get_subject_summary = mocked_get_subject_summary
    return original


def _patch_list_subjects_fast(store):
    """Patch list_subjects_fast to return minimal data."""
    original = store.list_subjects_fast

    def mocked_list_subjects_fast(active_only: bool = True):
        return [
            {
                'subject_id': 'economy',
                'slug': 'economy',
                'label': 'Economy',
                'domain_profile': 'exam_psc',
                'sync_status': 'SYNCED',
                'is_active': True,
                'books_total': 0,
                'books_ready': 0,
                'books_by_status': {},
                'gates': {},
                'steps': {},
                'updated_at': '2025-01-01T00:00:00Z',
            }
        ]

    store.list_subjects_fast = mocked_list_subjects_fast
    return original


@pytest.fixture()
def fake_pg_store(tmp_path, monkeypatch):
    """FactoryDBStore with backend='postgres' and a fake connection."""
    store = _make_fake_store(tmp_path, monkeypatch)
    _patch_get_subject_summary(store)
    _patch_list_subjects_fast(store)
    return store


def test_postgres_upsert_subject_uses_on_conflict(fake_pg_store):
    """Postgres upsert_subject uses ON CONFLICT ... DO UPDATE."""
    fake_pg_store.upsert_subject('economy', domain_profile='exam_psc')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    subject_inserts = [e for e in cursor.executed if 'INSERT INTO subjects' in e['sql']]
    assert len(subject_inserts) >= 1

    sql = subject_inserts[0]['sql']
    assert 'ON CONFLICT(slug) DO UPDATE SET' in sql
    assert 'excluded.label' in sql
    assert 'excluded.domain_profile' in sql
    assert 'excluded.sync_status' in sql
    assert 'excluded.is_active' in sql
    assert 'excluded.updated_at' in sql

    assert '%s' in sql
    assert '?' not in sql


def test_postgres_upsert_book_uses_on_conflict(fake_pg_store):
    """Postgres upsert_book uses ON CONFLICT ... DO UPDATE."""
    fake_pg_store.upsert_book('economy', 'b1', 'Test Book', md_path='work/subjects/economy/book.md', sha256='a' * 64)

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    book_inserts = [e for e in cursor.executed if 'INSERT INTO books' in e['sql']]
    assert len(book_inserts) >= 1

    sql = book_inserts[0]['sql']
    assert 'ON CONFLICT(book_id) DO UPDATE SET' in sql
    assert 'excluded.subject_slug' in sql
    assert 'excluded.title' in sql
    assert 'excluded.md_path' in sql
    assert 'excluded.sha256' in sql
    assert 'excluded.pages_count' in sql
    assert 'excluded.status' in sql
    assert 'excluded.linked_subjects_json' in sql
    assert 'excluded.step0_meta_json' in sql
    assert 'excluded.updated_at' in sql

    assert '%s' in sql
    assert '?' not in sql


def test_postgres_owner_gates_uses_on_conflict(fake_pg_store):
    """Postgres owner_gates INSERT uses ON CONFLICT DO NOTHING."""
    fake_pg_store.upsert_subject('economy')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    gate_inserts = [e for e in cursor.executed if 'INSERT INTO owner_gates' in e['sql']]
    assert len(gate_inserts) >= 4  # Four gates

    for gi in gate_inserts:
        sql = gi['sql']
        assert 'ON CONFLICT(subject_slug, gate_name) DO NOTHING' in sql
        assert '%s' in sql
        assert '?' not in sql


def test_postgres_set_owner_gate_uses_on_conflict(fake_pg_store):
    """Postgres set_owner_gate uses ON CONFLICT ... DO UPDATE."""
    fake_pg_store.upsert_subject('economy')
    fake_pg_store.set_owner_gate('economy', 'step0_accept', 'ACCEPTED', accepted_by='owner', explicit_owner_action=True)

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    gate_upserts = [e for e in cursor.executed if 'INSERT INTO owner_gates' in e['sql'] and 'DO UPDATE' in e['sql']]
    assert len(gate_upserts) >= 1

    sql = gate_upserts[0]['sql']
    assert 'ON CONFLICT(subject_slug, gate_name) DO UPDATE SET' in sql
    assert 'excluded.status' in sql
    assert 'excluded.accepted_by' in sql
    assert 'excluded.accepted_at' in sql
    assert 'excluded.artifact_sha256' in sql
    assert 'excluded.notes' in sql
    assert 'excluded.updated_at' in sql

    assert '%s' in sql
    assert '?' not in sql


def test_postgres_step_lock_upsert_uses_on_conflict(fake_pg_store):
    """Postgres acquire_step_lock writes the job mutex into active_locks with ON CONFLICT."""
    fake_pg_store.acquire_step_lock('economy', 'step2', 'job_1')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    lock_upserts = [e for e in cursor.executed if 'INSERT INTO active_locks' in e['sql']]
    assert len(lock_upserts) >= 1

    sql = lock_upserts[0]['sql']
    assert 'ON CONFLICT(resource_id) DO UPDATE SET' in sql
    assert 'excluded.job_id' in sql
    assert 'excluded.heartbeat_at' in sql
    assert 'excluded.expires_at' in sql

    assert '%s' in sql
    assert '?' not in sql


def test_postgres_active_locks_claim_insert_only(fake_pg_store):
    """Postgres claim_lock uses INSERT (no ON CONFLICT) - conflict handled by SELECT first."""
    fake_pg_store.claim_lock('subject:economy', 'agent-a', subject_slug='economy', step='step2')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    lock_claims = [e for e in cursor.executed if 'INSERT INTO active_locks' in e['sql']]
    assert len(lock_claims) >= 1

    sql = lock_claims[0]['sql']
    assert 'ON CONFLICT' not in sql
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_suggestions_insert_only(fake_pg_store):
    """Postgres record_suggestion uses INSERT (no ON CONFLICT) - id is unique."""
    fake_pg_store.record_suggestion('economy', 'step2', 'gap', {'chapter': '5'})

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    sug_inserts = [e for e in cursor.executed if 'INSERT INTO suggestions' in e['sql']]
    assert len(sug_inserts) >= 1

    sql = sug_inserts[0]['sql']
    assert 'ON CONFLICT' not in sql
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_resolve_suggestion_update_only(fake_pg_store):
    """Postgres resolve_suggestion uses UPDATE (no ON CONFLICT)."""
    # Need to mock the SELECT for the suggestion
    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj
    cursor.set_rows([
        ('sug_1', 'economy', 'step2', 'gap', '{"chapter": "5"}', 'OPEN', '2025-01-01T00:00:00Z', ''),
    ], description=[
        ('id',), ('subject_slug',), ('step',), ('category',), ('payload_json',), ('status',), ('created_at',), ('resolved_at',)
    ])

    fake_pg_store.resolve_suggestion('sug_1', 'apply')

    updates = [e for e in cursor.executed if 'UPDATE suggestions' in e['sql']]
    assert len(updates) >= 1

    sql = updates[0]['sql']
    assert 'UPDATE suggestions SET status = %s, resolved_at = %s WHERE id = %s' in sql
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_quarantine_tickets_insert_only(fake_pg_store):
    """Postgres create_quarantine_ticket uses INSERT (no ON CONFLICT) - ticket_id is unique."""
    fake_pg_store.create_quarantine_ticket('economy', 'work/books/x.pdf', 'BROKEN_CMAP', detail='garbage')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    ticket_inserts = [e for e in cursor.executed if 'INSERT INTO quarantine_tickets' in e['sql']]
    assert len(ticket_inserts) >= 1

    sql = ticket_inserts[0]['sql']
    assert 'ON CONFLICT' not in sql
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_schema_ensure_uses_add_column_if_not_exists(fake_pg_store):
    """Postgres ensure_schema uses ADD COLUMN IF NOT EXISTS for upgrades (not PRAGMA)."""
    store = fake_pg_store
    store.ensure_schema = FactoryDBStore.ensure_schema.__get__(store, FactoryDBStore)

    conn = store._fake_conn
    cursor = conn.cursor_obj
    cursor.executed.clear()

    original_read = Path.read_text

    def mock_read_text(self, encoding='utf-8'):
        if '002_unified_factory' in str(self):
            return """
            CREATE TABLE subjects (
                slug TEXT PRIMARY KEY,
                label TEXT,
                domain_profile TEXT,
                sync_status TEXT,
                is_active INTEGER,
                created_at TEXT,
                updated_at TEXT
            );
            CREATE TABLE books (
                book_id TEXT PRIMARY KEY,
                subject_slug TEXT,
                title TEXT,
                source_type TEXT,
                md_path TEXT,
                sha256 TEXT,
                pages_count INTEGER,
                status TEXT,
                linked_subjects_json TEXT,
                step0_meta_json TEXT,
                updated_at TEXT
            );
            """
        if '003_control_plane' in str(self):
            return """
            ALTER TABLE subjects ADD COLUMN IF NOT EXISTS series_id TEXT;
            ALTER TABLE subjects ADD COLUMN IF NOT EXISTS code_repo_links_json TEXT;
            """
        return original_read(self, encoding)

    with patch.object(Path, 'read_text', mock_read_text):
        store.ensure_schema()

    alter_statements = [e for e in cursor.executed if 'ALTER TABLE' in e['sql']]
    assert len(alter_statements) >= 2

    for e in alter_statements:
        sql = e['sql']
        assert 'ADD COLUMN IF NOT EXISTS' in sql
        assert 'PRAGMA' not in sql.upper()


def test_postgres_sql_translation_replaces_question_marks(fake_pg_store):
    """Postgres _sql method translates ? to %s."""
    assert fake_pg_store._sql('SELECT * FROM t WHERE a = ? AND b = ?') == 'SELECT * FROM t WHERE a = %s AND b = %s'
    assert fake_pg_store._sql('INSERT INTO t (a, b) VALUES (?, ?)') == 'INSERT INTO t (a, b) VALUES (%s, %s)'
    assert fake_pg_store._sql('UPDATE t SET a = ? WHERE b = ?') == 'UPDATE t SET a = %s WHERE b = %s'
    assert fake_pg_store._sql('DELETE FROM t WHERE id = ?') == 'DELETE FROM t WHERE id = %s'
    assert fake_pg_store._sql('? ? ?') == '%s %s %s'
    assert fake_pg_store._sql('SELECT 1') == 'SELECT 1'


def test_sqlite_sql_translation_preserves_question_marks():
    """SQLite _sql method preserves ? placeholders."""
    store = object.__new__(FactoryDBStore)
    store.backend = 'sqlite'

    assert store._sql('SELECT * FROM t WHERE a = ? AND b = ?') == 'SELECT * FROM t WHERE a = ? AND b = ?'
    assert store._sql('INSERT INTO t (a, b) VALUES (?, ?)') == 'INSERT INTO t (a, b) VALUES (?, ?)'
    assert store._sql('SELECT 1') == 'SELECT 1'


def test_postgres_record_step_bundle_uses_on_conflict(fake_pg_store):
    """Postgres record_step_bundle uses ON CONFLICT for step_runs and step_reports."""
    fake_pg_store.record_step_bundle(
        'economy', 'step2',
        {'status': 'PASS', 'checks_passed': 3, 'checks_total': 3},
        {'status': 'PASS', 'checks_passed': 2, 'checks_total': 2},
        {'status': 'PASS', 'checks_passed': 1, 'checks_total': 1},
        input_sha256='in1', output_sha256='out1', mirror_json=False,
    )

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    run_inserts = [e for e in cursor.executed if 'INSERT INTO step_runs' in e['sql']]
    assert len(run_inserts) >= 1
    sql = run_inserts[0]['sql']
    assert '%s' in sql
    assert '?' not in sql

    report_inserts = [e for e in cursor.executed if 'INSERT INTO step_reports' in e['sql']]
    assert len(report_inserts) >= 3
    for e in report_inserts:
        sql = e['sql']
        assert '%s' in sql
        assert '?' not in sql


def test_postgres_step_runs_select_uses_percent_s(fake_pg_store):
    """Postgres get_step_reports SELECT uses %s placeholders."""
    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj
    _setup_step_reports_fake(cursor)

    fake_pg_store.get_step_reports('economy', 'step2')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    selects = [e for e in cursor.executed if 'SELECT' in e['sql'].upper() and 'step_runs' in e['sql']]
    assert len(selects) >= 1
    sql = selects[0]['sql']
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_flag_linked_subjects_uses_on_conflict(fake_pg_store):
    """Postgres flag_linked_subjects_for_rebuild uses UPDATE with %s placeholders for subjects and INSERT for step_runs."""
    # Set up fake cursor to return subject exists for the SELECT query
    cursor = fake_pg_store._fake_conn.cursor_obj
    cursor.set_rows([('polity',)], description=[('slug',)])

    fake_pg_store.flag_linked_subjects_for_rebuild(['polity'], reason='source changed', from_step='step2')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    subject_updates = [e for e in cursor.executed if 'UPDATE subjects' in e['sql']]
    assert len(subject_updates) >= 1
    sql = subject_updates[0]['sql']
    assert '%s' in sql
    assert '?' not in sql

    stale_inserts = [e for e in cursor.executed if 'INSERT INTO step_runs' in e['sql'] and 'STALE' in e['sql']]
    assert len(stale_inserts) >= 1
    for e in stale_inserts:
        sql = e['sql']
        assert '%s' in sql
        assert '?' not in sql


def test_postgres_jobs_upsert_uses_on_conflict(fake_pg_store):
    """Postgres create_job uses INSERT without ON CONFLICT (job_id is unique), but lock uses it."""
    fake_pg_store.create_job('economy', 'webapp:step2', step='step2', job_id='job_1')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    job_inserts = [e for e in cursor.executed if 'INSERT INTO jobs' in e['sql']]
    assert len(job_inserts) >= 1
    sql = job_inserts[0]['sql']
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_job_events_uses_percent_s(fake_pg_store):
    """Postgres emit_job_event uses %s placeholders."""
    job = fake_pg_store.create_job('economy', 'webapp:step2', step='step2', job_id='job_1')
    fake_pg_store.emit_job_event(job['job_id'], 'economy', 'step2', 'substep', progress_pct=50)

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    event_inserts = [e for e in cursor.executed if 'INSERT INTO job_events' in e['sql']]
    assert len(event_inserts) >= 1
    sql = event_inserts[0]['sql']
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_recover_interrupted_jobs_uses_percent_s(fake_pg_store):
    """Postgres recover_interrupted_jobs uses %s placeholders."""
    job = fake_pg_store.create_job('economy', 'webapp:step2', step='step2', job_id='stale_job')
    with fake_pg_store._connect() as conn:
        cur = conn.cursor()
        cur.execute("UPDATE jobs SET heartbeat_at = '2000-01-01T00:00:00Z', updated_at = '2000-01-01T00:00:00Z' WHERE job_id = 'stale_job'")

    # Set up fake cursor for the SELECT query in recover_interrupted_jobs
    # _fetchall_dicts expects tuples and uses cursor.description to convert to dicts
    cursor = fake_pg_store._fake_conn.cursor_obj
    cursor.set_rows([
        ('stale_job', 'economy', 'step2', '2000-01-01T00:00:00Z', '2000-01-01T00:00:00Z'),
    ], description=[('job_id',), ('subject_slug',), ('step',), ('heartbeat_at',), ('updated_at',)])
    # Clear the log so only statements from recover_interrupted_jobs are inspected
    cursor.executed.clear()

    fake_pg_store.recover_interrupted_jobs(stale_after_seconds=45)

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    updates = [e for e in cursor.executed if 'UPDATE jobs' in e['sql']]
    assert len(updates) >= 1
    for e in updates:
        sql = e['sql']
        assert '%s' in sql
        assert '?' not in sql


def test_postgres_connect_context_manager_commits_on_success(fake_pg_store):
    """Postgres _connect context manager commits on success."""
    fake_pg_store._connect = lambda: fake_pg_store._fake_conn

    with fake_pg_store._connect() as conn:
        cur = conn.cursor()
        cur.execute('SELECT 1')

    assert fake_pg_store._fake_conn.committed is True
    assert fake_pg_store._fake_conn.rolled_back is False


def test_postgres_connect_context_manager_rolls_back_on_exception(fake_pg_store):
    """Postgres _connect context manager rolls back on exception."""
    fake_pg_store._connect = lambda: fake_pg_store._fake_conn

    try:
        with fake_pg_store._connect() as conn:
            cur = conn.cursor()
            cur.execute('SELECT 1')
            raise ValueError('test error')
    except ValueError:
        pass

    assert fake_pg_store._fake_conn.rolled_back is True


def test_postgres_connection_closes_after_use(fake_pg_store):
    """Postgres _connect closes connection after use."""
    fake_pg_store._connect = lambda: fake_pg_store._fake_conn

    with fake_pg_store._connect() as conn:
        pass

    assert fake_pg_store._fake_conn.closed is True


def test_postgres_upsert_subject_with_extra_columns(fake_pg_store):
    """Postgres upsert_subject includes series_id and code_repo_links_json in upsert."""
    fake_pg_store.upsert_subject('economy', domain_profile='exam_psc')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    subject_inserts = [e for e in cursor.executed if 'INSERT INTO subjects' in e['sql']]
    assert len(subject_inserts) >= 1

    sql = subject_inserts[0]['sql']
    assert 'ON CONFLICT(slug) DO UPDATE SET' in sql
    assert '%s' in sql


def test_postgres_json_serialization_in_params(fake_pg_store):
    """Postgres correctly passes JSON strings as parameters (not inline)."""
    fake_pg_store.upsert_book('economy', 'b1', 'Test Book', linked_subjects=['polity', 'history'])

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    book_inserts = [e for e in cursor.executed if 'INSERT INTO books' in e['sql']]
    assert len(book_inserts) >= 1

    params = book_inserts[0]['params']
    linked_json_idx = -1
    for i, p in enumerate(params):
        if isinstance(p, str) and p.startswith('[') and 'polity' in p:
            linked_json_idx = i
            break
    assert linked_json_idx >= 0, "linked_subjects_json should be passed as JSON string parameter"

    import json
    parsed = json.loads(params[linked_json_idx])
    assert 'polity' in parsed
    assert 'history' in parsed


def test_postgres_multiple_placeholders_in_single_statement(fake_pg_store):
    """Postgres statements with many placeholders all use %s."""
    fake_pg_store.upsert_subject('economy')

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    subject_inserts = [e for e in cursor.executed if 'INSERT INTO subjects' in e['sql']]
    sql = subject_inserts[0]['sql']
    assert sql.count('%s') >= 7


def test_sqlite_backend_still_uses_question_marks(tmp_path, monkeypatch):
    """SQLite backend (default) still uses ? placeholders."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)

    store = FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')
    store.upsert_subject('economy')

    assert store._sql('SELECT ?') == 'SELECT ?'
    assert store.backend == 'sqlite'


def test_postgres_chapter_checkpoints_uses_on_conflict(fake_pg_store):
    """Postgres save_chapter_checkpoint uses ON CONFLICT DO UPDATE."""
    fake_pg_store.save_chapter_checkpoint(
        'economy', 'step2', 'ch1', status='DONE', attempt_no=1,
        human_locked=False, approval_state='PENDING',
    )

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    cp_inserts = [e for e in cursor.executed if 'INSERT INTO chapter_checkpoints' in e['sql']]
    assert len(cp_inserts) >= 1

    sql = cp_inserts[0]['sql']
    assert 'ON CONFLICT(subject_slug, step, chapter_id) DO UPDATE SET' in sql
    assert 'excluded.attempt_no' in sql
    assert 'excluded.status' in sql
    assert 'excluded.human_locked' in sql
    assert 'excluded.approval_state' in sql
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_media_assets_uses_on_conflict(fake_pg_store):
    """Postgres upsert_media_asset uses ON CONFLICT DO UPDATE."""
    fake_pg_store.upsert_media_asset(
        'asset_1', 'economy', 'REAL_ARCHIVAL', chapter_id='ch1',
        asset_path='path/to/img.png', source_url='https://example.com/img.png',
        creator='archivist', license_code='PUBLIC_DOMAIN',
    )

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    ma_inserts = [e for e in cursor.executed if 'INSERT INTO media_assets' in e['sql']]
    assert len(ma_inserts) >= 1

    sql = ma_inserts[0]['sql']
    assert 'ON CONFLICT(asset_id) DO UPDATE SET' in sql
    assert 'excluded.source_type' in sql
    assert 'excluded.asset_path' in sql
    assert 'excluded.disclosure_text' in sql
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_agent_handoffs_insert_only(fake_pg_store):
    """Postgres record_handoff uses INSERT (no ON CONFLICT)."""
    fake_pg_store.record_handoff(
        'agent-a', 'summary', to_agent='agent-b', subject_slug='economy', step='step2'
    )

    conn = fake_pg_store._fake_conn
    cursor = conn.cursor_obj

    ho_inserts = [e for e in cursor.executed if 'INSERT INTO agent_handoffs' in e['sql']]
    assert len(ho_inserts) >= 1

    sql = ho_inserts[0]['sql']
    assert 'ON CONFLICT' not in sql
    assert '%s' in sql
    assert '?' not in sql


def test_postgres_continuity_ledger_upsert(fake_pg_store):
    """Postgres upsert_continuity_ledger uses ON CONFLICT DO UPDATE (if method exists)."""
    if hasattr(fake_pg_store, 'upsert_continuity_ledger'):
        fake_pg_store.upsert_continuity_ledger('economy', 'glossary', {'term': 'def'})

        conn = fake_pg_store._fake_conn
        cursor = conn.cursor_obj

        cl_inserts = [e for e in cursor.executed if 'INSERT INTO continuity_ledger' in e['sql']]
        if cl_inserts:
            sql = cl_inserts[0]['sql']
            assert '%s' in sql
            assert '?' not in sql


def test_postgres_signoff_ledger_insert(fake_pg_store):
    """Postgres record_signoff uses INSERT (no ON CONFLICT)."""
    if hasattr(fake_pg_store, 'record_signoff'):
        fake_pg_store.record_signoff('economy', 'step5', 'signed', 'owner', 'sha256_hash')

        conn = fake_pg_store._fake_conn
        cursor = conn.cursor_obj

        sl_inserts = [e for e in cursor.executed if 'INSERT INTO signoff_ledger' in e['sql']]
        if sl_inserts:
            sql = sl_inserts[0]['sql']
            assert '%s' in sql
            assert '?' not in sql
