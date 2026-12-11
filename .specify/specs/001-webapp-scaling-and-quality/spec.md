# Feature Specification: Webapp Scaling, Subject Isolation & Non-Limiting Quality Evaluation

**Feature ID:** `001-webapp-scaling-and-quality`
**Branch:** `arena/deepai-master-factory`
**Status:** Ready for Implementation & Verification
**Created:** `2026-12-11`
**Constitutional Alignment:** `.specify/memory/constitution.md` (Laws 1-7)
**Reference Architecture:** `architecture/WEBAPP-QUALITY-AND-SCALING-PLAN.md`

## Overview

The MPPSC/UPSC Learning Studio (`paper new nov/`, Port `8089`) is scaling from initial subjects (`economy`, `polity`, `modern-history`) to full multi-subject production including Geography (36 books), Science (3 books), and future exam papers. This specification defines the functional and non-functional requirements for:
1. Strict per-subject namespace isolation across Step 2 through Step 5 outputs.
2. Cross-subject Current Affairs resolution via `linked_subjects`.
3. Frontend `dist/` staleness detection and Google Drive duplicate-filename sync protection.
4. One-click idempotent subject onboarding and verified Geo Asset Catalog lookup.
5. Multi-layered, outcome-based, non-limiting AI quality evaluation culminating in an independent Step 5 Owner Scorecard.

All capabilities strictly preserve Port `8089`, `POST /api/step1/independent-research`, Mak Neon's Step 4 visual curation parameters (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier` on `POST /api/step4/select-visuals`), zero `U+2013`/`U+2014` characters, and strictly manual Owner gates (`Step 1 accept_toc: PENDING`, `Step 5 sign-off: PENDING`, `auto_signed: False`).

## User Stories & Acceptance Scenarios

### US1: Multi-Subject Runtime Namespace Isolation (Priority: P1)

As a curriculum engineer running pipelines across `economy`, `polity`, `modern-history`, `geography`, and `science`, I want Step 2 evidence outputs and Step 4 rendered book/visual outputs to be strictly scoped by `subject_id` so running one subject never overwrites or corrupts another subject's artifacts.

**Acceptance Scenarios:**
1. **Given** `economy` has generated Step 2 evidence packs in `paper new nov/runtime/step2/economy/` and Step 4 output in `paper new nov/runtime/step4/economy/book.html`, **When** the pipeline executes Step 2 and Step 4 for `polity`, **Then** `polity` writes exclusively to `paper new nov/runtime/step2/polity/` and `paper new nov/runtime/step4/polity/book.html`, leaving all `economy` files byte-for-byte unchanged.
2. **Given** a subject `modern-history` is requested via Step 2 or Step 4 API endpoints (`GET /api/step2/proposals`, `GET /api/step4/visual-options`, `POST /api/step4/select-visuals`) with `subject=modern-history`, **When** the server resolves artifact paths, **Then** it reads and writes inside the `modern-history` namespace without touching `economy` or `polity` state.
3. **Given** a legacy unscoped artifact exists in `runtime/step2/` or `runtime/step4/` while no subject-scoped directory exists yet for `economy`, **When** a read endpoint queries `economy`, **Then** the resolver gracefully falls back to the legacy path for read compatibility, while any subsequent write creates and targets `runtime/step2/economy/` or `runtime/step4/economy/`.
4. **Given** an invalid `subject_id` containing path traversal characters (e.g., `../polity` or uppercase/spaces), **When** passed to any subject-scoped route, **Then** the server rejects the request with HTTP `400` and writes nothing to disk.

### US2: Cross-Subject Current Affairs `linked_subjects` Resolution (Priority: P1)

As a content architect maintaining both subject-native current affairs (`work/subjects/<subject>/current/`) and global cross-subject current affairs (`work/subjects/current_affairs/current/*`), I want `build_current_index()` to automatically bridge global entries whose `linked_subjects` include the active subject so every subject gets fresh, non-duplicated current affairs overlays.

**Acceptance Scenarios:**
1. **Given** `work/subjects/economy/current/` contains `ca_01`..`ca_25` and `work/subjects/current_affairs/current/` contains `ca_04_mp_governance_districts_river_interlinking_science` with `linked_subjects: ["polity", "geography", "economy", "science"]`, **When** `build_current_index("economy")` runs, **Then** the resulting index includes all 25 local economy entries (`source_origin: "subject_local"`) plus `ca_04` (`source_origin: "global_ca_bridge"`).
2. **Given** a global current affairs item has `linked_subjects: ["polity", "geography"]` (not including `"economy"`), **When** `build_current_index("economy")` runs, **Then** that global item is excluded from the `economy` index.
3. **Given** both `work/subjects/economy/current/` and `work/subjects/current_affairs/current/` contain an entry with the same canonical slug ID, **When** `build_current_index("economy")` runs, **Then** deduplication retains the `subject_local` entry with deterministic precedence and records no duplicate slug in the output index.
4. **Given** a global bridged current affairs file is edited on disk, **When** `build_current_index("economy")` runs again, **Then** the computed `current_sha256` changes deterministically so Step 3 chapters linked to that topic surface `Update Available` without overwriting signed chapters.

### US3: Frontend `dist/` Freshness Check & Drive Duplicate-Filename Guard (Priority: P1)

As a developer or QA tester working on the Port `8089` studio and syncing bundles with Google Drive, I want an automated API check that warns when `frontend/dist/` is older than `frontend/src/` and a pre-sync guard that blocks duplicate Drive filenames so I never debug stale UI bundles or corrupt Git history.

**Acceptance Scenarios:**
1. **Given** a file under `paper new nov/frontend/src/` has a modification timestamp newer than `paper new nov/frontend/dist/index.html`, **When** a client calls `GET /api/system/frontend-freshness`, **Then** the endpoint returns HTTP `200` with `status: "stale"`, `is_stale: true`, non-empty `stale_files`, ISO-8601 `src_latest_mtime` and `dist_latest_mtime`, and the exact `rebuild_command`.
2. **Given** `paper new nov/frontend/dist/index.html` is newer than all files in `frontend/src/` and `frontend/package.json`, **When** a client calls `GET /api/system/frontend-freshness`, **Then** the endpoint returns HTTP `200` with `status: "fresh"`, `is_stale: false`, and `stale_files: []`.
3. **Given** `paper new nov/frontend/dist/index.html` is missing, **When** a client calls `GET /api/system/frontend-freshness`, **Then** the endpoint returns HTTP `200` with `status: "missing_dist"`, `is_stale: true`, and the rebuild command.
4. **Given** a Drive folder tree contains two active files with the same `(parent_id, name)` or a browser-suffixed sibling such as `server (1).py` alongside `server.py`, **When** `scan_duplicate_filenames(drive_tree)` executes, **Then** it flags both collision classes with file IDs, `modifiedTime`, and MD5 checksums, and exits with non-zero status code `2` to block sync until duplicates are moved to `mppsc/_gemini_backup/can be delete/`.

### US4: One-Click Subject Onboarding & Geo Asset Catalog (Priority: P2)

As an operations lead onboarding Geography (36 books), Science (3 books), and future MPPSC subjects, I want a single idempotent `POST /api/subjects/onboard` endpoint and a verified `runtime/assets/geo/catalog.json` registry so new subjects are scaffolded cleanly without manual folder creation or `server.py` code edits.

**Acceptance Scenarios:**
1. **Given** a valid onboarding payload for `geography` (`subject_id: "geography"`, `display_name`, `expected_book_count: 36`, `geo_asset_ids: ["mp_55_districts", "india_river_basins"]`, `link_global_current_affairs: true`), **When** `POST /api/subjects/onboard` is called, **Then** it creates `work/subjects/geography/{books,current}/`, `paper new nov/runtime/step2/geography/`, `paper new nov/runtime/step3/geography/chapters/`, `paper new nov/runtime/step4/geography/`, initializes `pipeline-state.json` (`step1_accept_toc: PENDING`, `step5_signoff: PENDING`, `auto_signed: False`), initializes `owner_signoff.geography.json`, creates a stub `canonical_topics.geography.json` if absent, and exposes `geography` via `GET /api/subjects`.
2. **Given** `geography` is already onboarded with an existing `canonical_topics.geography.json` and `pipeline-state.json`, **When** `POST /api/subjects/onboard` is called a second time with the same `subject_id`, **Then** the operation succeeds idempotently without overwriting existing canonical topics, books, or sign-off state.
3. **Given** `paper new nov/runtime/assets/geo/catalog.json` contains verified assets (`mp_55_districts` with `status: "verified"`) and planned slots (`india_river_basins` with `status: "planned"`), **When** Step 3/Step 4 or onboarding queries verified geo assets for a subject, **Then** only `status == "verified"` assets are bound for rendering while `planned` assets are reported as unavailable/planned without crashing generation.

### US5: Multi-Layered Non-Limiting Quality Evaluation & Step 5 Owner Scorecard (Priority: P1)

As an editorial reviewer and exam mentor, I want an automated, outcome-based quality evaluator (`step4/quality_evaluator.py` exposed via `POST /api/step4/quality-evaluate`) that grades chapters on storytelling, blind learner transfer, visual-to-fact and monochrome print accuracy, cross-source contradictions, and Step 5 Owner readiness without forcing rigid templates or artificial word caps.

**Acceptance Scenarios:**
1. **Given** a generated chapter HTML/Markdown with narrative prose, citations, and embedded SVGs, **When** `POST /api/step4/quality-evaluate` is called for a `(subject_id, chapter_id)`, **Then** `step4/quality_evaluator.py` executes all five evaluation layers (Storytelling & Narrative Arc Judge, Blind Learner-Transfer Check, Visual-to-Fact & Monochrome Print Audit, Cross-Source Contradiction Guard, and Step 5 Owner Scorecard synthesis) and returns a structured JSON scorecard.
2. **Given** a chapter uses an original narrative metaphor and bespoke non-template SVG layout that accurately teaches the concept and matches all cited facts, **When** evaluated by `step4/quality_evaluator.py`, **Then** the evaluator does NOT penalize it for departing from a fixed template or exceeding an arbitrary word count.
3. **Given** a chapter contains a `U+2013` or `U+2014` dash, an SVG label contradicting a cited milestone year in the prose, or an unresolved numeric contradiction between a static book and a newer Current Affairs source, **When** evaluated, **Then** the evaluator flags exact deterministic defects (dash locations, visual-fact mismatch, contradiction pair with source dates) in the scorecard.
4. **Given** a chapter passes all automated quality checks with a high Step 5 Owner Scorecard score, **When** the evaluation finishes, **Then** `owner_signoff.<subject_id>.json` remains `PENDING` (`auto_signed: False`) so final sign-off strictly requires manual Owner approval.

## Functional Requirements

- **FR-001 (Step 2 Subject Scoping):** All Step 2 evidence synthesis outputs, proposal manifests, and contradiction ledgers must be written under `paper new nov/runtime/step2/<subject_id>/` with legacy unscoped read fallback when the scoped directory is absent.
- **FR-002 (Step 4 Subject Scoping):** All Step 4 rendered books (`book.html`), visual selection states, and print audit logs must be written under `paper new nov/runtime/step4/<subject_id>/` with legacy unscoped read fallback.
- **FR-003 (Slug Validation):** All subject-scoped API endpoints and helpers must validate `subject_id` against `^[a-z0-9_-]+$` and reject invalid or path-traversal inputs with HTTP `400`.
- **FR-004 (Global Current Affairs Bridging):** `build_current_index(subject_id)` must compute the deterministic union of `work/subjects/<subject_id>/current/` (`source_origin: "subject_local"`) and entries in `work/subjects/current_affairs/current/` whose `linked_subjects` contains `subject_id` (`source_origin: "global_ca_bridge"`), with `subject_local` precedence on duplicate slugs.
- **FR-005 (Current Affairs Hash Invalidation):** `build_current_index(subject_id)` must compute a stable `current_sha256` over the merged index so updates to bridged global current affairs invalidate downstream Step 3 chapter freshness non-destructively (`Update Available` badge).
- **FR-006 (Frontend Freshness Endpoint):** `GET /api/system/frontend-freshness` must compare the newest mtime across `paper new nov/frontend/src/**` and `paper new nov/frontend/package.json` against `paper new nov/frontend/dist/index.html` and return `{status, is_stale, src_latest_mtime, dist_latest_mtime, stale_files, rebuild_command}`.
- **FR-007 (Drive Duplicate-Filename Guard):** `scan_duplicate_filenames(drive_tree)` must detect both exact `(parent_id, name)` collisions and browser-suffixed duplicates (`r"^(?P<base>.+?)\s+\(\d+\)(?P<ext>\.[^.]+)?$"`), returning a structured report and blocking sync with exit code `2`.
- **FR-008 (One-Click Subject Onboarding):** `POST /api/subjects/onboard` must idempotently scaffold subject directories, initialize monotonic `pipeline-state.json` and `owner_signoff.<subject_id>.json` (`PENDING`, `auto_signed: False`), create a non-destructive `canonical_topics.<subject_id>.json` stub if absent, and register the subject for `GET /api/subjects`.
- **FR-009 (Geo Asset Catalog Discovery):** `paper new nov/runtime/assets/geo/catalog.json` must serve as the single registry for shared geographic assets, filtering by `subjects` and enforcing `status == "verified"` before Step 3/Step 4 rendering.
- **FR-010 (Storytelling & Narrative Arc Judge):** `step4/quality_evaluator.py` must evaluate narrative clarity, causal flow, active teaching voice, and absence of boilerplate without enforcing rigid prose templates or word-count caps.
- **FR-011 (Blind Learner-Transfer Check):** `step4/quality_evaluator.py` must assess whether MPPSC Prelims and Mains exam prompts can be answered from the chapter alone, surfacing concept gaps where external lookup would be required.
- **FR-012 (Visual-to-Fact & Monochrome Print Audit):** `step4/quality_evaluator.py` must verify SVG XML validity, 1-to-1 alignment between visual labels/years/metrics and chapter text, `.sr-only` + `<figcaption class="svg-story">` accessibility twins, `@media print` safety (no `<script>`, `on*`, `javascript:`), and grayscale/monochrome contrast legibility.
- **FR-013 (Cross-Source Contradiction Guard):** `step4/quality_evaluator.py` must detect and report conflicting figures, dates, or institutional counts across static books and Current Affairs overlays, requiring explicit effective-date attribution rather than silent blending.
- **FR-014 (Step 5 Owner Scorecard & Quality Endpoint):** `POST /api/step4/quality-evaluate` must invoke `step4/quality_evaluator.py`, persist the subject-scoped quality report under `paper new nov/runtime/step4/<subject_id>/`, and produce a Step 5 Owner Scorecard summarizing Factual Accuracy, MPPSC Exam Relevance, Narrative Engagement, Visual Clarity, and Current Affairs Freshness while strictly keeping `auto_signed: False`.
- **FR-015 (Protected Contract Preservation & Modular System Router):** All additions must preserve Port `8089`, `POST /api/step1/independent-research`, and Mak Neon's Step 4 visual curation parameters (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier` on `POST /api/step4/select-visuals`), while isolating new system health routes into a modular router (`paper new nov/step0/routes/routes_system.py`) following Law 5.

## Non-Functional Requirements

- **NFR-001 (Zero Bad Dashes):** 100% of code, specs, configs, and generated reports must contain zero `U+2013` and zero `U+2014` characters, verified programmatically.
- **NFR-002 (Manual Gate Integrity):** Zero code paths may transition `Step 1 accept_toc` or `Step 5 sign-off` to accepted/signed automatically; `auto_signed` must remain `False` in all automated flows.
- **NFR-003 (Backward Compatibility):** Existing `economy`, `polity`, and `modern-history` endpoints, query parameters, and response envelopes must continue working with zero breaking changes.
- **NFR-004 (Performance & Latency):** `GET /api/system/frontend-freshness` must complete in `< 250ms` on local disk; `POST /api/subjects/onboard` must complete in `< 500ms`; deterministic checks in `step4/quality_evaluator.py` must complete in `< 2s` per chapter without requiring paid LLM calls.
- **NFR-005 (Determinism & Idempotency):** `build_current_index()`, `POST /api/subjects/onboard`, and deterministic quality checks must produce identical outputs across repeated runs on unchanged inputs.
- **NFR-006 (Multi-Agent File Ownership Isolation):** New modular routers, specs, planning docs, and test suites must live in cleanly separated files to eliminate merge conflicts across Aniket, Mak Neon, Claude, and Kilo lanes.

## Key Entities & Data Contracts

- **SubjectNamespace:** `{subject_id, display_name, work_dir, step2_dir, step3_chapters_dir, step4_dir, signoff_path, canonical_topics_path}`.
- **CurrentAffairsIndexEntry:** `{slug, title, path, source_origin: "subject_local" | "global_ca_bridge", linked_subjects: string[], content_sha256, effective_date}`.
- **FrontendFreshnessReport:** `{status: "fresh" | "stale" | "missing_dist", is_stale: boolean, src_latest_mtime: string, dist_latest_mtime: string | null, stale_files: string[], rebuild_command: string}`.
- **GeoCatalogAsset:** `{asset_id, title, status: "verified" | "planned", subjects: string[], files: string[], milestones?: array, attribution?: string}`.
- **QualityEvaluationScorecard:** `{subject_id, chapter_id, evaluated_at, auto_signed: false, layers: {storytelling_arc, blind_learner_transfer, visual_fact_print_audit, cross_source_contradictions}, owner_scorecard: {factual_accuracy, exam_relevance, narrative_engagement, visual_clarity, current_affairs_freshness}, defects: array, advisory_only: true}`.
