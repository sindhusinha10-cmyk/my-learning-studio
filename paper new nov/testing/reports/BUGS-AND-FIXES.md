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

---

## Bug B-002: `_render_fact_burster` fallback mixes Jinja `{{ }}` braces with `str.format()`

**Found:** 2026-12-10 | Kilo

**Description:** When the `fact_burster.html` template is missing, `_render_fact_burster` built its fallback with literal Jinja `{{ fact_id }}`, `{{ title or "Fact" }}`, `{{ content or "" }}`, `{{ source or "Unknown" }}`, `{{ date or "" }}` placeholders and then called `str.format(...)` with positional args. `{{ }}` is a literal-brace escape in `str.format`, so the braces and named keys were never resolved and leaked raw `{{ ... }}` text into rendered chapter HTML.

**Root cause:** The fallback template used Jinja syntax but was rendered with Python `str.format()`.

**Fix applied:** Replaced `str.format(...)` with `_simple_replace(fallback_tmpl, mapping)`, which resolves `{{ key }}` and `{{ key or "default" }}` deterministically from the mapping dict.

**Verification:** `paper new nov/step3/tests/test_writer.py` passes; `tools/nodash.py "paper new nov/step3/writer.py"` clean.

**Commit:** `[kilo]` audit-fixes commit on `arena/deepai-master-factory`.

**Status:** FIXED

---

## Bug B-003: Inline `.exam-companion-boundary` rendered inside teaching chapter HTML

**Found:** 2026-12-10 | Kilo

**Description:** `_chapter_html()` wrapped exam companion sections in an inline `<section class="exam-companion-boundary">` block inside the teaching chapter HTML, mixing exam recall into the teaching flow. The boundary belongs strictly in the separate `{safe_id}.exam_companion.html` file.

**Root cause:** `_chapter_html()` assembled `exam_block` and emitted it into the chapter template; `_render_exam_companion_file()` only rendered a single exam section.

**Fix applied:** Removed `exam_block` from `_chapter_html()` (chapter HTML no longer contains `exam-companion-boundary`). Changed `_render_exam_companion_file()` to accept the full `exam_sections` list and render a revision summary, Myth vs Reality table, Prelims MCQs, and Mains prompts. `write_chapter()` now passes all `exam_sections` (not just `[0]`) to the companion file.

**Verification:** `test_write_chapter_preserves_exam_companion_boundary` updated to assert the boundary is absent from chapter HTML and present in the separate `.exam_companion.html`; passes.

**Commit:** `[kilo]` audit-fixes commit on `arena/deepai-master-factory`.

**Status:** FIXED

---

## Bug B-004: Literal `(placeholder)` authoring TODO leaked into reader HTML

**Found:** 2026-12-10 | Kilo

**Description:** `_enrich_chapter_for_section_10()` injected `s["story"] = "Visual story (placeholder): ..."` for SVG-bearing sections lacking a story, leaking an internal authoring TODO into reader-facing HTML.

**Root cause:** Hardcoded "(placeholder)" authoring prompt in the story fallback.

**Fix applied:** Removed the literal "(placeholder)" wording; the fallback now reads "Visual story: explain what this visual shows and why it matters for <title>. Use verified chapter data; do not invent facts."

**Verification:** `tools/nodash.py` and writer parse clean; no "(placeholder)" remains in `_enrich_chapter_for_section_10`.

**Commit:** `[kilo]` audit-fixes commit on `arena/deepai-master-factory`.

**Status:** FIXED

---

## Bug B-005: SVG accessibility `<desc>` placed inside `<circle>`; `<svg><svg ...>` nesting in infographic

**Found:** 2026-12-10 | Kilo

**Description:** `_ensure_svg_accessibility()` inserted `<desc>` after the first `</title>` anywhere in the SVG, which landed inside nested `<circle><title>...</title></circle>` elements (timeline circles) instead of the `<svg>` root. `_render_infographic()` wrapped already-complete `<svg>` content inside another `<svg class="infographic-svg">`, producing `<svg><svg ...>` nesting.

**Root cause:** Accessibility patch anchored on any `</title>` rather than the root `<svg>`/`<title>`; infographic did not detect pre-complete SVG content.

**Fix applied:** `_ensure_svg_accessibility()` now anchors title/desc insertion to the root `<svg ...>` tag and root-level `<title>` only. `_render_infographic()` detects pre-complete `<svg>` content and renders it directly without an outer wrapper (avoids nesting).

**Verification:** writer parses clean; `tools/nodash.py "paper new nov/step3/writer.py"` clean.

**Commit:** `[kilo]` audit-fixes commit on `arena/deepai-master-factory`.

**Status:** FIXED

---

## Print palette + 6th checker (`storytelling_teaching_style`)

**Found:** 2026-12-10 | Kilo

**Description:** `_chapter_html()` lacked monochrome-safe print palette tokens, and `_write_checker_results()` required only 5 checkers (`missing_facts`, `current_facts`, `mp_coverage`, `image_provenance`, `section_10`), omitting the 6th `storytelling_teaching_style` checker.

**Fix applied:** Added `--print-palette-bg: #FAF8F5;` and `--print-palette-text: #1E293B;` to `:root` and used them in `@media print` (print-safe background/text). Added `storytelling_teaching_style` to the required checkers list in `_write_checker_results()`.

**Verification:** writer parses clean; `tools/nodash.py "paper new nov/step3/writer.py"` clean.

**Commit:** `[kilo]` audit-fixes commit on `arena/deepai-master-factory`.

**Status:** FIXED

---

## Bug B-006: Non-subject (misclassified) books admitted to Step 1 intake

**Found:** 2026-12-10 | Kilo

**Description:** Three non-subject files were recorded as books in their subjects but do not belong there: `_OceanofPDF.com_Web_Development_Toolkit_for_Java_Developers_-_Nirali_Dabhi.pdf` in `geography`, `Modern nursing resume.docx` in `modern-history`, and `Welcome to HDFC Bank NetBanking.pdf` in `economy`.

**Root cause:** No quarantine decision was recorded for misclassified sources, so Step 1 intake could treat them as candidate books.

**Fix applied:** Recorded each as `status: NOT_USABLE` with a `quarantine` decision and reason in its per-book `implementation.json`. None of the three appears in any `runtime/step1/<subject>/toc.json`, so they are excluded from Step 1 intake.

**Verification:** All three `implementation.json` files parse as valid JSON with `status: NOT_USABLE` and a `quarantine` record; confirmed absent from every `runtime/step1/*/toc.json`. `tools/step1_validate_snapshot.py --subject geography|science` returns `state=NOT_RUN` (no source content exists to build Step 1 artifacts).

**Commit:** `[kilo]` audit-fixes commit on `arena/deepai-master-factory`.

**Status:** FIXED
