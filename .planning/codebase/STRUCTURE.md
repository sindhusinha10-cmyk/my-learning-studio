# Codebase Structure

**Analysis Date:** 2026-11-29

## Directory Layout

```
mppsc avd/                                                    # repo root (workspace)
├── mppsc new nov/                                            # project root (PROJECT)
│   ├── step0/                                                # Step 0 server + modules (exists)
│   │   ├── server.py                                         # HTTP API + Store + scheduler + routes
│   │   ├── worker.py                                         # per-book PDF extraction subprocess
│   │   ├── free_model_router.py                              # verified-zero-cost model router
│   │   ├── secret_vault.py                                   # encrypted vault (DO NOT MODIFY)
│   │   ├── ide_bridge.py                                     # Lane B desktop IDE prompt bridge
│   │   ├── index.html                                        # browser UI
│   │   ├── test_step0.py                                     # Step 0 tests
│   │   ├── test_browser.cjs                                  # browser smoke test
│   │   ├── requirements.txt                                  # Python dependencies
│   │   ├── requirements-ocr-runtime.txt                      # OCR runtime dependencies
│   │   └── README.md                                         # Step 0 readme
│   ├── step2/                                                # does NOT exist yet (target for Step 2)
│   ├── runtime/                                              # runtime storage (PROJECT/runtime)
│   │   └── step0/                                            # Step 0 runtime storage
│   │       ├── catalog.json                                  # book catalog (id -> entry)
│   │       ├── jobs.json                                     # job registry (id -> job)
│   │       ├── settings.json                                 # persisted max_books (optional)
│   │       └── runs/                                         # per-book, per-job evidence dirs
│   │           └── <book_id>/<job_id>/                       # one run dir per job
│   │               ├── config.json                           # job configuration (queued at start)
│   │               ├── state.json                            # live/terminal job state + page ledger
│   │               ├── pages.json                            # per-page extraction metadata
│   │               ├── book.md                               # generated Markdown (2 MB cap for AI)
│   │               ├── book.backup.md                        # verified backup of book.md
│   │               ├── figures/                              # page_*.png renders
│   │               ├── figures.json                          # figure render manifest
│   │               ├── worker.log                            # worker stdout/stderr
│   │               └── native/                               # native extraction artifacts
│   ├── prompts/                                              # prompt templates (exists)
│   │   ├── step0-validation-prompt.md                        # Step 0 AI review prompt
│   │   ├── step1-skeleton-prompt.md                          # Step 1 skeleton prompt
│   │   └── step2-placement-prompt.md                         # Step 2 placement prompt (reference only, inactive)
│   ├── tools/                                                # desktop IDE tooling
│   │   └── chat_message.py                                   # referenced by ide_bridge (list-targets/draft/send)
│   ├── economy/                                              # authorized source root (economy PDFs)
│   ├── polity/                                               # authorized source root (polity PDFs)
│   │   └── resource/                                         # polity PDF resources
│   ├── history/                                              # authorized source root (history PDFs)
│   │   └── resource/                                         # history PDF resources
│   └── sources/pdfs/                                         # default source root if --source-root omitted
├── .planning/                                                # GSD planning documents
│   └── phases/
│       ├── 08-step2-source-placement/                        # Step 2 planning (exists, PROPOSED)
│       │   ├── 08-SPEC.md                                    # Step 2 specification
│       │   └── 08-PLAN.md                                    # Step 2 GSD wave plan
│       └── 09-step3-teacher-writing/                         # does NOT exist yet
├── economy/                                                  # preconverted research MD source (REPO/economy/research)
└── polity/                                                   # preconverted mains MD source (REPO/polity/resource/mains365-2025)
```

## Directory Purposes

**[mppsc new nov/step0]:**
- Purpose: Step 0 HTTP API server and supporting modules.
- Contains: server.py, worker.py, free_model_router.py, secret_vault.py, ide_bridge.py, index.html, tests, requirements.
- Key files: `server.py` (entry point + all routes), `worker.py` (extraction subprocess).

**[mppsc new nov/step2]:**
- Purpose: target location for Step 2 source placement implementation.
- Contains: nothing yet — directory does not exist.
- Note: Must not be created until Owner approves 08-SPEC.md and 08-PLAN.md (stop gate in both documents).

**[mppsc new nov/runtime/step0]:**
- Purpose: persisted Step 0 catalog, jobs, and settings.
- Contains: catalog.json, jobs.json, settings.json, runs/.
- Key files: `catalog.json`, `jobs.json`.

**[mppsc new nov/runtime/step0/runs/<book_id>/<job_id>]:**
- Purpose: isolated evidence for one completed/active job.
- Contains: config.json, state.json, pages.json, book.md, figures/, worker.log.
- Generated: yes (created at job start).

**[mppsc new nov/prompts]:**
- Purpose: prompt templates for AI lanes.
- Contains: step0-validation-prompt.md, step1-skeleton-prompt.md, step2-placement-prompt.md.
- Key file for Step 2: `step2-placement-prompt.md` (reference template, inactive until approved).

**[.planning/phases/08-step2-source-placement]:**
- Purpose: Step 2 specification and plan.
- Contains: 08-SPEC.md, 08-PLAN.md.
- Status: PROPOSED, PLAN-ONLY; Owner approval required before implementation.

**[mppsc new nov/economy, polity, history]:**
- Purpose: authorized source roots containing PDFs to ingest.
- Contains: resource/ subdirectories with PDF files.
- Referenced as `--source-root` values or default `sources/pdfs`.

## Key File Locations

**Entry Points:**
- `mppsc new nov/step0/server.py`: Step 0 HTTP server entry point (`__main__` at line 1437, default port 8090).
- `mppsc new nov/step0/worker.py`: per-book worker subprocess entry point.

**Configuration:**
- `mppsc new nov/step0/requirements.txt`: Python dependencies.
- `mppsc new nov/runtime/step0/settings.json`: persisted queue size (max_books), read at Store init.

**Core Logic:**
- `mppsc new nov/step0/server.py`: Store class, scheduler, route handler, auth, gate checks.
- `mppsc new nov/step0/free_model_router.py`: Lane A free model routing.
- `mppsc new nov/step0/secret_vault.py`: encrypted vault (DO NOT MODIFY).
- `mppsc new nov/step0/ide_bridge.py`: Lane B IDE prompt dispatch.

**Testing:**
- `mppsc new nov/step0/test_step0.py`: Step 0 unit tests.
- `mppsc new nov/step0/test_browser.cjs`: browser smoke test.

## Naming Conventions

**Files:**
- snake_case for Python modules: `server.py`, `free_model_router.py`, `ide_bridge.py`, `secret_vault.py`, `worker.py`.
- kebab-case / descriptive for prompt files: `step0-validation-prompt.md`, `step2-placement-prompt.md`.
- JSON data files: `catalog.json`, `jobs.json`, `config.json`, `state.json`, `pages.json`, `figures.json`.
- Markdown output: `book.md`, `book.backup.md`.

**Directories:**
- `step0`, `step2` (planned): phase-named directories under `mppsc new nov/`.
- `runs/<book_id>/<job_id>`: 24-hex book id and 24-hex job id (secrets.token_hex(12)).
- `figures/page_NNN.png`: zero-padded page render filenames.

**IDs:**
- book_id: 24-char hex SHA-256 prefix (`hashlib.sha256(str(real).encode()).hexdigest()[:24]`).
- job_id: 24-char hex (`secrets.token_hex(12)`).
- block_id (planned Step 2): `blk-<24 hex>`.
- placement_id (planned Step 2): `pl-<24 hex>`.

## Where to Add New Code

**New Step 2 feature (after Owner approval):**
- Primary code: `mppsc new nov/step2/` (new package; do not create until approved).
- Tests: `mppsc new nov/step2/tests/`.
- Route block: scoped addition inside `mppsc new nov/step0/server.py` `do_GET`/`do_POST` (Wave 2B, one route block only).

**New Step 2 service module:**
- Implementation: `mppsc new nov/step2/service.py`, `passage_collector.py`, `ourdata_builder.py`, `ai_lane.py` (per wave ownership in 08-PLAN.md).

**Utilities:**
- Shared helpers: keep in `step0/` if reused by Step 0; do not create a new shared utils dir without Owner decision.

**New prompt:**
- Add to `mppsc new nov/prompts/` following existing `*-prompt.md` naming.

## Special Directories

**[mppsc new nov/runtime]:**
- Purpose: runtime storage, not source code.
- Generated: yes.
- Committed: no (runtime artifacts are evidence; not staged per spec section 12).

**[mppsc new nov/runtime/step0/runs]:**
- Purpose: per-job evidence directories.
- Generated: yes.
- Committed: no.

**[secrets.enc]:**
- Purpose: encrypted vault at PROJECT/secrets.enc.
- Generated: yes (via `python secret_vault.py init`).
- Committed: no (contains encrypted secrets).

**[server.lock]:**
- Purpose: single-instance lock at runtime/step0/server.lock.
- Generated: yes at server start, removed on shutdown.
- Committed: no.

---

*Structure analysis: 2026-11-29*
