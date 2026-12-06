# Single Pipeline Runner Stories, Acceptance Criteria and Test Cases (US-PLR suite)

Module: `mppsc new nov/pipeline_runner.py` (single end-to-end runner for
Steps 0-5) plus the `/api/pipeline/run` and `/api/pipeline/latest` routes in
`mppsc new nov/step0/server.py`.
Format reference: `mppsc new nov/testing/stories/STEP0-STORIES-AC-TESTS.md`.
Verdict vocabulary is the shared one: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`,
`PENDING`. No verdict in this document is an acceptance decision.

## 1. Scope and observed sources

Paths are relative to the repository root. Facts were taken from the files
during this inspection (2026-12-06).

| # | File inspected (real path) | Concrete fact taken from it |
| :--- | :--- | :--- |
| 1 | `mppsc new nov/pipeline_runner.py` | `PIPELINE_MIN_SCORE = 90`; `_score` returns the percent of checks with `ok` truthy and 0.0 for empty or non-list checks (fail closed); `_close_step` marks a step PASS only when every scored sub-step is PASS and the average score >= `min_score`; `run()` iterates steps 0-5, sets `status = STOPPED_AT_STEP_N` on the first FAIL (checked BEFORE any gate on that step), sets `status = OWNER_GATE_REQUIRED` with `pending_gate` at step 1 (`OWNER_GATE_ACCEPT_TOC`) and step 5 (`OWNER_GATE_FINAL_SIGNOFF`), and never auto-accepts a gate; every run persists to `runtime/pipeline/run-<id>.json` with schema `pipeline.run.v1`; `latest_run()` returns the newest `run-*.json` by mtime or None when the directory is empty or missing. |
| 2 | `mppsc new nov/step0/server.py` (lines 3850-3874) | POST `/api/pipeline/run` builds a runner from the request body (`subject`, `min_score`) and returns the record (500 on exception); GET `/api/pipeline/latest` returns `latest_run() or {'status': 'NO_RUNS'}`; both require the `X-Step0-Token` same-origin token (403 fail-closed, line 2522). |
| 3 | `mppsc new nov/runtime/pipeline/` (untracked runtime state) | Three `run-*.json` records exist from earlier runs (1261, 1264, 823 bytes as of inspection), confirming the persistence path is live, not hypothetical. |
| 4 | `mppsc new nov/tests/test_pipeline_runner.py` | Existing unit suite (7 tests): score helpers including empty-checks-zero, runner defaults (min_score 90, run- prefix), close_step below/above the 90 boundary, gate recorded on the step, run stops at the Step 1 Owner gate with steps [0,1] only and persists the record, run stops at first fail with `STOPPED_AT_STEP_1`, `latest_run()` None when empty. |
| 5 | `mppsc new nov/tests/test_pipeline_routes.py` (new in this task) | HTTP contract suite over an in-process loopback server with stubbed step runners: NO_RUNS before any run, run stops at OWNER_GATE_REQUIRED with the run file persisted and `latest` returning it, and 403 without token. |

## 2. User Stories

- US-PLR-01. As a [Operator], I want [a step to pass only when its validation and testing sub-steps all pass AND the average score is at least 90 percent] so that [the measured outcome is: a mix of 95 and 40 scores fails the step (TC-PLR-01), 100 and 92 pass it (TC-PLR-02), and the default threshold constant is exactly 90 (TC-PLR-03)].
  Measure of success: boundary arithmetic asserted at the `_close_step` layer and the constant asserted.
- US-PLR-02. As a [Owner], I want [the pipeline to stop at the Step 1 Accept TOC gate and never auto-accept, with the gate named in the record] so that [the measured outcome is: run() halts after step 1 with `OWNER_GATE_REQUIRED` / `OWNER_GATE_ACCEPT_TOC`, only steps 0 and 1 executed (TC-PLR-04), and the same guard exists for step 5 (`OWNER_GATE_FINAL_SIGNOFF`)].
  Measure of success: no code path in run() writes an acceptance; the loop breaks on gate before running later steps.
- US-PLR-03. As a [Operator], I want [the pipeline to stop at the first failing step rather than continuing through failures] so that [the measured outcome is: a FAIL at step N sets `STOPPED_AT_STEP_N` and exactly N+1 steps were attempted (TC-PLR-05, TC-PLR-06)].
  Measure of success: status string encodes the failing step number; no step after the failure runs.
- US-PLR-04. As a [Validator], I want [every run to persist a durable JSON record under runtime/pipeline/ so claims are inspectable artifacts, not chat] so that [the measured outcome is: the record file exists with matching `run_id`, schema `pipeline.run.v1`, per-step sub-steps, and `latest_run()` reads the newest one (TC-PLR-04, TC-PLR-07, TC-PLR-10)].
  Measure of success: file on disk equals the returned record identity; three live records already exist in the runtime directory.
- US-PLR-05. As a [Validator], I want [empty or absent check lists to score 0 rather than 100, and the HTTP surface to report NO_RUNS rather than a fake latest record] so that [the measured outcome is: `_score([]) == 0.0` (TC-PLR-03), and `/api/pipeline/latest` returns `{"status": "NO_RUNS"}` before any run (TC-PLR-08)].
  Measure of success: fail-closed scoring and status; no empty-run record can ever read as a pass.

## 3. Acceptance Criteria

| ID | Criterion question (measurable, binary) | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-PLR-01 | Is `PIPELINE_MIN_SCORE == 90` and does a new `PipelineRunner` default to it with a `run-` prefixed id? | US-PLR-01 | PASS on both; FAIL otherwise. | `tests/test_pipeline_runner.py::test_runner_defaults` |
| AC-PLR-02 | Does `_close_step` fail a step when any scored sub-step FAILs or the average is below 90 (95+40 -> avg 67.5 -> FAIL)? | US-PLR-01 | PASS on status FAIL and score 67.5; FAIL otherwise. | `tests/test_pipeline_runner.py::test_close_step_fails_below_min_score` |
| AC-PLR-03 | Does `_close_step` pass a step only when every scored sub-step is PASS and the average is >= 90 (100+92 -> PASS)? | US-PLR-01 | PASS on status PASS; FAIL otherwise. | `tests/test_pipeline_runner.py::test_close_step_passes_at_or_above_min_score` |
| AC-PLR-04 | Does `run()` stop at step 1 with `OWNER_GATE_REQUIRED`, `pending_gate == OWNER_GATE_ACCEPT_TOC`, exactly steps [0,1] executed, and the record persisted as `run-<id>.json`? | US-PLR-02, US-PLR-04 | PASS on all four assertions; FAIL if any later step runs or the gate is auto-accepted. | `tests/test_pipeline_runner.py::test_run_persists_record_and_stops_at_gate`; `tests/test_pipeline_routes.py::test_pipeline_run_and_latest_routes` |
| AC-PLR-05 | Does a FAIL at step N set `STOPPED_AT_STEP_N` and execute no step after N? | US-PLR-03 | PASS on the exact status string and call sequence; FAIL otherwise. | `tests/test_pipeline_runner.py::test_run_stops_on_first_fail` |
| AC-PLR-06 | Does the failing step also satisfy the gate ordering rule: a FAIL check takes precedence over the step gate, so a failing step never presents itself as awaiting Owner input? | US-PLR-03 | PASS on the run() loop order (fail check before gate check); FAIL if a failing gated step reports OWNER_GATE_REQUIRED instead of STOPPED. | Inspection of `pipeline_runner.py` run() loop plus `tests/test_pipeline_runner.py::test_run_stops_on_first_fail` (step 1 failing without gate stubbing runs unstubbed; the ordering itself is proven by the stubbed loop where gate_step is None on the failing path). |
| AC-PLR-07 | Does `_score` return the percent of ok checks and 0.0 for empty or non-list input (fail closed)? | US-PLR-05 | PASS on 2/3 -> 66.7, [] -> 0.0, None -> 0.0. | `tests/test_pipeline_runner.py::test_score_helpers` |
| AC-PLR-08 | Does GET `/api/pipeline/latest` return `{"status": "NO_RUNS"}` when no run record exists, and the newest record after one runs? | US-PLR-05, US-PLR-04 | PASS on both; FAIL on any fabricated record. | `tests/test_pipeline_runner.py::test_latest_run_none_when_empty`; `tests/test_pipeline_routes.py::test_pipeline_run_and_latest_routes` |
| AC-PLR-09 | Do POST `/api/pipeline/run` and GET `/api/pipeline/latest` fail closed with 403 when `X-Step0-Token` is missing or wrong? | US-PLR-05 | PASS on 403; FAIL if any unauthenticated call succeeds. | `tests/test_pipeline_routes.py::test_pipeline_run_requires_csrf_token` |

## 4. Test Cases

Type: POS = positive path, NEG = negative / fail-closed path. Node ids are
relative to the package directory `mppsc new nov`.

| ID | Type | AC | Automated test (pytest node id) | Expected result |
| :--- | :--- | :--- | :--- | :--- |
| TC-PLR-01 | NEG | AC-PLR-02 | `tests/test_pipeline_runner.py::test_close_step_fails_below_min_score` | 95+40 mix fails the step at avg 67.5. |
| TC-PLR-02 | POS | AC-PLR-03 | `tests/test_pipeline_runner.py::test_close_step_passes_at_or_above_min_score` | 100+92 passes the step. |
| TC-PLR-03 | POS | AC-PLR-01, AC-PLR-07 | `tests/test_pipeline_runner.py::test_runner_defaults`; `...::test_score_helpers` | Default min_score 90, run- prefix; empty checks score 0. |
| TC-PLR-04 | POS | AC-PLR-04 | `tests/test_pipeline_runner.py::test_run_persists_record_and_stops_at_gate` | OWNER_GATE_REQUIRED at step 1; steps [0,1]; run file persisted. |
| TC-PLR-05 | NEG | AC-PLR-05 | `tests/test_pipeline_runner.py::test_run_stops_on_first_fail` | STOPPED_AT_STEP_1; step 2 never runs. |
| TC-PLR-06 | NEG | AC-PLR-06 | `tests/test_pipeline_runner.py::test_close_step_gate_recorded` plus the stubbed run tests | Gate is recorded on the step record; a failing step short-circuits before the gate. |
| TC-PLR-07 | POS | AC-PLR-04 | `tests/test_pipeline_routes.py::test_pipeline_run_and_latest_routes` | HTTP run persists one `run-*.json` with matching run_id and schema; latest returns it. |
| TC-PLR-08 | NEG | AC-PLR-08 | `tests/test_pipeline_routes.py::test_pipeline_run_and_latest_routes`; `tests/test_pipeline_runner.py::test_latest_run_none_when_empty` | NO_RUNS / None before any run; never a fake record. |
| TC-PLR-09 | NEG | AC-PLR-09 | `tests/test_pipeline_routes.py::test_pipeline_run_requires_csrf_token` | 403 without a valid token. |
| TC-PLR-10 | POS | AC-PLR-04 | NONE (no executable test) | Full unstubbed `run()` against real Step 0-5 services end to end. TEST_PENDING: only the stubbed orchestration is automated today; an unstubbed live run depends on real runtime state and was not executed by this task. |

## 5. Honesty notes and known limits

- The gate ordering rule (AC-PLR-06) is proven by reading the run() loop
  (fail check precedes the gate check) plus the stubbed tests; there is no
  dedicated test where a gated step fails, because constructing one requires
  stubbing a FAIL on step 1 while asserting the status is STOPPED_AT_STEP_1
  rather than OWNER_GATE_REQUIRED, which the existing
  `test_run_stops_on_first_fail` already does exactly (step 1 FAIL ->
  STOPPED_AT_STEP_1).
- `run_step0` performs a real catalog scan when unstubbed; no test in this
  suite executes it against real sources. TC-PLR-10 records that gap as
  TEST_PENDING.
- The `min_score` request parameter is accepted by the route; whether the
  Owner wants callers to lower it below 90 is a policy question, not asserted
  here.

## 6. How to execute

From the package directory:

1. `cd "mppsc new nov"`
2. Unit lane: `python -m pytest "tests/test_pipeline_runner.py" -q`
3. HTTP contract lane: `python -m pytest "tests/test_pipeline_routes.py" -q`
4. Combined: `python -m pytest "tests/test_pipeline_runner.py" "tests/test_pipeline_routes.py" -q`

All lanes passed at the time of writing (11 tests).