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

---

# AMENDMENT 001: Subject-Scoped Validation/Testing Dashboard & Internal AI Orchestration
**Author:** kilo desktop avd
**Date:** 2026-12-06
**Status:** PROPOSED (hard gate - no implementation until approved)

## 1. Problem Statement
Current architecture has:
- Single combined validation/testing reports per step (not per-subject)
- No run/rerun UI with AI model selection
- No step-gate progression UI showing validation/testing status before allowing next step
- No internal orchestration for multi-model AI validation with guardrails

## 2. Requirements

### 2.1 Per-Subject Validation/Testing Dashboard (Canonical Report Layout)
**R1:** Single canonical report layout per step, with per-subject directories deriving the flat `latest_stepX_*.json`:
```
runtime/
  step0/
    validation_reports/
      modern-history/
        latest_step0_validation.json        # per-subject
        latest_step0_testing.json           # per-subject
        <book_id>_validation.json
        <book_id>_testing.json
      ancient-history/
        ...
    latest_step0_validation.json            # flat rollup (derived from per-subject)
    latest_step0_testing.json               # flat rollup (derived from per-subject)
  step1/
    validation_reports/
      modern-history/
        latest_step1_validation.json
        latest_step1_testing.json
    latest_step1_validation.json            # flat rollup
    latest_step1_testing.json               # flat rollup
  step2/
    ...
  step3/
    ...
  step4/
    ...
```

**R2:** All readers (Step 5 gate, pipeline status, UI) consume the **flat rollup** files. Writers write per-subject first, then derive flat. Step 5 gate fails closed if any subject's per-subject report is missing or FAILED.

**R3:** Dashboard UI per step per subject showing:
- Current status: `NOT_RUN | RUNNING | PASSED | FAILED | BLOCKED`
- Last run timestamp, duration, pass/fail counts
- Expandable detail view with per-book results
- "Run Validation" / "Run Testing" buttons (idempotent)
- "Re-run" button when already run (deterministic: same params; AI: model selection)

### 2.2 Run/Rerun with AI Model Selection (Reusing Existing)
**R4:** For AI-powered validation/testing, provide model selection via **existing** `/api/ai-review/models` and `SettingsDrawer.jsx`:
- **Auto mode**: `free_model_router` runs internal orchestrator with concurrency cap (2-3), reuses existing `_rank_candidates` and `_is_cooling` for 402/403/404/429 rotation
- **Specific model**: User picks from `free_model_options()` (provider/model/variant)
- **Deterministic fallback**: Always available, no AI cost, no quota limits

**R5:** No external frameworks (langchain, langgraph, crewai, guardrails-ai) - not installed, not in requirements. Implement orchestration internally over `free_model_router` with staged functions, retry, escalation, and persisted `model_perf.json` per task type.

### 2.3 Step-Gate Progression UI
**R6:** Each step view shows a progression panel (extends existing Waves 1-5):
```
Step 0: Extract & Validate
├── Validation: [PASSED ✓] [Re-run] [View Report]
├── Testing:    [PASSED ✓] [Re-run] [View Report]
└── [Proceed to Step 1]  (enabled only when both PASSED)

Step 1: TOC & Accept
├── Build:      [DONE ✓]     [Re-build] [View TOC]
├── Validation: [PENDING]    [Run]      [View Report]
├── Testing:    [PENDING]    [Run]      [View Report]
├── Merge TOC:  [PENDING]    [Run]      [View Merged TOC]
└── [Accept TOC] (Owner gate, enabled when Validation+Testing PASSED)
```

**R7:** Pipeline status API (`/api/pipeline/status`) extended with per-subject step-gate state (no new endpoint):
```json
{
  "subjects": [
    {
      "subject": "Modern History",
      "subject_slug": "modern-history",
      "steps": {
        "step0": {"validation": "PASSED", "testing": "PASSED", "validation_report": "...", "testing_report": "..."},
        "step1": {"build": "DONE", "validation": "NOT_RUN", "testing": "NOT_RUN", "toc_merge": "NOT_RUN", "toc_accepted": false},
        ...
      }
    }
  ]
}
```

### 2.4 Internal AI Orchestration (No Task Tool, No External Deps)
**R8:** Orchestration runs in-process via `ThreadPoolExecutor` (max 2-3 concurrent) with the existing job scheduler pattern:
- `POST /api/stepX/validate-subject` returns `202 {job_id}` for AI mode; `200` for deterministic
- `GET /api/stepX/job/<job_id>` polls status
- Serializes per provider; reuses router cooldown (`_is_cooling`)
- Tracks model health in persisted `runtime/model_perf.json` per task type

**R9:** Guardrails (run on ALL AI outputs before persistence):
- JSON schema validation (pinned schema per report type, reject unknown fields)
- Dash check (U+2013/U+2014 = FAIL)
- Citation verification (cited page/node resolves in `our_data.json`/catalog)
- Secret scrubbing (reuse `_scrub` from `free_model_router.py:150`)
- AI repair: at most one retry, then `FAIL_BLOCKED` (never silent downgrade)
- Re-run deterministic checks after any AI repair

**R10:** Deterministic checks are the ONLY basis for gate state. AI output is advisory annotation attached to the report. "Step N+1 locked until validation+testing PASSED" = deterministic PASSED.

## 3. API Changes (Async Job Pattern)

### 3.1 New Endpoints (All require `X-Step0-Token` CSRF + Origin/Host match; `subject` slug-sanitized and validated against catalog)
```
POST /api/step0/validate-subject     { subject_slug, mode: "deterministic|ai|both", model?, force? } -> 200|202
POST /api/step0/test-subject         { subject_slug, force? }                  -> 200
POST /api/step1/validate-subject     { subject_slug, include_ai?, model?, force? } -> 200|202
POST /api/step1/test-subject         { subject_slug, force? }                  -> 200
POST /api/step2/validate-subject     { subject_slug, force? }                  -> 200|202
POST /api/step2/test-subject         { subject_slug, force? }                  -> 200
POST /api/step3/validate-subject     { subject_slug, force? }                  -> 200|202
POST /api/step3/test-subject         { subject_slug, force? }                  -> 200
POST /api/step4/validate-subject     { subject_slug, force? }                  -> 200|202
POST /api/step4/test-subject         { subject_slug, force? }                  -> 200

GET  /api/stepX/job/<job_id>         -> {status, progress, result}
GET  /api/reports/validation/<step>/<subject_slug>
GET  /api/reports/testing/<step>/<subject_slug>
```

### 3.2 Shared Response Envelope (all 12 endpoints)
```json
{
  "step": "step0",
  "subject_slug": "modern-history",
  "status": "NOT_RUN|RUNNING|PASSED|FAILED|BLOCKED",
  "ok": true,
  "mode": "deterministic|ai|both",
  "model": "provider:model|auto",
  "counts": {"total": 26, "passed": 26, "failed": 0},
  "duration_ms": 1234,
  "report_path": "runtime/step0/validation_reports/modern-history/latest_step0_validation.json",
  "generated_at": "2026-12-06T09:00:00Z"
}
```

### 3.3 `force` Semantics
- Who: Owner only (validated via request origin)
- What: Invalidates per-subject cache for that step, re-runs from scratch
- Constraint: Can never make a downstream gate pass (Step 5 gate re-evaluates fresh)

## 4. Frontend Changes (Reuse Existing)

### 4.1 Step View Component Structure
Each `StepXView.jsx` gets a **ValidationTestingPanel** component:
```jsx
<ValidationTestingPanel
  step="step0"
  subjectSlug="modern-history"
  subjectDisplay="Modern History"
  status={status}  // from /api/pipeline/status
  onRunValidation={...}
  onRunTesting={...}
  onViewReport={...}
  aiModelOptions={modelOptions}  // from /api/ai-review/models (reuse SettingsDrawer)
/>
```

### 4.2 Model Selection Modal
Reuses `SettingsDrawer.jsx`'s model list (line 459):
- Dropdown: Auto (recommended) / Specific provider:model
- Checkbox: "Use internal orchestrator for complex subjects" (not "multi-agent")
- Info tooltip: "Auto runs internal orchestrator with concurrency cap and guardrails"

### 4.3 Pipeline Progression Bar
Top-level component showing all steps with gate status (extends existing):
```
Step 0 ████████░░ 90%  [✓ Val] [✓ Test] → 
Step 1 ████░░░░░░ 40%  [✓ Build] [○ Val] [○ Test] [○ Merge] [○ Accept] → 
Step 2 ░░░░░░░░░░  0%  [LOCKED] ...
```

## 5. Implementation Waves (Amendment - Re-scoped)

### Wave A: Subject-Scoped Reports & Async API (Backend) - READY NOW
1. Consolidate report paths: write per-subject first, derive flat `latest_stepX_*.json`
2. Add subject-scoped async validate/test endpoints returning `202 {job_id}` for AI mode
3. Extend `/api/pipeline/status` with per-subject step-gate state (build on existing `subjects_summary` at server.py:1937-1990)
4. Add canonical slug resolution (display name only in UI)
5. Update Step 5 gate to fail closed on missing/failed per-subject reports

### Wave B: Internal Orchestration & Guardrails - READY AFTER A
1. Add `orchestration.py` (internal, no external deps):
   - Staged validation pipeline (extract -> verify -> score)
   - `ThreadPoolExecutor` with max 3 workers, per-provider serialization
   - Persisted `model_perf.json` (model -> task_type -> latency, error_rate, last_used)
   - Retry with escalation (router's ranked candidates)
2. Centralize dash validator (call from every step + report prose)
3. Citation resolver (verify page/node in `our_data.json`/catalog)
4. Secret scrubbing pass before report write

### Wave C: Frontend Dashboard & Progression UI - READY AFTER A
1. Create `ValidationTestingPanel` component
2. Create `PipelineProgressionBar` component
3. Update each `StepXView.jsx` to use new components
4. Reuse `SettingsDrawer` model picker for modal
5. Wire ActivityConsole to show orchestrator activity (job_id, model, book)

### Wave D: Integration Testing & Polish - READY ONCE A IS IN
1. E2E test: Modern History subject through all step gates (deterministic path)
2. Verify zero-dash compliance across all modified files
3. Load test orchestrator with concurrent per-book AI validation
4. Document model performance metrics in `model_perf.json`

## 6. Constraints & Prohibitions
- Zero U+2013/U+2014 dashes in all new code
- No paid API calls in validation/testing paths (free models only)
- No `Task` tool in backend (stdlib `ThreadingHTTPServer` only)
- No langchain/langgraph/crewai/guardrails-ai (not installed, no requirements file)
- In-process orchestrator only (`ThreadPoolExecutor` + job scheduler)
- Guardrails run on ALL AI outputs before persistence
- Owner gates (Step 1 TOC Accept, Step 5 Sign-off) remain manual only
- Deterministic checks only for gate state; AI = advisory annotation

## 7. Measurable Acceptance Criteria
- [ ] Per-subject reports exist for all 6 steps for Modern History (`runtime/stepX/validation_reports/modern-history/`)
- [ ] Flat rollup `latest_stepX_*.json` derived from per-subject and consumed by Step 5 gate
- [ ] `POST /api/stepX/validate-subject` returns `202 {job_id}` for AI mode; `GET /api/stepX/job/<id>` polls to completion
- [ ] `/api/pipeline/status` returns per-subject step-gate state with correct statuses
- [ ] Step 5 gate fails closed when any subject per-subject report is missing or FAILED
- [ ] Run/Re-run buttons work for both deterministic and AI modes
- [ ] AI model selection modal reuses `/api/ai-review/models` (SettingsDrawer)
- [ ] Internal orchestrator: max 3 concurrent, per-provider serialization, model_perf.json persisted
- [ ] Guardrails: JSON schema pinned, dash check FAIL, citation resolves, secret scrubbed, AI repair max 1 retry
- [ ] Pipeline progression bar shows correct gate states; Step N+1 locked until Step N deterministic PASSED
- [ ] All tests pass, zero dash violations, `npm run build` succeeds

---

*Amendment created by: kilo desktop avd*
*Branch: arena/deepai-master-factory*
*Remote push required before review circulation*