<!-- refreshed: 2026-11-29 -->
# Architecture

**Analysis Date:** 2026-11-29

## System Overview

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HTTP API Layer (stdlib ThreadingHTTPServer)              │
│                    `mppsc new nov/step0/server.py`                          │
├──────────────────┬──────────────────┬──────────────────┬───────────────────┤
│   GET /api/state │   GET /api/jobs  │   POST /api/start│   POST /api/step1 │
│   /api/artifact  │   /api/ide/*     │   /api/batch-start│   /build, /ai-draft│
│   /api/existing-md│  /api/vault/*   │   /api/cancel ...│   /export ...     │
└────────┬─────────┴────────┬─────────┴────────┬─────────┴──────────┬────────┘
         │                  │                    │                     │
         ▼                  ▼                    ▼                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         Store (in-memory + JSON persistence)                │
│                 `Store` class in server.py (catalog, jobs, scheduler)       │
└────────┬──────────────────────┬──────────────────────────┬──────────────────┘
         │                      │                          │
         ▼                      ▼                          ▼
┌──────────────┐   ┌──────────────────────┐   ┌────────────────────────────┐
│ runtime/step0│   │ runtime/step0/runs/  │   │ worker.py (per-job process)│
│ catalog.json │   │ <book_id>/<job_id>/  │   │ reads config.json, writes  │
│ jobs.json    │   │ config.json          │   │ state.json, pages.json,    │
│ settings.json│   │ state.json           │   │ book.md, figures.json      │
│ server.lock  │   │ pages.json           │   │                            │
│              │   │ book.md              │   └────────────────────────────┘
│              │   │ figures/             │
└──────────────┘   └──────────────────────┘
```

## Component Responsibilities

| Component | Responsibility | File |
|-----------|----------------|------|
| HTTP server / request handler | Binds 127.0.0.1:8090; Basic auth via STEP0_PASSWORD; same-origin X-Step0-Token + Origin checks; routes GET/POST; bounded JSON responses | `mppsc new nov/step0/server.py` (`build_handler`) |
| Store | Holds catalog/jobs in memory, persists to catalog.json/jobs.json, runs a scheduler thread that launches worker.py processes, enforces max_book_workers (1-10), terminal-state reconciliation on restart | `mppsc new nov/step0/server.py` (`Store`) |
| Scheduler | Polls running worker processes, enforces per-job timeout, launches QUEUED jobs up to max_book_workers concurrency | `mppsc new nov/step0/server.py` (`Store.scheduler`) |
| Worker | Per-book extraction process invoked via `subprocess.Popen([sys.executable, worker.py, --config, run/config.json])`; writes book.md, pages.json, figures.json, state.json | `mppsc new nov/step0/worker.py` |
| Free model router | Verified-zero-cost model calls only (OpenRouter/Groq/Gemini), keys from vault RAM > env > runtime/secrets.env, no paid fallback, response scrubbing | `mppsc new nov/step0/free_model_router.py` |
| Encrypted vault | scrypt-derived HMAC-CTR authenticated blob at secrets.enc; names in clear, values encrypted; init/status/unlock CLI | `mppsc new nov/step0/secret_vault.py` (DO NOT MODIFY) |
| IDE bridge | Writes prompt templates to runtime/ide_prompts; optional chat_message.py dispatch (file/draft/send modes); target ID allowlist | `mppsc new nov/step0/ide_bridge.py` |
| Step 1 service (lazy) | Imported on demand from `step1.service.Step1Service`; provides TOC/export/build for Step 1 | referenced from `server.py` (`Store.step1`) |

## Pattern Overview

**Overall:** Standard-library local HTTP API with an in-memory store backed by JSON files, plus long-lived subprocess workers for CPU-bound PDF extraction.

**Key Characteristics:**
- Single standard-library HTTP server (`ThreadingHTTPServer`), not Flask/FastAPI despite route-style registration.
- All routes local-only (127.0.0.1); no remote hosting, no production deployment.
- Auth is optional Basic auth (`STEP0_PASSWORD` env var); when unset, `auth()` returns True.
- Every mutating POST requires `X-Step0-Token` equal to a per-server CSRF token and an `Origin` matching `Host`.
- JSON responses use `json.dumps` with `Cache-Control: no-store` and a strict CSP.
- Store is the single source of truth; catalog.json and jobs.json are rewritten atomically via `worker.atomic_json`.
- Jobs outlive server restarts: non-terminal jobs become INTERRUPTED, QUEUED jobs stay queued; nothing is launched during init.
- Scheduler runs as a daemon thread; worker processes are tracked in `store.processes` and stopped on shutdown.
- Secrets never leave RAM after unlock; never logged, printed, or returned; scrubbed from router outputs.
- Source text is treated as untrusted; previews are byte-bounded and never rendered as HTML.

## Layers

**HTTP API Layer:**
- Purpose: expose dashboard endpoints and job control over HTTP.
- Location: `mppsc new nov/step0/server.py` (`build_handler`, `Handler`).
- Contains: route registration, auth(), output(), do_GET, do_POST.
- Depends on: `Store`, `free_model_router`, `secret_vault`, `ide_bridge`, `worker`.
- Used by: browser UI (`index.html`), external callers on localhost.

**Store Layer:**
- Purpose: in-memory catalog/jobs + JSON persistence + worker scheduling.
- Location: `mppsc new nov/step0/server.py` (`Store`).
- Contains: catalog, jobs, processes, locks, vault state, preconverted cache, scheduler thread.
- Depends on: `worker` (atomic_json, capabilities, now, sha), `free_model_router`, `secret_vault`, `ide_bridge`.
- Used by: HTTP handler, scheduler.

**Worker Layer:**
- Purpose: per-book PDF extraction subprocess.
- Location: `mppsc new nov/step0/worker.py`.
- Contains: extraction logic, page workers, OCR, image detection.
- Depends on: pypdf, pypdfium2, pymupdf, rapidocr, tesseract, pdfplumber, pymupdf4llm (optional capabilities).
- Used by: `Store.scheduler` via subprocess.

**Runtime Data Layer:**
- Purpose: persisted catalog, jobs, per-run evidence.
- Location: `mppsc new nov/runtime/step0/` and `runs/<book_id>/<job_id>/`.
- Contains: catalog.json, jobs.json, settings.json, config.json, state.json, pages.json, book.md, figures.json.
- Depends on: none (plain JSON).
- Used by: Store, worker, API artifact/file routes.

## Data Flow

### Primary Request Path (job lifecycle)

1. Client calls `POST /api/scan` (`server.py:1360`) → `Store.scan()` walks authorized roots, indexes PDFs into `catalog.json` (`server.py:356`).
2. Client calls `POST /api/start` (`server.py:1364`) → `Store.start()` → `_start_locked()` validates action/engine/language/workers/priority/timeout, checks book availability and source stat, creates run dir `runs/<book_id>/<job_id>/`, writes `config.json` and `state.json` (`server.py:390`).
3. `Store.scheduler()` (`server.py:574`) picks up QUEUED jobs, launches `worker.py --config run/config.json` as a subprocess, marks job RUNNING (`server.py:603`).
4. Worker writes `state.json`, `pages.json`, `book.md`, `figures.json` under the run dir and exits.
5. Scheduler detects process exit, updates state to COMPLETED/ERROR/INTERRUPTED (`server.py:585`).
6. Client polls `GET /api/state` (`server.py:1260`) → `Store.snapshot()` returns books, jobs, progress, preconverted MDs (`server.py:756`).

### Artifact Retrieval Path

1. Client calls `GET /api/artifact?job=<id>&kind=md` (`server.py:1305`) → `Store.artifact()` resolves the allowlisted run-relative path, verifies md_sha256, returns bounded bytes (`server.py:1103`).
2. Path traversal is rejected: resolved path must be relative to the run dir; symlinks rejected (`server.py:1112`).

## Key Abstractions

**[Job]:**
- Purpose: one booked PDF conversion/inspection with full provenance.
- Examples: `mppsc new nov/runtime/step0/jobs.json` entries.
- Pattern: dict with id, book_id, action, status, engine, language, workers, priority, timeout_seconds, source, source_stat, run_dir, storage, created_at.

**[Run directory]:**
- Purpose: isolated evidence for one job.
- Examples: `mppsc new nov/runtime/step0/runs/<book_id>/<job_id>/` containing config.json, state.json, pages.json, book.md, book.backup.md, figures/, worker.log.
- Pattern: `<storage>/runs/<book_id>/<job_id>/`.

**[Block / sheet marker]:**
- Purpose: page boundary in generated Markdown (`## PDF sheet N`).
- Examples: `SHEET_MARKER = re.compile(r'^## PDF sheet ([0-9]{1,6})[ \t]*$', re.M)` (`server.py:213`).
- Pattern: structural lines recorded separately from source prose; figure tokens are `kind: figure_ref` blocks.

**[Pre-converted MD allowlist]:**
- Purpose: repository Markdown safe to reference; symlinks/runtime storage refused.
- Location: `safe_markdown()` (`server.py:47`), `existing_md()` (`server.py:726`).
- Pattern: resolved path must be a file, `.md` suffix, under REPO but not under RUNTIME.

## Entry Points

**[server.py main]:**
- Location: `mppsc new nov/step0/server.py:1437`.
- Triggers: `python server.py [--port] [--source-root] [--storage] [--book-workers]`.
- Responsibilities: acquire `server.lock`, construct `Store`, initial scan if catalog empty, warm text probe, serve forever on 127.0.0.1, stop workers and release lock on shutdown.

**[Store.__init__]:**
- Location: `server.py:279`.
- Triggers: server startup.
- Responsibilities: load catalog.json/jobs.json, reconcile non-terminal/queued jobs, start scheduler thread.

## Architectural Constraints

- **Threading:** `ThreadingHTTPServer` handles requests concurrently; `Store` methods guard mutable state with `self.lock`; `text_probe_lock` and `vault_guard` are separate fine-grained locks; scheduler is a single daemon thread.
- **Global state:** `Store` singleton created once in `main` and passed to the handler closure; `unlocked_secrets` holds decrypted vault entries in RAM only; `processes` dict tracks live workers.
- **Circular imports:** None detected; `server.py` imports `worker`, `free_model_router`, `secret_vault`, `ide_bridge`; `step1.service` imported lazily inside `Store.step1()`.
- **Binding:** Server binds only to `127.0.0.1` (`server.py:1461`).
- **File locking:** `server.lock` (O_EXCL) prevents duplicate server instances on the same storage (`server.py:1449`).

## Anti-Patterns

### Absolute paths leaked in API responses

**What happens:** `/api/artifact` preview returns `path=str(path)` (an absolute filesystem path) in the JSON body (`server.py:1323`); `/api/existing-md` likewise returns `path=str(path)` (`server.py:1343`).
**Why it's wrong:** Spec S2-F3 requires state responses not leak absolute paths; artifact/file routes should return relative/allowlisted names only.
**Do this instead:** Return only relative names/hashes; keep absolute paths internal.

### Source text returned in API responses

**What happens:** `/api/artifact` and `/api/existing-md` return up to 750,000 bytes of Markdown text in the response (`server.py:1320-1321`, `server.py:1336-1337`).
**Why it's wrong:** Spec S2-F3 says state responses must not expose full source text; large excerpts should be bounded and downloaded explicitly.
**Do this instead:** Return metadata + bounded excerpt flag; offer explicit download.

## Error Handling

**Strategy:** Typed `ValueError`/`KeyError`/`RateLimited` raised from Store methods, caught in the handler and mapped to HTTP status codes.

**Patterns:**
- `RateLimited` → HTTP 429 with `retry_after_seconds: 60` (`server.py:1430`).
- `ValueError`/`OSError`/`TypeError` → HTTP 400 (`server.py:1432`).
- `KeyError` (unknown job in cancel) → HTTP 404 (`server.py:1427`).
- Auth failure → HTTP 401 (`server.py:1233`).
- Invalid token/origin → HTTP 403 (`server.py:1351`).
- Route not found → HTTP 404 (`server.py:1344`, `server.py:1429`).
- Store read tolerates transient Windows file locks with 5 attempts (`Store.read`, `server.py:322`).
- Vault failures use fixed, value-free messages (`VaultError`, `secret_vault.py:38`).
- Free model failures return `_completion('error', ...)` / `_result(...)` with reason, never raise (`free_model_router.py:256`, `free_model_router.py:289`).

## Cross-Cutting Concerns

**Logging:** Worker output goes to `run/worker.log` via `subprocess.Popen(stdout=log, stderr=subprocess.STDOUT)` (`server.py:603`); server itself prints startup/shutdown lines to stdout. No structured application logging in the handler.
**Validation:** Input validation in `_start_locked`/`batch_start`/`retry` with typed `ValueError`; route bodies bounded to 0 < length < 64000 (`server.py:1355`); prompt bounds `PROMPT_MAX_CHARS = 14000` (`free_model_router.py:24`).
**Authentication:** Optional Basic auth (`STEP0_PASSWORD`); same-origin `X-Step0-Token` + `Origin` == `Host` on all POSTs; GET `/` and read endpoints require `auth()` too.

---

*Architecture analysis: 2026-11-29*
