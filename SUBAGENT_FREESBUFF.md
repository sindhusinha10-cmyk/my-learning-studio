# SUBAGENT TASK PROMPT: freesbuff (Backend - Waves A+B)

## Mission
Implement Amendment 001 Waves A + B on branch `arena/deepai-master-factory`

## Context Files (READ FIRST)
1. `.planning/phases/step1-to-step5-e2e-validation-plan.md` - Amendment 001 v2 (full spec)
2. `WORK_DIVISION.md` - Your detailed task list (Waves A1-A3, B)
3. `mppsc new nov/step0/server.py` - 3300 lines, main server
4. `mppsc new nov/step0/free_model_router.py` - Router with `_rank_candidates`, `_is_cooling`, `_scrub`
5. `mppsc new nov/step0/step0_status_store.py` - Per-book validation cache
6. `mppsc new nov/step1/service.py` - Step 1 validate/test
7. `mppsc new nov/step5/acceptance_gate.py` - Step 5 gate

## Constraints (NON-NEGOTIABLE)
- Zero U+2013/U+2014 dashes
- No Task tool / langchain / langgraph / crewai / guardrails-ai in backend
- Deterministic ONLY for gate state; AI = advisory annotation
- All endpoints: `X-Step0-Token` CSRF + Origin/Host match
- `subject` slug-sanitized + validated against catalog
- Python: `mppsc new nov/step0/.venv/Scripts/python.exe`

## Wave A1: Canonical Report Layout
**Goal:** Consolidate report paths - per-subject first, flat rollup derived

**Tasks:**
1. Add `get_subject_slug(book_id)` and `get_subject_display(slug)` helpers in `server.py`
2. Modify validation/testing writers in `server.py` (lines 1923, 2441, 2583, 2721, 2742, 2851, 2873) to:
   - Write per-subject: `runtime/stepX/validation_reports/<slug>/latest_stepX_validation.json`
   - Derive flat: `runtime/stepX/latest_stepX_validation.json` (aggregate all subjects)
3. Update ALL readers: Step 5 gate, pipeline status, reports modal

**Test:** `python -m pytest step0/test_book_index_and_validation.py::ValidationRunnerTests::test_run_modern_validation_writes_reports -xvs`

## Wave A2: Subject-Scoped Async Endpoints
**Goal:** 10 new endpoints with async job pattern

**Endpoints to add in `server.py` (use dispatch table at top of do_POST):**
```
POST /api/step0/validate-subject  {subject_slug, mode, model?, force?} -> 200|202
POST /api/step0/test-subject      {subject_slug, force?} -> 200
POST /api/step1/validate-subject  {subject_slug, include_ai?, model?, force?} -> 200|202
POST /api/step1/test-subject      {subject_slug, force?} -> 200
POST /api/step2/validate-subject  {subject_slug, force?} -> 200|202
POST /api/step2/test-subject      {subject_slug, force?} -> 200
POST /api/step3/validate-subject  {subject_slug, force?} -> 200|202
POST /api/step3/test-subject      {subject_slug, force?} -> 200
POST /api/step4/validate-subject  {subject_slug, force?} -> 200|202
POST /api/step4/test-subject      {subject_slug, force?} -> 200
GET  /api/stepX/job/<job_id>      -> {status, progress, result}
```

**Implementation:**
- Add `validation_jobs` dict to `Store` class (like `jobs` at line 482)
- AI mode: create job, return `202 {job_id}`, process in background thread
- Deterministic: run inline, return `200`
- Reuse existing `log_event` for ActivityConsole

**Test:** Manual curl each endpoint with Modern History subject

## Wave A3: Pipeline Status + Step 5 Gate
**Goal:** Extend `/api/pipeline/status` with per-subject step-gate state; update Step 5 gate

**Tasks:**
1. In `server.py` `/api/pipeline/status` (line 1937), extend `subjects_summary` with step-gate state per subject
2. In `acceptance_gate.py` `evaluate()`:
   - Read flat rollup `latest_stepX_*.json`
   - Fail closed if ANY subject's per-subject report missing or FAILED
   - Deterministic PASSED only for gate (AI advisory ignored)

**Test:** Run Modern History through all steps, verify gate behavior

## Wave B: Internal Orchestrator + Guardrails
**Goal:** `orchestration.py` with ThreadPoolExecutor, validators, model_perf.json

**Create `mppsc new nov/step0/orchestration.py`:**
```python
class ValidationOrchestrator:
    def __init__(self, store, router):
        self.executor = ThreadPoolExecutor(max_workers=3)
        self.provider_semaphores = defaultdict(lambda: asyncio.Semaphore(1))  # per-provider serialization
        self.model_perf_path = RUNTIME / 'model_perf.json'
    
    def run_subject_validation(self, subject_slug, step, mode, model, job_id):
        # Staged: extract -> verify -> score
        # Serialize per provider using semaphore
        # Track latency/errors in model_perf.json
```

**Validators (in same file or validators.py):**
- `dash_validator(text)` - FAIL on U+2013/U+2014
- `citation_resolver(citation, subject_slug)` - resolves in our_data.json/catalog
- `secret_scrub(text)` - reuse `_scrub` from router
- `schema_validator(report, step)` - pinned JSON schema, reject unknown fields

**AI Repair:** Max 1 retry, then `FAIL_BLOCKED` (never silent downgrade)

**Test:** Run AI validation on Modern History, verify guardrails trigger

---

## Deliverables
- Modified: `server.py`, `step0_status_store.py`, `free_model_router.py`, `acceptance_gate.py`
- New: `orchestration.py`, `runtime/model_perf.json`
- All existing pytest pass + new async job flow tests

## Commit Format
```
[freesbuff] Wave A1: canonical report layout per-subject first
[freesbuff] Wave A2: async validate/test endpoints with job polling
[freesbuff] Wave A3: pipeline status per-subject gates + Step 5 gate update
[freesbuff] Wave B: internal orchestrator + guardrails
```

## Coordination
- Push after each wave
- Update `.planning/phases/step1-to-step5-e2e-validation-plan.md` with progress checkboxes
- Handoff to kilo antigravity when Wave A1/A2/A3 done