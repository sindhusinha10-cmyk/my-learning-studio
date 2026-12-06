# Step 3 stories, acceptance criteria and tests

Status: AUTHOR DRAFT written by the coordinating session. Authoring is not validation. Test results quoted here are one observed run on one revision.

## 1. Scope and sources

Scope: Step 3, the teaching surface that renders approved chapter structure into reader HTML, accessible diagrams, a separate exam companion, an image brief lane and the six review checkers.

Sources inspected (paths relative to the package root `mppsc new nov`):
- `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` sections 5 (`X-01` to `X-06`), 6 (gate rules 3 and 4) and the `C3-01` to `C3-12` rows, especially `C3-08` (static, JavaScript disabled), `C3-09` (print), `C3-10` (dashes), `C3-11` (companion separation) and `C3-12` (visual semantics).
- `AGENTS.md` section 3.1 (free-form teaching, banned `phase-*` modules), 3.2 (visuals, illustration is not evidence, provenance and rights) and 3.3 (separate exam companion, no rigid marker bands).
- `step3/writer.py`: `_safe_text`, `_ensure_svg_accessibility`, `_wrap_svg_with_story`, `_has_exam_companion_section`, `_render_exam_companion_file`, `_render_image_blueprint`, `render_section`, `_collect_svg`, `_collect_image`.
- `step3/templates/svg/*.svg` (five templates).
- `step3/checkers/__init__.py` and the modules `section_10`, `mp_coverage`, `current_facts`, `image_provenance`, `missing_facts`, `run_all`.

Not inspected in depth: any real rendered chapter of the book, a browser or screen reader run, and any paid or live image generation.

Test isolation: every test calls the writer on in memory dictionaries and reads shipped templates. No network, no subprocess, no image generation.

## 2. User stories

- US-S3-01: As a reader using a screen reader, I need every diagram to carry a title and a description and a short story right below it.
- US-S3-02: As the typography owner, I need shipped diagram templates to be well formed and dash free.
- US-S3-03: As a reader, I need the banned compulsory presentation modules kept out of the teaching surface.
- US-S3-04: As an aspirant, I need the exam companion as its own document with revision, myth versus reality, prelims and mains material, without invented marker bands.
- US-S3-05: As a maintainer, I need companion presence detected from structure rather than from prose length.
- US-S3-06: As a reader, I need a rendered diagram section to combine an accessible SVG with its story.
- US-S3-07: As the image owner, I need an image brief that says the artefact is illustration, not evidence, and records rights or provenance.
- US-S3-08: As a reviewer, I need the six checkers to exist and be runnable together.
- US-S3-09: As the typography owner, I need clean input to render without a forbidden dash.
- US-S3-10: As a maintainer, I need this document and the executable index to agree.

## 3. Acceptance criteria

| ID | Criterion question | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-S3-01 | Does a diagram gain a title and description, and does its story sit directly below it? | C3-12, section 3.2 | PASS only if both text equivalents are present once and the story follows the closing SVG tag within a short gap | TC-S3-01, TC-S3-02 |
| AC-S3-02 | Are the shipped diagram templates well formed and dash free? | C3-10, C3-12 | PASS only if each template parses as XML and contains no U+2013 or U+2014 | TC-S3-03 |
| AC-S3-03 | Are the banned `phase-*` modules absent from the writer? | C3-01, section 3.1 | PASS only if none of the five banned class names appears in the writer source | TC-S3-04 |
| AC-S3-04 | Is the exam companion a separate document with revision, myth, MCQ and Mains material and no rigid marker bands? | C3-11, section 3.3 | PASS only if the companion document carries all four material types and no `3 mark`, `5 mark` or `11 mark` string appears in the writer | TC-S3-05, TC-S3-06 |
| AC-S3-05 | Is companion presence detected from structure? | C3-11 | PASS only if an empty or prose only chapter reports false and a typed companion section reports true | TC-S3-07 |
| AC-S3-06 | Does a rendered diagram section combine an accessible SVG with its story below it? | C3-12 | PASS only if the rendered section has a title and description and the story appears after the closing SVG tag | TC-S3-08 |
| AC-S3-07 | Does an image brief state illustration, not evidence, and record rights or provenance? | section 3.2 of AGENTS.md | PASS only if the brief text declares illustration or not evidence and records rights, provenance or a licence | TC-S3-09 |
| AC-S3-08 | Do the six checkers exist and can they be run together? | gate rule 4 | PASS only if each `check_*` entry point is callable and the aggregate entry point is callable | TC-S3-10 |
| AC-S3-09 | Does clean input render without a forbidden dash? | C3-10 | PASS only if a plain paragraph renders with no U+2013 or U+2014 | TC-S3-11 |
| AC-S3-10 | Do this document and the executable index agree? | X-02 | PASS only if every indexed test exists, ids match, sections 1 to 7 exist and the file has no forbidden dash | TC-S3-12 |

## 4. Implementation questions

- IQ-S3-01: Is `role="img"` or `aria-label` required on a diagram, or are `<title>` and `<desc>` sufficient? Observed: `_ensure_svg_accessibility` adds only `<title>` and `<desc>`. This suite therefore requires the two text equivalents and does not fail the absence of a role attribute.
- IQ-S3-02: What is the minimum rendered text size in the shipped SVG templates? No `font-size` declaration exists in any of the five templates, so the `>= 12px` legibility rule cannot be verified from source and stays NOT_RUN.
- IQ-S3-03: Does the writer refuse an upstream em dash? Observed: `_safe_text` passes U+2013 and U+2014 through unchanged. The dash guard lives in Step 4 assembly, which raises `ValueError`.
- IQ-S3-04: Does an image brief currently record rights or provenance? Observed: no. The brief renders a caption, a note and one definition list entry. It carries neither an illustration label nor a rights field. This is reported as a defect.
- IQ-S3-05: Which of the five visual templates is chosen for a given topic? Selection is by item type in `render_section`, not by a documented rule.
- IQ-S3-06: Is a prelims MCQ answer validated against the option list? Observed: the answer is rendered as given. No validation of the answer value was found.
- IQ-S3-07: Does the companion file embed the chapter stylesheet or stand alone? Observed: it renders its own document with inline styles.
- IQ-S3-08: Do the six checkers share one result shape? Observed: each returns a result object with a name, a verdict and a list of findings, and `run_all` aggregates them. Field level agreement was not asserted here.

## 5. Test cases

| TC | Test | What it proves |
| :--- | :--- | :--- |
| TC-S3-01 | `test_tc_s3_01_svg_gains_title_and_desc` | A bare SVG gains one title and one description, and a second call does not duplicate them |
| TC-S3-02 | `test_tc_s3_02_story_sits_directly_under_the_svg` | The story follows the closing SVG tag with a short gap |
| TC-S3-03 | `test_tc_s3_03_templated_svgs_are_valid_xml_and_dash_free` | Every shipped template parses as XML and has no forbidden dash |
| TC-S3-04 | `test_tc_s3_04_no_banned_phase_classes` | None of the five banned class names is in the writer |
| TC-S3-05 | `test_tc_s3_05_exam_companion_is_its_own_document` | The companion document carries myth, MCQ and Mains material |
| TC-S3-06 | `test_tc_s3_06_no_rigid_marker_bands` | No `3 mark`, `5 mark` or `11 mark` string is imposed |
| TC-S3-07 | `test_tc_s3_07_exam_companion_detection` | Detection is structural, not prose length based |
| TC-S3-08 | `test_tc_s3_08_rendered_svg_item_is_accessible_with_story` | A rendered diagram section has both text equivalents and a story below it |
| TC-S3-09 | `test_tc_s3_09_image_brief_declares_illustration_and_rights` | The image brief declares illustration and records rights. Currently FAILS |
| TC-S3-10 | `test_tc_s3_10_six_checkers_are_present_and_runnable` | All five `check_*` functions and the aggregate entry point are callable |
| TC-S3-11 | `test_tc_s3_11_clean_rendering_has_no_forbidden_dash` | A plain paragraph renders with no forbidden dash |
| TC-S3-12 | `test_tc_s3_12_story_document_and_index_agree` | This document and `STORY_INDEX` agree, sections 1 to 7 exist, no forbidden dash |

## 6. How to execute

```
python -m pytest "mppsc new nov/step3/tests/test_story_acceptance_s3.py" -v
python "mppsc new nov/testing/score_stories.py" --step 3
```

## 7. BLOCKED, NOT_RUN and known limits

- FAIL observed: TC-S3-09 reports that the image brief has no illustration label and no rights or provenance field. The section 3.2 requirement is unmet on this revision.
- NOT_RUN: minimum rendered text size (`>= 12px`), overlap detection and monochrome proof for the five SVG templates. No `font-size` declaration and no renderer output were available, so legibility is unverified rather than passed.
- NOT_RUN: browser and screen reader behaviour, keyboard traversal and an actual print proof of a rendered chapter.
- BLOCKED: any real rendered Modern History chapter. No accepted Step 2 ledger exists in this checkout, so the writer has only been exercised on in memory dictionaries.
- Limit: these tests check rendering structure. They do not check that a diagram is factually correct, that geography is right, or that the companion teaches examination technique well.
- Limit: the checker presence test proves the entry points exist and are callable. It does not prove that any checker result is correct or that a run was executed on a real chapter.