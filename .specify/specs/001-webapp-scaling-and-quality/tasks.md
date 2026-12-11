# Task List: Webapp Scaling, Subject Isolation & Non-Limiting Quality Evaluation

**Feature ID:** `001-webapp-scaling-and-quality`
**Methodology:** Spec-Kit + GSD (Get Stuff Done) Wave Execution
**Release Policy:** Strictly local staging in `/working_dir/c_bbb1836a05935674/release_bundle/` until Wave 3 Owner approval.
**Legend:** `[P]` = Parallelizable across independent files/lanes.

## Wave 1: Core Backend, Quality Evaluator & Geo Catalog

**Objective:** Land subject namespace isolation, global Current Affairs `linked_subjects` bridging, one-click subject onboarding, the verified Geo Asset Catalog, and the 5-layer non-limiting quality evaluator while preserving Port `8089`, `/api/step1/independent-research`, Mak Neon's Step 4 params, and manual Owner gates.

- [x] **T1.1 [P]** Create `paper new nov/runtime/assets/geo/catalog.json` registering verified `mp_55_districts` assets (`mp_55_districts.topojson`, `mp_district_lineage_1956_2024.json`) and 4 planned verified geo slots (`india_states_1947_2026`, `india_river_basins`, `mp_physiographic_divisions`, `world_trade_chokepoints`). *(FR-009)*
- [x] **T1.2 [P]** Author `architecture/WEBAPP-QUALITY-AND-SCALING-PLAN.md` and append timestamped decision/delivery entry to `architecture/ARCHITECTURE-LOG.md`. *(Constitution Law 3, Law 7)*
- [ ] **T1.3 [P]** Update `paper new nov/step0/pipeline_state.py` to enforce subject-scoped Step 2 (`runtime/step2/<subject_id>/`) and Step 4 (`runtime/step4/<subject_id>/`) paths with backward-compatible read fallbacks, strict slug validation (`^[a-z0-9_-]+$`), and `build_current_index()` `linked_subjects` global CA bridging with `source_origin` and `current_sha256`. *(FR-001, FR-002, FR-003, FR-004, FR-005)*
- [ ] **T1.4 [P]** Implement `paper new nov/step4/quality_evaluator.py` with all 5 non-limiting outcome layers: Storytelling & Narrative Arc Judge, Blind Learner-Transfer Check, Visual-to-Fact & Monochrome Print Audit, Cross-Source Contradiction Guard, and Step 5 Owner Scorecard (`auto_signed: False`, zero rigid templates/word caps). *(FR-010, FR-011, FR-012, FR-013, FR-014)*
- [ ] **T1.5** Wire `paper new nov/step0/server.py` (Port `8089`) with subject-scoped Step 2/Step 4 handlers, `GET /api/system/frontend-freshness`, `POST /api/subjects/onboard`, and `POST /api/step4/quality-evaluate` while preserving `/api/step1/independent-research`, Mak Neon's Step 4 curation params (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier`), and manual Owner gates. *(FR-001, FR-002, FR-006, FR-008, FR-014, FR-015)*
- [ ] **T1.6** Run Wave 1 verification: `py_compile` on `pipeline_state.py`, `server.py`, `quality_evaluator.py`; `json.load` on `catalog.json`; zero `U+2013`/`U+2014` scan. *(NFR-001, NFR-002)*

## Wave 2: Spec-Kit/GSD Governance, Modular System Health Router & E2E Test Suite

**Objective:** Establish Spec-Kit + GSD governance artifacts, extract modular system health & duplicate-filename safety utilities, and build an automated E2E test suite verifying US1 through US5 without touching live Owner gates.

- [x] **T2.1 [P]** Create `.specify/memory/constitution.md` codifying the 7 non-negotiable engineering and editorial laws. *(Governance)*
- [x] **T2.2 [P]** Create `.specify/specs/001-webapp-scaling-and-quality/spec.md` with US1..US5 Given/When/Then scenarios, `FR-001`..`FR-015`, and `NFR-001`..`NFR-006`. *(Governance)*
- [x] **T2.3 [P]** Create `.specify/specs/001-webapp-scaling-and-quality/plan.md` mapping every FR to file ownership, fallbacks, API contracts, and zero-collision boundaries with Mak Neon, Claude, and Kilo. *(Governance)*
- [x] **T2.4 [P]** Create `.specify/specs/001-webapp-scaling-and-quality/tasks.md` organized by GSD Waves 1..3. *(Governance)*
- [x] **T2.5 [P]** Create `.planning/ROADMAP.md` and `.planning/STATE.md` tracking live Wave 1..3 progress, manifest, verification commands, and Drive release checklist. *(Governance)*
- [ ] **T2.6 [P]** Create modular system health router `paper new nov/step0/routes/routes_system.py` implementing reusable `compute_frontend_freshness()` and `scan_duplicate_filenames()` helpers with clean route dispatch contract. *(FR-006, FR-007, FR-015)*
- [ ] **T2.7** Create E2E and contract test suite `paper new nov/testing/e2e/test_scaling_and_quality_e2e.py` verifying US1 (subject isolation), US2 (`linked_subjects` bridging), US3 (frontend freshness & duplicate-filename guard), US4 (`POST /api/subjects/onboard` & `catalog.json`), US5 (`quality_evaluator.py` & `POST /api/step4/quality-evaluate`), and invariant preservation (Port `8089`, `/api/step1/independent-research`, Mak Neon Step 4 params, `auto_signed: False`). *(US1..US5, NFR-001..NFR-005)*
- [ ] **T2.8** Verify all Wave 2 artifacts exist, compile cleanly, pass `pytest`, and contain zero `U+2013`/`U+2014` characters. *(NFR-001)*

## Wave 3: Full Local Audit & Single-Batch Google Drive Release

**Objective:** Perform a comprehensive local release audit across all Wave 1 and Wave 2 artifacts, confirm zero duplicate Drive targets, and present the release manifest for Owner sign-off before executing a single-batch Google Drive upload.

- [ ] **T3.1** Run full-bundle zero-dash audit across every file in `/working_dir/c_bbb1836a05935674/release_bundle/` (must return `0` `U+2013` and `0` `U+2014`). *(Law 1)*
- [ ] **T3.2** Run full local verification suite: `py_compile` on all `.py` files, JSON schema validation on all `.json` files, and `pytest` on `test_scaling_and_quality_e2e.py` plus existing Step 1/Step 3 unit tests. *(NFR-003, NFR-004)*
- [ ] **T3.3** Confirm Owner gate invariants across all runtime/state artifacts: `Step 1 accept_toc == PENDING`, `Step 5 sign-off == PENDING`, `auto_signed == False`. *(Law 2)*
- [ ] **T3.4** Run `scan_duplicate_filenames` against target Google Drive folders and queue any superseded Drive files for backup into `mppsc/_gemini_backup/can be delete/`. *(Law 7, FR-007)*
- [ ] **T3.5** Update `.planning/STATE.md` and `architecture/ARCHITECTURE-LOG.md` with final local audit results and hold bundle locally until Owner approves single-batch Drive upload. *(Law 7)*
- [ ] **T3.6** Upon explicit Owner approval, execute backup-before-replace single-batch upload to Google Drive and verify remote checksums. *(Law 7)*
