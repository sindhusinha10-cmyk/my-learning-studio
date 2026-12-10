# Bugs and Fixes Ledger

Records bugs discovered during test runs, their root causes, applied fixes, and the verification commit that closed them. Updated by `run_all_suites.py` and by manual test sessions.

Zero U+2013 / U+2014 dashes in this file.

---

## Bug B-001: Test files and runtime artifacts co-located at `testing/` root

**Found:** 2026-12-10 | Lane B (Kilo)

**Description:** `mppsc new nov/testing/` held `test_*.py` files together with runtime artifacts (`*.json` extraction snapshots), runner scripts (`economy_extraction_runner.py`, `polity_extraction_runner.py`), helpers (`persist_test_reports.py`, `score_stories.py`), and `run_all_tests.py` at the same root level. This broke per-kind Allure reporting and pytest discovery: there was no way to run unit, integration, e2e, or UI suites separately, and `allure-results`/`allure-report` had no destination folders.

**Root cause:** No standardized folder structure existed under `testing/` per `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md` (Lane 2). Tests were not classified by kind.

**Fix applied:**
- Created `testing/unit/`, `testing/integration/`, `testing/e2e/`, `testing/ui/`, `testing/reports/`, `testing/allure-results/`, `testing/allure-report/`.
- Moved `test_pipeline_e2e_modern.py` and `test_webapp_content_quality.py` to `testing/integration/`.
- Moved `test_ui_e2e.py` and `test_api_contract.py` to `testing/e2e/` (HTTP API contract tests).
- Created `testing/reports/BUGS-AND-FIXES.md`.
- Runtime artifacts and helper scripts left at `testing/` root (not test files; no production code touched).

**Verification:** `git status` confirms exactly four `test_*.py` files relocated; `step0/`, `step1/`, `step2/` untouched.

**Commit:** `[lane-b]` test-organization commit on `arena/deepai-master-factory`.

**Status:** FIXED
