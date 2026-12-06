# WORK DIVISION: Amendment 001 Implementation
**Branch:** `arena/deepai-master-factory` (pushed to origin)
**Plan:** `.planning/phases/step1-to-step5-e2e-validation-plan.md` (Amendment 001 v2)
**Status:** PROPOSED - awaiting Owner approval to start

---

## CONTEXT FOR BOTH AGENTS

### Repository State
- **HEAD:** `b74c8a70` - Amendment 001 v2 committed and pushed
- **Base:** `cce92e04` (origin was 62 commits behind)
- **Server:** Running at `http://127.0.0.1:8089` (stdlib ThreadingHTTPServer)
- **Python:** `mppsc new nov/step0/.venv/Scripts/python.exe`
- **Frontend:** `mppsc new nov/frontend/` (React + Vite)

### Key Files to Know
| File | Purpose |
|------|---------|
| `mppsc new nov/step0/server.py` | 3,300 lines, 50+ hand-written route handlers, job scheduler |
| `mppsc new nov/step0/free_model_router.py` | Free model routing, `_rank_candidates`, `_is_cooling`, `_scrub` |
| `mppsc new nov/step0/step0_status_store.py` | Per-book validation/testing cache |
| `mppsc new nov/step1/service.py` | Step 1 TOC build/validate/test |
| `mppsc new nov/step5/acceptance_gate.py` | Step 5 fail-closed gate |
| `mppsc new nov/frontend/src/components/ActivityConsole.jsx` | Live AI/pipeline log |
| `mppsc new nov/frontend/src/components/SettingsDrawer.jsx` | Model picker (line 459) |
| `mppsc new nov/frontend/src/views/Step0View.jsx` - `Step5View.jsx` | Step views |

### Critical Constraints (NON-NEGOTIABLE)
- Zero U+2013/U+2014 dashes in all new code
- No paid API calls (free models only)
- No `Task` tool in backend (stdlib only)
- No langchain/langgraph/crewai/guardrails-ai (not installed)
- Owner gates (Step 1 TOC Accept, Step 5 Sign-off) manual only
- Deterministic checks ONLY for gate state; AI = advisory annotation
- All endpoints require `X-Step0-Token` CSRF + Origin/Host match
- `subject` must be slug-sanitized and validated against catalog

---

## WORK DIVISION

### 🔴 FREES-BUFF (Backend Lead) - Waves A + B
**Focus:** Server-side report consolidation, async job API, internal orchestrator, guardrails, Step 5 gate

#### Wave A1: Canonical Report Layout (Priority 1)
- [ ] **Consolidate report paths** in `server.py` and `step0_status_store.py`
  - Write per-subject first: `runtime/stepX/validation_reports/<subject_slug>/latest_stepX_validation.json`
  - Derive flat rollup: `runtime/stepX/latest_stepX_validation.json` (aggregates all subjects)
  - Update ALL existing readers (Step 5 gate, pipeline status, UI reports modal)
- [ ] **Subject slug resolution**: Add `get_subject_slug(book_id)` and `get_subject_display(slug)` helpers
  - Use catalog `relative_path` heuristics (Modern History → `modern-history`)
  - Single canonical slug everywhere; display name only in UI

#### Wave A2: Subject-Scoped Async Validate/Test Endpoints (Priority 1)
- [ ] Add 10 new endpoints in `server.py` (use dispatch table, not 50+ `if self.path ==`):
  ```
  POST /api/step0/validate-subject  {subject_slug, mode, model?, force?}
  POST /api/step0/test-subject      {subject_slug, force?}
  POST /api/step1/validate-subject  {subject_slug, include_ai?, model?, force?}
  POST /api/step1/test-subject      {subject_slug, force?}
  POST /api/step2/validate-subject  {subject_slug, force?}
  POST /api/step2/test-subject      {subject_slug, force?}
  POST /api/step3/validate-subject  {subject_slug, force?}
  POST /api/step3/test-subject      {subject_slug, force?}
  POST /api/step4/validate-subject  {subject_slug, force?}
  POST /api/step4/test-subject      {subject_slug, force?}
  ```
- [ ] **Async pattern**: AI mode → `202 {job_id}`; Deterministic → `200`
- [ ] **Job persistence**: Extend `Store.jobs` or add `validation_jobs` dict with status/polling
- [ ] **Poll endpoint**: `GET /api/stepX/job/<job_id>` → `{status, progress, result}`

#### Wave A3: Pipeline Status Extension + Step 5 Gate (Priority 1)
- [ ] Extend `/api/pipeline/status` with per-subject step-gate state (build on `subjects_summary` at line 1937)
- [ ] Update Step 5 `acceptance_gate.evaluate()` to:
  - Read flat rollup `latest_stepX_*.json`
  - Fail closed if ANY subject's per-subject report is missing or FAILED
  - Verify deterministic PASSED only (AI advisory ignored for gate)

#### Wave B: Internal Orchestrator + Guardrails (Priority 2)
- [ ] Create `mppsc new nov/step0/orchestration.py`:
  - `ValidationOrchestrator` class with `ThreadPoolExecutor(max_workers=3)`
  - Per-provider serialization (reuse `_is_cooling` from router)
  - Staged pipeline: `extract → verify → score`
  - Persisted `runtime/model_perf.json` (model → task_type → latency, error_rate, last_used)
- [ ] **Centralized validators** (call from every step + report prose):
  - `dash_validator(text)` → FAIL on U+2013/U+2014
  - `citation_resolver(citation, subject_slug)` → resolves in `our_data.json`/catalog
  - `secret_scrub(text)` → reuse `_scrub` from router
  - `schema_validator(report, step)` → pinned JSON schema per step, reject unknown fields
- [ ] **AI repair**: max 1 retry, then `FAIL_BLOCKED` (never silent downgrade)
- [ ] Re-run deterministic checks after any AI repair

#### Deliverables for freesbuff
- Modified: `server.py`, `step0_status_store.py`, `free_model_router.py`, `acceptance_gate.py`
- New: `orchestration.py`, `model_perf.json` (runtime)
- Tests: All existing pytest pass + new async job flow tests

---

### 🔵 KILO ANTIGRAVITY (Frontend Lead) - Waves C + D
**Focus:** ValidationTestingPanel, PipelineProgressionBar, model picker reuse, ActivityConsole wiring, E2E tests

#### Wave C1: ValidationTestingPanel Component (Priority 1)
- [ ] Create `frontend/src/components/ValidationTestingPanel.jsx`:
  ```jsx
  // Props: step, subjectSlug, subjectDisplay, status, onRunValidation, onRunTesting, onViewReport, aiModelOptions
  // Shows: status badge (NOT_RUN|RUNNING|PASSED|FAILED|BLOCKED), last run meta, per-book expandable
  // Buttons: "Run Validation" / "Run Testing" (idempotent), "Re-run" (if run), "View Report"
  // AI mode: shows model selector (reuses SettingsDrawer model list)
  ```
- [ ] Integrate into each `StepXView.jsx` (X=0..4) below existing Build button

#### Wave C2: PipelineProgressionBar Component (Priority 1)
- [ ] Create `frontend/src/components/PipelineProgressionBar.jsx`:
  - Reads from `/api/pipeline/status` (extended with per-subject step-gate)
  - Shows: Step 0 ████████░░ 90% [✓ Val] [✓ Test] → Step 1 ████░░░░░░ 40% [✓ Build] [○ Val] [○ Test] [○ Merge] [○ Accept] → Step 2 [LOCKED]...
  - Click step to navigate; disabled steps show tooltip why locked
- [ ] Place at top of main layout (above step views)

#### Wave C3: Model Picker Reuse (Priority 1)
- [ ] **Reuse** `SettingsDrawer.jsx` model list (`/api/ai-review/models` at line 459)
- [ ] Create `ModelPickerModal.jsx` that imports SettingsDrawer's model fetching logic
- [ ] Modal: Auto (recommended) / Specific provider:model dropdown + "Use internal orchestrator" checkbox

#### Wave C4: ActivityConsole Wiring (Priority 2)
- [ ] Extend `ActivityConsole.jsx` to show orchestrator activity:
  - Job started: `🔄 Validation job <job_id> started for Modern History (AI: auto)`
  - Per-book: `📖 Validating book <book_id> with <provider:model>`
  - Complete: `✅ Validation PASSED (26/26) in 12.3s`
- [ ] Poll `GET /api/stepX/job/<id>` during RUNNING state

#### Wave D: E2E Integration Tests (Priority 2)
- [ ] Add pytest test: `test_e2e_modern_history_gates.py`
  - Run deterministic validation/testing for all 6 steps for Modern History
  - Assert per-subject reports exist
  - Assert flat rollup derived correctly
  - Assert Step 5 gate passes
  - Assert `/api/pipeline/status` shows correct per-subject gate states
- [ ] Verify zero-dash compliance: `python tools/nodash.py` on all modified files
- [ ] Run `npm run build` and full pytest suite

#### Deliverables for kilo antigravity
- New: `ValidationTestingPanel.jsx`, `PipelineProgressionBar.jsx`, `ModelPickerModal.jsx`
- Modified: `Step0View.jsx`..`Step5View.jsx`, `ActivityConsole.jsx`, `App.jsx` (layout)
- Tests: `test_e2e_modern_history_gates.py`, frontend build passes

---

## COORDINATION PROTOCOL

### Shared State
- Both agents work on **same branch** `arena/deepai-master-factory`
- Commit frequently with `[kilo antigravity]` or `[freesbuff]` prefix
- Push after each logical chunk
- No force push

### Handoff Points
| From | To | Artifact |
|------|-----|----------|
| freesbuff → kilo antigravity | Wave A1 done | Per-subject report paths working, flat rollup derived |
| freesbuff → kilo antigravity | Wave A2 done | Async endpoints returning 202/200, poll endpoint working |
| freesbuff → kilo antigravity | Wave A3 done | Pipeline status shows per-subject gates, Step 5 gate updated |
| kilo antigravity → freesbuff | Wave C1 done | ValidationTestingPanel integrated in all StepXViews |
| kilo antigravity → freesbuff | Wave C2 done | PipelineProgressionBar shows live gate states |

### Daily Sync
- Check `git log --oneline -10` for other's commits
- Update `.planning/phases/step1-to-step5-e2e-validation-plan.md` with progress checkboxes
- Blockers: Post to board or create `BLOCKER-<id>.md` in `.planning/phases/`

---

## ACCEPTANCE CRITERIA (Shared - Both Must Pass)

- [ ] Per-subject reports exist for all 6 steps for Modern History
- [ ] Flat rollup derived from per-subject and consumed by Step 5 gate
- [ ] `POST /api/stepX/validate-subject` returns `202 {job_id}` for AI mode; poll works
- [ ] `/api/pipeline/status` returns per-subject step-gate state
- [ ] Step 5 gate fails closed when any subject report missing/FAILED
- [ ] ValidationTestingPanel works in all StepXViews with run/rerun/view
- [ ] PipelineProgressionBar shows correct gate states; Step N+1 locked until Step N deterministic PASSED
- [ ] Model picker reuses `/api/ai-review/models` (SettingsDrawer)
- [ ] Internal orchestrator: max 3 concurrent, per-provider serialization, `model_perf.json` persisted
- [ ] Guardrails: JSON schema pinned, dash check FAIL, citation resolves, secret scrubbed, AI repair max 1 retry
- [ ] All tests pass, zero dash violations, `npm run build` succeeds

---

## START CONDITIONS

**WAIT FOR OWNER APPROVAL** before starting implementation.
Amendment status: `PROPOSED` (hard gate).

When Owner approves:
1. freesbuff starts Wave A1
2. kilo antigravity can start Wave C1 (UI components) in parallel once A1 paths defined
3. Coordinate via git commits and board updates

---

*Generated by: kilo desktop avd*
*Branch: arena/deepai-master-factory*
*Pushed: 2026-12-06T09:38:08Z*