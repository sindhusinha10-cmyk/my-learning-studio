# Factory v2 Shared Contract (lane/deepai-backend)

Frozen interface for Wave 1. Every module below must match these names exactly so the
pieces mount together without rework. No U+2013 and no U+2014 anywhere in code or docs.

## Hard rules

- Zero en-dash (U+2013) and zero em-dash (U+2014) in every file.
- Owner gates stay manual: `is_accepted_toc: false`, `human_locked: true` preserved.
- Never write to `frontend/src/`, `step3/`, or Google Drive.
- Python 3.14 venv: `paper new nov/step0/.venv/Scripts/python.exe`.
- Stdlib only for server-side code. pypdf and pymupdf are available. No uvicorn, no psycopg.
- Files under `learning-studio` are outside the Perch workspace root, so write them with
  PowerShell here-strings or python, not with writeLocalFile.

## Paths

- PROJECT root: `paper new nov/`
- DB default: `paper new nov/runtime/factory.db` (SQLite WAL)
- Postgres: env `NEON_DATABASE_URL`
- Migrations: `db/migrations/002_unified_factory.sql`, `db/migrations/003_control_plane_and_media.sql`

## Canonical tables (16)

Base 8: subjects, books, material_links, step_runs, step_reports, owner_gates, jobs, job_events
Control plane 7: active_locks, quarantine_tickets, chapter_checkpoints, continuity_ledger,
agent_handoffs, media_assets, signoff_ledger
Plus: suggestions

Every table must be valid on both SQLite and Neon Postgres:
- TEXT primary keys, TEXT timestamps in ISO-8601 UTC with `Z` suffix (no TIMESTAMPTZ default)
- INTEGER for counters, REAL for percentages
- JSON payloads stored as TEXT (JSON string), never JSONB
- `CREATE TABLE IF NOT EXISTS` and `CREATE INDEX IF NOT EXISTS` only
- No `::` casts, no `NOW()`, no `SERIAL`, no partial indexes

## Status vocabularies

- jobs.status: QUEUED, RUNNING, PASS, FAIL, CANCELLED, INTERRUPTED
- step_runs.verdict: PASS, FAIL, STALE, RUNNING, NOT_RUN
- step_reports.kind: implementation, testing, validation
- owner_gates.status: PENDING_M4_REVIEW, ACCEPTED, REJECTED
- quarantine_tickets.status: OPEN, RETRY, REPLACE, EXCLUDE, RESOLVED
- quarantine_tickets.reason: BLOCKED_NO_PAGES, NEEDS_OCR, QUARANTINED_BROKEN_CMAP,
  DUPLICATE_SHA256, QUARANTINED_MISCLASSIFIED, STUB_NO_TEXT, SKIPPED_ENCRYPTED

## HTTP codes

- 400 invalid slug or malformed body
- 404 unknown job, subject, or route
- 409 active lock collision
- 413 payload over cap
- 423 resource is human_locked

## db_store.py public surface

```python
DB_FILENAME = "factory.db"
MIN_BYTES_PER_PAGE = 200

class DriveSyncViolation(RuntimeError): ...
class LockConflict(RuntimeError):      # .lock_key .owner .expires_at
class HumanLocked(RuntimeError):       # .resource_key .locked_by

def utc_now() -> str
def normalize_posix_path(path) -> str
def validate_slug(slug) -> str
def sha256_file(path) -> str
def assert_not_drive_synced(db_path) -> None
def connect(db_path=None, database_url=None)
def init_db(conn) -> None
def table_names(conn) -> list

def create_job(conn, subject_slug, job_type, message=None) -> dict
def update_job(conn, job_id, **fields) -> dict
def heartbeat_job(conn, job_id) -> None
def cancel_job(conn, job_id) -> dict
def get_job(conn, job_id) -> dict | None
def list_jobs(conn, subject_slug=None, status=None, limit=50) -> list

def emit_job_event(conn, job_id, step=None, substep=None, agent_name=None, model=None,
                   status=None, progress_pct=None, current_item=None, total_items=None,
                   detail=None, elapsed_ms=None) -> dict
def list_job_events(conn, job_id, after_seq=0, limit=500) -> list

def record_step_bundle(conn, subject_slug, step, run=None, reports=None, gate=None) -> dict
def list_step_reports(conn, subject_slug, step) -> list

def acquire_lock(conn, lock_key, owner, ttl_seconds=900) -> dict
def release_lock(conn, lock_key, owner) -> bool
def reap_expired_locks(conn) -> int
def list_locks(conn) -> list

def set_human_locked(conn, resource_key, locked_by, reason=None) -> dict
def clear_human_locked(conn, resource_key) -> bool
def is_human_locked(conn, resource_key) -> bool

def mark_downstream_stale(conn, subject_slug, from_step) -> list
def record_suggestion(conn, subject_slug, kind, payload) -> dict
```

## routers/factory_v2.py public surface

Stdlib only, no FastAPI import. Mountable into the existing ThreadingHTTPServer.

```python
MAX_PDF_BYTES = 50 * 1024 * 1024
MAX_JSON_BYTES = 2 * 1024 * 1024

def lifespan_startup(conn) -> dict   # reaps expired locks and zombie jobs
def lifespan_shutdown(conn) -> None
def route_table() -> list            # [(method, regex, handler_name)]
def handle(method, path, query, body, headers, store) -> tuple[int, dict] | None
```

`handle` returns None when the path is not a v2 route, so the legacy router keeps working.

v2 routes:
- GET  /api/v2/health
- GET  /api/v2/jobs/{job_id}
- GET  /api/v2/jobs/{job_id}/events
- POST /api/v2/jobs/{job_id}/cancel
- GET  /api/v2/subjects/{slug}/steps/{step}/reports
- GET  /api/v2/locks
- POST /api/v2/locks/{lock_key}/release
- GET  /api/v2/books/{slug}/export-story-seed

## story_seed.v1 envelope

```json
{
  "schema": "story_seed.v1",
  "subject": "economy",
  "generated_at": "2026-12-11T00:00:00Z",
  "read_only": true,
  "audio_mode": "sfx_only_text_popups",
  "license_verified": true,
  "chapters": [
    {"chapter_id": "...", "title": "...", "md_path": "work/subjects/...", "sha256": "..."}
  ],
  "story": {
    "read_only": true,
    "audio_mode": "sfx_only_text_popups",
    "...": "beats, claims, timelines, svg specs"
  }
}
```

`md_path` is always repo-relative POSIX. `sha256` is the file digest. `license_verified`
is true only when every referenced source carries a verified license record. `read_only`
is true at the envelope top level (and inside `story`). `audio_mode` accepts exactly
`sfx_only_text_popups` (default; text popup cues only) or `voice_plus_sfx` (narration text
plus sfx cues); any other value returns HTTP 400.

## Migration parity target

`tools/migrate_legacy_to_db.py --dry-run` must report economy syllabus parity 127/127
against `paper new nov/runtime/step1/economy/coverage.json` totals.units and
`paper new nov/step1/syllabus/economy.json` units.
