# Spec-Kit 003: Fast, Unified Architecture, Sub-Pipelines & Live Agent UI

**Spec ID:** `003-unified-fast-architecture-and-audit`
**Date:** 2026-12-11
**Status:** APPROVED (Complete Spec Including Sub-Pipelines, Concurrency Safety & Live SSE UI)
**Depends On:** `DEEP-INSPECTION-AUDIT.md`, `HANDOFF-CLAUDE-KILO-STEP0-STEP1-FIXES.md`

## 1. Problem Statement

The MPPSC/UPSC Learning Studio & Book Factory suffers from slow page loads, invisible step reports, split-brain state across 3 schemas and 4 folders, legacy global vs per-subject path collisions in Steps 2 to 5, overlapping routes, 0 DB wiring, multi-threaded JSON race conditions (`ThreadingHTTPServer` with 0 locks), 13 silent `except: pass` blocks, unbounded `Content-Length` reads, hardcoded `mppsc`/`upsc` domain leaks, and zero live streaming or animated agent feedback in the UI.

## 2. Non-Negotiable Principles

1. **Single Active Database per Environment (No Dual-Write):** One `db_store.py` repository runs on **SQLite WAL** (`runtime/factory.db`) locally for sub-5ms reads, **OR** connects directly to **Neon Postgres** when `NEON_DATABASE_URL` is set. Never dual-write. Explicit one-way SQLite to Neon backup via `tools/db_snapshot_push.py`.
2. **Git Is Sole Code/Spec/Test Truth:** Branch `arena/deepai-master-factory` in Git is the sole truth for code, specs, and tests; Google Drive is strictly for heavy binary assets (raw PDFs, images, backups). Note: `staged_update_2026-12-11.zip` already includes `canonical_topics.{geography,science}.json`, `syllabus/{geography,science}.json`, and `ca_01..06` `linked_subjects` (`economy` at `100.0%`, `127/127`).
3. **Atomic 3-Report Contract per Step:** Every Step 0 through Step 5 run calls `record_step_bundle()` to atomically persist `implementation`, `testing`, and `validation` to DB and mirror one canonical JSON path (`work/subjects/<slug>/reports/<step>/`).
4. **Strict Per-Subject Path Isolation (Steps 0 to 5):** Zero global single-subject paths (`our_data.json`, `step3/chapters/`, `step4/book.html`, `step4/book_proof.pdf`). Every artifact is strictly scoped under `<slug>`.
5. **One Canonical Route per Action:** Collapse overlapping routes (Step 1: 3 accept routes; Step 2: 3 build routes; Step 3: `teach` with hardcoded `include_ai=False` vs `generate`; Step 4: 2 PDF routes; Step 5: 2 sign-off routes) into 1 canonical endpoint per action with thin aliases where needed.
6. **Hardening, Concurrency & Domain Neutrality:**
   - Replace `ThreadingHTTPServer` unlocked JSON writes with ACID DB transactions; eliminate all 13 silent `except: pass` blocks; enforce a max `Content-Length` request cap.
   - Enforce all 5 `HANDOFF-CLAUDE-KILO-STEP0-STEP1-FIXES.md` invariants: repo-relative POSIX paths only, `linked_subjects`/`title` diffing, deleted-book pruning, raw `.pdf` `pending_pdfs` detection, strict subject slug regex `^[a-z0-9][a-z0-9_-]{0,63}$`.
   - Drive all prompts, UI labels, and exam boxes from `subject.domain_type` (`exam_psc`, `technical`, `general`) so hardcoded `mppsc`/`upsc` leaks are eliminated.
7. **Strict Manual-Only Owner Gates & Zero-Dash Invariant:** `Step 0 acceptance`, `Step 1 accept_toc`, and `Step 5 sign-off` stay `PENDING_M4_REVIEW` until explicitly signed by Owner; `0` `U+2013`/`U+2014` dashes repo-wide.

## 3. Functional Requirements (Including Sub-Pipelines & Live SSE UI)

- **FR-01 (DB + `job_events` + Stale Cascade):** `002_unified_factory.sql` + `db_store.py` (8 tables including `job_events`), `mark_downstream_stale()` for `linked_subjects` fan-out (`ca_04 -> [polity, economy, geography]`), and `test_api_ui_contract.py` CI gate.
- **FR-02 (Live Non-Blocking Jobs & SSE Stream):** Long-running step endpoints return `202 Accepted` with `{ job_id }`, execute in background workers, stream structured substep events over `GET /api/v2/jobs/{job_id}/stream` (`text/event-stream` with `Last-Event-ID` replay), and support `POST /api/v2/jobs/{job_id}/cancel`.
- **FR-03 (Animated Live Agent UI & Speed):**
  - `<SubstepPipelineTrack />`: Animated horizontal Step 0 to Step 5 + active substep rail (pulsing active node, flowing connector, duration checkmarks).
  - `<LiveAgentDock />`: Always-on floating/expandable live agent monitor (active agent/model badge, progress bar, item counter, elapsed timer, Cancel button, collapsible auto-scrolling trace drawer, Owner gate alert).
  - `<StepReportBar />`: Live `Implementation`, `Testing`, `Validation`, and `Owner Gate` badges flipping automatically on completion.
  - `React.lazy` code splitting (`< 150 KB` gzipped initial bundle) + paginated TOC tree API (`< 50 ms` `/api/subjects`, `< 100 ms` TOC expand).
- **FR-04 (Required Internal Sub-Pipelines per Step):**
  - **Step 0:** Unified Source Intake (`detect -> convert/verify md -> nodash + SHA-256 -> link -> 3 reports`) + encrypted/corrupt/misclassified Quarantine queue.
  - **Step 1:** Auto-hook `material_linker`, closed-loop `1E -> 0C` AI research auto-registration, Pre-Accept TOC Diff Preview, canonical Owner accept endpoint.
  - **Step 2:** Pre-placement Front-Matter / Boilerplate Filter (fixes `economy` `83.0% -> >= 90%`), unified resumable Claim Placement state machine, Orphan Claim Triage UI, explicit CA-to-TOC Node Binding, incremental `compute_dirty_units` skip.
  - **Step 3:** Unified per-`<slug>` writer (remove hardcoded `include_ai=False`), Per-Chapter Checkpoint & Resume, Current Affairs Absorption Pass, Bounded Critique-Revise Loop (max-iteration cap), Citation & Zero-Dash Grounding Check.
  - **Step 4:** Visual Asset Completeness Gate (verify all SVGs/images + print CSS overflow before PDF render), Targeted Failed-Chapter Auto-Repair loop, live DB/API binding in `Step4View.jsx`.
  - **Step 5:** Automated Freshness / Dirty-Chapter Gate, Full Step 0 to Step 4 SHA-256 Provenance Hash Chain, and Versioned Releases (`v1.0`, `v1.1`).


## 4. Resilience, 3-Layer Verification & Global SSE Addendum (Spec 05)
- **3-Layer Verification (`docs/05-THREE-LAYER-VERIFICATION-AND-RESILIENCE-SPEC.md`):** Eliminate duplicate `test` vs `validate` runs; enforce 14 inline substep contract gates (`< 2s`), SHA-256 bound `validation.json` (`input_sha256` + `output_sha256`, auto-flipping `PASS -> STALE` on upstream change), and real behavioral `testing.json` suites (API-UI contract, Step `N->N+1` handoffs, portability, negative/adversarial tests, multi-domain golden fixtures).
- **Concurrency & Crash Recovery:** Per-`(subject, step)` mutex lock (`active_locks` table returning HTTP `409 Conflict` on duplicate mutating jobs while allowing parallel subjects), `heartbeat_at` zombie-job recovery on boot (`RUNNING -> INTERRUPTED` with "Resume from Checkpoint"), and ASGI-only FastAPI/Uvicorn SSE (`GET /api/v2/jobs/{job_id}/stream` + global `GET /api/v2/events/stream`).
- **Upstream Fan-Out, Domain Profile & Router Resilience:** Step `0D` flags `linked_subjects` as `NEEDS_DELTA_REBUILD` with 1-click "Sync linked subjects" UI action; `subjects.domain_profile` (`exam_psc | technical | general`) gates PYQ/exam checks; free-model router adds 429/quota circuit breaker + cooldown + pre-run dry-run chapter estimate.
- **UI Polish:** Global SSE auto-discovery (CLI + refresh), `4 renders/sec` event throttling, `prefers-reduced-motion`, and pulsing amber "Review & Decide" Owner gate button inside `<LiveAgentDock />`.


## 5. Content Quality, Storytelling Craft & Existing Standards Addendum (Docs 06 & 07)
- **Governing Pedagogy (`TEACHING-STANDARD-02.md`):** Freedom in Form, Rigor in Outcomes. Banned `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap` templates and forced visual/word quotas remain strictly forbidden; exam practice stays in `.exam_companion.html`.
- **4-Domain Lifecycle (`domain_profile`):** All registries (`ai_question_registry.py`, `story_readiness.py`, `db_store.py`) and storytelling craft modes support `exam_psc`, `technical`, `general`, and `current_affairs`.
- **3-Tier Content Quality Gate Stack & `11/18` `TEST_PENDING` Closure:**
  - **Tier 1 (Deterministic):** Close `AC-STORY-06` (Step 2 claim-ledger quote/fact verifier), `AC-STORY-12` (`>= 12px` SVG text + Playwright bounding-box overlap check), `AC-STORY-14` (4-part aggregate gate in `run_all.py`), `AC-STORY-01` concrete-anchor check, `IQ-S4-02` monochrome palette (`#FAF8F5`/`#1E293B`), `story_builder.py` subject-leak + `economy` `PART_MAPS` fix, and the hard **Legacy Contamination Quarantine Gate** (`NEEDS_CLEAN_REGEN` for legacy `phase-*` chapters like `27/28` History chapters).
  - **Tier 2 (Independent Non-Author Critic):** Replace the 5 static `"ADVISORY"` stubs in `step_critic.py` (`CRIT-STAKES`, `CRIT-FLOW`, `CRIT-FRAME`, `CRIT-DATE`, `CRIT-MP`); wire `ai_question_registry.py`, `ai_judge.py`, and `quality_evaluator.run_blind_transfer_test()` (`S-Transfer` unseen question test) + bounded 4D repair loop.
  - **Tier 3 (Owner Quality Risk Digest):** Surface unresolved claims, contradictions, `TEST_PENDING` counts, and `S-Transfer` verdicts in `<StepReportBar />` for strictly manual `PENDING_M4_REVIEW` decisions.
- **Unwired Phases (`P8`, `P9`, `P11`, `P14`, `P15`, `P16`) & Story-First UI:** Wire `P8/P9` (Depth & Editorial repair), **`P11` Cross-Chapter & Cross-Subject Consistency**, and `P14..P16` hooks; make `story.json` the default primary view in `Step1View.jsx` (`skeleton.json` as secondary drill-down).
- **Upgraded Storytelling Craft & CI Fixtures:** Add 6 goal-led storytelling modes + Active Information-Gap Pacing + Concrete Scale Anchoring + `chapter_memory.json` anti-repetition ledger, backed by 6 Golden/Poisoned CI fixtures (`TC-CQ-01..06`).
