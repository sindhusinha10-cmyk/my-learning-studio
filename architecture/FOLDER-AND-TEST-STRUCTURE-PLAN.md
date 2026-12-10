# Detailed Plan: Standardized Subject, Webapp, and Testing/Allure Folder Structure

**Branch:** `arena/deepai-master-factory`
**Status:** Ready for assignment to AI lanes
**Rules:** Follow `AGENTS.md` (strictly zero U+2013/U+2014 dashes, never auto-accept Owner gates `Step 1 accept_toc` or `Step 5 sign-off`, use `$0.00` free models only via `mppsc new nov/step0/free_model_router.py`, and append a timestamped entry to `architecture/ARCHITECTURE-LOG.md` before finishing).

---

## 1. Target Folder Structure

### 1.1 Standardized Subject Layout (`subjects/<subject-slug>/`)
Every subject (`modern-history`, `polity`, `economy`, `geography`, `science`, `language`, `ancient-history`, `medieval-history`, `exam`, `other`) uses one common layout:

```text
subjects/<subject-slug>/
  sources/                      # Raw PDFs, JSONs, extracted MDs, pages.json, book_md_index.json
  pipeline/                     # One dedicated folder per pipeline stage
    step0/                      # Intake & extraction state + catalog snapshot
    step1/                      # Scoped TOC, skeleton.json, heading recovery outputs
    step2/                      # Evidence & passage placement (ourdata)
    step3/                      # Generated chapters & 6-pillar checker outputs
    step4/                      # Assembled book.html, inline SVGs + sr-only twins, book_proof.pdf
    step5/                      # Release manifest & Owner sign-off record (manual Owner gate)
  books/<book-id>/              # Per-book deliverables
    implementation.json         # Implementation report (inputs, outputs, sha256, status)
    user-stories.md             # User stories & acceptance criteria for this book
    acceptance-criteria.md      # Verifiable acceptance checklist + gate status
  reports/                      # Subject-level validation, testing, & Allure report links
```

### 1.2 Webapp & Pipeline Layout (`mppsc new nov/`)
```text
mppsc new nov/
  step0/ ... step5/             # One folder per pipeline stage (backend logic + stage APIs)
  frontend/                     # React/Vite UI (src/ + dist/)
  testing/                      # Dedicated testing & Allure reporting root
    unit/                       # Fast deterministic unit tests
    integration/                # Pipeline & gate integration tests
    e2e/                        # End-to-end API & UI tests (Playwright / HTTP)
    ui/                         # Frontend component & visual/accessibility checks
    reports/                    # Human-readable bug & fix ledger per test run
      BUGS-AND-FIXES.md         # Recorded bugs, root causes, and applied fixes
    allure-results/             # Raw Allure JSON/attachments per test kind
    allure-report/              # Generated static HTML Allure reports (per kind + combined)
```

---

## 2. Parallel Execution Lanes (For AI Assignment)

### Lane 1: Subject Scaffold & Per-Book Deliverables
- **Goal:** Create a deterministic scaffold script (e.g. `tools/scaffold_subjects.py`) that initializes `subjects/<subject-slug>/` (`sources/`, `pipeline/step0..step5/`, `books/<book-id>/`, `reports/`) for all subjects in `catalog.json` without deleting or breaking existing `polity/`, `economy/`, `history/` files.
- **Per-Book Outputs:** Generate `implementation.json`, `user-stories.md`, and `acceptance-criteria.md` for each book under `subjects/<subject-slug>/books/<book-id>/` from existing catalog/job/validation data.
- **Acceptance:** Every subject in `catalog.json` has the identical folder structure; re-running the scaffold is idempotent.

### Lane 2: Testing Organization & Comprehensive Allure Reporting
- **Goal:** Organize tests by kind under `mppsc new nov/testing/` (`unit/`, `integration/`, `e2e/`, `ui/`) and wire pytest + `allure-pytest` so each kind produces its own Allure results and HTML report showing:
  - Test cases and pass/fail/skip results
  - Bugs discovered (`BUGS-AND-FIXES.md` attached/linked)
  - Fixes applied and verification commit hashes
- **Runner Script:** Add a single reproducible runner (`mppsc new nov/testing/run_all_suites.py`) that runs `unit`, `integration`, `e2e`, and `ui` separately, generates Allure HTML reports per kind, and outputs a summary JSON for the Factory Studio UI.
- **Acceptance:** Running `run_all_suites.py` generates valid Allure HTML reports for each test kind and updates `BUGS-AND-FIXES.md` without modifying production gates.

### Lane 3: Path Resolver & Factory Studio Wiring
- **Goal:** Update path resolution in `mppsc new nov/step0/server.py` and `mppsc new nov/pipeline_runner.py` with backward-compatible fallback (check `subjects/<slug>/...` first, fall back to `runtime/...` and top-level `<subject>/` so nothing breaks mid-sprint).
- **UI Wiring:** Expose per-book `implementation.json`, `user-stories.md`, `acceptance-criteria.md`, and per-kind Allure HTML reports in `mppsc new nov/frontend/` (`npm run build` and commit `dist/`).
- **Acceptance:** `server.py` serves all subject/book/Allure routes cleanly; `npm run build` exits 0.

### Lane 4: Independent Verification (`ai-d`)
- **Goal:** Run `run_all_suites.py`, `pytest`, `tools/nodash.py "mppsc new nov"`, and `tools/nodash.py "architecture"` against Lanes 1-3.
- **Acceptance:** Zero U+2013/U+2014 dashes, zero auto-accepted Owner gates, all test suites pass or have exact documented blockers.

---

## 3. Mandatory Verification & Logging Before Commit
1. Run `mppsc new nov/step0/.venv/Scripts/python.exe -m pytest ...`
2. Run `mppsc new nov/step0/.venv/Scripts/python.exe tools/nodash.py "mppsc new nov"`
3. Run `npm run build` in `mppsc new nov/frontend` (if frontend changed)
4. Append a timestamped entry to `architecture/ARCHITECTURE-LOG.md`
5. Commit with agent prefix (e.g. `[lane-1]`, `[kilo]`, `[deepai]`) and push to `origin/arena/deepai-master-factory`.
