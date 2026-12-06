# Independent HTTP Route Re-verification: Step 1 Reports HTML

Scope: independent re-verification of two previously reported defects after code changes, performed over real HTTP against a live server. This document records observed wire behaviour only. It does not assert acceptance of Step 1 content, and it does not modify any repository source file.

## Verdict

**PASS**

Both reported defects are resolved. All 6 required endpoint checks returned the required status and body evidence. The one 404 (`GET /api/step1/export`) is confirmed as by-design POST-only behaviour, not a defect.

## Environment

| Item | Value |
| --- | --- |
| Repository | `F:\Code by Akshat\mppsc` |
| Branch | `arena/deepai-master-factory` (no branch switch performed) |
| Server | `python 'mppsc new nov/step0/server.py' --port 8098` |
| Server PID started and verified | 20220 |
| Base URL | `http://127.0.0.1:8098` |
| Ready signal | `GET /api/state` returned 200 during polling |
| Client | Python `urllib` only, no browser automation |

## Endpoint Results

| # | Method | Endpoint | Status | Observation |
| --- | --- | --- | --- | --- |
| 1 | GET | `/api/reports/html?step=step1` | 200 | `text/html; charset=utf-8`, 5560 bytes. Contains `Modern History` and `Total Cases` followed by `5` (nonzero). Header reads `STEP1 : testing`; cards show `Total Cases 5`, `Passed 5`, `Pass Rate 100.0%`. |
| 2 | GET | `/api/reports/html?step=step1&id=modern-history` | 200 | `text/html; charset=utf-8`, 4151 bytes. Subject slug `modern-history` now resolves; body contains `Modern History`, plus `Total Cases 7` / `Passed 7`. |
| 3 | GET | `/api/reports/html?step=step0` | 200 | `text/html; charset=utf-8`, 3508 bytes. Title `Allure Report: STEP0 (testing)`. |
| 4 | GET | `/api/step1/state` | 200 | `application/json`, 326699 bytes. `acceptance_status` = `PENDING_M4_REVIEW`, `is_accepted_toc` = `false`, `has_skeleton` present, keys include `toc`, `export`, `coverage`, `blockers`. |
| 5 | POST | `/api/step1/export` (JSON body `{}`) | 200 | Returns `files` list with 4 entries: `manifest.json` (1229 B), `skeleton.json` (32700 B), `coverage.md` (437 B), `GAPS.md` (1089 B). `export_dir` = `runtime/step1/export`. |
| 6 | GET | `/api/step1/export/file?name=coverage.md` | 200 | `application/octet-stream`, 437 bytes, matching the byte count advertised in the export manifest. |
| 7 | GET | `/api/step1/export` | 404 | Expected, not a defect. Route is POST-only; see expectation note below. |

Endpoint count: 6 required checks executed and passed (rows 1 to 6). Row 7 is the recorded expectation note, not a required pass.

## Post-fix Confirmation for Both Defects

### Defect (a): subject slug id returned 404

Status after fix: **RESOLVED**.

`GET /api/reports/html?step=step1&id=modern-history` returns 200 and the served body contains `Modern History`. The handler at `step0/server.py` line 2266 calls `resolve_report_html(RUNTIME / 'reports', rid, step_q)`; that helper (line 412) now tries a direct `{id}.html`, then a step-scoped `subjects/{id}/{step}/*/*.html` glob, then a cross-step fallback glob. The on-disk tree `runtime/reports/subjects/modern-history/step1/testing/*.html` matches the step-scoped branch, which explains the successful resolution.

### Defect (b): run-wide Step 1 HTML lacked subject name and showed 0 cases

Status after fix: **RESOLVED**.

`GET /api/reports/html?step=step1` (no `id`) returns 200 with `Modern History` present and `Total Cases` followed by `5`, a nonzero count. This is the documented regression: the run-wide view is now populated rather than zeroed and unnamed.

## Test File Row Check

Requirement: run-wide Step 1 body lists the 5 test files as PASSED rows.

Confirmed via `search for 'step1/tests/'`: 5 distinct test paths found, each rendered in a row whose status cell reads `PASSED`.

| Test file | Row status |
| --- | --- |
| `step1/tests/test_front_matter.py` | PASSED |
| `step1/tests/test_service.py` | PASSED |
| `step1/tests/test_skeleton_builder.py` | PASSED |
| `step1/tests/test_toc_extractor.py` | PASSED |
| `step1/tests/test_toc_handoff.py` | PASSED |

Counts are consistent: 5 test files, `Total Cases 5`, `Passed 5`, `Skipped 0`, `Pass Rate 100.0%`. Note that the subject-scoped report (`id=modern-history`) shows 7 cases because it is a different capture (validation run), not a contradiction of the run-wide test view.

## Expectation Note (not a defect)

`GET /api/step1/export` returns 404. This is by design: the route is POST-only.

Code evidence: `frontend/src/views/Step1View.jsx` line 221 calls `api.post('/api/step1/export', {})`, and `frontend/src/lib/api.js` line 15 sets `method` to `POST` whenever a body argument is supplied. The UI therefore never issues a GET to this path, and no UI defect arises.

Header evidence: `api.js` injects `X-Step0-Token` from the `csrf-token` meta tag (line 7), and `step0/server.py` line 2299 requires that token for every POST. A POST sent without the token correctly returned 403 `Invalid same-origin request token`; the same POST with the token taken from the served app shell returned 200. This confirms the CSRF guard is intact and the UI path works as written.

## Defects

| ID | Description | Severity |
| --- | --- | --- |
| (a) | `GET /api/reports/html?step=step1&id=modern-history` returned 404 for a valid subject slug. | Resolved, none remaining |
| (b) | Run-wide Step 1 HTML lacked the subject name and reported 0 cases. | Resolved, none remaining |

Remaining defects found by this re-verification: **none**.

No new functional defects were introduced by the fix within the checked surface.

## Observations Carried Forward (not defects of the reported fixes)

1. Stale lock on startup. The first launch on port 8098 aborted with `Storage already locked. Verify prior server/workers are stopped before removing a stale server.lock.` The lock at `runtime/step0/server.lock` contained PID 34472, which no longer existed (owner dead). The lock is an exclusive-create sentinel (`step0/server.py` line 3661) with no liveness check of its owner, so any hard-killed prior server blocks every later startup until the file is removed by hand. This is a pre-existing operational sharp edge, independent of the two reported defects, and is recorded here for the owner's triage. It did not affect the verification outcome because the dead owner was confirmed before the file was moved aside.
2. Forced stop bypasses cleanup. `Stop-Process -Force` on the Windows equivalent terminates the interpreter without running the `finally` block at line 3682, so `server.lock` was left behind again and the listening sockets entered `TimeWait`. The port was still immediately rebindable, and the lock was removed after confirming its owner PID was dead.
3. Transient write abort. One `GET /api/state` produced `ConnectionAbortedError: [WinError 10053]` server-side because the polling client closed early. This was a client-side abandon, not a server fault, and the retry succeeded.

## Cleanup Evidence

| Step | Evidence |
| --- | --- |
| Exact PID stopped | `before-stop: PID 20220 python.exe :: "...python.exe" "mppsc new nov/step0/server.py" --port 8098` |
| Termination confirmed | `PID 20220 terminated` |
| Listening socket removed | `NO LISTENING SOCKET ON 8098` (residual entries were `State = TimeWait`, `OwningProcess = 0`, i.e. kernel-level teardown remnants, not a server) |
| Port bindable again | `PORT 8098 IS BINDABLE (free)` |
| No stray process | `no stray 8098 server process` |
| Lock reconciled | `removed stale lock (owner dead)`; `lock present now: False` |
| Background job | Job `pwsh-e1a72c46defe4c42` finished, and its log corroborates the 200/404 statuses recorded above |
| Probe scripts | Temporary scripts `_http_probe.py`, `_http_probe2.py`, `_http_probe3.py` deleted; none remaining |
| Repository state | `git status --porcelain` line count unchanged from session start (55); no source file edited by this verification |

Note: the verification sequence was 2 server launches. Launch 1 exited immediately on the stale lock and bound no port; launch 2 (PID 20220) served all requests and was the process stopped in the evidence above.

## Limits of This Verification

Only HTTP status codes and served bytes were checked. This verification does not establish factual accuracy, teaching quality, source completeness or review acceptance of Step 1, and it is not an M4 acceptance record. `acceptance_status` remains `PENDING_M4_REVIEW` and `is_accepted_toc` remains `false`, which is the correct pre-review state and must not be read as acceptance.

