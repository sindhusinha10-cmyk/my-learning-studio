# Playwright Testing (Gate A)

Directory: `paper new nov/testing/playwright/`

Scope: automated tests for Gate A. All tests are read-only against
`paper new nov/step0/server.py` and `paper new nov/frontend/src/studio_v2/`.
Nothing under `server.py`, `db/`, or `frontend/src/studio_v2/` is modified.

## Files

- `pytest.ini`  -  pytest configuration and markers
- `playwright.config.py`  -  shared Playwright config (URL, workspaces, browser)
- `conftest.py`  -  best-effort Step 0 server lifecycle for live tests
- `test_api_ui_route_parity.py`  -  100% API-UI route parity inspection
- `test_live_409_lock_collision.py`  -  live concurrent 409 lock collision
- `test_live_423_human_locked.py`  -  live human_locked 423 negative test
- `test_studio_v2_workspaces_smoke.py`  -  Playwright smoke test across 6 workspaces
- `test_studio_v2_e2e.py`  -  Spec 16 US-26 E2E: desktop 1440x900 + mobile 390x844 / 412x915, both themes
- `make_allure_summary.py`  -  merges Allure result files into `testing/allure_summary.json`
- `route_parity_report.json`  -  generated parity report
- `human_locked_gap_report.json`  -  generated human_lock gap report
- `README.md`  -  this file

Note: this directory has no `__init__.py` on purpose. With one, pytest
imports `conftest.py` as `playwright.conftest`, which shadows the installed
Playwright package (`ModuleNotFoundError: No module named 'playwright.conftest'`).
Without it, pytest uses rootdir-relative module names and the real
`playwright` package stays importable.

## Test design

### test_api_ui_route_parity.py
Reads `server.py` (read-only) and extracts every `/api/` route via regex over
`url.path ==`, `url.path in (...)`, `url.path.startswith(...)`, and
`post_url.path ==`. Reads `frontend/src/studio_v2/*.jsx` for `api.get` /
`api.post` calls. Marks each API route as covered or gap. Routes with no UI
coverage are listed in `DOCUMENTED_GAPS`. The test fails only when a route is
neither covered nor documented. Writes `route_parity_report.json`.

### test_live_409_lock_collision.py
Live test. Sends concurrent POST requests to `/api/step1/build` and asserts a
409 conflict appears under lock contention. Skips when the Step 0 server is not
reachable or the Step 1 service is unavailable.

### test_live_423_human_locked.py
Live test. POSTs to `/api/v2/text/inline-edit` (the route Studio v2 uses for
human-locked edits) and asserts a 423. The route is not implemented in
`server.py`, so the test writes `human_locked_gap_report.json` and skips,
documenting the gap.

### test_studio_v2_workspaces_smoke.py
Playwright browser test. Opens `/studio-v2` and clicks through all 6 workspaces
(intake, toc, evidence, studio, proof, release), asserting each activates.
Reads `frontend/src/studio_v2/` only for the workspace list. Skips if the
server does not serve studio-v2.

## Markers

- `live`  -  requires a running Step 0 server on 127.0.0.1:8089
- `playwright`  -  browser-based
- `parity`  -  static inspection

## Running

Use the project venv:

```
paper new nov\step0\.venv\Scripts\python.exe -m pytest paper new nov/testing/playwright
```

Start the Step 0 server separately for the `live` tests:

```
paper new nov\step0\.venv\Scripts\python.exe paper new nov\step0\server.py
```

Playwright Chromium is installed under `C:\Users\AkshatSinha\AppData\Local\ms-playwright`.

## Constraints

- No `U+2013` / `U+2014` dashes anywhere (verified by nodash)
- No dot-phase banned tokens anywhere
- Read-only against `server.py`, `db/`, `frontend/src/studio_v2/`
