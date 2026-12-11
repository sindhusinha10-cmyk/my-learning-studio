# 01. Backend, API & Database Solution Architecture (Spec-Kit 003)

**Date:** 2026-12-11
**Scope:** Single-active-DB architecture, strangler-fig backend migration, canonical API contract, concurrency/security hardening, and latency budgets.

## 1. Single-Active-DB Architecture (Zero Dual-Write)

### Mode Selection Rule
`paper new nov/step0/db_store.py` selects exactly **one** database engine at startup:
- **Local Default (`NEON_DATABASE_URL` unset):** SQLite in WAL mode (`paper new nov/runtime/factory.db`) with `PRAGMA journal_mode=WAL`, `PRAGMA synchronous=NORMAL`, `PRAGMA foreign_keys=ON`. Delivers `< 5 ms` reads and ACID transactional writes with zero external network latency.
- **Cloud Direct (`NEON_DATABASE_URL` set):** Connects directly to Neon Postgres via `psycopg` / `psycopg2` using the identical SQL schema (`db/migrations/002_unified_factory.sql`) and parameter binding.
- **One-Way Cloud Backup:** `python tools/db_snapshot_push.py --dry-run` (or `--apply`) performs an explicit, idempotent one-way push from local SQLite to Neon Postgres. Dual-writing during HTTP requests is strictly forbidden.

### Performance & Latency Budgets

| Endpoint / Operation | Current Behavior | Target Architecture | p95 Latency Budget |
| --- | --- | --- | --- |
| `GET /api/subjects` | Crawls subject directories and parses JSON files on disk | Single indexed SQL query (`list_subjects_fast()`) | `< 50 ms` |
| `GET /api/v2/subjects/{slug}/steps/{step}/reports` | Reads 4 inconsistent folders; omits `implementation` | Indexed join on `step_runs` + `step_reports` + `owner_gates` | `< 30 ms` |
| `GET /api/v2/step1/toc?subject={slug}&topic_id=...` | Loads entire 3.8-5.7 MB `toc.json` into browser | Paginated topic summary + lazy node expansion | `< 100 ms` |
| `POST /api/step1/build`, `/api/step2/assemble`, `/api/step3/teach` | Synchronous blocking HTTP POST until job finishes | Returns `202 Accepted` with `{ job_id }`; runs in background worker + SSE stream | `< 50 ms` ack |

## 2. Canonical API Contract & Route Consolidation

All legacy duplicate routes become thin backward-compatible aliases delegating to **one canonical handler** per action:

| Step | Canonical Endpoint | Legacy Aliases (Deprecated, Delegating) | Key Guarantee |
| --- | --- | --- | --- |
| **Subjects** | `GET /api/subjects` | `/api/pipeline/status` | DB-only `< 50 ms`; returns `books_total`, `steps`, `gates` |
| **Reports** | `GET /api/v2/subjects/{slug}/steps/{step}/reports` | `/api/step0/latest-reports`, `/api/pipeline/reports` | Always returns `{ implementation, testing, validation, verdict, acceptance }` |
| **Jobs / SSE** | `GET /api/v2/jobs/{job_id}/stream`, `POST /api/v2/jobs/{job_id}/cancel` | None (new) | `text/event-stream` with `Last-Event-ID` replay and 15s heartbeat |
| **Step 0** | `POST /api/step0/amend-subject`, `POST /api/step0/link-material`, `GET /api/step0/linked-materials` | `/api/step0/ingest` | Enforces POSIX relative paths, `pending_pdfs`, `linked_subjects` diffing, ghost pruning |
| **Step 1** | `POST /api/step1/accept` (canonical Owner gate), `GET /api/step1/gap-notification`, `POST /api/step1/independent-research` | `/api/step1/toc/accept`, `/api/step1/prepared-toc/accept` | All 3 write to the same `owner_gates` row (`step1_accept_toc`); never auto-accepted |
| **Step 2** | `POST /api/step2/run` (resumable state machine) | `/api/step2/build`, `/api/step2/run-build`, `/api/step2/assemble`, `/api/step2/merge-subject` | Strictly writes to `work/subjects/<slug>/step2/` (zero global `our_data.json`) |
| **Step 3** | `POST /api/step3/write` (unified writer), `POST /api/step3/ai-action` | `/api/step3/teach`, `/api/step3/generate` | Strictly writes to `work/subjects/<slug>/step3/chapters/`; removes hardcoded `include_ai=False` |
| **Step 4** | `POST /api/step4/select-visuals`, `POST /api/step4/render-proof` | `/api/step4/pdf`, `/api/step4/pdf-proof` | Preserves `proposal_id`, `edited_spec`, `reideate_prompt`, `tier`; scoped per `<slug>` |
| **Step 5** | `GET /api/step5/manifest`, `POST /api/step5/sign-off` | `/api/step5/signoff-manifest` | Scoped per `<slug>`; full Step 0 to Step 4 SHA-256 lineage; strictly manual sign-off |

## 3. Strangler-Fig Migration Plan (Zero Big-Bang Rewrite)

1. **Stage A (Wire Foundation Inside Port 8089):** Inject `FactoryDBStore` into `server.py`, add missing routes (`/api/step0/amend-subject`, `/api/step1/gap-notification`, `/api/step3/ai-action`, `/api/v2/subjects/{slug}/steps/{step}/reports`, `/api/v2/jobs/*`), and enable `test_api_ui_contract.py` so zero UI calls can 404.
2. **Stage B (Extract Hot Read & Step 0/1 Routers to FastAPI/Uvicorn):** Mount `routers/subjects.py`, `routers/reports.py`, `routers/jobs_sse.py`, `routers/step0.py`, `routers/step1.py`, and `routers/system_health.py` in FastAPI on Port `8089`, proxying unmigrated Steps 2-5 routes cleanly.
3. **Stage C (Extract Steps 2-5 & Retire Monolith):** Move Steps 2-5 into `routers/step2.py`..`step5.py` with per-`<slug>` path isolation, then archive the 6,012-line legacy `server.py`.

## 4. Concurrency, Error Handling & Security Hardening

- **Eliminate JSON Write Races:** Replace unlocked `ThreadingHTTPServer` flat-file JSON writes with ACID transactions in `db_store.py` (SQLite WAL `timeout=30.0` + atomic temp-file-rename for disk artifacts).
- **Zero Silent Swallowed Failures:** Replace all 13 `except ...: pass` blocks in `server.py` with structured logging + `emit_job_event(..., status='WARN'|'FAILED')` so every failure is visible in UI trace logs.
- **Request Payload Caps:** Enforce strict `Content-Length` limits (`25 MB` for JSON payloads, `250 MB` streamed to temp file for PDF uploads), returning HTTP `413 Payload Too Large` on violation.
- **Path Traversal & Slug Guard:** Validate every `subject` parameter against `^[a-z0-9][a-z0-9_-]{0,63}$` (HTTP `400` on invalid slug) and normalize every stored file path through `to_repo_relative_posix()`.
