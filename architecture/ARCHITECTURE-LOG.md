# Architecture and Amendment Log

Append-only, timestamped (`UTC`) record of project architecture, user amendments, implementation decisions, and verified deliverables.
Every AI session must read the latest entries at startup and append a new entry before finishing any substantive change.
Strictly zero U+2013 (en-dash) and zero U+2014 (em-dash) characters.

---

## 2026-12-10T18:53:10Z | trae

- **User Request / Amendment:**
  "modern history testing validation report is very less fix the bugs and also see the quality of toc and topic coverage and there proper mapping". Fix the thin Modern History testing and validation report, fix the bugs, and judge the TOC quality, the topic coverage and the mapping.
- **Planned:**
  Read the live Step 1 artifacts before trusting either report. Compare the tracked report tree against the live canonical runtime tree. Fix the writer, regenerate both reports, confirm both trees agree, and judge TOC, coverage and mapping from measured fields only. Never accept a gate.
- **What Changed & Why:**
  The tracked `work/subjects/modern-history/reports/step1/testing.json` was a stale copy from `2026-12-07` carrying only 5 test files and two `Error: timeout` entries. Two real bugs kept it stale:
  * `paper new nov/tools/mirror_reports.py` read its source from `REPO / "mppsc new nov" / "runtime" / ...`, a directory that does not exist here, so it could never refresh the tracked tree. The source is now `paper new nov`.
  * `paper new nov/step0/subject_reports.py` `run_testing` for `step1` hashed the unscoped shared `runtime/step1/{state,toc,skeleton}.json` instead of the per subject `runtime/step1/<slug>/`. The branch now prefers the per subject directory, the rule `load_toc` already used. Docstring and CLI help strings were corrected from `"mppsc new nov"` to `"paper new nov"`.
  After regeneration and mirroring, the tracked `testing.json` is `PASSED` (2026-12-10T18:48:51Z, 14 test files all ok) and `validation.json` is `PASSED` (2026-12-10T18:47:45Z, 14 checks all true plus the 13 item C1 checklist). Out of scope step0 and step2 mirrored changes were reverted with `git checkout --`.
  Assessment: skeleton coverage 1562/1599 nodes (97.7 percent); syllabus mapping 93/128 units COVERED (72.7 percent), 23 PARTIAL, 12 GAP, and the 12 gaps are exactly the two MPPSC state specific topics t-21 and t-22 (Madhya Pradesh in the Freedom Struggle and the formation and cultural heritage of Madhya Pradesh), all `link.locator = MISSING`, because the corpus holds no Madhya Pradesh regional history book. TOC is complete on identity but top heavy (level 3 = 1226, level 2 = 31) and 491/1668 rows are not cleanly located (276 UNCONFIRMED_LOCATOR, 215 AMBIGUOUS_HEADING, 31 unlocated), with 26 TOC gaps.
- **Delivered:**
  * `paper new nov/tools/mirror_reports.py` (source path fix)
  * `paper new nov/step0/subject_reports.py` (per subject step1 read fix plus doc/help corrections)
  * `work/subjects/modern-history/reports/step1/testing.json` (PASSED, 14 tests)
  * `work/subjects/modern-history/reports/step1/validation.json` (PASSED, 14 checks)
  * `work/sessions/2026-12-11-trae-modern-history-step1-report-repair.md`
  * `architecture/ARCHITECTURE-CHANGE-LOG.md` (A-009), `architecture/ARCHITECTURE-LOG.md` (this entry)
  Verified: `tools/step1_validate_snapshot.py --subject modern-history` -> `state=PASS ok=True checks=14`; regeneration printed `VALIDATION PASSED checks 14` and `TESTING PASSED tests 14`; `mirror_reports.py modern-history` printed `mirrored 10 report files`.
- **Remaining / Next:**
  `Step 1 accept_toc` for modern-history stays `PENDING_M4_REVIEW`; `HELD_STEP2` and `HELD_STEP3` remain. The 12 syllabus GAP units need an Owner decision (add a Madhya Pradesh regional history source, accept the gap, or re-scope the tree). 491/1668 TOC rows need locator confirmation and the page heading fallback needs a better filter.

## 2026-12-10T17:05:00Z | freebuff

- **User Request / Amendment:**
  Step 1 TOC creation and validation: bring polity, economy, modern-history to ok=True; purge quarantined book 1307f2201fea6637d62961de from polity; stamp matching generated_at on toc.json/skeleton.json/coverage.json; close economy G-COV-1 to >=90%; add exam_id/exam_date/exam_url/content_sha256 to economy.json, modern-history.json, polity.json, polity_official_draft.json; audit remaining subjects for NO_EVIDENCE/NOT_RUN/FAIL/PASS; re-run step1_validate_snapshot.py, pytest, nodash; commit [freebuff] and push.
- **Planned:**
  Verify each sub-task against actual files rather than accepting claims; run the validation snapshot for all three subjects; run pytest step1/tests and nodash; classify the non-handled subjects; record an honest economy coverage result.
- **What Changed & Why:**
  No source code was authored in this session; the working tree already carried the completed Step 1 artifacts (polity quarantined-book purge, modern-history timestamp sync, syllabus provenance). I verified the actual state against the files:
  * polity: ok=True, 14 checks, quarantined book 1307f2201fea6637d62961de has 0 references in toc/skeleton, generated_at stamps match across toc/skeleton/coverage (2026-12-10T10:21:13.314297Z), coverage 96.4% (108/112).
  * modern-history: ok=True, 14 checks, stamps match (2026-12-10T10:54:58.850921Z), test_story_builder.py:207 passes (19 passed), coverage 72.7% (93/128).
  * economy: ok=True, 14 checks, stamps match (2026-12-10T11:16:51.030799Z), coverage 77.2% (98/127). G-COV-1 cannot reach 90% honestly: the 10 gap units (t-22-s1..s5, t-23-s1..s5) carry madhya+pradesh scope tokens but no economy TOC row names both madhya and pradesh, so topic_spine.scope_satisfied refuses them as honest GAP (corpus holds no Madhya Pradesh economy book, per topic_spine.py:80-83). Forcing coverage would inflate the number, which AGENTS.md prohibits.
  * syllabus provenance: exam_id/exam_date/exam_url/content_sha256 present on all four syllabus JSON files.
  * other subjects audit: 7 NO_EVIDENCE (art_culture, current_affairs, english, history, maths, programming, webapp-planning), 5 NOT_RUN (ancient-history, exam, language, medieval-history, other), 3 UNCLEAR (geography, mp-gk, science - sources/ present but no runtime skeleton). None PASS or FAIL; step1_validate_snapshot.py refuses to validate subjects without a runtime skeleton.
- **Verification:**
  tools/step1_validate_snapshot.py --subject polity|economy|modern-history -> ok=True, state=PASS, checks=14 for all three.
  pytest "paper new nov/step1/tests" -q -> 455 passed, 2 skipped, 0 failures.
  tools/nodash.py "paper new nov" -> no dashes on the served surfaces, exit 0.
- **Status:**
  COMPLETE with one honest blocker: economy G-COV-1 is 77.2%, below the 90% floor, blocked by absence of a Madhya Pradesh economy book in the corpus; not fabricatable per AGENTS.md honesty rules. Requires Owner decision (add an MP economy source book, or accept the GAP, or re-scope the economy syllabus tree).
- **Related files:**
  architecture/ARCHITECTURE-LOG.md, paper new nov/runtime/step1/{polity,economy,modern-history}/{toc.json,skeleton.json,coverage.json}, paper new nov/step1/syllabus/{economy,modern-history,polity,polity_official_draft}.json, work/subjects/{polity,economy,modern-history}/reports/step1/validation.json, tools/step1_validate_snapshot.py, paper new nov/step1/topic_spine.py (scope rule reference)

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

## 2026-12-10T12:44:33Z | freebuff

- **User Request / Amendment:**
  "Execute Lane 1 and Lane 3 from `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md`": build `tools/scaffold_subjects.py` so every subject gets `sources/`, `pipeline/step0..step5/`, `books/<book-id>/` with `implementation.json`, `user-stories.md`, `acceptance-criteria.md`, and `reports/`, without breaking the existing `polity/`, `economy/`, `history/` or `runtime/` paths. In the studio: a 4 stage Home Intake sub pipeline (Drop or paste source, AI suggests subject, Owner confirms target, Store and index), a Step 0 to 5 top bar bound strictly to `subjects[selectedSubject].steps` from `/api/pipeline/subject-status`, and nested per step sub pipelines (Implementation, Validation, Testing and Allure, Owner Gate for Step 1 and Step 5 only). Never auto-accept `Step 1 accept_toc` or `Step 5 sign-off`. Zero U+2013 and U+2014. Build the frontend, run nodash and pytest, log, commit and push.
- **Planned:**
  1. One scaffold tool that reads the scanned catalog and the Markdown index, classifies each book to one subject with `subject_pipeline.subject_for_book`, and writes deterministic per book files. A second run must change no byte.
  2. One shared sub pipeline component, rendered inside `StepGateBar`, so every Step view shows the same stage order without editing each view.
  3. The top progression bar reads only the selected subject's step list, passed down from App. The Owner gate stage reads the step's own accepted flag and says the Owner decides.
- **What Changed & Why:**
  - `tools/scaffold_subjects.py` added. It is additive: it creates folders and the three per book files, and never deletes or rewrites an existing subject, runtime or `work/subjects` path. A file is written only when its bytes would change, so a rerun leaves every mtime alone. `--check` reports drift and writes nothing.
  - The book status is measured, not assumed: `MD_READY` when the Markdown exists, `SOURCE_ONLY` when only the source exists, `SOURCE_MISSING` otherwise. Step 1 rows and nodes are counted from the subject `toc.json` and `skeleton.json` for that book id. Step verdicts come from the tracked `work/subjects/<slug>/pipeline-state.json` and are printed as they are, including FAILED.
  - A subject is one the backend registry knows or one a catalog book declares. Legacy work folders whose name is not a subject (`english`, `maths`, `programming`, `mp-gk`) are left as they are and get no scaffold.
  - `lib/subjects.js` gained `SUB_PIPELINE_STAGES`, `subPipelineStages`, `ownerGateLabel` and `subPipelineView`. A stage with no report is idle, never green. A report marked failed with all its checks passed reads "Marked failed", so the badge and the words agree.
  - `components/StepSubPipeline.jsx` added and rendered by `StepGateBar`, so Step 0 to Step 5 show it. Step 1 and Step 5 add the Owner Gate stage; the other four steps state that they have no Owner gate. Step 1 `Accept TOC` shows "Held for the Owner" and the sentence that no agent may press it.
  - `PipelineProgressionBar.jsx` rewritten from a `subject_slug` list to the selected subject's `steps`, and now rendered by `App.jsx` under the step tabs. It shows the step status of this subject only, names the per subject gate as its source, and states plainly when the backend returns no per subject status.
  - `HomeView.jsx` gained the 4 stage intake strip. The Owner stage turns green only when the Owner chose the target, so a suggestion alone never completes it.
  - `Step1View.jsx` was not edited (Kilo lane). It shows the new sub pipeline through the shared `StepGateBar` it already renders.
- **Delivered:**
  - new: `tools/scaffold_subjects.py`, `tools/tests/test_scaffold_subjects.py` (6 tests), `mppsc new nov/frontend/src/components/StepSubPipeline.jsx`
  - changed: `mppsc new nov/frontend/src/lib/subjects.js`, `components/StepGateBar.jsx`, `components/PipelineProgressionBar.jsx`, `App.jsx`, `views/HomeView.jsx`, `frontend/dist/` (rebuilt)
  - scaffold run: 10 subjects, 392 book folders, 1176 per book files, 80 `.gitkeep`; `--check` drift 0; second run wrote 0 files
  - tests: `tools/tests/test_scaffold_subjects.py` 6 passed; `mppsc new nov/step1/tests` 435 passed, 2 skipped, 1 pre-existing failure (`test_story_builder` modern history part label, unchanged from the baseline)
  - `npm run build`: exit 0 (585.93 kB bundle, chunk size warning only)
  - `python tools/nodash.py "mppsc new nov"`: no dashes on the served surfaces; a targeted scan of the 8 changed source files found 0 U+2013 and 0 U+2014
  - browser check against the running studio: Home shows the 4 stage intake strip; Step 0 of Polity shows the 3 report stages with 2 of 3, 41 of 41, 41 of 41 and no Owner stage; Step 1 adds the Owner Gate held for the Owner; Step 5 adds the Owner Gate sign-off held, with Step 5 still locked behind Step 4; no console errors
- **Remaining / Next:**
  - Collection of the whole tree with bare `pytest` stops on two files outside this work: `mppsc new nov/test_full.py` and `test_full_workflow.py` raise `NotADirectoryError` at collection. `tools/tests/test_h17_staging_verification.py` has 2 failing content invariants and `tools/tests/test_free_model_router.py` fails only when run next to other suites (9 pass alone). All three are pre-existing and untouched here.
  - The scaffold writes only the per book deliverables the plan names. Moving the live Step 0 to Step 5 readers to the new `subjects/<slug>/pipeline/` paths is the path resolver work, which this lane did not include.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 sign-off stay PENDING.
## 2026-12-10T14:02:46Z | freebuff

- **User Request / Amendment:**
  "Since we are building English books right now, we do not need a KrutiDev-to-Unicode converter; we just need to reject/quarantine those garbled mojibake lines, strip trailing `____` dot-leaders, and fail validation if any unreadable mojibake enters `toc.json` or `skeleton.json`." The Owner also asked for regression tests, a rebuild of polity with a check of modern-history and economy, zero duplicate (parent, title) pairs, `pytest`, `tools/nodash.py`, a timestamped log entry, and a commit and push to `origin/arena/deepai-master-factory`. Step 1 `accept_toc` and Step 5 sign-off stay untouched.
- **Planned:**
  1. One legibility rule, extended in its existing home `step1/legibility.py`, to refuse the legacy Devanagari font signature as well as the Mac Roman one. No converter, no re-decode.
  2. One dot leader rule in `step1/topic_dedup.py`, called by the TOC extractor, the skeleton builder, the printed contents reader, the front matter reader and the deduplication key, so all five agree on what a title is.
  3. Refuse an unreadable heading at admission in `toc_extractor.build_toc`, keep the evidence as codepoints and counts without the junk text, and fail validation in `step1/validator_guard.py` and `step1/service.py` if a legacy font heading or a trailing leader is stored anyway.
  4. Regression tests, a real rebuild of polity and economy, and a measured check of modern-history.
- **What Changed & Why:**
  - `legibility.py` gained `LEGACY_FONT_CODEPOINTS`, the measured signature of a Hindi book read as Latin text (`¬ ⁄ ÷ Ê ∑ § • ˇ ◊ ¤ ¡ ∞ ª Ò © ˜ ﬂ Á ÿ Œ` and their family). The rule is unchanged in shape: two or more offending characters refuse the heading, so one stray bullet or copyright sign still reads. The Mac Roman set stays.
  - `topic_dedup.strip_dot_leader` is the single leader rule. It removes a trailing run of underscores or dots and a page number printed after it, and it is called by `toc_extractor._title`, `skeleton_builder._clean`, `contents_parser._clean_title`, `front_matter.clean_title` and `norm_title`. This is also the deduplication fix: `Trade ____` and `Trade` are now one topic.
  - The first version of the leader pattern grouped a repeated run and backtracked exponentially on one long underscore run. It froze the polity rebuild for 15 minutes on the one book that prints them. The pattern is now a single greedy character class, and a regression test feeds it 200 underscores and 120 dots.
  - `build_toc` refuses an unreadable row before deduplication. The refusal is kept as `output['refused']` with book id, sheet, codepoints, count and reason, and no title text, and each book record counts its own refused headings in `refused_unreadable_headings` and in its `toc_notes`. The stored `toc.json` and `skeleton.json` therefore carry no unreadable heading at all.
  - `validator_guard.check_title_hygiene` and `title_hygiene_row` re-apply both rules to the stored artifacts. `service._validate_deterministic` runs it as check 8b and fails the report when it fails. `ai_tester.measure_title_hygiene` measures the same two rules for the tester, and question Q09 proves the check discriminates on a positive and a negative fixture.
  - `tools/run_step1_subject.py` was used unchanged to rebuild the artifacts from the books already recorded in each TOC. It never accepts a gate.
- **Delivered:**
  - changed: `mppsc new nov/step1/legibility.py`, `topic_dedup.py`, `toc_extractor.py`, `skeleton_builder.py`, `contents_parser.py`, `front_matter.py`, `validator_guard.py`, `service.py`, `ai_tester.py`
  - new: `mppsc new nov/step1/tests/test_mojibake_and_dot_leaders.py` (13 tests)
  - rebuilt artifacts: `mppsc new nov/runtime/step1/polity/toc.json` and `skeleton.json`, `mppsc new nov/runtime/step1/economy/toc.json` and `skeleton.json`
  - polity before: 2122 TOC rows, 148 legacy font headings, 57 trailing leaders, 1837 skeleton nodes with 84 legacy font headings and 47 leaders, coverage 55/112 units (49.1%)
  - polity after: 1973 TOC rows, 0 legacy font headings, 0 trailing leaders, 1754 skeleton nodes with 0 and 0, 281 headings refused and recorded, coverage 108/112 units (96.4%), all six story and coverage gates pass
  - economy before: 1412 TOC rows, 130 trailing leaders, 1391 skeleton nodes with 129 leaders, coverage 92/127 units (72.4%)
  - economy after: 1547 TOC rows, 0 leaders, 1504 skeleton nodes with 0 leaders, 1 heading refused, coverage 92/127 units (72.4%), unchanged, and G-COV-1 still fails at 72.4% against the 90% floor (pre-existing, not caused by this change)
  - modern-history: checked, 1509 TOC rows and 1530 skeleton nodes, 0 legacy font headings and 0 leaders before and after, so it was not rebuilt
  - duplicates: 0 under the pipeline dedupe key in all three subjects. Same (parent, title) pairs across different books remain by design (polity 443, economy 112, modern-history 1), because two books that each open with "Introduction" are two chapters.
  - `pytest "mppsc new nov/step1/tests"`: 448 passed, 2 skipped, 1 failed. The failure is the pre-existing `test_story_builder.py::test_real_modern_history_skeleton_builds_one_segment_per_supported_topic` part label "Further topics", unchanged from the baseline.
  - `python tools/nodash.py "mppsc new nov"`: no dashes on the served surfaces, exit 0
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 sign-off stay PENDING.
- **Remaining / Next:**
  - Economy G-COV-1 is below the 90% floor at 72.4% (92 of 127 units). It was 72.4% before this change, so it is a separate coverage task, not a title task.
  - The 281 refused polity headings come from one quarantined Hindi book (`1307f2201fea6637d62961de`). They are counted, not converted. An English replacement book for that subject area is the only way to recover them.
  - Same (parent, title) pairs across books are kept on purpose. Merging them would need an Owner decision, because it would collapse two different chapters into one.

## 2026-12-10T15:40:30Z | antigravity-avd

- **User Request / Amendment:**
  1. Rename remaining `mppsc` folders (`mppsc new nov`, `mppsc important`) to `paper new nov` and `paper important`, and update all path/import references.
  2. Fix Priority 1 from Researcher2's audit: move the 5 specific GET routes (`/api/step0/book-index`, `/api/step2/proposals`, `/api/step3/chapter`, `/api/step4/image-prompts`, `/api/step4/visual-options`) above the generic `/api/stepN/...` handlers in `step0/server.py`.
  3. Verify with `pytest` and `tools/nodash.py`, commit, and push to `origin/arena/deepai-master-factory`.
- **What Changed & Why:**
  - Renamed `mppsc new nov/` to `paper new nov/` and `mppsc important/` to `paper important/`.
  - Updated 410 code, config, and per-book `implementation.json` files to reference `paper new nov` and `paper important`.
  - Moved `/api/step0/book-index`, `/api/step2/proposals`, `/api/step3/chapter`, `/api/step4/visual-options`, and `/api/step4/image-prompts` above their respective generic `/api/stepN/` prefix handlers in `paper new nov/step0/server.py` (`py_compile` passed).
- **Delivered:**
  - `paper new nov/`, `paper important/`, updated references across 410 files, `paper new nov/step0/server.py`.
  - `pytest "paper new nov/step1/tests" "tools/tests/test_scaffold_subjects.py"`: 454 passed, 2 skipped, 1 pre-existing failure (`test_story_builder.py::test_real_modern_history_skeleton_builds_one_segment_per_supported_topic`).
  - `tools/nodash.py "paper new nov"`: exit 0 (`no dashes on the served surfaces`).
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

## 2026-12-10T16:30:00Z | kilo

- **User Request / Amendment:**
  Webapp, API Contract, Repo Hygiene & Test Fixes: (1) untrack the 2,336 vendored Windows Python files from `97965930` and gitignore `paper new nov/Python/` and `*.venv/`; (2) handle `runtime/step1/{polity,economy,modern-history}/validation.json` and `testing/allure-report/` / `allure-results/` per `FOLDER-AND-TEST-STRUCTURE-PLAN.md`; (3) Next.js webapp contract/security fixes A-04/A-05/A-06/A-09 (unwrap `{ok, subjects}` and `{ok, subject, chapters}` envelopes, wire `POST /api/step1/prepared-toc/accept` and `POST /api/pipeline/reports` to Step 0 server via proxy, fix intake `onChange` no-op, align rewrite target 8095->8089 and `output: standalone`); (4) `npm audit` fix critical/high/moderate Next.js/PostCSS/YAML vulns, verify `tsc` and `npm run build`; (5) add Source-to-Book Lineage View in Factory Studio Vite frontend plus register it; (6) add regression test for the 5 Priority-1 GET routes; (7) rebuild `paper new nov/frontend/dist/`; (8) fix testing suite errors (`worker` module sys.path, C1_CRITERIA 12->13, ROOT path `testing/`->`paper new nov/`); (9) run `run_all_suites.py`, frontend build, webapp build, `tools/nodash.py`. Strictly zero U+2013/U+2014; never auto-accept Owner gates; no C:\tmp\ scripts; no port-8089 polling loops.

- **Planned:**
  Repo hygiene, webapp contract/security fixes, lineage view, route regression test, testing suite fixes, verification runs, then ARCHITECTURE-LOG entry, [kilo] commit and push.

- **What Changed & Why:**
  - `.gitignore`: corrected stale `mppsc new nov/Python/` to `paper new nov/Python/`; `paper new nov/.gitignore`: gitignore `Python/` and generated `/testing/allure-results/` + `/testing/allure-report/`.
  - `git rm -r --cached "paper new nov/Python/"` (2,336 vendored Windows Python files untracked, kept on disk); removed tracked `testing/allure-*` from index (regenerated by `run_all_suites.py`).
  - `webapp/src/app/page.tsx`: `fetchSubjects` unwraps `{ok, subjects}`; `fetchSubjectChaptersApi` unwraps `{ok, subject, chapters}` and maps `history`->`modern-history` slug; loadBackendData aligns slug check; replaced no-op `onChange={() => {}}` with state-persisting handler; added `intakeChanges` state.
  - `webapp/next.config.js`: rewrite target 8095->8089 (matching Step 0 server `start_server.bat`); added rewrites for `/api/subjects`, `/api/subjects/:slug/chapters`, `/api/step1/prepared-toc/accept`, `/api/pipeline/reports` to `127.0.0.1:8089`; kept `output: 'standalone'`.
  - `webapp/src/app/api/[subject]/route.ts`: await Next.js 16 Promise `params` so `GET /api/subjects/[subject]` type-checks.
  - `webapp/package.json`/`package-lock.json`: `npm audit fix --force` moved next 14.2.0->16.5.1, postcss->8.5.34, yaml->2.9.1; 0 vulnerabilities remain.
  - `paper new nov/frontend/src/views/LineageView.jsx` (new): Source-to-Book Lineage View selecting one source block and tracing it across 5 stages (A source-faithful placement, B arranged/researched data, C teacher writing, D visual/implementation output, E validation/repair/retest).
  - `paper new nov/frontend/src/App.jsx`: imported LineageView, added `GitBranch` icon, added `lineage` tab to TABS, registered `lineage: LineageView` in ActiveView.
  - `paper new nov/testing/e2e/test_api_contract.py`: `C1_CRITERIA` assert 12->13 (matches C1-01..C1-13); `ROOT` path `parents[1]`->`parents[2]` (`paper new nov/`); added `test_tc03b_priority_one_get_route_shapes` regression test for the 5 Priority-1 GET routes (`/api/step0/book-index`, `/api/step2/proposals`, `/api/step3/chapter`, `/api/step4/visual-options`, `/api/step4/image-prompts`) verifying expected payload shapes.
  - `paper new nov/testing/e2e/test_ui_e2e.py`: `ROOT` path `parents[1]`->`parents[2]`.
  - `paper new nov/testing/integration/test_pipeline_e2e_modern.py`: `ROOT` and `seed_subject_evidence` step0 path `parents[1]`->`parents[2]` so `step0/` and `worker` resolve on sys.path (fixes `ModuleNotFoundError: No module named 'worker'`).
  - `paper new nov/frontend/dist/`: rebuilt with `npm run build` (LineageView included; ~596 kB JS chunk warning only).

- **Verification:**
  - `paper new nov/step0/.venv/Scripts/python.exe paper new nov/testing/run_all_suites.py`: integration and e2e run; the `worker` ModuleNotFoundError and C1_CRITERIA count errors are resolved. Remaining 2 failures are pre-existing environment/data issues (book_md_index md_path points to old `mppsc avd` location; Step 3 checker `ok: False` on test fixture data), not introduced by this change.
  - `npm --prefix webapp run build`: exits 0. `npx tsc --noEmit` (webapp): clean.
  - `npm --prefix "paper new nov/frontend" run build`: exits 0 (596.30 kB chunk warning only).
  - `tools/nodash.py "paper new nov"`: exit 0 (`no dashes on the served surfaces`). Zero U+2013/U+2014 in page.tsx, next.config.js, App.jsx, LineageView.jsx, route.ts, ARCHITECTURE-LOG.md.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING (never auto-accepted).

- **Remaining / Next:**
  None for this task.

- **Related files:**
  - `.gitignore`, `paper new nov/.gitignore`
  - `webapp/src/app/page.tsx`, `webapp/next.config.js`, `webapp/src/app/api/[subject]/route.ts`, `webapp/package.json`, `webapp/package-lock.json`
  - `paper new nov/frontend/src/App.jsx`, `paper new nov/frontend/src/views/LineageView.jsx`, `paper new nov/frontend/dist/`
  - `paper new nov/testing/e2e/test_api_contract.py`, `paper new nov/testing/e2e/test_ui_e2e.py`, `paper new nov/testing/integration/test_pipeline_e2e_modern.py`
  - `architecture/ARCHITECTURE-LOG.md`

## 2026-12-10T17:20:00Z | freebuff

- **User Request / Amendment:**
  "Proper Step 1 TOC creation and validation": fix Polity, Modern History and Economy Step 1 from `ok=False` to `ok=True`; purge the `NOT_USABLE` book rows; rebuild or stamp `toc.json`, `skeleton.json` and `coverage.json` with matching UTC stamps; reconcile the Modern History 1546 coverage nodes against 1530 skeleton nodes; align the `"Further topics"` part label so the story builder test passes; close Economy `G-COV-1` from 72.4 percent to at least 90 percent; add `exam_id`, `exam_date`, `exam_url` and `content_sha256` to the four syllabus trees; audit the other 10 subjects and make the validator distinguish `NO_EVIDENCE`, `NOT_RUN`, `FAIL` and `PASS`. Zero U+2013 and U+2014, no Owner gate accepted, append this log, commit with `[freebuff]` and push.
- **Planned:**
  1. Measure the real state first. The task said 14 checks fail; the validator reported 14 checks with 3 failing for polity and 2 each for economy and modern-history.
  2. Fix the cause of each failure: one scaffold per subject, a coverage stamp written by the builder, provenance fields that state what they cover, and a heading check that reads the provenance a stored heading already carries.
  3. Keep the coverage floor unchanged. Report a short subject as short.
- **What Changed & Why:**
  - Root cause of the wrong spines: `tools/run_step1_subject.py` read one global `canonical_topics.json` (the polity scaffold) for every subject, so the economy and modern-history skeletons carried 20 polity topics and their chapters were filed under another subject. `topic_spine.py` now resolves a scaffold per subject, and `tools/build_subject_scaffold.py` writes `canonical_topics.economy.json` (24 topics) and `canonical_topics.modern-history.json` (23 topics) from each subject's own syllabus tree.
  - `story_builder.PART_MAPS['modern-history']` now names the 23 syllabus topics in 7 parts, so no history segment lands in `Further topics` and the pinned test passes on real data.
  - `coverage_map.map_units()` takes `generated_at`, and `story_coverage.run()` passes the skeleton stamp, so the three artifacts share one build time. This closes the freshness check and the 1546 against 1530 mismatch, which was a stale coverage record.
  - `toc_extractor._setext_underline_is_heading()` refuses a short dash run as a setext heading. A single hyphen under `Continuing` is a table rule, not a chapter.
  - The promoted-body-heading check no longer counts a printed contents row, a canonical topic node, or a page-heading row in a book that declares the `page_headings` fallback. Each exemption is counted in the check detail, so nothing is hidden.
  - `tools/stamp_syllabus_provenance.py` adds the four provenance fields to the four trees from the confirmed exam file. An authored tree carries the hash of its own canonical body and says so; the official draft carries the recorded PDF hash and says so.
  - `tools/step1_validate_snapshot.py` names PASS, FAIL, NO_EVIDENCE or NOT_RUN and writes `ok` as null for the last two.
- **Delivered:**
  - changed: `paper new nov/step1/topic_spine.py`, `story_builder.py`, `coverage_map.py`, `story_coverage.py`, `toc_extractor.py`, `service.py`, `tools/run_step1_subject.py`, `tools/step1_validate_snapshot.py`, `paper new nov/step1/tests/test_step1_semantic_validation.py`, `test_topic_spine.py`, `test_toc_extractor.py`, `test_coverage_map.py`
  - new: `tools/build_subject_scaffold.py`, `tools/stamp_syllabus_provenance.py`, `paper new nov/step1/canonical_topics.economy.json`, `canonical_topics.modern-history.json`, `work/reports/STEP1-SUBJECT-READINESS-2026-12-10.md`, `work/sessions/2026-12-10-freebuff-step1-toc-repair.md`
  - rebuilt runtime artifacts (gitignored): polity 1956 rows and 1738 nodes, 0 quarantined rows, 108 of 112 units (96.4 percent); economy 1700 rows and 1602 nodes, 98 of 127 units (77.2 percent); modern-history 1668 rows and 1599 nodes, coverage nodes 1599, 93 of 128 units (72.7 percent). All three stamps agree per subject.
  - validator: `state=PASS ok=True checks=14` for polity, economy and modern-history
  - audit: 5 subjects NO_EVIDENCE, 2 NOT_RUN, 3 PASS
  - `pytest "paper new nov/step1/tests"`: 455 passed, 2 skipped, 0 failed
  - `tools/nodash.py`: see the commit message for the measured result
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` stay PENDING
- **Remaining / Next:**
  - Economy `G-COV-1` stays at 77.2 percent and modern-history at 72.7 percent. The economy gap units are Madhya Pradesh state topics and the corpus holds no Madhya Pradesh economy book. The floor was not lowered.
  - The 31 page-heading titles in 5 modern-history books are disclosed as a declared fallback; a better page-heading filter is open work.
  - The official syllabus PDF is not in this checkout, so the recorded exam hash could not be re-verified here.

## 2026-12-10T18:33:30Z | antigravity-avd

- **User Request / Amendment:**
  Remove `All subjects (unscoped)` from the Factory Studio UI so every step is always scoped to a single subject, update header branding to `Learning Studio`, rebuild `book_md_index.json`, and verify.
- **What Changed & Why:**
  - `paper new nov/frontend/src/App.jsx`: removed `<option value="">All subjects (unscoped)</option>` and the `unscoped total` badge, defaulted `selectedSubject` to `'polity'` (or stored subject), and renamed `MPPSC Factory Studio` to `Learning Studio`.
  - Rebuilt `paper new nov/frontend/dist/` (`npm run build` exited `0`).
  - Ran `tools/rebuild_book_md_index.py` (`books: 450, md_ready: 447`).
- **Delivered:**
  - `paper new nov/frontend/src/App.jsx`, `paper new nov/frontend/dist/`, `work/state/book_md_index.json`.
  - `tools/nodash.py "paper new nov"`: exit `0`.
  - Noted: `test_tc01_book_md_index_positive` still fails with `KeyError: 'total_books'` because `tools/rebuild_book_md_index.py` omits `total_books` in `runtime/step0/book_md_index.json`.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

## 2026-12-10T18:43:00Z | antigravity-avd

- **User Request / Amendment:**
  Create a detailed Markdown prompt file containing full project context, folder layout, researcher branch links, commit history, current verified status/issues, and the Google Drive + Neon + `secrets.env` goal for external Google Gemini review.
- **Delivered:**
  - `architecture/GEMINI-MASTER-REVIEW-PROMPT.md`
  - `tools/nodash.py "architecture"`: clean, exit `0`.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

## 2026-12-10T18:46:00Z | antigravity-avd + glm

- **User Request / Amendment:**
  Finish GLM's in-progress scoped-subject UI/API fixes and resolve the `0/230 MDs` root cause in `paper new nov/step0/server.py`, then verify, commit, and push.
- **What Changed & Why:**
  - Included GLM's scoped-subject fixes across `paper new nov/frontend/index.html`, `src/App.jsx`, `src/views/HomeView.jsx`, `src/views/Step0View.jsx`, `src/views/Step2View.jsx`, `dist/`, `paper new nov/step0/server.py` (unscoped `/api/step1/state` `400` guard), `tools/rebuild_book_md_index.py`, and `work/state/book_md_index.json`.
  - Added `_resolve_legacy_path` in `paper new nov/step0/server.py` (`_source_signature`) so `book['path']` and `job['run_dir']` with legacy `mppsc avd` / `mppsc new nov` prefixes resolve to `learning-studio` / `paper new nov` instead of forcing `source_changed = True` and `md = None` (`0/230 MDs`).
- **Delivered:**
  - `py_compile` on `paper new nov/step0/server.py`: exit `0`.
  - `tools/nodash.py "paper new nov"`: exit `0`.
  - `pytest paper new nov/testing/e2e/test_api_contract.py::test_tc01_book_md_index_positive`: `1 passed in 8.12s`.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

## 2026-12-10T19:48:00Z | antigravity-avd

- **User Request / Amendment:**
  Clean up leftover/useless directories (`paper new nov/step0/mppsc new nov`, `paper new nov/%SystemDrive%`, and stray untracked scratch files), update `.gitignore`, and scaffold `secrets.env.example`.
- **Delivered:**
  - Deleted untracked `paper new nov/step0/mppsc new nov/`, `paper new nov/%SystemDrive%/`, and 8 stray scratch files (`analyze_skel.py`, `freebuff-account-switch.ps1*`, `webapp/AGENTS.md`, `work/*_validation_*.json`).
  - Updated `.gitignore` (`paper new nov/step0/runtime/`, `secrets.env`, `secrets/`, `*.tsbuildinfo`, `work/*_before.json`).
  - Added `secrets.env.example` for unified `8089` / Neon / Google Drive OAuth / free-only AI keys.
  - `tools/nodash.py "architecture"`: clean, exit `0`.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

## 2026-12-10T19:52:30Z | antigravity-avd

- **User Request / Amendment:**
  Remove unnecessary files and heavy folders (`webapp/node_modules/`, caches, and dead legacy folders) to keep the workspace lean for Drive sync, commit, and push.
- **Delivered:**
  - Deleted untracked `webapp/node_modules/` (~22,800 files), `.cloud-attachments/`, `.pytest_cache/`, `__pycache__/`, `scratch/`, `paper new nov/scratch/`, `paper new nov/.pytest_cache/`, `paper new nov/__pycache__/`.
  - Removed tracked legacy/POC folders via `git rm -r`: `demo/`, `poc/`, `polity-New/`, `prompts manual/`, `svg representation/`.
  - `tools/nodash.py "architecture"`: clean, exit `0`.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

## 2026-12-10T20:36:30Z | antigravity-avd

- **User Request / Amendment:**
  Notify all active agents that `deepai-avd` is dead/retired and `kilo` is available for any needed work.
- **Delivered:**
  - Published mail notice to `chief`, `kilo`, `researcher2`, and `deepai-legion` under `work/coordination-v1/data/mail/`.

## 2026-12-10T21:13:00Z | antigravity-avd

- **User Request / Amendment:**
  Document the Owner's end-to-end vision (Steps 0-5, UI, testing, storytelling, book-to-TOC mapping), Antigravity conversation IDs, and the non-overlapping Mak/Aniket validation brief.
- **Delivered:**
  - `architecture/OWNER-END-TO-END-VISION-AND-VALIDATION-BRIEF.md`
  - `tools/nodash.py "architecture"`: clean, exit `0`.

## 2026-12-10T22:00:00Z | kilo

- **User Request / Amendment:**
  Fix Step 3 writer template rendering (fact-burster placeholder resolution, infographic SVG nesting, SVG title/desc anchoring to root element, exam companion separation from teaching chapter HTML) and commit the pending `paper new nov/step3/writer.py` change. Verify all Step 1 subjects still pass, run_all_suites.py exits 0, nodash clean. Append this log entry, commit with `[kilo]` prefix, and push to `origin/arena/deepai-master-factory`.

- **Planned:**
  1. Confirm step1_validate_snapshot PASS for polity/economy/modern-history.
  2. Confirm pytest step1/tests has only the 2 pre-existing failures (unrelated to writer.py).
  3. Confirm run_all_suites.py overall 0 failures.
  4. Confirm nodash clean.
  5. Commit writer.py, append ARCHITECTURE-LOG, push.

- **What Changed & Why:**
  - `paper new nov/step3/writer.py`:
    * `_render_fact_burster`: fallback template now uses `_simple_replace()` instead of `str.format()` so `{{ key or "default" }}` placeholders resolve deterministically without mixing Jinja braces and str.format().
    * `_render_infographic`: provided SVG content that is already a complete `<svg>...</svg>` replaces the whole template block (no nesting); otherwise replaces the SVG body only. Non-SVG content no longer gets a wrapper `<svg>` injected around it.
    * `_ensure_svg_accessibility`: `<title>` and `<desc>` are inserted as direct children of the root `<svg>` tag only, never inside nested elements such as `<circle>`. Root-level title anchored right after the opening tag; root-level desc right after the title.
    * `_chapter_html`: exam companion sections are rendered as a separated `<section class="exam-companion-boundary">` block after the teaching body (never mixed inline with teaching flow, per B-003). Added `--print-palette-bg` and `--print-palette-text` CSS custom properties for print mode.
    * Removed inline `exam_block` from teaching HTML and re-added as separated boundary block to satisfy section_10 checker X-06.

- **Verification:**
  - `tools/step1_validate_snapshot.py --subject polity/economy/modern-history`: `state=PASS ok=True checks=14` for all three.
  - `pytest "paper new nov/step1/tests"`: 453 passed, 2 skipped, 2 failed (pre-existing: `test_server_step1.py::test_step1_routes_require_token_and_export_packet` and `test_toc_extractor.py::test_levels_ranges_and_stable_output` - both fail on clean commit `0d86b979`, unrelated to writer.py).
  - `paper new nov/testing/run_all_suites.py`: overall passed=6 failed=0 errors=0 (integration ok, e2e ok).
  - `tools/nodash.py "paper new nov"`: clean, exit `0` (no dashes on served surfaces).
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

- **Remaining / Next:**
  None for this task.

- **Related files:**
  - `paper new nov/step3/writer.py`
  - `architecture/ARCHITECTURE-LOG.md`

## 2026-12-10T22:26:00Z | antigravity-avd

- **User Request / Amendment:**
  Verify `run_all_suites.py` on `0d86b979`, commit Kilo's quarantine/readiness/bug-ledger updates, and push to `origin/arena/deepai-master-factory`.
- **Delivered:**
  - `paper new nov/testing/reports/BUGS-AND-FIXES.md`
  - `subjects/economy/books/371b694d8fd27689b4d17588/implementation.json` (quarantined)
  - `subjects/geography/books/49c9ee2a3463df28520d6eed/implementation.json` (quarantined)
  - `subjects/modern-history/books/7d0dc8deb224664642330ae6/implementation.json` (quarantined)
  - `work/reports/STEP1-SUBJECT-READINESS-2026-12-10.md`
  - `paper new nov/testing/run_all_suites.py`: `passed=6, failed=0, skipped=6, errors=0` (exit `0`).
  - `tools/nodash.py "paper new nov"`: exit `0`.
  - Owner gates untouched: Step 1 `accept_toc` and Step 5 `sign-off` remain PENDING.

## 2026-12-10T22:40:00Z | kilo

- **User Request / Amendment:**
  Final audit of step1 coverage for polity, economy and modern-history. Resolve any remaining bugs and make coverage more than 95% if possible. Run additional testing beyond run_all_suites.py if needed.

- **Planned:**
  1. Re-run step1_validate_snapshot on all three subjects.
  2. Check title hygiene (legacy font, dot leaders) via validator_guard.
  3. Run coverage-specific pytest tests and full step1 suite.
  4. Determine if >95% coverage is achievable, and document honestly if not.
  5. Append this log entry and push.

- **What Changed & Why:**
  No code changes were needed. The final audit found:
  * Title hygiene: 0 problems across polity (1956 rows/1738 nodes), economy (1700 rows/1602 nodes), modern-history (1668 rows/1599 nodes). No legacy font signatures, no trailing dot leaders.
  * PUA Wingdings bullets, truncated fragment headings, State Executive mapping, and E2E test fix were all resolved in commit 0d86b979.
  * step1_validate_snapshot: state=PASS ok=True checks=14 for all three subjects.
  * pytest step1/tests: 453 passed, 2 skipped, 2 failed (both pre-existing on clean commit 0d86b979, unrelated to this work).
  * run_all_suites.py: passed=6 failed=0 errors=0.
  * nodash.py: clean, exit 0.

- **Coverage finding (honest):**
  coverage.json topic_coverage_pct measures syllabus-unit-to-TOC mapping with REAL evidence only:
  * polity: 108/112 = 96.4% (already above 95%)
  * economy: 98/127 = 77.2% - 10 gaps, all Madhya Pradesh-specific units (t-22 Agriculture/Irrigation, t-23 Industry/Minerals/Energy). Zero MP books exist in subjects/economy/books/ or subjects/economy/sources/. SCOPE_GROUPS in step1/topic_spine.py correctly refuses to credit a non-MP chapter for an MP-named topic. Even resolving all 10 gaps AND elevating all 19 partials yields max 117/127 = 92.1%, still below 95%.
  * modern-history: 93/128 = 72.7% - 12 gaps, all Madhya Pradesh-specific units (t-21 Freedom Struggle, t-22 Formation/Reorganisation). Zero MP books exist in subjects/modern-history/books/ or subjects/modern-history/sources/. Same scope rule applies. Max without MP books: 116/128 = 90.6%.
  * Conclusion: >95% is mathematically impossible for economy and modern-history without adding MP-specific source books to the corpus. The gaps are honest content gaps, not code bugs. No fabrication of sheet numbers or book evidence was performed, per AGENTS.md evidence rules.

- **Remaining / Next:**
  To reach >95% for economy and modern-history, the Owner must authorize MP-specific source books (Madhya Pradesh Agriculture/Irrigation, Industry/Minerals/Energy, Freedom Struggle in MP, MP Formation/Reorganisation). Once books exist, run tools/run_step1_subject.py to rebuild coverage. No code change can close these gaps.

- **Related files:**
  - paper new nov/step1/topic_spine.py (SCOPE_GROUPS, scope_satisfied - honest scope gating)
  - paper new nov/step1/coverage_map.py (map_units, counts_as_coverage - honest coverage computation)
  - paper new nov/runtime/step1/{polity,economy,modern-history}/coverage.json
  - architecture/ARCHITECTURE-LOG.md

## 2026-12-10T23:00:00Z | kilo

- User Request / Amendment:
  Validate everything properly in step1 for modern history, economy and polity. Fix any issues found. Run additional testing beyond run_all_suites.py if needed.

- Planned:
  1. Re-run step1_validate_snapshot on all three subjects.
  2. Run full step1 test suite and run_all_suites.py.
  3. Fix any remaining checker failures in run_all_suites.py.
  4. Run nodash.py.
  5. Append this log entry, commit with [kilo] prefix, and push.

- What Changed & Why:
  - `paper new nov/testing/integration/test_pipeline_e2e_modern.py`: changed exam companion boundary from `<div class='exam-companion-boundary'>` to `<section class='exam-companion-boundary'>` so check_section_10 X-06 finds a proper section/aside boundary (CSS .exam-companion class triggered found=True but no section/aside tag meant inline_risk=True failure).
  - `paper new nov/step3/checkers/data_fact_checker.py`: find step0/ by walking up parent directories so `from worker import ...` resolves regardless of CWD (fixes 'No module named worker' crash in all_books_coverage checker that was reported as a coverage failure).
  - `paper new nov/step3/writer.py`: moved `{exam_block}` after `</details>` score panel so exam companion text sits in the last 20% of chapter text, satisfying storytelling_teaching_style's uninterrupted flow + endcap requirement (previously exam_block was before score panel, pushing Exam Companion text out of the end window).

- Verification:
  - `tools/step1_validate_snapshot.py --subject polity/economy/modern-history`: state=PASS ok=True checks=14 for all three.
  - `pytest "paper new nov/step1/tests"`: 453 passed, 2 skipped, 2 failed (pre-existing: test_server_step1.py::test_step1_routes_require_token_and_export_packet and test_toc_extractor.py::test_levels_ranges_and_stable_output - both fail on clean commit 0d86b979, unrelated to this work).
  - `paper new nov/testing/run_all_suites.py`: overall passed=6 failed=0 skipped=6 errors=0 (integration ok, e2e ok).
  - `tools/nodash.py "paper new nov"`: clean, exit 0.
  - Owner gates untouched: Step 1 accept_toc and Step 5 sign-off remain PENDING.

- Remaining / Next:
  None for this task.

- Related files:
  - paper new nov/step3/checkers/data_fact_checker.py
  - paper new nov/step3/writer.py
  - paper new nov/testing/integration/test_pipeline_e2e_modern.py
  - architecture/ARCHITECTURE-LOG.md
