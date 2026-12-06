# SUBAGENT TASK PROMPT: kilo antigravity (Frontend - Waves C+D)

## Mission
Implement Amendment 001 Waves C + D on branch `arena/deepai-master-factory`

## Context Files (READ FIRST)
1. `.planning/phases/step1-to-step5-e2e-validation-plan.md` - Amendment 001 v2 (full spec)
2. `WORK_DIVISION.md` - Your detailed task list (Waves C1-C4, D)
3. `mppsc new nov/frontend/src/views/Step0View.jsx` - `Step5View.jsx` (6 views)
4. `mppsc new nov/frontend/src/components/ActivityConsole.jsx` - Live AI/pipeline log
5. `mppsc new nov/frontend/src/components/SettingsDrawer.jsx` - Model picker (line 459)
5. `mppsc new nov/frontend/src/App.jsx` - Main layout
6. `mppsc new nov/frontend/package.json` - Dependencies

## Constraints (NON-NEGOTIABLE)
- Zero U+2013/U+2014 dashes
- Reuse existing components where possible
- React + Vite, no new dependencies without approval
- Commit with `[kilo antigravity]` prefix

## Wave C1: ValidationTestingPanel Component
**Goal:** Reusable panel for each StepXView

**Create:** `frontend/src/components/ValidationTestingPanel.jsx`
```jsx
// Props:
//   step: "step0" | "step1" | "step2" | "step3" | "step4"
//   subjectSlug: "modern-history"
//   subjectDisplay: "Modern History"
//   status: { validation: "PASSED", testing: "PASSED", validation_report: "...", testing_report: "..." }
//   onRunValidation: (step, subjectSlug, mode, model) => void
//   onRunTesting: (step, subjectSlug) => void
//   onViewReport: (step, subjectSlug, type) => void
//   aiModelOptions: [{provider, model, variant}, ...]  // from /api/ai-review/models

// UI:
//   Status badge: NOT_RUN | RUNNING | PASSED | FAILED | BLOCKED
//   Last run: timestamp, duration, pass/fail counts
//   Expandable per-book detail (from report)
//   Buttons: "Run Validation" / "Run Testing" (idempotent)
//   "Re-run" if already run
//   "View Report" link
//   AI mode toggle: shows ModelPickerModal
```

**Integrate into each `StepXView.jsx`** below existing Build button

## Wave C2: PipelineProgressionBar Component
**Goal:** Top-level progression bar showing all step gates

**Create:** `frontend/src/components/PipelineProgressionBar.jsx`
```jsx
// Reads from /api/pipeline/status (extended with per-subject step-gate)
// Shows:
//   Step 0 ████████░░ 90%  [✓ Val] [✓ Test] →
//   Step 1 ████░░░░░░ 40%  [✓ Build] [○ Val] [○ Test] [○ Merge] [○ Accept] →
//   Step 2 ░░░░░░░░░░  0%  [LOCKED] ...
// Click step to navigate
// Disabled steps show tooltip: "Waiting for Step 0 Validation+Testing PASSED"
```

**Place in `App.jsx`** above step views, spans full width

## Wave C3: ModelPickerModal (Reuse SettingsDrawer)
**Goal:** Reuse existing model list from `/api/ai-review/models`

**Create:** `frontend/src/components/ModelPickerModal.jsx`
```jsx
// Imports model fetching from SettingsDrawer.jsx (line 459)
// Modal UI:
//   Dropdown: "Auto (recommended)" / Specific "provider:model"
//   Checkbox: "Use internal orchestrator for complex subjects"
//   Tooltip: "Auto runs internal orchestrator with concurrency cap and guardrails"
//   OK / Cancel
// Returns: {mode: "auto" | "specific", model?: "provider:model", useOrchestrator: boolean}
```

**Integrate into ValidationTestingPanel** when AI mode selected

## Wave C4: ActivityConsole Wiring
**Goal:** Show orchestrator activity in live console

**Extend `ActivityConsole.jsx`:**
- Poll `GET /api/stepX/job/<job_id>` during RUNNING state
- Display:
  - `🔄 Validation job <job_id> started for Modern History (AI: auto)`
  - `📖 Validating book <book_id> with <provider:model>`
  - `✅ Validation PASSED (26/26) in 12.3s`
  - `⚠️ Guardrail: dash check FAILED on book <book_id>`
  - `🔁 AI repair attempt 1/1 for book <book_id>`

## Wave D: E2E Integration Tests
**Goal:** Full Modern History deterministic path test

**Create:** `mppsc new nov/test_e2e_modern_history_gates.py`
```python
# 1. Run deterministic validation/testing for all 6 steps for Modern History
# 2. Assert per-subject reports exist in runtime/stepX/validation_reports/modern-history/
# 3. Assert flat rollup derived correctly in runtime/stepX/latest_stepX_*.json
# 4. Assert Step 5 gate passes
# 5. Assert /api/pipeline/status shows correct per-subject gate states
```

**Verify:**
- Zero-dash: `python tools/nodash.py` on all modified frontend files
- `npm run build` succeeds
- Full pytest suite passes

---

## Deliverables
- New: `ValidationTestingPanel.jsx`, `PipelineProgressionBar.jsx`, `ModelPickerModal.jsx`
- Modified: `Step0View.jsx`..`Step5View.jsx`, `ActivityConsole.jsx`, `App.jsx`
- New: `test_e2e_modern_history_gates.py`
- All tests pass, zero dash violations, `npm run build` succeeds

## Commit Format
```
[kilo antigravity] Wave C1: ValidationTestingPanel component + integration
[kilo antigravity] Wave C2: PipelineProgressionBar component
[kilo antigravity] Wave C3: ModelPickerModal (reuses SettingsDrawer)
[kilo antigravity] Wave C4: ActivityConsole orchestrator wiring
[kilo antigravity] Wave D: E2E Modern History gates test
```

## Coordination
- Can start Wave C1 in parallel with freesbuff Wave A1 (once paths defined)
- Push after each wave
- Update plan file with progress checkboxes
- Handoff to freesbuff when UI needs backend endpoints

---

## READY TO START WHEN:
1. Owner approves Amendment 001 (currently PROPOSED)
2. freesbuff has defined per-subject report paths (Wave A1) - for C1 integration
3. freesbuff has async endpoints working (Wave A2) - for C1 button wiring