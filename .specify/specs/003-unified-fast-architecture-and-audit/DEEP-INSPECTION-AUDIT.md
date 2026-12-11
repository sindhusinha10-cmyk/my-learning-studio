# Deep Inspection Audit: Reality Check, Subject Quality & Architecture Gaps

**Date:** 2026-12-11
**Branch:** `arena/deepai-master-factory`
**Scope:** End-to-end forensic audit of Backend, API, Database, UI, Reports, Planned vs Actual Specs, and Subject-by-Subject Quality across all 4 AI lanes (Aniket, Mak Neon, Claude, Kilo).

## 1. Executive Reality Check

The webapp currently appears broken, bulky, and out of sync because **work was completed in isolated silos without a unified database, without a unified report contract, and without modular API boundaries.** Specifically:

1. **Zero database wiring:** `db/migrations/001_init.sql` exists on disk, but `paper new nov/step0/server.py` (6,012 lines, 342,842 bytes) has **0 database imports or queries**. Everything still runs on scattered flat JSON files.
2. **Report path split-brain:** The UI reads step reports from `paper new nov/runtime/reports/subjects/<slug>/<step>/{implementation,testing,validation}.json`, while agents and CLI scripts wrote reports into `work/subjects/<slug>/reports/`, `work/status/*_validation.json`, and legacy `mppsc new nov/runtime/reports/`. Furthermore, `GET /api/step0/latest-reports` only reads `validation` and `testing` and ignores `implementation`.
3. **Three incompatible state schemas:**
   - `work/subjects/<slug>/pipeline-state.json` uses `factory.pipeline-state.v1` (`steps.step0.verdict`, `steps.step0.acceptance: PENDING_M4_REVIEW`), last stamped Dec 7-9.
   - `paper new nov/step0/pipeline_state.py` uses `pipeline.state.v1` (`stage: STEP0_INDEXED`, `stage_rank`, `gates.step1_accept_toc`).
   - `server.py` `/api/subjects` and `/api/pipeline/status` read `SubjectPipeline(RUNTIME)` and `pipe.ledger`.
   None of these three systems updates the other two automatically.
4. **Step 0 was bypassed for new `.md` research books:** The 27 new sourced research and current-affairs books (`eco_res_01..05`, `mh_res_01..11`, `pol_res_01..05`, `ca_01..06`) were placed directly into `work/subjects/<subject>/books/` without running a unified Step 0 register + validate + test pipeline that emits fresh Step 0 `implementation`, `testing`, and `validation` reports.
5. **Monolith and route drift across 4 AI lanes:**
   - `server.py`: 6,012 lines (342.8 KB), 140 distinct `/api/*` strings, single-threaded `BaseHTTPRequestHandler`.
   - `Step0View.jsx`: 2,038 lines (95.7 KB); `Step1View.jsx`: 2,335 lines (126.0 KB); `Step4View.jsx`: 55.7 KB; Vite bundle: 619 KB unsplit.
   - `Step1View.jsx` calls `POST /api/step0/amend-subject` (missing in live `server.py`).
   - `Step3View.jsx` calls `POST /api/step3/ai-action` (missing in live `server.py`).
   - Duplicate repo trees exist in Drive: two root `.planning/` folders, three `subjects/` folders, duplicate `specs/` vs `.specify/specs/`, and 5 stray duplicate/conflict files (`mak.md` older copy, `amend_step0_and_step1.py` older copy, `skeleton_builder (1).py`, `skeleton_builder (2).py`, `validator_guard (1).py`).

## 2. Functionality Audit: What Is Really Done vs Left

| Subsystem | Planned | Really Done (Verified) | Broken / Drifted / Left | Status |
| --- | --- | --- | --- | --- |
| **Database Layer** | Neon Postgres (`001_init.sql`) + single source of truth | `db/migrations/001_init.sql` SQL schema written | 0 DB calls in `server.py`; no SQLite local fallback; no ORM/repository layer; no migrations runner | **NOT DONE** |
| **Backend Server (`server.py`)** | Fast modular API on Port `8089` | 140 `/api/*` paths, health router (`system_health.py`), `/api/step1/independent-research`, `/api/step4/select-visuals`, material linker routes | 6,012-line sync monolith; missing `/api/step0/amend-subject`, `/api/step1/gap-notification`, `/api/step3/ai-action`; scans disk on requests | **PARTIAL / BULKY** |
| **State & Gate Ledger** | Single monotonic state + Owner-only gates (`M4`, `Step 1 accept_toc`, `Step 5 sign-off`) | Owner gates preserved manual everywhere (`auto_signed: False`); `pipeline_state.py` frozen-TOC guard built | 3 incompatible schemas (`factory.pipeline-state.v1`, `pipeline.state.v1`, `SubjectPipeline`); Dec 7-9 stale `pipeline-state.json` files | **SPLIT-BRAIN** |
| **Reporting Pipeline** | Every step emits `implementation`, `testing`, `validation` visible in UI | Individual JSON reports exist in scattered folders | Split across 4 folders; `/api/step0/latest-reports` omits `implementation`; CLI scripts do not update UI report paths | **BROKEN SYNC** |
| **Step 0 Ingestion & Linking** | Convert PDFs, link books/notes across subjects, validate 100% | `material_linker.py`, `book_index_loader.py`, `Step0View.jsx` (95 KB), 137 economy + 40 polity + 27 MH PDFs cataloged | New `.md` research books bypassed Step 0 report generation; Polity still had 19/40 PDFs in Dec 7 ledger; 1 encrypted MH PDF (`Vision_2021_Modern_History.pdf`) | **PARTIAL** |
| **Step 1 TOC & Coverage** | Clean hierarchy, `0` promoted body headings, `>= 90%` coverage, `17/17 PASS`, manual Accept TOC | `fix_toc_validation.py`, `toc_extractor.py`, `skeleton_builder.py`, `gap_notifications.py`, `amend_step0_and_step1.py`; Mak local run `17/17 PASS` on 4 subjects | Live Drive `work/status/*_validation.json` still Dec 11 `12:53Z` `FAIL`; `Step1View.jsx` Amend button 404s on live `server.py`; frontend `dist/` stale | **PARTIAL / UNSYNCED** |
| **Step 2 Claim Placement** | Place claims onto frozen Step 1 TOC (`>= 90%`) | `economy` ran Dec 8 (`5,649/6,810` = `83.0%` FAIL); Step 2 routes gated behind `STEP1_NOT_ACCEPTED` | Blocked properly until Step 1 TOC accepted; `83.0%` placement below `90%` bar due to front-matter leakage | **BLOCKED / NEEDS FIX** |
| **Step 3 Teacher Writer & Visual Planner** | 8-dimension depth teaching + 2-pass visual showcase planner | `writer.py` upgraded by Mak (`8/8` depth + 4-tier visual showcase); `Step3View.jsx` updated by Claude | `Step3View.jsx` calls missing `/api/step3/ai-action`; Dec 8 economy Step 3 failed 6/12 checkers; not re-run on new TOC | **PARTIAL** |
| **Step 4 Visual Curation & Quality Evaluator** | 4-tier visual curation + automated quality scoring + proof PDF | `quality_evaluator.py` (`14/14` tests), `step_critic.py`, `visual_options.py`, `ChoroplethTimelineMap.jsx`, `InteractiveDiagramHost.jsx`, `Step4View.jsx` | Not end-to-end verified on live Port `8089` after Step 1 accept; `Step4View.jsx` demo-wired only | **PARTIAL** |
| **Step 5 Release Gate** | Manifest, checker, Owner sign-off, release bundle | `Step5View.jsx` complete (Dec 10); `STEP5` gate strictly `PENDING` | Blocked until Steps 1-4 pass; no end-to-end signed run yet | **BLOCKED** |
| **Frontend Performance & Build** | Fast responsive SPA with code splitting and clean state | Vite builds cleanly (619 KB single bundle), `LineageView.jsx` added | No route/tab lazy-loading; 619 KB single chunk warning; 2,000+ line monolithic JSX views; manual `npm run build` required | **SLOW / BULKY** |
| **Testing & CI Hygiene** | Unified passing test suite + zero-dash enforcement | Our 42 unit/E2E tests PASS; Mak 27 tests PASS; `nodash.py` PASS on code | Claude run showed 48 pre-existing unit test failures (API mismatches between Drive and Git); `claude.md` has em-dashes; 5 Drive duplicate files | **FRAGMENTED** |

## 3. Planned vs Actual Spec Audit

| Plan / Spec Document | Location | Actual Completion | Key Unfinished Items |
| --- | --- | --- | --- |
| **Spec-Kit 001: Webapp Scaling & Quality** | `.specify/specs/001-webapp-scaling-and-quality/` | ~45% | Health router, `quality_evaluator.py`, geo `catalog.json` done. **Not done:** DB wiring, `server.py` modularization, response caching, frontend code splitting. |
| **Spec-Kit 002: Step 0 Linking & Step 1 TOC Fixes** | `.specify/specs/002-step0-linking-step1-toc-fixes/` | ~85% | `material_linker.py`, `fix_toc_validation.py`, frozen-TOC guard, unified UI done. **Not done:** merging Mak's `/api/step0/amend-subject` & `/api/step1/gap-notification` into `server.py` and re-generating live Step 0/1 UI reports. |
| **Mak Spec 001: Universal Book Pipeline** | `specs/001-universal-book-pipeline/` | ~70% | Research books, `amend_step0_and_step1.py`, `gap_notifications.py` done. **Not done:** duplicate `specs/` vs `.specify/specs/` consolidation, Neon DB activation, `geography` & `science` onboarding. |
| **GSD Roadmap & State** | `.planning/{ROADMAP,STATE}.md` | Drift detected | Duplicate `.planning/` folder exists in Drive root; `STATE.md` did not reflect the DB/report split-brain discovered today. |

## 4. Subject-by-Subject Deep Quality Matrix

| Subject | Books / Sources | Step 0 Quality & Reports | Step 1 TOC & Coverage | Current Affairs & 8-Dim Depth | Dash Hygiene | Downstream (Step 2-5) | Critical Issues |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`economy`** | 136 original + 5 new (`eco_res_01..05`) = **141** | Dec 7 `PASS` (`PENDING_M4_REVIEW`); **new 5 `.md` books have no Step 0 report yet** | Mak local: **97.6%** (`124/127`, 3 partial, 0 gap), `17/17 PASS`. Drive status JSON still stale `12:53Z` `FAIL`. | 2024-2026 Budget, Survey, RBI, Labour Codes, MP Agri/Industry covered in `eco_res_01..05`. | Clean (`0` bad dashes in new files). | Dec 8 Step 2 (`83.0%` FAIL), Step 3 (`6/12` FAIL), Step 4 (`PASS` proof PDF), Step 5 (`BLOCKED`). | Needs fresh Step 0 + Step 1 unified report write to UI path; Step 2 front-matter leakage (`83% < 90%`). |
| **`polity`** | 40 original + 5 new (`pol_res_01..05`) + 5 Claude CA drafts = **45+5** | Dec 7 `PASS` (`PENDING_M4_REVIEW`), **note: only 19/40 original PDFs converted in Dec 7 ledger**; new `.md` books not in Step 0 report. | Mak local: **97.3%** (`109/112`, 3 partial, 0 gap), `17/17 PASS`. Dec 9 `pipeline-state.json` still shows `FAILED`. | `ca_01..03` (`8/8` depth) + 5/10 Claude `work/subjects/polity/current/` files done (`6-10` pending). | Clean on code/content. | Not run yet (properly gated on Step 1 accept). | Reconcile 19/40 vs 40/40 PDF conversion status; finish CA files `6-10`; refresh stale Dec 9 `FAILED` state. |
| **`modern-history`** | 26 ready + 1 encrypted PDF + 11 new (`mh_res_01..11`) = **37+1** | Dec 8 `PASS` (`PENDING_M4_REVIEW`); `Vision_2021_Modern_History.pdf` password-protected (`SKIPPED_ENCRYPTED`); 11 new `.md` books not in Step 0 report. | Mak local: **96.1%** (`123/128`, 5 partial, 0 gap), `17/17 PASS`. Drive status JSON still stale `12:53Z` `FAIL`. | `mh_res_11` + `ca_04..06` cover MP UNESCO sites, 55 districts, tribal heritage, BNS/BNSS/BSA. | Clean (`0` bad dashes). | Not run yet (properly gated). | 1 encrypted PDF permanently skipped (document or replace); refresh Step 0/1 UI reports. |
| **`current_affairs`** | 6 unified books (`ca_01..ca_06`) + Master Plan | Created directly as `.md` + `pages.json` + `step0_meta.json`; **no Step 0 UI report ledger yet**. | Mak local: 22 TOC rows (`0` ambiguous/unconfirmed/unlegible), `17/17 PASS`. | **100% (`8/8` dimensions)** verified by Mak critic; includes 2 SVG + `.twin.html` prototypes (`ca_04`). | Clean (`0` bad dashes). | Ready to link into `polity`, `modern-history`, `economy` via `material_linker.py`. | Needs Step 0 report generation and explicit cross-subject link verification in UI. |
| **`geography`** | ~35 source PDFs | **Not validated** (`geography_validation.json` is 265 B stub from `07:09Z`). | **Not built:** missing `canonical_topics.geography.json`; misclassified Java book (`49c9ee2a3463df28520d6eed`) needs quarantine verification. | Not started. | Unverified on raw PDFs. | Not started. | Full Step 0 + Step 1 onboarding pending. |
| **`science`** | ~3 source PDFs | **Not validated** (`science_validation.json` is 261 B stub from `07:09Z`). | **Not built:** missing `canonical_topics.science.json`. | Not started. | Unverified. | Not started. | Full Step 0 + Step 1 onboarding pending. |
| **11 Remaining Folders** (`ancient-history`, `medieval-history`, `history`, `mp-gk`, `art_culture`, `english`, `maths`, `programming`, `language`, `exam`, `other`) | Empty or legacy scaffolds (`history` duplicates `modern-history` slug) | None. | None. | None. | N/A | N/A | Decide which slugs are active vs archive/quarantine (`history` vs `modern-history` ambiguity). |

## 5. Master Issue Registry

### Architecture & Speed (`ARCH`)
- **ARCH-01 (P0):** `server.py` has 0 DB integration; `001_init.sql` is unused.
- **ARCH-02 (P0):** Report path split-brain across 4 directories; UI reads empty/stale `runtime/reports/subjects/<slug>/<step>/`.
- **ARCH-03 (P0):** `GET /api/step0/latest-reports` omits `implementation.json`.
- **ARCH-04 (P0):** 3 incompatible state schemas (`factory.pipeline-state.v1`, `pipeline.state.v1`, `SubjectPipeline`).
- **ARCH-05 (P0):** `server.py` is a 6,012-line sync monolith (slow disk re-scans on every `/api/subjects` and `/api/state` call).
- **ARCH-06 (P1):** Missing routes in live `server.py`: `POST /api/step0/amend-subject`, `GET /api/step1/gap-notification`, `POST /api/step3/ai-action`.
- **ARCH-07 (P1):** Frontend `Step0View.jsx` (2,038 lines) and `Step1View.jsx` (2,335 lines) are unsplit monoliths producing a 619 KB single Vite chunk.

### Quality & Subject Data (`QUAL`)
- **QUAL-01 (P0):** New `.md` research books (`eco_res`, `mh_res`, `pol_res`, `ca_01..06`) bypassed Step 0 validation/testing/implementation report generation.
- **QUAL-02 (P1):** `polity` Dec 7 Step 0 ledger records only 19/40 PDFs converted; needs live count verification against all 45 books.
- **QUAL-03 (P1):** `economy` Step 2 claim placement is `83.0%` (`< 90%` bar) due to front-matter leakage.
- **QUAL-04 (P1):** `polity` Current Affairs files `6-10` still pending.
- **QUAL-05 (P2):** `geography` (35 books, 1 misclassified Java book) and `science` (3 books) not yet onboarded.
- **QUAL-06 (P2):** 48 pre-existing unit test failures from Drive-vs-Git API mismatches.

### Sync & Repo Hygiene (`SYNC`)
- **SYNC-01 (P1):** Duplicate root `.planning/` folders and duplicate `specs/` vs `.specify/specs/` directories.
- **SYNC-02 (P1):** Duplicate `subjects/` folders (`mppsc/subjects/`, `work/subjects/`, `runtime/.../subjects/`) and 14 nested `work/` directories.
- **SYNC-03 (P2):** 5 stray duplicate/conflict files in Drive (`mak.md`, `amend_step0_and_step1.py`, `skeleton_builder (1/2).py`, `validator_guard (1).py`).
- **SYNC-04 (P2):** `work/status/claude.md` contains em-dashes (`U+2014`) in markdown headings.


## 6. Addendum: Combined Mak + Aniket Deep Sub-Pipeline & Concurrency Audit (2026-12-11)

Verified directly against `server.py`, `step1/service.py`, `step3/writer.py`, `Step0View.jsx`, and `Step1View.jsx`:

### A. Legacy Global vs. Per-Subject Path Collisions (Steps 2 to 5)
- `step2/subject/our_data.json` (global, no `<slug>`): `/api/step2/merge-subject` collides with per-subject `/api/step2/assemble` (`runtime/step2/subject/<slug>/our_data.json`).
- `step3/chapters` (global, 14 hits in `server.py`): `/api/step3/generate` overwrites other subjects while `/api/step3/teach` writes per-subject `runtime/step3/subjects/<slug>/chapters/` (and hardcodes `include_ai=False`).
- `step4/book.html` (6 hits) and `step4/book_proof.pdf` (6 hits): `/api/step4/*` and `/api/step5/manifest` still read/write global Step 4 outputs, disconnecting per-subject Step 3 outputs from Step 5.

### B. Overlapping / Conflicting Routes Inside the Same Step
- **Step 1:** 3 accept routes (`/api/step1/accept`, `/api/step1/toc/accept`, `/api/step1/prepared-toc/accept`) -> collapse to 1 canonical Owner accept endpoint with backward-compat aliases writing to the same `owner_gates` row.
- **Step 2:** 3 build routes (`/api/step2/build`, `/api/step2/run-build`, `/api/step2/assemble`) + `/api/step2/merge-subject` -> unify into 1 resumable Claim Placement state machine scoped per `<slug>`.
- **Step 3:** 2 write routes (`/api/step3/teach` with `include_ai=False` vs `/api/step3/generate`) -> unify per `<slug>` with bounded Critique-Revise loop + Current Affairs Absorption Pass.
- **Step 4:** 2 PDF routes (`/api/step4/pdf` vs `/api/step4/pdf-proof`) -> add Asset Completeness Gate + print CSS check scoped per `<slug>`.
- **Step 5:** 2 sign-off routes (`/api/step5/sign-off` vs `/api/step5/signoff-manifest`) -> scope per `<slug>` with full Step 0 to Step 4 SHA-256 provenance chain and versioned releases (`v1.0`, `v1.1`).

### C. Cross-Pipeline Fan-Out, Concurrency & Robustness Gaps
- **`linked_subjects` fan-out (`0` hits in `server.py`):** Adding/editing a Current Affairs book (e.g. `ca_04` linked to `[polity, economy, geography]`) never marks linked subjects or downstream Steps 2 to 5 as `STALE`.
- **Concurrency race risk:** `server.py` uses `ThreadingHTTPServer` with **`0` `threading.Lock` guards** on flat JSON writes.
- **Silent failures:** `server.py` has **13 bare/silent `except ...: pass` blocks** hiding real errors from the UI.
- **Domain leaks:** Hardcoded `mppsc`/`upsc` references remain (`server.py`: 21/4, `Step1View.jsx`: 9/6, `Step0View.jsx`: 2/2, `quality_evaluator.py`: 3/2, `service.py`: 11, `writer.py`: 8); must be profile-driven (`exam_psc`, `technical`, `general`).
- **Zero live agent animation / streaming:** `server.py` has `0` SSE, `0` WebSockets, `0` `threading.Thread`, and `0` `/api/jobs`; `Step1View.jsx` has `0` `EventSource`, `0` `setInterval`, `0` CSS animations, and `0` live log panels.

### D. Live Agent Mission Control & SSE Architecture (Folded Into Spec-Kit 003)
- **Database (`job_events` table in `002_unified_factory.sql`):** Stores structured substep events (`job_id`, `subject_slug`, `step`, `substep`, `agent_name`, `model`, `status`, `progress_pct`, `current_item`, `total_items`, `detail`, `elapsed_ms`, `created_at`).
- **Backend SSE Contract:** Long-running steps return `202 Accepted` with `{ job_id }`, execute in background workers, stream over `GET /api/v2/jobs/{job_id}/stream` (`text/event-stream` with `Last-Event-ID` replay), and support `POST /api/v2/jobs/{job_id}/cancel`.
- **Frontend Components:** `<SubstepPipelineTrack />` (animated horizontal Step 0 to Step 5 + active substep rail with pulsing nodes and flowing connectors), `<LiveAgentDock />` (active agent/model badge, item progress, elapsed timer, Cancel button, collapsible auto-scrolling trace drawer, Owner gate alert), and `<StepReportBar />` (live 3-report flip from Running to PASS/FAIL).
