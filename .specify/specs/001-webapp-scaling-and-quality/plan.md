# Technical Implementation Plan: Webapp Scaling, Subject Isolation & Quality Evaluation

**Feature ID:** `001-webapp-scaling-and-quality`
**Branch:** `arena/deepai-master-factory`
**Date:** `2026-12-11`
**Spec Reference:** `.specify/specs/001-webapp-scaling-and-quality/spec.md`
**Constitution Reference:** `.specify/memory/constitution.md`

## Architecture Summary

This plan executes a phased, zero-regression rollout across three GSD Waves without breaking Port `8089`, `POST /api/step1/independent-research`, Mak Neon's Step 4 visual curation contract, or manual Owner gates (`Step 1 accept_toc: PENDING`, `Step 5 sign-off: PENDING`, `auto_signed: False`).

Key design decisions:
1. **Strict Subject-Scoped Paths with Read Fallback:** Step 2 and Step 4 resolvers always write to `paper new nov/runtime/step2/<subject_id>/` and `paper new nov/runtime/step4/<subject_id>/`. Read helpers check the subject-scoped path first and fall back to legacy unscoped files only if the scoped path does not exist yet.
2. **Modular Router Strangler Pattern:** Rather than expanding the 5,579-line `paper new nov/step0/server.py`, new system health and governance routes are implemented in `paper new nov/step0/routes/routes_system.py` and mounted cleanly by the dispatcher, establishing the blueprint for extracting `routes_step0.py`..`routes_step5.py`.
3. **Pure-Python Deterministic Core + Optional Free-Router LLM Hooks:** `paper new nov/step4/quality_evaluator.py` executes deterministic structural, XML/SVG, zero-dash, monochrome print, contradiction, and rubric checks locally with zero external cost, and exposes clean hooks for optional `$0.00` `free_model_router` judge passes when enabled.
4. **Local-First Release Bundle:** Every Wave 1 and Wave 2 deliverable is staged and verified inside `/working_dir/c_bbb1836a05935674/release_bundle/` with zero Google Drive uploads until Wave 3 Owner approval.

## Requirement-to-File Ownership Matrix

| Requirement | Summary | Primary File(s) | Owner Lane | Backward-Compatibility Fallback |
| :--- | :--- | :--- | :--- | :--- |
| **FR-001** | Step 2 subject-scoped runtime outputs | `paper new nov/step0/pipeline_state.py`, `paper new nov/step0/server.py` | Wave 1 (Core Backend) | Reads legacy `runtime/step2/` if `runtime/step2/<subject>/` absent; writes scoped only. |
| **FR-002** | Step 4 subject-scoped `book.html` & visuals | `paper new nov/step0/pipeline_state.py`, `paper new nov/step0/server.py` | Wave 1 (Core Backend) | Reads legacy `runtime/step4/book.html` if scoped missing; writes scoped only. |
| **FR-003** | Strict `subject_id` slug validation | `paper new nov/step0/pipeline_state.py`, `paper new nov/step0/server.py` | Wave 1 (Core Backend) | Maps legacy alias `history` -> `modern-history` where already supported; rejects traversal with HTTP `400`. |
| **FR-004** | `build_current_index()` global `linked_subjects` bridge | `paper new nov/step0/pipeline_state.py` | Wave 1 (Core Backend) | Works cleanly when `work/subjects/current_affairs/current/` is empty or absent (returns local-only index). |
| **FR-005** | Deterministic `current_sha256` invalidation | `paper new nov/step0/pipeline_state.py` | Wave 1 (Core Backend) | Preserves existing JSON keys in `current_index.json`; adds `source_origin` and `linked_subjects` additively. |
| **FR-006** | `GET /api/system/frontend-freshness` | `paper new nov/step0/routes/routes_system.py`, `paper new nov/step0/server.py` | Wave 1 / Wave 2 (System Router) | Returns `status: "missing_dist"` instead of HTTP `500` when `frontend/dist/` has not been built yet. |
| **FR-007** | `scan_duplicate_filenames()` pre-sync guard | `paper new nov/step0/routes/routes_system.py` / `tools/sync_safety.py` | Wave 2 (System Router & QA) | Read-only scanner; never deletes files automatically; directs duplicates to `mppsc/_gemini_backup/can be delete/`. |
| **FR-008** | `POST /api/subjects/onboard` one-click scaffold | `paper new nov/step0/server.py`, `paper new nov/step0/pipeline_state.py` | Wave 1 (Core Backend) | Idempotent; never overwrites existing `canonical_topics.<subject>.json`, `pipeline-state.json`, or `owner_signoff.<subject>.json`. |
| **FR-009** | Verified Geo Asset Catalog | `paper new nov/runtime/assets/geo/catalog.json` | Wave 1 (Architecture / Geo) | Only `status == "verified"` assets bind to Step 3/4; `planned` slots return structured metadata without failing builds. |
| **FR-010** | Storytelling & Narrative Arc Judge | `paper new nov/step4/quality_evaluator.py` | Wave 1 (Quality Evaluator) | Evaluates outcomes (clarity, active voice, arc) without enforcing fixed templates or word caps. |
| **FR-011** | Blind Learner-Transfer Check | `paper new nov/step4/quality_evaluator.py` | Wave 1 (Quality Evaluator) | Deterministic exam-prompt coverage & concept self-containment check with optional LLM judge hook. |
| **FR-012** | Visual-to-Fact & Monochrome Print Audit | `paper new nov/step4/quality_evaluator.py` | Wave 1 (Quality Evaluator) | Validates XML/SVG, `.sr-only` + `<figcaption class="svg-story">`, `@media print`, zero `<script>`/`on*`, grayscale contrast, and prose-label parity. |
| **FR-013** | Cross-Source Contradiction Guard | `paper new nov/step4/quality_evaluator.py` | Wave 1 (Quality Evaluator) | Surfaces conflicting numbers/dates across static vs. CA sources with effective dates; advisory ledger. |
| **FR-014** | `POST /api/step4/quality-evaluate` & Owner Scorecard | `paper new nov/step4/quality_evaluator.py`, `paper new nov/step0/server.py` | Wave 1 (Core Backend + Quality) | Persists scorecard under `runtime/step4/<subject>/`; strictly enforces `auto_signed: False`. |
| **FR-015** | Protected contracts & modular router boundaries | `paper new nov/step0/routes/routes_system.py`, `paper new nov/step0/server.py` | Wave 1 + Wave 2 | Preserves Port `8089`, `/api/step1/independent-research`, and Mak Neon Step 4 params verbatim. |

## API Contracts

### 1. `GET /api/system/frontend-freshness`
- **Response (`200 OK`):**
  ```json
  {
    "ok": true,
    "status": "fresh",
    "is_stale": false,
    "src_latest_mtime": "2026-12-11T14:20:00Z",
    "dist_latest_mtime": "2026-12-11T14:22:10Z",
    "stale_files": [],
    "rebuild_command": "cd 'paper new nov/frontend' && npm run build"
  }
  ```
- **Statuses:** `"fresh"` (`is_stale: false`), `"stale"` (`is_stale: true`), `"missing_dist"` (`is_stale: true`).

### 2. `POST /api/subjects/onboard`
- **Request:**
  ```json
  {
    "subject_id": "geography",
    "display_name": "Geography (India, World & MP)",
    "expected_book_count": 36,
    "geo_asset_ids": ["mp_55_districts", "india_river_basins"],
    "link_global_current_affairs": true
  }
  ```
- **Response (`200 OK`):**
  ```json
  {
    "ok": true,
    "subject_id": "geography",
    "created_paths": [],
    "existing_paths": [],
    "gates": {
      "step1_accept_toc": "PENDING",
      "step5_signoff": "PENDING",
      "auto_signed": false
    },
    "verified_geo_assets": ["mp_55_districts"],
    "planned_geo_assets": ["india_river_basins"]
  }
  ```
- **Errors:** `400 Bad Request` on invalid `subject_id` slug.

### 3. `POST /api/step4/quality-evaluate`
- **Request:**
  ```json
  {
    "subject": "economy",
    "chapter_id": "ch_01",
    "chapter_html": "<article>...</article>",
    "evidence_context": {},
    "current_affairs_context": {}
  }
  ```
- **Response (`200 OK`):**
  ```json
  {
    "ok": true,
    "subject_id": "economy",
    "chapter_id": "ch_01",
    "auto_signed": false,
    "owner_gate_status": "PENDING",
    "advisory_only": true,
    "layers": {
      "storytelling_arc": {"score": 0, "notes": []},
      "blind_learner_transfer": {"score": 0, "gaps": []},
      "visual_fact_print_audit": {"passed": true, "defects": []},
      "cross_source_contradictions": {"count": 0, "conflicts": []}
    },
    "owner_scorecard": {
      "factual_accuracy": 0,
      "exam_relevance": 0,
      "narrative_engagement": 0,
      "visual_clarity": 0,
      "current_affairs_freshness": 0
    },
    "forbidden_dashes_found": 0
  }
  ```

### 4. Protected Existing Endpoints (Zero-Regression Guarantees)
- **Port `8089`:** Default `HTTPServer`/`ThreadingHTTPServer` binding unchanged.
- **`POST /api/step1/independent-research` (and `/api/step1/research`):** Request/response contract and `step1/independent_research.py` integration preserved intact.
- **`POST /api/step4/select-visuals`:** Mak Neon's curation actions (`pick`, `keep`, `revise`, `approve_ai_proposal`, `edit_spec`, `reideate`) and payload parameters (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier`) preserved verbatim.

## Zero-Collision Multi-Agent Boundaries

To prevent merge collisions and duplicate Drive files across parallel team lanes:

| Team / Agent Lane | Owned Surface | Strict Do-Not-Touch Boundary |
| :--- | :--- | :--- |
| **Aniket (Architecture & Core Backend)** | `paper new nov/step0/server.py`, `paper new nov/step0/pipeline_state.py`, `paper new nov/step4/quality_evaluator.py`, `paper new nov/runtime/assets/geo/catalog.json`, `architecture/WEBAPP-QUALITY-AND-SCALING-PLAN.md`, `architecture/ARCHITECTURE-LOG.md` | Do not modify Mak Neon's `step3/writer.py`, `step4/step_critic.py`, or `ca_04` SVG prototypes. |
| **Spec-Kit & GSD Architect (Wave 2)** | `.specify/memory/constitution.md`, `.specify/specs/001-webapp-scaling-and-quality/{spec,plan,tasks}.md`, `.planning/{ROADMAP,STATE}.md` | Do not modify Wave 1 core backend files, `catalog.json`, or `architecture/*.md`. |
| **System Router & QA Subagent (Wave 2)** | `paper new nov/step0/routes/routes_system.py`, `paper new nov/testing/e2e/test_scaling_and_quality_e2e.py` | Do not edit `step3/writer.py`, `Step1View.jsx`, or Owner gate state files. |
| **Mak Neon (Visuals & Depth)** | `paper new nov/step3/writer.py`, `paper new nov/step4/step_critic.py`, `paper new nov/step4/visual_options.py`, `paper new nov/runtime/assets/geo/mp_*`, `ca_01`..`ca_06` | Preserved intact; `server.py` honors all Step 4 curation params (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier`). |
| **Claude (Step 1/2 Content & Reviews)** | Independent reviews, syllabus/content verification, and non-overlapping Step 1/2 helpers | Coordinated via `architecture/ARCHITECTURE-LOG.md` and `.planning/STATE.md`. |
| **Kilo (Frontend / Webapp & Testing Harness)** | `paper new nov/frontend/src/views/LineageView.jsx`, `paper new nov/testing/run_all_suites.py`, `webapp/` Next.js proxy (`8089`), `paper new nov/frontend/dist/` rebuilds | Coordinated via `GET /api/system/frontend-freshness` and `testing/reports/BUGS-AND-FIXES.md`. |

## Verification Strategy

1. **Syntax & Import Check:** `python3 -m py_compile` on all modified and new Python modules (`pipeline_state.py`, `server.py`, `quality_evaluator.py`, `routes_system.py`).
2. **Zero-Dash Scan:** Python codepoint audit confirming `0` occurrences of `U+2013` and `U+2014` across the entire `release_bundle/`.
3. **JSON Schema Validation:** `json.load` validation on `runtime/assets/geo/catalog.json` and generated test outputs.
4. **Automated E2E & Contract Suite:** Run `pytest` on `testing/e2e/test_scaling_and_quality_e2e.py` covering US1 through US5, protected route parity, and manual Owner gate invariants (`auto_signed: False`).
5. **Pre-Sync Duplicate Guard:** Execute `scan_duplicate_filenames` against target Drive manifest before any Wave 3 upload.
