# 05. 3-Layer Verification Contract, Resilience & Global Live SSE Spec (Spec-Kit 003)

**Date:** 2026-12-11
**Scope:** Eliminating false-green duplicate test/validate checks, 14 inline substep contract gates, SHA-256 bound validation verdicts, per-`(subject, step)` mutex locks, zombie-job crash recovery, `NEEDS_DELTA_REBUILD` fan-out, free-model circuit breaker, and global SSE + UI throttling.

## 1. The 3-Layer Verification Contract (Zero False Greens)

Today `/api/step0/test-books` and `/api/step3/test-subject` re-run the same deterministic validators as `validate`, turning both `Testing: PASS` and `Validation: PASS` green even when routes 404 or 48 unit tests fail. Spec-Kit 003 enforces **3 strictly separate layers**:

| Layer | Stored In | Question It Answers | When It Runs | What Fails It |
| --- | --- | --- | --- | --- |
| **1. Substep Contract Gate** | `job_events` (`status='GATE_FAIL'`) | Is this substep output valid enough to feed the next substep? | Inline after every substep (`< 2s`) | Schema mismatch, empty output, absolute OS path, broken link, stale `toc_sha256`. Halts job immediately before wasting LLM/PDF time. |
| **2. Subject Data Validation** | `step_reports` (`kind='validation'`) + `validation.json` | Does THIS subject's data meet quality bars? | End of each step, cryptographically bound to `input_sha256` + `output_sha256` | Coverage `< 90%` (`exam_psc`), placement `< 90%`, any `U+2013`/`U+2014` dash, ungrounded claim, missing visual, print overflow. Auto-flips `PASS -> STALE` if any upstream SHA changes. |
| **3. Software & Behavioral Testing** | `step_reports` (`kind='testing'`) + `testing.json` | Does pipeline CODE, API-UI wiring, handoffs, and gate enforcement work? | On code change / pre-release (NEVER duplicates `validation.json`) | Missing UI->API route (`test_api_ui_contract.py`), Step `N -> N+1` schema drift, path portability leak, negative/adversarial test failure, multi-domain golden fixture regression, crash/resume failure. |

## 2. The 14 Mandatory Inline Substep Contract Gates

- **Step 0 (`0A -> 0F`):**
  - `0B -> 0C`: Non-empty text + readable page count (quarantine encrypted/0-text PDFs in `0E` before indexing).
  - `0C -> 0D`: Repo-relative POSIX paths only (`0` absolute `/...` or `C:\...` paths), SHA-256 present, deleted ghost entries pruned.
  - `0D -> 0F`: Every `linked_subjects` target exists; `tools/nodash.py` exit `0` on all `.md` books; flag linked targets `NEEDS_DELTA_REBUILD`.
- **Step 1 (`1A -> 1G`):**
  - `1B -> 1C`: `0` promoted body headings, `0` unlegible/garbled headings.
  - `1C -> 1D`: Valid tree depth, `0` orphan nodes, `0` duplicate canonical slugs.
  - `1D -> 1F`: Coverage report stamped with `syllabus_sha256` (or non-blocking pass when `domain_profile != 'exam_psc'`).
  - `1G`: Manual Owner accept freezes exact `toc_sha256` + `skeleton_sha256` (never auto-accepted).
- **Step 2 (`2A -> 2G`):**
  - `2A`: Hard **HTTP `409 Conflict`** if frozen `toc_sha256` is missing or drifted since Step 1.
  - `2C -> 2D`: Front-matter, index, copyright, and printed TOC pages stripped before placement scoring.
  - `2D/2F -> 2G`: Subject-level merged register (`work/subjects/<slug>/step2/our_data.json`) passes `>= 90%` placement, `0` dangling `toc_node_id`, and all `linked_subjects` CA chunks bound to valid nodes (fixes Step 2 per-book-only validation blind spot).
- **Step 3 (`3A -> 3G`):**
  - `3A -> 3B`: Non-empty context packet matching frozen `toc_sha256` before invoking any LLM.
  - `3B -> 3C`: Per-chapter checkpoint written + `0` forbidden dashes + every claim cites a real Step 2 claim/source ID + `domain_profile`-aware checks.
  - `3D -> 3E`: Every planned visual has a valid tier and target anchor.
- **Step 4 (`4A -> 4F`):**
  - `4A/4B -> 4E`: Every selected visual/SVG exists on disk, passes SVG sanitization, and has `0` broken `<img src>` references before running PDF proof.
  - `4C -> 4D`: Failed chapters isolated into `dirty_chapters` for targeted repair only.
  - `4E -> 4F`: Print CSS overflow + non-zero page count + valid PDF structure check.
- **Step 5 (`5A -> 5E`):**
  - `5B`: Full cross-step SHA-256 chain check (Step 0 book SHAs -> Step 1 frozen TOC SHA -> Step 2 register SHA -> Step 3 chapter SHAs -> Step 4 HTML/PDF SHA) before `5C` manual Owner Sign-Off.

## 3. Concurrency Locks, Crash Recovery & Circuit Breaker

1. **Per-`(subject, step)` Mutex Lock (`active_locks` table):** Different subjects (`economy` and `polity`) run concurrently, while a second mutating job on the same `(subject, step)` is rejected immediately with HTTP `409 Conflict`.
2. **Zombie-Job Recovery on Boot (`recover_interrupted_jobs()`):** Every running worker updates `jobs.heartbeat_at` every 10s. On server startup, any `RUNNING` job whose heartbeat is stale (`> 45s`) auto-transitions to `INTERRUPTED` so `<LiveAgentDock />` surfaces a 1-click **"Resume from Checkpoint"** button instead of a stuck spinner.
3. **ASGI-Only SSE + Global Event Discovery:** Serve `GET /api/v2/jobs/{job_id}/stream` and global `GET /api/v2/events/stream` strictly on **FastAPI/Uvicorn** (never on blocking `BaseHTTPRequestHandler`) with `15s` `: ping` keepalives and `Last-Event-ID` replay. The global stream lets `<LiveAgentDock />` auto-discover jobs launched from CLI or after a browser refresh.
4. **Free-Model Router Circuit Breaker & Pre-Run Dry-Run Estimate:** On `429` or quota exhaustion, cool down the provider for `N` minutes, fail over immediately to the next healthy free model, stream the switch live to `<LiveAgentDock />`, and display a pre-run estimate (`checkpointed` vs `remaining` chapters) before heavy Step 3 runs.
5. **UI Throttling, Accessibility & Gate Handoff:** Throttle rapid sub-step UI updates to max `4 renders/sec` during 400+ book scans, respect `prefers-reduced-motion`, and display a pulsing amber **"Review & Decide"** button inside `<LiveAgentDock />` whenever a job pauses at an Owner gate (`1G Accept TOC`, `4B Visual Curation`, `5C Sign-Off`).

## 4. Mandatory Negative & Multi-Domain Test Classes

- **Adversarial / Negative Tests (Must Fail/Block):** Em-dash injection fails `3C`; encrypted PDF quarantines in `0E`; unaccepted or drifted TOC returns HTTP `409` in `2A`; stale chapter blocks `5B`; duplicate `(subject, step)` mutating job returns HTTP `409`; auto-accept attempt raises `PermissionError`.
- **Multi-Domain Golden Fixtures:** Run Steps 1, 3, and 4 checks against three golden fixtures (`exam_psc`, `technical`, `general`) proving non-PSC subjects never fail for missing PYQs or exam boxes.
- **Step `N -> N+1` Schema Handoff & Portability Tests:** Verify `pages.json` list/dict normalization, `linked_subjects` persistence, `0` absolute host paths in saved JSONs, and `3F` crash/resume continuity.
