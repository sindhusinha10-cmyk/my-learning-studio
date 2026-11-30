"""BookState step machine: one persisted state row per book and step.

Phase 3 owns the strict step contract for the pipeline:

* steps 1..5 each carry one of STATES for one book
* accepting a step is recorded separately from running it, with actor, reason,
  updated_at and a JSON detail payload
* rerunning step N puts N back to RUNNING and marks every downstream step STALE
* require_step_accepted() is the gate other stations call before work that
  depends on an accepted upstream step

The functions work on a SQLAlchemy Session. A caller with no database passes
session=None and gets an honest NOT_STARTED summary (book_summary) or a
StepGateError (require_step_accepted); nothing here pretends that a missing
database is an accepted step.

Only the catalog models are imported, never alembic, so this module is usable
where alembic is not installed. ensure_book_state_table() creates the table
idempotently for those runtimes.

Only ASCII hyphens are used in this file; no en dash (U+2013) or em dash
(U+2014) characters appear anywhere.
"""
from __future__ import annotations

from datetime import datetime, timezone

try:  # imported as step0_backend.book_state
    from .models import Base, BookState
except ImportError:  # imported as a top level module from the backend directory
    from models import Base, BookState

STEP_MIN = 1
STEP_MAX = 5
STEPS = tuple(range(STEP_MIN, STEP_MAX + 1))

NOT_STARTED = "NOT_STARTED"
RUNNING = "RUNNING"
RESULT_READY = "RESULT_READY"
ACCEPTED = "ACCEPTED"
CHANGES_REQUIRED = "CHANGES_REQUIRED"
BLOCKED = "BLOCKED"
STALE = "STALE"
STATES = (NOT_STARTED, RUNNING, RESULT_READY, ACCEPTED, CHANGES_REQUIRED, BLOCKED, STALE)

MAX_BOOK_ID_LEN = 120
MAX_ACTOR_LEN = 128
MAX_REASON_CHARS = 2000


def utc_now() -> str:
    """UTC timestamp in the same shape the catalog uses (seconds, Z suffix)."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def gate_code(step: int) -> str:
    """Stable error code for a blocked step, for example STEP1_NOT_ACCEPTED."""
    return "STEP" + str(step) + "_NOT_ACCEPTED"


class StepGateError(Exception):
    """An upstream step is not accepted. .code is stable, .detail explains it."""

    def __init__(self, code: str, detail: str = ""):
        self.code = str(code)
        self.detail = str(detail or "")
        message = self.code + (": " + self.detail if self.detail else "")
        super().__init__(message)


# ---------- validation ----------

def _check_book_id(book_id) -> str:
    if not isinstance(book_id, str) or not book_id.strip():
        raise ValueError("book_id is required")
    value = book_id.strip()
    if len(value) > MAX_BOOK_ID_LEN:
        raise ValueError("book_id is too long")
    return value


def _check_step(step) -> int:
    value = step
    if isinstance(value, str) and value.strip().isdigit():
        value = int(value.strip())
    if isinstance(value, bool) or not isinstance(value, int) or not STEP_MIN <= value <= STEP_MAX:
        raise ValueError("step must be an integer from 1 to 5")
    return value


def _check_state(state) -> str:
    if state not in STATES:
        raise ValueError("state must be one of: " + ", ".join(STATES))
    return state


def _check_actor(actor) -> str:
    if not isinstance(actor, str) or not actor.strip():
        raise ValueError("actor is required")
    return actor.strip()[:MAX_ACTOR_LEN]


def _check_reason(reason) -> str:
    if reason is None:
        return ""
    if not isinstance(reason, str):
        raise ValueError("reason must be a string")
    return reason.strip()[:MAX_REASON_CHARS]


# ---------- rows ----------

def _serialize(row: BookState) -> dict:
    detail = row.detail if isinstance(row.detail, dict) else {}
    return dict(book_id=row.book_id, step=int(row.step), state=row.state,
                actor=row.actor or "", reason=row.reason or "",
                updated_at=row.updated_at or "", detail=detail)


def _not_started(book_id: str, step: int) -> dict:
    return dict(book_id=book_id, step=step, state=NOT_STARTED, actor="",
                reason="", updated_at="", detail={})


def _require_session(session, step: int):
    if session is None:
        raise StepGateError(gate_code(step), "BookState is unavailable: no database session")
    return session


def _query_row(session, book_id: str, step: int):
    return (session.query(BookState)
            .filter(BookState.book_id == book_id, BookState.step == step)
            .first())


def _ensure_row(session, book_id: str, step: int) -> BookState:
    row = _query_row(session, book_id, step)
    if row is None:
        row = BookState(book_id=book_id, step=step, state=NOT_STARTED, actor="",
                        reason="", updated_at=utc_now(), detail={})
        session.add(row)
    return row


# ---------- public contract ----------

def ensure_book_state_table(engine) -> None:
    """Create the book_state table when it is absent. Idempotent; needs no alembic."""
    if engine is None:
        raise ValueError("engine is required")
    Base.metadata.create_all(engine, tables=[BookState.__table__])


def step_state(session, book_id: str, step: int):
    """Return the stored state string for book+step, or None when no row exists."""
    book_id = _check_book_id(book_id)
    step = _check_step(step)
    if session is None:
        return None
    row = _query_row(session, book_id, step)
    return row.state if row is not None else None


def is_step_accepted(session, book_id: str, step: int) -> bool:
    """True only when a stored row says ACCEPTED. Never raises for missing rows."""
    return step_state(session, book_id, step) == ACCEPTED


def accepted_books(session, step: int) -> list:
    """Sorted book_ids whose given step is ACCEPTED."""
    step = _check_step(step)
    if session is None:
        return []
    rows = (session.query(BookState.book_id)
            .filter(BookState.step == step, BookState.state == ACCEPTED)
            .all())
    return sorted({row[0] for row in rows})


def book_summary(session, book_id: str) -> dict:
    """Return {book_id, steps: {"1": {...} ... "5": {...}}, current_step}.

    current_step is the first step that is not ACCEPTED, or 5 when all five are
    accepted. A book with no rows reports NOT_STARTED for every step.
    """
    book_id = _check_book_id(book_id)
    found = {}
    if session is not None:
        for row in session.query(BookState).filter(BookState.book_id == book_id).all():
            if STEP_MIN <= int(row.step) <= STEP_MAX:
                found[int(row.step)] = _serialize(row)
    steps = {}
    current_step = None
    for step in STEPS:
        entry = found.get(step) or _not_started(book_id, step)
        steps[str(step)] = entry
        if current_step is None and entry["state"] != ACCEPTED:
            current_step = step
    if current_step is None:
        current_step = STEP_MAX
    return dict(book_id=book_id, steps=steps, current_step=current_step)


def set_step(session, book_id: str, step: int, state: str, actor: str, reason: str = "") -> dict:
    """Write one state row and return its serialized form. Creates the row when absent."""
    book_id = _check_book_id(book_id)
    step = _check_step(step)
    state = _check_state(state)
    actor = _check_actor(actor)
    reason = _check_reason(reason)
    _require_session(session, step)
    row = _ensure_row(session, book_id, step)
    row.state = state
    row.actor = actor
    row.reason = reason
    row.updated_at = utc_now()
    entry = _serialize(row)
    session.commit()
    return entry


def accept_step(session, book_id: str, step: int, actor: str, reason: str = "") -> dict:
    """Mark one step ACCEPTED for one book and return its serialized form.

    Idempotent: a second accept of an already accepted step changes nothing and
    returns the stored row with already_accepted True. Acceptance is a separate
    row per step, so accepting step 2 does not borrow or rewrite step 1.
    """
    book_id = _check_book_id(book_id)
    step = _check_step(step)
    actor = _check_actor(actor)
    reason = _check_reason(reason)
    _require_session(session, step)
    row = _ensure_row(session, book_id, step)
    if row.state == ACCEPTED:
        entry = _serialize(row)
        entry["already_accepted"] = True
        session.commit()
        return entry
    row.state = ACCEPTED
    row.actor = actor
    row.reason = reason
    row.updated_at = utc_now()
    entry = _serialize(row)
    entry["already_accepted"] = False
    session.commit()
    return entry


def rerun_step(session, book_id: str, step: int, actor: str, reason: str) -> dict:
    """Restart one step and invalidate every downstream step.

    The rerun step becomes RUNNING. Steps above it become STALE, because their
    results were derived from work that is being redone. A reason is required:
    an unexplained rerun is not an auditable rerun.

    Returns {book_id, step, invalidated_steps, state}.
    """
    book_id = _check_book_id(book_id)
    step = _check_step(step)
    actor = _check_actor(actor)
    reason = _check_reason(reason)
    if not reason:
        raise ValueError("reason is required to rerun a step")
    _require_session(session, step)
    now = utc_now()
    row = _ensure_row(session, book_id, step)
    row.state = RUNNING
    row.actor = actor
    row.reason = reason
    row.updated_at = now
    invalidated = []
    for downstream in range(step + 1, STEP_MAX + 1):
        target = _ensure_row(session, book_id, downstream)
        target.state = STALE
        target.actor = actor
        target.reason = "invalidated by rerun of step " + str(step) + ": " + reason
        target.updated_at = now
        detail = dict(target.detail) if isinstance(target.detail, dict) else {}
        detail["invalidated_by_step"] = step
        detail["invalidated_at"] = now
        target.detail = detail
        invalidated.append(downstream)
    session.commit()
    return dict(book_id=book_id, step=step, invalidated_steps=invalidated, state=RUNNING)


def require_step_accepted(session, book_id: str, step: int) -> None:
    """Raise StepGateError unless book+step is stored as ACCEPTED. Returns None otherwise."""
    step = _check_step(step)
    code = gate_code(step)
    book_id = _check_book_id(book_id)
    if session is None:
        raise StepGateError(code, "BookState is unavailable: no database session")
    try:
        row = _query_row(session, book_id, step)
    except Exception as exc:  # a broken store must block, not silently pass
        raise StepGateError(code, "BookState could not be read: " + type(exc).__name__) from exc
    if row is None:
        raise StepGateError(code, "book " + book_id + " has no recorded state for step " + str(step))
    if row.state != ACCEPTED:
        raise StepGateError(code, "book " + book_id + " step " + str(step) + " is " + str(row.state))
