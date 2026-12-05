# GSD Plan: End-to-End Subject-Scoped Validation, Testing, Reports, and Visual Pipeline (Steps 0 to 5)

## Goal
Enable an independent AI (and the Owner) to take a single book or a complete subject (e.g. Modern History) from Step 0 through Step 5 to final illustrated HTML/PDF notes with real validation, automated testing, live AI activity visibility, and inspectable per-step reports in the UI.

## Current Baseline (Already Fixed in This Session)
- `mppsc new nov/secrets.enc`: Sealed with all 8 provider keys and 3 security question slots (`q1`..`q3`).
- `mppsc new nov/frontend/src/components/ActivityConsole.jsx` + `App.jsx`: Live scrollable AI & Pipeline Activity console visible across Steps 0 to 5, polling `/api/logs/recent`.
- `mppsc new nov/step0/free_model_router.py`: Logs every attempted `provider/model` (`ai_model_trying`, `ai_model_ok`, `ai_model_fail`) and tries up to 3 candidates in Auto mode.
- `mppsc new nov/step0/server.py`: `step0_done` now unlocks Step 1 as soon as any subject achieves `>=90%` MD + Validated + Tested (`accepted_subjects`), and Step 1 build/merge log live events.

## Wave 1: Step 1 Real Validation, Testing, and Gap/Coverage Report
1. **Backend (`mppsc new nov/step1/` + `mppsc new nov/step0/server.py`):**
   - Add `POST /api/step1/validate` (deterministic + optional AI TOC/node/gap verification: verifies every ready book in the target subject has parsed TOC nodes, non-empty claims, zero duplicate node IDs, zero unresolved P0 blockers, and valid coverage JSON). Persist report to `runtime/step1/latest_step1_validation.json`.
   - Add `POST /api/step1/test` (runs Step 1 unit/integration checks or schema/hash integrity tests, persists to `runtime/step1/latest_step1_testing.json`).
   - Emit `log_event(RUNTIME, 'step1_validation', ...)` and `log_event(RUNTIME, 'step1_testing', ...)` so ActivityConsole shows live Step 1 progress.
2. **Frontend (`mppsc new nov/frontend/src/views/Step1View.jsx`):**
   - Add `Validate Step 1` and `Test Step 1` buttons next to `Build Step 1`.
   - Replace static-only `C1_ITEMS` checkboxes with automated validation/testing status badges plus an inspectable **Step 1 TOC & Coverage Report** card.

## Wave 2: Step 2 Subject-Scoped Build, Automated Validation, Testing, and Conflict Report
1. **Backend (`mppsc new nov/step2/` + `mppsc new nov/step0/server.py`):**
   - Scope Step 2 `build`, `run-build`, `ai-place`, and `apply-ai` by `subject` or `book_id` so one subject can complete without requiring the whole catalog.
   - Add `POST /api/step2/validate` (checks `our_data.json` schema, source-page citations, zero unplaced critical nodes, zero unresolved conflicts) and `POST /api/step2/test`. Persist to `runtime/step2/latest_step2_validation.json` and `latest_step2_testing.json`.
   - Update `step2_done` in `/api/pipeline/status` to require `s2_ready` AND Step 2 validation/testing pass.
2. **Frontend (`mppsc new nov/frontend/src/views/Step2View.jsx`):**
   - Wire `ctx.setAiStatus` during `ai-place` and `run-build` so ActivityConsole auto-opens.
   - Add `Validate Step 2` and `Test Step 2` buttons and showcase a **Step 2 Evidence Placement & Conflict Report** card.

## Wave 3: Step 3 AI Teaching Synthesis, Visual Blueprints, Non-Author Critique, and Checkers
1. **Backend (`mppsc new nov/step3/` + `mppsc new nov/step0/server.py`):**
   - Upgrade `/api/step3/generate` to support AI-assisted teaching synthesis via `free_model_router.route_free_completion` (with `ctx`/ActivityConsole logging every chapter and model used) plus deterministic fallback, producing rich teaching HTML (no banned `phase-trigger`/`phase-mech` classes, zero U+2013/U+2014 dashes), separate `.exam_companion.html`, and structured SVG/visual blueprints.
   - Add `POST /api/step3/critique` (independent non-author AI critique via a different model/provider from generation, checking omissions, factual grounding, and transfer clarity) and persist `runtime/step3/critique_<chapter>.json`.
   - Ensure `/api/step3/check` runs all deterministic + dash + link + blueprint + non-author critique checks and persists `checker_results.json`.
2. **Frontend (`mppsc new nov/frontend/src/views/Step3View.jsx`):**
   - Wire `ctx.setAiStatus` for `generate`, `check`, and `critique`.
   - Showcase **Step 3 Chapter Checkers & Non-Author Critique Report** in the UI.

## Wave 4: Step 4 Per-Subject Assembly, Automated SVG/Visual Generation, and Print/PDF Proof
1. **Backend (`mppsc new nov/step4/` + `mppsc new nov/step0/server.py`):**
   - Scope Step 4 outputs by `subject` / `book_id` (e.g. `runtime/step4/<subject_slug>/book.html` and `book_proof.pdf`, while maintaining compatibility symlink/copy for `runtime/step4/book.html` if needed).
   - Auto-render Step 3 SVG blueprints into clean inline SVGs with text equivalents, run monochrome/print CSS checks, and generate `book_proof.pdf` with page-count and layout verification.
   - Add `POST /api/step4/validate` and `POST /api/step4/test` (SVG XML validity, zero broken links, zero U+2013/U+2014 dashes, PDF non-empty & page count > 0).
2. **Frontend (`mppsc new nov/frontend/src/views/Step4View.jsx`):**
   - Wire `ctx.setAiStatus` for `assemble`, `pdf-proof`, and `validate`.
   - Showcase **Step 4 Visual & Print/PDF Proof Report** in the UI.

## Wave 5: Step 5 Fail-Closed Release Gate & End-to-End Regression Test
1. **Backend (`mppsc new nov/step5/` + `mppsc new nov/step0/server.py`):**
   - Update `acceptance_gate.evaluate` to verify Step 0..4 validation + testing reports (`>=90%` / pass), SHA-256 manifest hashes, non-author critique completion, and Owner sign-off.
2. **Verification:**
   - Add an end-to-end pytest suite covering Step 0 -> Step 1 -> Step 2 -> Step 3 -> Step 4 -> Step 5 gates on a single subject.
   - Run `npm run build` and full `pytest` suite after all edits; verify zero U+2013/U+2014 dashes in all modified files.
