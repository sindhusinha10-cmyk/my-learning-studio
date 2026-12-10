# Use Cases, User Stories and Positive / Negative Test Cases

Scope: `mppsc new nov/` from Step 0 to Step 5. This file is the index. The detailed User Stories, Acceptance Criteria, Implementation Questions and Test Case rows for one step live in that step own story file under `mppsc new nov/testing/stories/`.

Every verdict in this repository uses the vocabulary from `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md`: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `PENDING`. A `PASS` is a criterion check on one revision. It is never a chapter acceptance, and it never grants the Owner gates at Step 1 (`accept_toc`) or Step 5 (`sign-off`).

## 1. Use Cases

| ID | Use Case | Actor | Scope |
| :--- | :--- | :--- | :--- |
| **UC-01** | Step 0 Catalog & Book-to-MD Discovery | Owner / AI | `book_md_index.json`, `/api/state`, `/api/catalog`, `/api/step0/book-index` |
| **UC-02** | Step 0 Security & Access Control | Owner | `127.0.0.1` binding, `X-Step0-Token` CSRF protection, encrypted PDF non-bypass |
| **UC-03** | Step 1 Consolidated TOC & `C1-01..C1-12` Gate | Owner / AI | `/api/step1/state`, `/api/step1/build`, `/api/step1/toc/merge`, `/api/step1/toc/accept` |
| **UC-04** | Step 2 Source Placement & `C2-01..C2-12` + Full HTML | Owner / AI | `/api/step2/state`, `/api/step2/html`, `_require_gate()` |
| **UC-05** | Step 3 Teacher Writing, Rounds 1-4 & Section 10 Checkers | Owner / AI | `writer.py`, `revisions.py`, `run_all.py`, `/api/step3/revise` |
| **UC-06** | Step 4 Multi-Option Visual Approval, Assembly & PDF Proof | Owner | `visual_options.py`, `assemble.py`, `pdf_proof.py`, `/api/step4/*` |
| **UC-07** | Step 5 Fail-Closed Acceptance Gate | Owner / Auditor | `acceptance_gate.py`, `/api/step5/manifest`, `/api/step5/sign-off` |
| **UC-08** | Modern History End-to-End Book Production | Owner / AI | Full pipeline `Step 0 -> Step 1 -> Step 2 -> Step 3 -> Step 4 -> Step 5` |
| **UC-09** | Smart Intake and Subject Hub | Owner / AI | `/api/intake/suggest-subject`, `/api/intake/assign`, `/api/pipeline/subject-status`, subject scoped Studio views |
| **UC-10** | Per-Subject Report Ledger and Step Gate | Owner / Validator | `step0/subject_pipeline.py`, `step0/audit_log.py`, Implementation / Testing / Validation badges |
| **UC-11** | Story, Acceptance Criterion and Test Case Suite | Validator | `testing/stories/STEP<N>-STORIES-AC-TESTS.md`, `step<N>/tests/test_story_acceptance_s<N>.py`, `testing/score_stories.py` |
| **UC-12** | Durable Test Evidence and Owner Decision | Owner / Validator | `testing/run_all_tests.py`, `testing/persist_test_reports.py`, `runtime/reports/subjects/<subject>/<step>/<kind>/` |

---

## 2. Domain skills that every story must enforce

Four skill specifications apply from Step 1 to Step 5. Each one is measurable, so each one appears as an Acceptance Criterion in the step story file, not as a stylistic wish.

### 2.1 Storytelling skill

| Requirement | Measurable check |
| :--- | :--- |
| Documentary narrative flow (History Connect and Alif Laila style) paired with Bookstawa frame clarity | The chapter carries an opening that states a real historical stake or contradiction, then backstory, turning point and mechanism, consequences, and contested accounts or qualifications. Checked by `step3/checkers/section_10.py` and `step3/explanation_scorer.py`. |
| Zero invented scenes, dialogue or motives | No quoted speech that no source records. A chapter that invents dialogue fails the check and is never repaired by adding a disclaimer. |
| Zero banned presentation templates | No `phase-trigger`, `phase-mech`, `phase-mechanism`, `phase-outcome` or `phase-trap` classes or headings in accepted learner content. |
| MP and regional depth | `step3/checkers/mp_coverage.py` must find a Central Provinces or MP perspective woven into the national narrative, not appended as a separate box. |
| Dated current affairs separation | A current affairs bridge carries an explicit `as-of` date (checked by `step3/checkers/current_facts.py`) and never sits inside the historical narrative as if it were past fact. |

### 2.2 Answer writing and exam companion skill

| Requirement | Measurable check |
| :--- | :--- |
| Main narrative stays uninterrupted | Revision summaries, myth versus reality tables, Prelims questions and Mains prompts are not placed inside the teaching body. |
| Separate companion file | `step3/writer.py` emits `_render_exam_companion_file(...)` as a separate `.exam_companion.html`, and `_has_exam_companion_section(...)` confirms the section exists. |
| No invented examination pattern | No fabricated PYQ attribution, no guaranteed scoring rubric, and no hard coded 3, 5 or 11 marker band presented as the official pattern. |

### 2.3 SVG skill

| Requirement | Measurable check |
| :--- | :--- |
| Purposeful inline SVG | Several inline `<svg>` elements per chapter (map, causal flow, timeline, comparison, logistics), each chosen because it explains that question. |
| Story directly underneath each SVG | `_wrap_svg_with_story(...)` places a short story directly after the SVG. A test asserts the story element follows the SVG in document order, not above it and not in another section. |
| Legible and accessible | Text at 12px or larger, no overlapping labels, `role` and `title` or `desc` present through `_ensure_svg_accessibility(...)`, plus a semantic text equivalent. |
| Print safe | Monochrome safe styling on `#FAF8F5` and `#1E293B`. |

### 2.4 Image skill

| Requirement | Measurable check |
| :--- | :--- |
| Brief when no admitted free image route is available | A complete image brief exists: placement trigger, the narrative gap it solves, text free composition, factual constraints and exclusions, caption, alt text, semantic equivalent and print treatment. |
| No decorative quota | No fixed number of images per topic. An image that solves nothing is a defect, not a bonus. |
| Honest provenance | Generated imagery is labelled illustration, not evidence. `step3/checkers/image_provenance.py` checks provenance and rights before use. |

---

## 3. Story, Acceptance Criterion, Implementation Question and Test Case layer

Each step has one story file and one executable test module. The test module declares a `STORY_INDEX` table that maps every test function to its Acceptance Criterion, and a meta test checks that the story file and the index agree.

| Step | Story, AC and question file | Executable test module | Required acceptance themes |
| :--- | :--- | :--- | :--- |
| **Step 0** | `testing/stories/STEP0-STORIES-AC-TESTS.md` | `step0/test_story_acceptance_s0.py` | Per subject PDF and MD reconciliation, encrypted PDF `c38db46907ebdd9b78be7d9d` marked `BLOCKED` and never opened, subject scoped counts, 90 percent test rule, Allure HTML and JSON persisted through `audit_log.save_report(..., subject_id=...)` |
| **Step 1** | `testing/stories/STEP1-STORIES-AC-TESTS.md` | `step1/tests/test_story_acceptance_s1.py` | Clean Topic to Subtopic hierarchy against `canonical_topics.json`, cross book coverage and explicit gaps, zero fabricated page numbers (printed label and PDF sheet are separate observed fields), 90 percent test rule, Owner `accept_toc` gate preserved and never auto accepted |
| **Step 2** | `testing/stories/STEP2-STORIES-AC-TESTS.md` | `step2/tests/test_story_acceptance_s2.py` | Verbatim source bound passages with true locators, conflicting accounts preserved, MP and regional gaps flagged, OCR and inference labelled, `HELD_STEP3` marker, 90 percent test rule |
| **Step 3** | `testing/stories/STEP3-STORIES-AC-TESTS.md` | `step3/tests/test_story_acceptance_s3.py` | Section 2.1 to 2.4 of this file plus `C3-01` to `C3-12`, four part scores at 90 percent or better (coverage, current affairs, way of answer and explanation quality, visual and image and zero dash), separate `.exam_companion.html` |
| **Step 4** | `testing/stories/STEP4-STORIES-AC-TESTS.md` | `step4/tests/test_story_acceptance_s4.py` | Static HTML complete with JavaScript disabled, monochrome print safe CSS, PDF proof generated, no external network asset, 90 percent test rule |
| **Step 5** | `testing/stories/STEP5-STORIES-AC-TESTS.md` | `step5/tests/test_story_acceptance_s5.py` | End to end API, UI and content quality regression through `testing/run_all_tests.py`, 90 percent test rule, Owner `sign-off` gate preserved and failing closed with `HELD_STEP3` when owner acceptance is absent |

Score any step with:

```
python "mppsc new nov/testing/score_stories.py"
python "mppsc new nov/testing/score_stories.py" --step 1
```

Strict score counts a criterion as met only when its own test ran and passed. `BLOCKED` and `NOT_RUN` are not passes. Results are written to `runtime/testing/stories-score.json` and `runtime/testing/stories-score.md`.

Observed result on this revision (recorded by `score_stories.py`, strict counting):

| Step | Acceptance criteria | Test functions | Strict score | BLOCKED | NOT_RUN | Open CRITICAL or HIGH | 90 percent bar |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Step 0 | 16 | 18 | 100.0 percent | 0 | 0 | 0 | met |
| Step 1 | 13 | 16 | 100.0 percent | 0 | 0 | 0 | met |
| Step 2 | 12 | 12 | 100.0 percent | 0 | 0 | 0 | met |
| Step 3 | 10 | 12 | 100.0 percent | 0 | 0 | 0 | met |
| Step 4 | 8 | 12 | 100.0 percent | 0 | 0 | 0 | met |
| Step 5 | 9 | 12 | 100.0 percent | 0 | 0 | 0 | met |

Two defects were found by these tests during the first pass and repaired before the recorded score: the Step 3 image brief carried neither an illustration label nor a rights or provenance field, and the Step 4 reading surface did not use the monochrome palette `#FAF8F5` and `#1E293B`. Both were repaired in code. Neither test was relaxed.

Full suite on commit bee46207: 408 passed, 0 failed, 9 skipped in 294 s (pytest over `mppsc new nov`; `testing/run_all_tests.py --full` writes JUnit XML and converts it to Allure JSON and HTML under `runtime/testing/`).

Step 1 was validated by a separate session from the authors and the fixer. That report is `runtime/testing/step1-retest-validation.md` and its verdict governs the Step 1 gate, not this table. The deterministic Step 1 subject validation and testing reports are written as `BLOCKED` on hosts that do not carry `runtime/step1/toc.json` and `skeleton.json`, because those artifacts are gitignored and live only in the runtime of the host that built the 446 node TOC. They are not failures of the content and not passes either.
---

## 4. System level positive and negative test cases

| TC ID | Type | Scenario | Expected Result | Automated Script |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Positive | Load `book_md_index.json` | Books indexed with verified `book.md` on disk | `test_api_contract.py` |
| **TC-02** | Negative | Encrypted PDFs (`Vision_2021_Ancient_History`, `Vision_2021_Modern_History`) | Marked `FAILED`/`ERROR` encrypted, never `md_ready=true` | `test_api_contract.py` |
| **TC-03** | Positive | Live `GET` endpoints (`/`, `/api/state`, `/api/step0..5/*`) | All return `HTTP 200` with valid JSON / React HTML | `test_api_contract.py` |
| **TC-04** | Negative | `POST /api/step1/toc/merge` without `X-Step0-Token` | Fails closed with `HTTP 403` | `test_api_contract.py` |
| **TC-05** | Negative | `GET /api/step2/html?book_id=../bad` (invalid/traversal `book_id`) | Rejected with `HTTP 400` | `test_api_contract.py` |
| **TC-06** | Positive | Step 1 `C1-01..C1-12` & Step 2 `C2-01..C2-12` definitions | Both contain 12 structured criteria items | `test_api_contract.py` |
| **TC-07** | Negative | Step 2 placement before Step 1 Owner acceptance | Raises `GateError` (`STEP1_NOT_ACCEPTED`) | `test_pipeline_e2e_modern.py` |
| **TC-08** | Positive | Modern History E2E `Step 3 -> Step 4 -> Step 5` in isolated `tmp_path` | Generates static HTML, checks Section 10, selects visuals, assembles `book.html`, renders PDF (if engine available) | `test_pipeline_e2e_modern.py` |
| **TC-09** | Negative | Step 3 chapter with em-dash (`U+2014`) or missing MP context | Section 10 / `mp_coverage` checker flags failure | `test_pipeline_e2e_modern.py` |
| **TC-10** | Negative | Step 5 `acceptance_gate.py` without `owner_acceptance.json` | Fails closed with `HELD_STEP3` (never auto-accepts) | `test_pipeline_e2e_modern.py` |
| **TC-11** | Positive | Step 5 `acceptance_gate.py` with valid manifest, checkers, and Owner sign-off | Returns `ACCEPTED` | `test_pipeline_e2e_modern.py` |
| **TC-12** | Positive | React UI bundle & Matte Light/Dark CSS variables | Serves `index.html` with `csrf-token`, `[data-theme="light"]`, `[data-theme="dark"]` | `test_ui_e2e.py` |
| **TC-13** | Negative | Non-existent API route `GET /api/does-not-exist` | Returns `404` JSON error | `test_ui_e2e.py` |

---

## 5. Running the suites

From the repository root:

```
python -m pytest "mppsc new nov/step1/tests" -v
python "mppsc new nov/testing/run_all_tests.py" --full
python "mppsc new nov/testing/score_stories.py"
python tools/verify_zero_dash.py
```

`run_all_tests.py` writes `runtime/testing/latest_summary.json`, `runtime/testing/junit.xml` and `runtime/testing/allure-summary.html`. It writes Allure result JSONs itself when `allure-pytest` is not installed, so real counts are always recorded. When the `allure` command line tool is present it also generates the full Allure report.

To persist evidence for one subject and step:

```
python "mppsc new nov/testing/persist_test_reports.py" --subject modern-history --step step1 --kind validation
```

Reports land under `runtime/reports/subjects/<subject>/<step>/<kind>/` as a SHA-256 bound JSON file plus an Allure HTML twin. The report records `owner_decision: PENDING`, because a persisted test report is evidence, not an Owner decision.

---

## 6. Limits of this suite

- A passing suite proves that the automated checks ran and agreed. It does not prove factual accuracy, source completeness, reader understanding or print quality.
- Tests that cannot execute because a named dependency is absent are marked `BLOCKED` with the reason, never silently skipped into a pass.
- The Owner gates at Step 1 (`accept_toc`) and Step 5 (`sign-off`) remain human decisions. No automated result opens them.