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

# AMENDMENT 001: Subject-Scoped Validation/Testing Dashboard & AI Model Orchestration
**Author:** kilo desktop avd
**Date:** 2026-12-06
**Status:** PROPOSED

## 1. Problem Statement
Current architecture has:
- Single combined validation/testing reports per step (not per-subject)
- No run/rerun UI with AI model selection
- No step-gate progression UI showing validation/testing status before allowing next step
- No integration framework for multi-agent AI orchestration (langchain/langgraph/crewAI/guardrails)

## 2. Requirements

### 2.1 Per-Subject Validation/Testing Dashboard
**R1:** Separate validation and testing reports per subject (not combined across all subjects)
- `runtime/step0/validation_reports/<subject>/latest_step0_validation.json`
- `runtime/step0/validation_reports/<subject>/latest_step0_testing.json`
- `runtime/step1/validation_reports/<subject>/latest_step1_validation.json`
- etc.

**R2:** Dashboard UI per step per subject showing:
- Current status: NOT_RUN | RUNNING | PASSED | FAILED | BLOCKED
- Last run timestamp, duration, pass/fail counts
- Expandable detail view with per-book results
- "Run Validation" / "Run Testing" buttons (idempotent)
- "Re-run" button when already run (deterministic: same params; AI: model selection)

### 2.2 Run/Rerun with AI Model Selection
**R3:** For AI-powered validation/testing, provide model selection:
- **Auto mode**: `free_model_router` deploys subagents from available free models (rotates on 402/403/404, retries on 429/empty)
- **Specific model**: User picks from `free_model_options()` (provider/model/variant)
- **Multi-agent orchestration**: When task complexity requires, auto-spawn langchain/langgraph/crewAI pipelines with:
  - Guardrails for output validation (JSON schema, dash checks, citation presence)
  - Retry with escalation (cheaper model -> more capable model)
  - Parallel subagent execution for independent books

**R4:** Deterministic validation/testing always available as fallback (no AI cost, no quota limits)

### 2.3 Step-Gate Progression UI
**R5:** Each step view shows a progression panel:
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

**R6:** Pipeline status API (`/api/pipeline/status`) returns per-subject step-gate state:
```json
{
  "subjects": [
    {
      "subject": "Modern History",
      "steps": {
        "step0": {"validation": "PASSED", "testing": "PASSED", "validation_report": "...", "testing_report": "..."},
        "step1": {"build": "DONE", "validation": "NOT_RUN", "testing": "NOT_RUN", "toc_merge": "NOT_RUN", "toc_accepted": false},
        ...
      }
    }
  ]
}
```

### 2.4 Multi-Agent AI Orchestration Framework
**R7:** When AI validation/testing is selected, support these orchestration patterns:

| Pattern | Use Case | Implementation |
|---------|----------|----------------|
| Single Agent | Simple book-level check | `free_model_router.route_free_check()` |
| Parallel Subagents | Multiple books in subject | `Task` tool with `background=true` per book |
| LangGraph Pipeline | Multi-stage (extract -> verify -> score) | `langgraph.StateGraph` with checkpointer |
| CrewAI | Role-based (extractor, verifier, scorer) | `crewai.Crew` with agents/tasks |
| Guardrails | Output validation (schema, dashes, citations) | `guardrails-ai` or custom validators |

**R8:** Free model router enhancements:
- Track model performance per task type (validation vs testing vs extraction)
- Auto-fallback chain: `gemma2:9b` -> `llama3.1:8b` -> `qwen2.5:7b` -> `phi3:mini`
- Cost/latency logging per model per subject
- Subagent spawning via `Task` tool (not direct API calls)

## 3. API Changes

### 3.1 New Endpoints
```
POST /api/step0/validate-subject     { subject, mode: "deterministic|ai|both", model?, force? }
POST /api/step0/test-subject         { subject, force? }
POST /api/step1/validate-subject     { subject, include_ai?, model?, force? }
POST /api/step1/test-subject         { subject, force? }
POST /api/step2/validate-subject     { subject, force? }
POST /api/step2/test-subject         { subject, force? }
POST /api/step3/validate-subject     { subject, force? }
POST /api/step3/test-subject         { subject, force? }
POST /api/step4/validate-subject     { subject, force? }
POST /api/step4/test-subject         { subject, force? }

GET  /api/reports/validation/<step>/<subject>
GET  /api/reports/testing/<step>/<subject>
GET  /api/pipeline/status-subject    { subject? }  -- returns step-gate state per subject
```

### 3.2 Report Storage Structure
```
runtime/
  step0/
    validation_reports/
      modern-history/
        latest_step0_validation.json
        latest_step0_testing.json
        <book_id>_validation.json
        <book_id>_testing.json
      ancient-history/
        ...
  step1/
    validation_reports/
      modern-history/
        latest_step1_validation.json
        latest_step1_testing.json
    consolidated_tocs/
      modern-history_308.json
  ...
```

## 4. Frontend Changes

### 4.1 Step View Component Structure
Each `StepXView.jsx` gets a **ValidationTestingPanel** component:
```jsx
<ValidationTestingPanel
  step="step0"
  subject="Modern History"
  status={status}  // from /api/pipeline/status-subject
  onRunValidation={...}
  onRunTesting={...}
  onViewReport={...}
  aiModelOptions={modelOptions}  // from /api/ai-review/models
/>
```

### 4.2 Model Selection Modal
When AI mode selected:
- Dropdown: Auto (recommended) / Specific provider:model
- Checkbox: "Use multi-agent orchestration for complex subjects"
- Info tooltip: "Auto deploys subagents from free model pool with guardrails"

### 4.3 Pipeline Progression Bar
Top-level component showing all steps with gate status:
```
Step 0 ████████░░ 90%  [✓ Val] [✓ Test] → 
Step 1 ████░░░░░░ 40%  [✓ Build] [○ Val] [○ Test] [○ Merge] [○ Accept] → 
Step 2 ░░░░░░░░░░  0%  [LOCKED] ...
```

## 5. Implementation Waves (Amendment)

### Wave A: Subject-Scoped Reports & API (Backend)
1. Modify `step0/server.py` validation/testing endpoints to accept `subject` parameter
2. Create subject-scoped report directories and persistence
3. Add `/api/pipeline/status-subject` endpoint
4. Update `free_model_router.py` with subagent orchestration helpers

### Wave B: Multi-Agent Orchestration Layer
1. Add `orchestration/` module with:
   - `langgraph_pipeline.py` - StateGraph for validation/testing workflows
   - `crewai_agents.py` - Role-based agent definitions
   - `guardrails.py` - Output validators (JSON schema, dash check, citation check)
2. Integrate with `free_model_router` for model selection/fallback
3. Add `Task` tool subagent spawning for parallel book processing

### Wave C: Frontend Dashboard & Progression UI
1. Create `ValidationTestingPanel` component
2. Create `PipelineProgressionBar` component
3. Update each `StepXView.jsx` to use new components
4. Add model selection modal
5. Wire ActivityConsole to show subagent activity

### Wave D: Integration Testing & Polish
1. E2E test: Modern History subject through all step gates
2. Verify zero-dash compliance
3. Load test with parallel subagents
4. Document model performance metrics

## 6. Constraints & Prohibitions
- Zero U+2013/U+2014 dashes in all new code
- No paid API calls in validation/testing paths (free models only)
- Subagents must use `Task` tool with `background=true` for parallelism
- Guardrails must run on ALL AI outputs before persistence
- Owner gates (Step 1 TOC Accept, Step 5 Sign-off) remain manual only

## 7. Acceptance Criteria
- [ ] Per-subject validation/testing reports generated and accessible
- [ ] Run/Re-run buttons work for both deterministic and AI modes
- [ ] AI model selection modal appears when AI mode chosen
- [ ] Auto mode deploys parallel subagents for multi-book subjects
- [ ] Guardrails validate all AI outputs (schema, dashes, citations)
- [ ] Pipeline progression bar shows correct gate states
- [ ] Step N+1 locked until Step N validation+testing PASSED
- [ ] All tests pass, zero dash violations, `npm run build` succeeds

---

*Amendment created by: kilo desktop avd*
*Branch: arena/deepai-master-factory*