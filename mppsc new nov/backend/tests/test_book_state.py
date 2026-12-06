"""BookState tests: transitions, rerun invalidation, strict gating and honest fallbacks.

SQLite files live under tmp_path only. No network, no server, no subprocess.

Only ASCII hyphens are used in this file; no en dash (U+2013) or em dash
(U+2014) characters appear anywhere.
"""
import importlib.util
import json
import sys
import types
from pathlib import Path

import pytest
import sqlalchemy as sa
from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker

BACKEND = Path(__file__).resolve().parents[1]
PROJECT = BACKEND.parent
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))
if str(PROJECT / "step1") not in sys.path:
    sys.path.insert(0, str(PROJECT / "step1"))
if str(PROJECT / "step2") not in sys.path:
    sys.path.insert(0, str(PROJECT / "step2"))

from step0_backend import book_state  # noqa: E402
from step0_backend.models import BookState  # noqa: E402

MIGRATION_0004 = BACKEND / "migrations" / "versions" / "0004_book_state.py"


def _load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _sqlite_url(path):
    return "sqlite:///" + Path(path).as_posix()


@pytest.fixture
def session(tmp_path):
    engine = create_engine(_sqlite_url(tmp_path / "book_state.db"), future=True)
    book_state.ensure_book_state_table(engine)
    session_factory = sessionmaker(bind=engine, future=True)
    db = session_factory()
    try:
        yield db
    finally:
        db.close()
        engine.dispose()


def _rows(db, book_id):
    return (db.query(BookState)
            .filter(BookState.book_id == book_id)
            .order_by(BookState.step)
            .all())


def _summary_of(db_path, book_id):
    engine = create_engine(_sqlite_url(db_path), future=True)
    db = sessionmaker(bind=engine, future=True)()
    try:
        return book_state.book_summary(db, book_id)
    finally:
        db.close()
        engine.dispose()


def _write_accepted_station(root):
    station = root / "runtime" / "step1"
    station.mkdir(parents=True, exist_ok=True)
    (station / "skeleton.json").write_text(
        json.dumps(dict(schema_version="step1.skeleton.v1",
                        acceptance_status="ACCEPTED_M4", is_accepted_toc=True)),
        encoding="utf-8")


def _book_state_db(root):
    path = root / "runtime" / "step1" / "step1.db"
    path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(_sqlite_url(path), future=True)
    book_state.ensure_book_state_table(engine)
    db = sessionmaker(bind=engine, future=True)()
    return path, engine, db


# ---------- table + summary ----------

def test_ensure_book_state_table_creates_only_that_table(tmp_path):
    engine = create_engine(_sqlite_url(tmp_path / "fresh.db"), future=True)
    try:
        book_state.ensure_book_state_table(engine)
        book_state.ensure_book_state_table(engine)  # idempotent
        inspector = inspect(engine)
        assert "book_state" in inspector.get_table_names()
        columns = [column["name"] for column in inspector.get_columns("book_state")]
        assert columns == list(BookState.__table__.columns.keys())
    finally:
        engine.dispose()


def test_unknown_book_summary_is_not_started(session):
    summary = book_state.book_summary(session, "book-with-no-rows")
    assert summary["book_id"] == "book-with-no-rows"
    assert sorted(summary["steps"], key=int) == ["1", "2", "3", "4", "5"]
    for step in ("1", "2", "3", "4", "5"):
        assert summary["steps"][step]["state"] == book_state.NOT_STARTED
        assert summary["steps"][step]["book_id"] == "book-with-no-rows"
    assert summary["current_step"] == 1


def test_book_summary_without_session_is_not_started():
    summary = book_state.book_summary(None, "book-x")
    assert summary["steps"]["1"]["state"] == book_state.NOT_STARTED
    assert summary["current_step"] == 1


# ---------- transitions ----------

def test_set_step_records_each_transition(session):
    seen = []
    for state in (book_state.RUNNING, book_state.RESULT_READY,
                  book_state.CHANGES_REQUIRED, book_state.BLOCKED):
        entry = book_state.set_step(session, "bk1", 2, state, "step2.build", "step " + state)
        assert entry["state"] == state
        assert entry["actor"] == "step2.build"
        assert entry["reason"] == "step " + state
        assert entry["updated_at"]
        seen.append(entry["state"])
    assert seen == [book_state.RUNNING, book_state.RESULT_READY,
                    book_state.CHANGES_REQUIRED, book_state.BLOCKED]
    assert len(_rows(session, "bk1")) == 1
    summary = book_state.book_summary(session, "bk1")
    assert summary["steps"]["2"]["state"] == book_state.BLOCKED
    assert summary["steps"]["1"]["state"] == book_state.NOT_STARTED
    assert summary["current_step"] == 1


def test_set_step_rejects_bad_input(session):
    with pytest.raises(ValueError):
        book_state.set_step(session, "bk1", 0, book_state.RUNNING, "actor")
    with pytest.raises(ValueError):
        book_state.set_step(session, "bk1", 6, book_state.RUNNING, "actor")
    with pytest.raises(ValueError):
        book_state.set_step(session, "bk1", 1, "DONE", "actor")
    with pytest.raises(ValueError):
        book_state.set_step(session, "bk1", 1, book_state.RUNNING, "   ")
    with pytest.raises(ValueError):
        book_state.set_step(session, "", 1, book_state.RUNNING, "actor")
    assert _rows(session, "bk1") == []


def test_set_step_leaves_other_steps_alone(session):
    book_state.set_step(session, "bk1", 1, book_state.RESULT_READY, "step1.build")
    book_state.set_step(session, "bk1", 2, book_state.RUNNING, "step2.build")
    book_state.set_step(session, "bk2", 1, book_state.RUNNING, "step1.build")
    rows = _rows(session, "bk1")
    assert [row.step for row in rows] == [1, 2]
    assert rows[0].state == book_state.RESULT_READY
    assert len(_rows(session, "bk2")) == 1


# ---------- acceptance ----------

def test_accept_step_is_idempotent(session):
    first = book_state.accept_step(session, "bk1", 1, "Owner", "toc reviewed")
    assert first["state"] == book_state.ACCEPTED
    assert first["already_accepted"] is False
    second = book_state.accept_step(session, "bk1", 1, "Someone Else", "repeat")
    assert second["state"] == book_state.ACCEPTED
    assert second["already_accepted"] is True
    rows = _rows(session, "bk1")
    assert len(rows) == 1
    assert rows[0].actor == "Owner"
    assert rows[0].reason == "toc reviewed"


def test_accept_step_is_recorded_separately_per_step(session):
    book_state.accept_step(session, "bk1", 1, "Owner")
    book_state.accept_step(session, "bk1", 2, "Owner")
    rows = _rows(session, "bk1")
    assert [(row.step, row.state) for row in rows] == [(1, "ACCEPTED"), (2, "ACCEPTED")]
    summary = book_state.book_summary(session, "bk1")
    assert summary["current_step"] == 3
    book_state.accept_step(session, "bk1", 3, "Owner")
    book_state.accept_step(session, "bk1", 4, "Owner")
    book_state.accept_step(session, "bk1", 5, "Owner")
    assert book_state.book_summary(session, "bk1")["current_step"] == 5


# ---------- rerun ----------

def test_rerun_invalidates_every_downstream_step(session):
    book_state.accept_step(session, "bk1", 1, "Owner")
    book_state.accept_step(session, "bk1", 2, "Owner")
    book_state.set_step(session, "bk1", 3, book_state.RESULT_READY, "step3.blueprint")
    book_state.accept_step(session, "bk1", 4, "Owner")
    result = book_state.rerun_step(session, "bk1", 2, "Owner", "source pages changed")
    assert result == dict(book_id="bk1", step=2, invalidated_steps=[3, 4, 5],
                          state=book_state.RUNNING)
    summary = book_state.book_summary(session, "bk1")
    assert summary["steps"]["1"]["state"] == "ACCEPTED"
    assert summary["steps"]["2"]["state"] == "RUNNING"
    for step in ("3", "4", "5"):
        assert summary["steps"][step]["state"] == "STALE", step
        assert summary["steps"][step]["detail"]["invalidated_by_step"] == 2
    assert summary["current_step"] == 2


def test_rerun_from_step_one_invalidates_steps_two_to_five(session):
    book_state.accept_step(session, "bk1", 1, "Owner")
    result = book_state.rerun_step(session, "bk1", 1, "Owner", "new edition")
    assert result["invalidated_steps"] == [2, 3, 4, 5]
    summary = book_state.book_summary(session, "bk1")
    assert summary["steps"]["1"]["state"] == "RUNNING"
    assert all(summary["steps"][str(step)]["state"] == "STALE" for step in (2, 3, 4, 5))


def test_rerun_of_last_step_invalidates_nothing(session):
    book_state.accept_step(session, "bk1", 5, "Owner")
    result = book_state.rerun_step(session, "bk1", 5, "Owner", "final proof redo")
    assert result["invalidated_steps"] == []
    assert book_state.book_summary(session, "bk1")["steps"]["5"]["state"] == "RUNNING"


def test_rerun_requires_a_reason(session):
    with pytest.raises(ValueError):
        book_state.rerun_step(session, "bk1", 2, "Owner", "")
    with pytest.raises(ValueError):
        book_state.rerun_step(session, "bk1", 2, "Owner", "   ")
    assert _rows(session, "bk1") == []


# ---------- strict gate ----------

def test_require_step_accepted_raises_the_step_code(session):
    with pytest.raises(book_state.StepGateError) as first:
        book_state.require_step_accepted(session, "bk1", 1)
    assert first.value.code == "STEP1_NOT_ACCEPTED"
    assert "no recorded state" in first.value.detail
    with pytest.raises(book_state.StepGateError) as second:
        book_state.require_step_accepted(session, "bk1", 2)
    assert second.value.code == "STEP2_NOT_ACCEPTED"
    book_state.accept_step(session, "bk1", 1, "Owner")
    assert book_state.require_step_accepted(session, "bk1", 1) is None
    with pytest.raises(book_state.StepGateError) as third:
        book_state.require_step_accepted(session, "bk1", 2)
    assert third.value.code == "STEP2_NOT_ACCEPTED"


def test_require_step_accepted_reports_the_stored_state(session):
    book_state.set_step(session, "bk1", 2, book_state.RESULT_READY, "step2.build")
    with pytest.raises(book_state.StepGateError) as info:
        book_state.require_step_accepted(session, "bk1", 2)
    assert info.value.code == "STEP2_NOT_ACCEPTED"
    assert "RESULT_READY" in info.value.detail


def test_require_step_accepted_without_session_raises_gate_error():
    with pytest.raises(book_state.StepGateError) as info:
        book_state.require_step_accepted(None, "bk1", 1)
    assert info.value.code == "STEP1_NOT_ACCEPTED"
    assert "no database session" in info.value.detail


def test_is_step_accepted_and_accepted_books(session):
    assert book_state.step_state(session, "bk1", 1) is None
    assert book_state.is_step_accepted(session, "bk1", 1) is False
    assert book_state.accepted_books(session, 1) == []
    book_state.accept_step(session, "bk1", 1, "Owner")
    book_state.accept_step(session, "bk2", 1, "Owner")
    book_state.set_step(session, "bk3", 1, book_state.RESULT_READY, "step1.build")
    assert book_state.step_state(session, "bk3", 1) == "RESULT_READY"
    assert book_state.is_step_accepted(session, "bk1", 1) is True
    assert book_state.accepted_books(session, 1) == ["bk1", "bk2"]


# ---------- migration 0004 ----------

def test_migration_0004_is_importable_without_alembic():
    module = _load_module("book_state_migration_plain", MIGRATION_0004)
    assert module.revision == "0004"
    assert module.down_revision == "0003"
    assert callable(module.upgrade) and callable(module.downgrade)
    if importlib.util.find_spec("alembic") is None:
        assert module.op is None


class _RecordingOp:
    def __init__(self):
        self.created = []
        self.indexes = []
        self.dropped_tables = []
        self.dropped_indexes = []

    def create_table(self, name, *columns, **kwargs):
        self.created.append((name, columns, kwargs))

    def create_index(self, name, table, columns, **kwargs):
        self.indexes.append((name, table, tuple(columns)))

    def drop_index(self, name, table_name=None):
        self.dropped_indexes.append((name, table_name))

    def drop_table(self, name):
        self.dropped_tables.append(name)


def test_migration_0004_matches_the_model(monkeypatch):
    recorder = _RecordingOp()
    stub = types.ModuleType("alembic")
    stub.op = recorder
    monkeypatch.setitem(sys.modules, "alembic", stub)
    module = _load_module("book_state_migration_stub", MIGRATION_0004)
    module.upgrade()
    assert len(recorder.created) == 1
    name, items, kwargs = recorder.created[0]
    assert name == "book_state"
    columns = [item for item in items if isinstance(item, sa.Column)]
    constraints = [item for item in items if isinstance(item, sa.UniqueConstraint)]
    assert [column.name for column in columns] == list(BookState.__table__.columns.keys())
    assert all(column.nullable is not True for column in columns)
    assert [constraint.name for constraint in constraints] == ["uq_book_state_book_step"]
    assert recorder.indexes == [("ix_book_state_book_id", "book_state", ("book_id",))]
    assert kwargs == {}
    model_index_names = {index.name for index in BookState.__table__.indexes}
    assert "ix_book_state_book_id" in model_index_names
    module.downgrade()
    assert recorder.dropped_tables == ["book_state"]
    assert recorder.dropped_indexes == [("ix_book_state_book_id", "book_state")]


# ---------- Step 2 gate integration ----------

@pytest.fixture(scope="module")
def step2():
    return _load_module("book_state_step2_under_test", PROJECT / "step2" / "service.py")


def test_step2_gate_without_database_uses_the_file_record(tmp_path, step2):
    made = step2.Step2Service(tmp_path)
    ok, reason = made.check_gate("book-1")
    assert ok is False and reason.startswith("STEP1_NOT_ACCEPTED")
    _write_accepted_station(tmp_path)
    assert made.check_gate("book-1") == (True, "")
    assert made.check_gate() == (True, "")


def test_step2_gate_reads_book_state_step1(tmp_path, step2):
    made = step2.Step2Service(tmp_path)
    db_path, engine, db = _book_state_db(tmp_path)
    try:
        book_state.set_step(db, "bk1", 1, book_state.RESULT_READY, "step1.build")
    finally:
        db.close()
        engine.dispose()
    ok, reason = made.check_gate("bk1")
    assert ok is False
    assert reason.startswith("STEP1_NOT_ACCEPTED")
    assert "RESULT_READY" in reason
    assert made.check_gate("bk-never-seen")[0] is False  # no store, no file
    engine = create_engine(_sqlite_url(db_path), future=True)
    db = sessionmaker(bind=engine, future=True)()
    try:
        book_state.accept_step(db, "bk1", 1, "Owner")
        book_state.accept_step(db, "bk2", 1, "Owner")
    finally:
        db.close()
        engine.dispose()
    assert made.check_gate("bk1") == (True, "")
    assert made.check_gate() == (True, "")


def test_step2_gate_book_state_blocks_even_with_an_old_file_record(tmp_path, step2):
    _write_accepted_station(tmp_path)
    made = step2.Step2Service(tmp_path)
    db_path, engine, db = _book_state_db(tmp_path)
    try:
        book_state.accept_step(db, "bk-ok", 1, "Owner")
    finally:
        db.close()
        engine.dispose()
    assert made.check_gate("bk-ok") == (True, "")
    assert made.check_gate("bk-without-a-row") == (True, "")  # falls back to the file
    engine = create_engine(_sqlite_url(db_path), future=True)
    db = sessionmaker(bind=engine, future=True)()
    try:
        book_state.rerun_step(db, "bk-ok", 1, "Owner", "toc superseded")
    finally:
        db.close()
        engine.dispose()
    ok, reason = made.check_gate("bk-ok")
    assert ok is False
    assert reason.startswith("STEP1_NOT_ACCEPTED")
    with pytest.raises(step2.GateError):
        made.get_tree("bk-ok")


# ---------- Step 1 service integration ----------

def _load_step1(name):
    return _load_module(name, PROJECT / "step1" / "service.py")


def test_step1_service_marks_result_ready_then_accepted(tmp_path):
    step1 = _load_step1("book_state_step1_marks")
    root = tmp_path / "runtime" / "step1"
    root.mkdir(parents=True)
    db_path = tmp_path / "step1.db"
    step1.set_db_path_override(db_path)
    try:
        service = step1.Step1Service(None, root=root)
        # This test covers book state transitions, not the C1 evidence gate. A
        # synthetic book has no index entry, so the checklist is stubbed and the
        # gate itself stays with test_accept_toc_blocks_on_failing_c1_verdict.
        service._c1_checklist = lambda *args, **kwargs: [
            {"id": "C1-01", "verdict": "PASS"},
        ]
        service.save_toc_nodes("bk1", [
            {"id": "n1", "title": "Unit 1", "level": 1, "page_start": 1, "page_end": 9},
        ])
        summary = _summary_of(db_path, "bk1")
        assert summary["steps"]["1"]["state"] == "RESULT_READY"
        assert summary["steps"]["1"]["actor"] == "step1.save_toc_nodes"
        consolidated_id = service.merge_toc(["bk1"])
        summary = _summary_of(db_path, "bk1")
        assert summary["steps"]["1"]["state"] == "RESULT_READY"
        assert "merged into consolidated toc " + str(consolidated_id) in summary["steps"]["1"]["reason"]
        handoff = service.accept_toc(accepted_by="Owner", consolidated_id=consolidated_id)
        assert handoff["acceptance_status"] == "ACCEPTED_M4"
        summary = _summary_of(db_path, "bk1")
        assert summary["steps"]["1"]["state"] == "ACCEPTED"
        assert summary["steps"]["1"]["actor"] == "Owner"
        assert summary["current_step"] == 2
    finally:
        step1.dispose_db_engine()
        step1.set_db_path_override(None)


def test_step1_service_survives_without_book_state(tmp_path, monkeypatch):
    step1 = _load_step1("book_state_step1_missing")
    root = tmp_path / "runtime" / "step1"
    root.mkdir(parents=True)
    db_path = tmp_path / "step1.db"
    step1.set_db_path_override(db_path)
    monkeypatch.setattr(step1, "_book_state_module", lambda: None)
    try:
        service = step1.Step1Service(None, root=root)
        # Book-state bookkeeping only; the C1 gate has its own test.
        service._c1_checklist = lambda *args, **kwargs: [
            {"id": "C1-01", "verdict": "PASS"},
        ]
        assert service._mark_book_state("bk1", "RESULT_READY", "step1.save_toc_nodes") is False
        service.save_toc_nodes("bk1", [
            {"id": "n1", "title": "Unit 1", "level": 1, "page_start": 1, "page_end": 9},
        ])
        assert len(service.load_toc_nodes("bk1")) == 1
        consolidated_id = service.merge_toc(["bk1"])
        handoff = service.accept_toc(accepted_by="Owner", consolidated_id=consolidated_id)
        assert handoff["is_accepted_toc"] is True
        assert (root / "accepted" / handoff["toc_sha256"] / "acceptance.json").is_file()
        engine = create_engine(_sqlite_url(db_path), future=True)
        db = sessionmaker(bind=engine, future=True)()
        try:
            assert db.query(BookState).count() == 0
        finally:
            db.close()
            engine.dispose()
    finally:
        step1.dispose_db_engine()
        step1.set_db_path_override(None)
