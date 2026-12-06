# Step 2 stories, acceptance criteria and tests

Status: AUTHOR DRAFT written by the coordinating session. Authoring is not validation. Test results quoted here are one observed run on one revision.

## 1. Scope and sources

Scope: Step 2, the verbatim passage ledger that turns an accepted Step 1 skeleton into claim level, reconstruction verifiable evidence, while Step 3 stays held.

Sources inspected (paths relative to the package root `mppsc new nov`):
- `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` sections 5 (`X-01` to `X-06`, especially `X-01` evidence and `X-06` code closure), 6 (gate rules 1 to 3) and the `C2-01` to `C2-12` rows.
- `AGENTS.md` section 1 (traceability, printed label versus PDF index, no invented attribution) and section 4.1 (Step 2 is research and gap interrogation, not authoring).
- `step2/ourdata_builder.py`: `map_blocks_to_nodes`, `build_claims`, `detect_conflicts`, `detect_omissions`, `build_ourdata`, `render_ourdata_html`, `canonical_json`, `sha256_text`.
- `step2/passage_collector.py`: `extract_passages`, `verify_reconstruction`.
- `step2/service.py`: `GateError`, the `STEP1_NOT_ACCEPTED` code and the gate helper.

Not inspected in depth: any real Modern History source PDF, real OCR output, and the Owner acceptance record for the skeleton of any live chapter.

Test isolation: every test builds its own passages and skeleton in memory and writes only under pytest `tmp_path`. No network, no subprocess.

## 2. User stories

- US-S2-01: As an auditor, I need stable claim ids so a claim can be followed from source to page.
- US-S2-02: As a reader, I need quoted spans to be verbatim, never paraphrased.
- US-S2-03: As the citation owner, I need a printed page and a PDF sheet range kept as separate observed fields.
- US-S2-04: As a reviewer, I need to rebuild the source text from passages and see any drift immediately.
- US-S2-05: As a historian, I need dates and numbers preserved exactly, not normalised.
- US-S2-06: As a reader, I need contested values kept side by side instead of harmonised.
- US-S2-07: As a reviewer, I need unmapped passages and covered nodes with no passage to be disclosed.
- US-S2-08: As Chief, I need Step 2 output to hold Step 3 until an independent review and the Owner decide.
- US-S2-09: As a reader, I need the passage view to stay static and dash free.
- US-S2-10: As an auditor, I need the output bound to its inputs and repeatable.
- US-S2-11: As the gate owner, I need Step 2 work refused without the Step 1 Owner acceptance.
- US-S2-12: As a maintainer, I need this document and the executable index to agree.

## 3. Acceptance criteria

| ID | Criterion question | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-S2-01 | Are claim ids stable, unique and shaped as a prefixed hash? | C2-01, X-06 | PASS only if every id matches the pattern, all ids are unique and a rebuild gives the same ids | TC-S2-01 |
| AC-S2-02 | Is every claim span an exact substring with a matching hash? | C2-02, X-01 | PASS only if each span occurs verbatim in its passage and the stored hash equals the recomputed hash | TC-S2-02 |
| AC-S2-03 | Does every claim carry both locators as separate observed values? | C2-03 | PASS only if page, sheet start and sheet end are integers with start not above end | TC-S2-03 |
| AC-S2-04 | Does reconstruction reproduce the source, and does it detect drift? | C2-04, X-01 | PASS only if an exact source returns True with the matching digest and an altered source returns False | TC-S2-04 |
| AC-S2-05 | Are dates and numbers left in their source form? | C2-05 | PASS only if the claim text keeps the literal date and year | TC-S2-05 |
| AC-S2-06 | Are competing values in one node reported without a winner? | C2-06, section 1 of AGENTS.md | PASS only if two different years in the same node produce a conflict naming both claims | TC-S2-06 |
| AC-S2-07 | Are unmapped passages and uncovered covered nodes disclosed with a reason? | C2-07 | PASS only if both omission types appear and each carries a reason | TC-S2-07 |
| AC-S2-08 | Does the output keep Step 3 held and acceptance pending? | C2-08, gate rule 5 | PASS only if the written payload states HELD_STEP3, PENDING for both acceptor fields and `is_accepted` false | TC-S2-08 |
| AC-S2-09 | Is the rendered view static, offline and dash free? | C2-09, X-02 | PASS only if there is no script tag, no remote URL and no U+2013 or U+2014 | TC-S2-09 |
| AC-S2-10 | Is the payload revision bound and repeatable? | C2-10, X-01 | PASS only if the schema matches, claims and nodes repeat and an evidence digest is present | TC-S2-10 |
| AC-S2-11 | Is Step 2 work refused without the Step 1 acceptance? | C2-11, gate rule 2 | PASS only if a gate error type and the `STEP1_NOT_ACCEPTED` code exist in the service | TC-S2-11 |
| AC-S2-12 | Do this document and the executable index agree? | X-02 | PASS only if every indexed test exists, ids match, sections 1 to 7 exist and the file has no forbidden dash | TC-S2-12 |

## 4. Implementation questions

- IQ-S2-01: What does `build_ourdata` return? Observed: a counts dictionary. The evidence payload is written to the JSON path, so every assertion here reads the file.
- IQ-S2-02: Does a conflict record name a preferred reading? Observed: no winner is chosen. The register forbids choosing one silently.
- IQ-S2-03: Which node identities count as covered? Observed: only nodes with status `COVERED` are valid mapping targets. A node in `GAP` is not a mapping target but can still be reported as an omission.
- IQ-S2-04: How is `evidence_sha256` computed? It is the canonical JSON digest of the payload without the digest field. `generated_at` is filled before the digest, so two runs at different times give different digests while claims and nodes repeat.
- IQ-S2-05: Is the held marker enforced by code or only recorded? Observed: recorded in the payload. Nothing in Step 2 can release Step 3.
- IQ-S2-06: Are figure and table references extracted from typeset tables? Observed: `build_table_entries` and `build_figure_refs` read passage text. Cells are not parsed into columns, so a table is not verified cell by cell.
- IQ-S2-07: Does OCR quality get scored? No OCR confidence is recorded in this payload.

## 5. Test cases

| TC | Test | What it proves |
| :--- | :--- | :--- |
| TC-S2-01 | `test_tc_s2_01_claim_ids_are_stable_and_unique` | Ids match the pattern, are unique and repeat for the same input |
| TC-S2-02 | `test_tc_s2_02_claim_text_is_verbatim` | Each span occurs in its passage and the hash matches |
| TC-S2-03 | `test_tc_s2_03_every_claim_carries_both_locators` | Page and sheet range are integers and ordered |
| TC-S2-04 | `test_tc_s2_04_reconstruction_matches_the_source_and_detects_drift` | Exact source returns True with the digest, altered source returns False |
| TC-S2-05 | `test_tc_s2_05_dates_and_numbers_are_not_normalised` | The literal date and year survive into the claims |
| TC-S2-06 | `test_tc_s2_06_conflicting_values_are_kept_not_harmonised` | Two years in one node are reported as a conflict naming both claims |
| TC-S2-07 | `test_tc_s2_07_unplaced_blocks_and_uncovered_nodes_are_disclosed` | Both omission types appear with a reason |
| TC-S2-08 | `test_tc_s2_08_step3_is_held_and_acceptance_is_pending` | The written payload holds Step 3 and keeps acceptance pending |
| TC-S2-09 | `test_tc_s2_09_html_is_static_and_dash_free` | The rendered view has no script, no remote URL and no forbidden dash |
| TC-S2-10 | `test_tc_s2_10_output_is_revision_bound_and_repeatable` | Schema, claims and nodes repeat and an evidence digest is written |
| TC-S2-11 | `test_tc_s2_11_gate_error_names_step1_acceptance` | The service refuses Step 2 work without the Step 1 acceptance |
| TC-S2-12 | `test_tc_s2_12_story_document_and_index_agree` | This document and `STORY_INDEX` agree, sections 1 to 7 exist, no forbidden dash |

## 6. How to execute

```
python -m pytest "mppsc new nov/step2/tests/test_story_acceptance_s2.py" -v
python "mppsc new nov/testing/score_stories.py" --step 2
```

## 7. BLOCKED, NOT_RUN and known limits

- BLOCKED: any real Modern History passage ledger. No accepted Step 1 skeleton for a live chapter exists in this checkout, and the only catalogued source `Vision_2021_Modern_History.pdf` is encrypted and must not be bypassed.
- NOT_RUN: real OCR drift, table cell verification, figure provenance and the visual rendering of `our_data.html` in a browser.
- Limit: `verify_reconstruction` proves byte level agreement with a supplied markdown file. It does not prove that file is an accurate transcription of the printed page.
- Limit: the conflict detector reports entity and value disagreements inside one node. It does not detect two sources disagreeing in different nodes, and it cannot decide which reading is correct.
- Limit: TC-S2-11 inspects the service source for the gate contract. It does not prove that a running server refused a request.