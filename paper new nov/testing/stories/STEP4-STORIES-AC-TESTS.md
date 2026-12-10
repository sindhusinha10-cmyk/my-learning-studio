# Step 4 stories, acceptance criteria and tests

Status: AUTHOR DRAFT written by the coordinating session. Authoring is not validation. Test results quoted here are one observed run on one revision.

## 1. Scope and sources

Scope: Step 4, assembly of the static reading surface and the print proof from reviewed chapter HTML.

Sources inspected (paths relative to the package root `mppsc new nov`):
- `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` sections 1, 5 (`X-01` to `X-06`) and 6 (gate rule 4 and 5), plus `C3-08`, `C3-09` and `C3-10` which assembly must not break.
- `AGENTS.md` section 3.2 and 3.3 for the print surface, monochrome palette and separate exam companion rules.
- `step4/assemble.py`: `build_book`, `_validate_deterministic`, `_toc`, `_clean_title`, `_slug`, `_is_sample_or_test_chapter`, and the dash guard at `assemble.py:370` that raises `ValueError` when generated output contains U+2013 or U+2014.
- `step4/pdf_proof.py`: `build_proof_html`, `build_proof_pdf`, `PdfEngineUnavailable`, `_add_heading_ids`.
- `step4/visual_options.py`: `_default_options`, `get_all_candidates`, `load_decisions`, `select_visual_options`.

Not inspected in depth: any real assembled Modern History book, the visual decision ledger of a live topic, and an actual PDF render on this machine (no WeasyPrint and no Edge headless PDF engine at test time).

Test isolation: every test writes only under pytest `tmp_path`. No network, no subprocess.

## 2. User stories

- US-S4-01: As a reader, I need every chapter present exactly once with a working contents anchor, and the exam companion kept in its own module.
- US-S4-02: As a reader with JavaScript disabled and no network, I need the book to be complete and self contained.
- US-S4-03: As the typography owner, I need a forbidden dash in a chapter to stop assembly instead of being rewritten silently.
- US-S4-04: As a print owner, I need a print stylesheet with page breaks and a monochrome-safe palette.
- US-S4-05: As an auditor, I need a rebuild of the same input to be byte identical, so the hash names the revision.
- US-S4-06: As the Owner reviewing a proof, I need the print proof to carry page rules and a contents list.
- US-S4-07: As the Owner choosing visuals, I need several options per topic and a persisted decision.
- US-S4-08: As a maintainer, I need this document and the executable index to agree.

## 3. Acceptance criteria

| ID | Criterion question | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-S4-01 | Is every chapter assembled once, anchored, with the exam companion kept separate? | C3-08, gate rule 4 | PASS only if both chapters, both anchors and the companion boundary class are present | TC-S4-01, TC-S4-02 |
| AC-S4-02 | Does the book work with JavaScript disabled and without network assets? | C3-08 | PASS only if no script tag and no remote URL survive assembly | TC-S4-03, TC-S4-04 |
| AC-S4-03 | Is a forbidden dash refused instead of silently rewritten? | C3-10, X-02 | PASS only if a chapter carrying U+2014 raises `ValueError` and clean input stays dash free | TC-S4-05, TC-S4-06 |
| AC-S4-04 | Does the print surface carry print rules, page breaks and the monochrome palette? | C3-09 | PASS only if `@media print`, a page break rule and both `#FAF8F5` and `#1E293B` appear | TC-S4-07, TC-S4-08 |
| AC-S4-05 | Is assembly deterministic for the same input? | X-01, X-06 | PASS only if two independent builds are byte identical | TC-S4-09 |
| AC-S4-06 | Does the print proof carry page rules and a contents list? | C3-09 | PASS only if `@page` and a contents list appear in the proof HTML | TC-S4-10 |
| AC-S4-07 | Are several visual options offered with a persisted decision? | section 3.2 of AGENTS.md | PASS only if at least two options are offered and decisions load as a mapping | TC-S4-11 |
| AC-S4-08 | Do this document and the executable index agree? | X-02 | PASS only if every indexed test exists, ids match, sections 1 to 7 exist and the file has no forbidden dash | TC-S4-12 |

## 4. Implementation questions

- IQ-S4-01: Should assembly rewrite a forbidden dash, or refuse the chapter? Observed: it refuses with `ValueError` at `assemble.py:370`. Refusing is the fail-closed behaviour and matches the instruction not to mass-rewrite content to pass a scanner.
- IQ-S4-02: Where is the monochrome palette supposed to enter, in `assemble.py` or in the chapter templates? Observed: neither the assembled book nor the proof HTML contains `#FAF8F5` or `#1E293B`, so the palette requirement is currently unmet at this stage.
- IQ-S4-03: Is a PDF engine required for Step 4 to close? Observed: `build_proof_pdf` raises `PdfEngineUnavailable` when no engine is present. This suite does not treat the absence of an engine as an assembly defect, but it also does not treat a missing PDF as a pass.
- IQ-S4-04: Which chapters are excluded from a book build? `_is_sample_or_test_chapter` filters sample and test chapters. The rule is not recorded in the register and remains unconfirmed.
- IQ-S4-05: Does the visual decision ledger have an Owner approval field? Observed: `select_visual_options` records choices. The approval semantics are not documented in the register.
- IQ-S4-06: Is a byte identical rebuild guaranteed across Python versions? Determinism is observed on this revision only.
- IQ-S4-07: Should the assembled book embed the chapter CSS twice when both the template and the chapter carry a style block? Not tested here.

## 5. Test cases

| TC | Test | What it proves |
| :--- | :--- | :--- |
| TC-S4-01 | `test_tc_s4_01_every_chapter_is_assembled_with_an_anchor` | Both chapters are present once with a contents anchor each |
| TC-S4-02 | `test_tc_s4_02_exam_companion_stays_separate` | The companion file is placed in its own module, not merged into a chapter |
| TC-S4-03 | `test_tc_s4_03_no_script_survives_assembly` | No script tag reaches the reading surface |
| TC-S4-04 | `test_tc_s4_04_no_external_network_asset` | No remote URL is referenced by the assembled book |
| TC-S4-05 | `test_tc_s4_05_forbidden_dash_in_a_chapter_fails_closed` | An em dash in a chapter raises `ValueError` mentioning dashes |
| TC-S4-06 | `test_tc_s4_06_clean_input_stays_dash_free` | Clean input remains free of U+2013 and U+2014 |
| TC-S4-07 | `test_tc_s4_07_print_stylesheet_and_page_breaks` | `@media print` and an explicit page break rule exist |
| TC-S4-08 | `test_tc_s4_08_monochrome_print_palette` | Both palette colours appear in the print surface. Currently FAILS |
| TC-S4-09 | `test_tc_s4_09_rebuild_is_byte_identical` | Two builds of the same input produce identical bytes |
| TC-S4-10 | `test_tc_s4_10_proof_html_has_page_rules_and_contents` | The proof HTML carries `@page` and a contents list |
| TC-S4-11 | `test_tc_s4_11_visual_options_are_offered_and_loadable` | At least two visual options exist and decisions load as a mapping |
| TC-S4-12 | `test_tc_s4_12_story_document_and_index_agree` | This document and `STORY_INDEX` agree, sections 1 to 7 exist, no forbidden dash |

## 6. How to execute

```
python -m pytest "mppsc new nov/step4/tests/test_story_acceptance_s4.py" -v
python "mppsc new nov/testing/score_stories.py" --step 4
```

## 7. BLOCKED, NOT_RUN and known limits

- FAIL observed: TC-S4-08 reports that neither `#FAF8F5` nor `#1E293B` appears in the assembled book. The print palette requirement is unmet at Step 4 on this revision. This is recorded as a defect, not repaired by widening the test.
- BLOCKED: a real PDF proof. No WeasyPrint and no Edge headless PDF engine are available at test time, so `build_proof_pdf` was not exercised end to end.
- NOT_RUN: rendering the proof in a real printer profile, keyboard and assistive-technology checks, and a visual inspection of any assembled chapter.
- Limit: assembly checks are structural. They do not prove that an assembled chapter teaches well or that its facts are correct.