# Architecture and Amendment Log

Append-only, timestamped (`UTC`) record of project architecture, user amendments, implementation decisions, and verified deliverables.
Every AI session must read the latest entries at startup and append a new entry before finishing any substantive change.
Strictly zero U+2013 (en-dash) and zero U+2014 (em-dash) characters.

---

## 2026-12-10T08:40:00Z | antigravity-avd

- **User Request / Amendment:**
  Establish a living architecture and amendment log codified in `AGENTS.md` so every AI records what was planned, why it was done, what the user asked/amended (with timestamp), and what was delivered; keep a clean, proper webapp and folder structure.
- **Planned:**
  1. Create `architecture/ARCHITECTURE-LOG.md` as the single append-only decision and delivery ledger.
  2. Add Section 10 to `AGENTS.md` requiring all AI sessions to read and update this log.
  3. Keep the 3-bucket layout (`sources` in `polity/`, `economy/`, `history/`, `language/`, `english/`; Factory Studio webapp in `mppsc new nov/`; coordination/audits in `work/` and `architecture/`) without breaking `catalog.json` or `server.py` paths mid-sprint.
- **What Changed & Why:**
  - Option B lanes (AI-A `e808956a`, AI-B `ebbade62`/`680b7ee8`, AI-C `2ad6b442`/`a5880495`, AI-D `6cf20142`) and AI-D gap/test-isolation fixes (`c2016b23`) are landed on `arena/deepai-master-factory`.
  - Added `architecture/ARCHITECTURE-LOG.md` and `AGENTS.md` Section 10 so future sessions do not lose context or duplicate work.
- **Delivered:**
  - `architecture/ARCHITECTURE-LOG.md`
  - `AGENTS.md` (Section 10)
- **Remaining / Next:**
  - Fix the 2 remaining test failures (`test_failure_state_ocr_unavailable` and `test_step2_ai_place_and_step3_to_step5_routes` `sign-off` -> `REJECTED`).
  - Re-run AI-D verification (`0` failures), restart `mppsc new nov/step0/server.py` on `8089`, and run Modern History (then Polity & Economy) through Steps 1-5 with manual Owner gates (`Step 1 accept_toc`, `Step 5 sign-off`).

## 2026-12-10T11:54:00Z | kilo (Lane B)

- **User Request / Amendment:**
  Organize the `mppsc new nov/testing/` directory per `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md` Lane 2: create kind-separated subdirectories (`unit/`, `integration/`, `e2e/`, `ui/`, `reports/`, `allure-results/`, `allure-report/`), move existing test files by type, and add `testing/reports/BUGS-AND-FIXES.md`.
- **Planned:**
  1. Create the seven testing subdirectories.
  2. Move existing `test_*.py` files into `unit/`, `integration/`, `e2e/`, `ui/` by type.
  3. Create `testing/reports/BUGS-AND-FIXES.md` with at least one bug/fixed entry.
  4. Append this architecture-log entry; commit with `[lane-b]` prefix and push to `origin/arena/deepai-master-factory`.
- **What Changed & Why:**
  - Created `testing/unit/`, `testing/integration/`, `testing/e2e/`, `testing/ui/`, `testing/reports/`, `testing/allure-results/`, `testing/allure-report/`.
  - `testing/integration/test_pipeline_e2e_modern.py` and `testing/integration/test_webapp_content_quality.py` moved from root (integration between components).
  - `testing/e2e/test_ui_e2e.py` and `testing/e2e/test_api_contract.py` moved from root (end-to-end API/HTTP tests).
  - `testing/reports/BUGS-AND-FIXES.md` created with Bug B-001 (test files co-located with runtime artifacts at root).
  - The listed unit files (`test_server_routes.py`, `test_toc_structure.py`, `test_validator_guard.py`) do not exist in the repo; `testing/unit/` is created empty per the required structure.
  - No production code under `step0/`, `step1/`, `step2/` was modified.
- **Delivered:**
  - `testing/unit/`, `testing/integration/`, `testing/e2e/`, `testing/ui/`, `testing/reports/`, `testing/allure-results/`, `testing/allure-report/`
  - `testing/reports/BUGS-AND-FIXES.md`
  - Relocated `testing/e2e/test_api_contract.py`, `testing/e2e/test_ui_e2e.py`, `testing/integration/test_pipeline_e2e_modern.py`, `testing/integration/test_webapp_content_quality.py`
- **Remaining / Next:**
  - Commit and push to `origin/arena/deepai-master-factory`.

## 2026-12-10T08:50:00Z | antigravity-avd

- **User Request / Amendment:**
  Create a detailed plan for a standardized subject folder structure (`subjects/<slug>/` with actual PDFs/JSONs, per-pipeline folders, per-book implementation report + user stories + acceptance criteria) and a clean extensible webapp + testing/Allure reporting structure (separate folders per test kind, comprehensive Allure reports with test cases, results, bugs, and applied fixes) so other AIs can be assigned to execute it.
- **Planned:**
  Authored `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md` defining 4 parallel lanes (Lane 1: Subject Scaffold & Per-Book Deliverables; Lane 2: Testing & Allure Reporting; Lane 3: Backward-Compatible Path Resolver & UI Wiring; Lane 4: Independent Verification).
- **What Changed & Why:**
  Created the execution-ready plan without moving existing files mid-sprint so `catalog.json` and `server.py` stay intact until Lane 3 wires backward-compatible path resolution.
- **Delivered:**
  - `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md`
  - `architecture/ARCHITECTURE-LOG.md` (this entry)
- **Remaining / Next:**
  Assign Lanes 1-4 to AI workers using `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md`.

## 2026-12-10T12:12:41Z | kilo (Lane B)

- **User Request / Amendment:**
  Create `mppsc new nov/testing/run_all_suites.py`, a single runner script that runs pytest on each test kind (unit, integration, e2e, ui) separately, generates Allure HTML reports per kind, and outputs a summary JSON for the Factory Studio UI, per `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md` Lane 2.
- **Planned:**
  1. Create `testing/run_all_suites.py` using subprocess + `pytest --alluredir` per kind.
  2. Route each kind's results to `testing/allure-results/<kind>/` and reports to `testing/allure-report/<kind>/`.
  3. Write `testing/allure-report/summary.json` with per-kind passed/failed/skipped/errors.
  4. Skip kinds whose test directory is missing; exit 0 only when every existing kind passes or has no tests.
  5. Run nodash on the new file, append this log entry, commit with `[kilo]` prefix, push to `origin/arena/deepai-master-factory`.
- **What Changed & Why:**
  - Created `mppsc new nov/testing/run_all_suites.py`. It runs unit/integration/e2e/ui as separate `pytest` processes, each with a dedicated `--alluredir`, parses Allure result JSONs for counts, attempts `allure generate` per kind (skipped when the `allure` CLI is absent), and writes `testing/allure-report/summary.json`.
  - Verified the script runs: unit skipped (no dir), ui skipped (no dir), integration and e2e executed; exit code 1 because pre-existing test failures exist (missing `worker` module, unbuilt frontend `dist/`, checklist-count assertion). These failures are not caused by the runner.
  - `tools/nodash.py` on the new file: clean (exit 0); zero U+2013/U+2014 characters.
  - No production code under step0/..step5/ was modified; no Owner gates touched.
- **Delivered:**
  - `mppsc new nov/testing/run_all_suites.py`
  - `testing/allure-report/summary.json` (regenerated by the run)
  - `testing/allure-results/{unit,integration,e2e,ui}/` (regenerated by the run)
- **Remaining / Next:**
  - Commit and push to `origin/arena/deepai-master-factory`.

## 2026-12-10T12:16:45Z | freebuff

- **User Request / Amendment:**
  "Fix the duplicate TOC topics/subtopics in Polity immediately": inspect `f4d19fa5`, find why duplicates remain, normalize topics and subtopics (case, whitespace, leading numbering and punctuation) and merge them into one canonical entry per (subject, parent topic, normalized title) with every source locator kept, rebuild Polity Step 1, add a regression test for zero duplicate pairs, run pytest and nodash, append this log entry, never accept a gate, commit and push.
- **Planned:**
  1. One shared merge rule in `step1/topic_dedup.py`, used by the TOC builder and the skeleton builder, so a rebuild cannot re-emit copies.
  2. A tool `tools/dedupe_toc.py` to repair artifacts already on disk without a full rebuild.
  3. A regression test that reads the Polity artifacts and asserts zero duplicate (topic, subtopic) pairs.
  4. Keep the pinned rule that the same title in two different books stays two chapters, because the two ranges are different pages of different books.
- **What Changed & Why:**
  - Diagnosis: `f4d19fa5` changed only the runtime artifacts and added no code, so the next rebuild returned the duplicates. It also merged on title alone, which the pinned test `test_same_title_in_two_books_stays_separate` forbids.
  - `step1/topic_dedup.py` added. Titles are compared after case, whitespace, punctuation and leading numbering are removed. A number followed by a preposition ("Chapter 1 of Modern One") stays part of the title, so two numbered chapters are not folded into one.
  - Rows merge on (part, parent chapter, normalized title) and keep every book and sheet range in `sources`; nodes merge the same way and their source ranges are unioned, with children of a merged copy moved to the canonical node. A top level row or node has no parent topic, so it merges only with a copy in the same book.
  - `toc_extractor.build_toc` merges after all books are collected and records the counts in `dedupe`. `skeleton_builder.build_skeleton` merges nodes before validation. `coverage_map.normalise_toc_rows` matches each stored locator separately, so a merged topic is evidenced from any book that teaches it.
- **Delivered:**
  - `mppsc new nov/step1/topic_dedup.py`, `tests/test_topic_dedup.py`, `tools/dedupe_toc.py`
  - changed: `toc_extractor.py`, `skeleton_builder.py`, `coverage_map.py`
  - Polity rebuild: TOC 4231 rows to 2122, skeleton 1837 nodes, coverage still 108/112 units (96.4 percent)
  - Modern History TOC 1525 to 1509 and Economy TOC 1455 to 1412 by the repair tool; their skeletons 1530 and 1391 nodes
  - pytest `mppsc new nov/step1/tests`: 435 passed, 2 skipped, 1 pre-existing failure (`test_story_builder` modern history part label, fails on the committed tree too)
  - `python tools/nodash.py "mppsc new nov"`: no dashes on the served surfaces
- **Remaining / Next:**
  - A top level chapter title that appears in several books is still one entry per book (for example 15 `Introduction` rows in Polity). Merging those needs an Owner decision, because it contradicts the pinned two-book rule.
  - Acceptance gates untouched: `accept_toc` stays `PENDING_M4_REVIEW`.
