# GSD Roadmap: MPPSC/UPSC Learning Studio Scaling & Quality Release

**Branch:** `arena/deepai-master-factory`
**Local Staging Root:** `/working_dir/c_bbb1836a05935674/release_bundle/`
**Governance Baseline:** `.specify/memory/constitution.md`
**Feature Spec:** `.specify/specs/001-webapp-scaling-and-quality/spec.md`

## Release Goal

Deliver a production-hardened, multi-subject Book Factory release capable of scaling cleanly to Geography (36 books), Science (3 books), and future subjects with full Step 2/Step 4 namespace isolation, cross-subject Current Affairs bridging, automated frontend staleness & Drive duplicate guards, and non-limiting 5-layer quality evaluation, while keeping all Owner gates strictly manual (`PENDING`, `auto_signed: False`) and holding Google Drive upload until Owner batch approval.

## Execution Waves

### Wave 1: Core Backend, Quality Evaluator & Geo Catalog
- **Target Scope:**
  - Verified Geo Asset Catalog (`paper new nov/runtime/assets/geo/catalog.json`)
  - Master Scaling Plan & Architecture Log (`architecture/WEBAPP-QUALITY-AND-SCALING-PLAN.md`, `architecture/ARCHITECTURE-LOG.md`)
  - Subject-scoped Step 2/Step 4 path resolution & `build_current_index()` `linked_subjects` bridging (`paper new nov/step0/pipeline_state.py`)
  - Multi-layered non-limiting quality evaluator (`paper new nov/step4/quality_evaluator.py`)
  - Port `8089` route wiring (`paper new nov/step0/server.py`) for `GET /api/system/frontend-freshness`, `POST /api/subjects/onboard`, and `POST /api/step4/quality-evaluate`
- **Exit Criteria:**
  - All Wave 1 Python files pass `py_compile` and zero-dash checks.
  - Port `8089`, `/api/step1/independent-research`, and Mak Neon's Step 4 params (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier`) remain 100% intact.
  - `Step 1 accept_toc` and `Step 5 sign-off` remain strictly manual (`PENDING`, `auto_signed: False`).

### Wave 2: Spec-Kit/GSD Governance, Modular System Health Router & E2E Test Suite
- **Target Scope:**
  - Spec-Kit artifacts: `.specify/memory/constitution.md`, `.specify/specs/001-webapp-scaling-and-quality/{spec,plan,tasks}.md`
  - GSD tracking artifacts: `.planning/ROADMAP.md`, `.planning/STATE.md`
  - Modular system health & Drive duplicate-filename guard router (`paper new nov/step0/routes/routes_system.py`)
  - Comprehensive E2E & contract test suite (`paper new nov/testing/e2e/test_scaling_and_quality_e2e.py`)
- **Exit Criteria:**
  - All 6 Spec-Kit/GSD files exist, are non-empty, and contain zero `U+2013`/`U+2014` characters.
  - `routes_system.py` passes `py_compile` and unit/E2E checks for `fresh`/`stale`/`missing_dist` and exact/suffix Drive duplicate detection.
  - E2E suite passes 100% against isolated temp workspaces without mutating live Owner gates.

### Wave 3: Full Local Audit & Single-Batch Google Drive Release
- **Target Scope:**
  - End-to-end local verification across the entire `release_bundle/`
  - Pre-sync Drive duplicate scan (`scan_duplicate_filenames`) and backup staging to `mppsc/_gemini_backup/can be delete/`
  - Owner review of final release manifest and single-batch upload approval
- **Exit Criteria:**
  - Zero `U+2013`/`U+2014` across 100% of staged files.
  - Zero test failures across Wave 1 + Wave 2 verification suites.
  - Explicit Owner approval received before any Google Drive write occurs.

## Post-Release Horizon (Next Milestones)

- **Milestone M2 (Full `server.py` Modularization):** Incrementally extract `routes_step5.py` -> `routes_step4.py` -> `routes_step3.py` -> `routes_step2.py` -> `routes_step1.py` -> `routes_step0.py` -> `routes_common.py`, shrinking `paper new nov/step0/server.py` below 350 lines with route-parity smoke tests per PR.
- **Milestone M3 (Geography 36-Book & Science 3-Book Onboarding):** Trigger `POST /api/subjects/onboard` for `geography` and `science`, verify chunked Step 0 indexing, and promote planned geo assets (`india_river_basins`, `mp_physiographic_divisions`, `india_states_1947_2026`, `world_trade_chokepoints`) to `status: "verified"`.
- **Milestone M4 (Frontend Freshness Banner & Owner Scorecard UI):** Surface `GET /api/system/frontend-freshness` amber banner in Studio top bar and render Step 5 Owner Scorecard in the Step 5 sign-off view (Kilo/Frontend lane).

## Key Risks & Mitigations

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| Parallel agent edits colliding in `server.py` | Regressions in Step 1 research or Step 4 visual curation | Strict lane ownership + progressive extraction into `step0/routes/routes_*.py` + E2E contract tests. |
| Drive duplicate files (`server (1).py`) overwriting GitHub | Silent code rollback during sync | Mandatory `scan_duplicate_filenames()` pre-sync gate (exit code `2`) + move superseded copies to `mppsc/_gemini_backup/can be delete/`. |
| Stale `frontend/dist/` served on Port `8089` | False bug reports during QA | `GET /api/system/frontend-freshness` compares `src/` vs. `dist/` mtimes and returns exact rebuild command. |
| Accidental auto-acceptance of Owner gates | Violation of editorial governance | Hardcoded `auto_signed: False` in evaluator/onboarding + E2E assertions verifying `PENDING` state. |
