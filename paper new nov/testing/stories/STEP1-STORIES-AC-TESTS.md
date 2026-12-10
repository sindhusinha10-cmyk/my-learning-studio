# Step 1 stories, acceptance criteria and tests

Status: AUTHOR DRAFT. Written by a Step 1 story author session. Authoring is not validation. No verdict in this file is an acceptance decision. Test results are observations of one run, not PASS certifications.

## 1. Scope and sources

Scope: Step 1 (TOC extraction and skeleton building) of the MPPSC factory, as implemented in `step1/`.

Sources inspected (paths relative to the package root `mppsc new nov`):
- `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` (verdict vocabulary PASS, FAIL, BLOCKED, NOT_RUN, PENDING; criteria C1-01 to C1-12).
- `testing/USE-CASES-AND-TEST-CASES.md` (UC-03 covers Step 1 endpoints and the C1 gate).
- `step1/service.py` (`C1_CRITERIA`, `_c1_checklist`, `_legacy`, `accept_toc`).
- `step1/toc_extractor.py` (`extract_book`, `_page_ledger`, `_parse_markdown`).
- `step1/skeleton_builder.py` (`build_skeleton`, `ACCEPTANCE_STATUS = 'PENDING_M4_REVIEW'`).
- `step1/canonical_topics.json` (status `DRAFT_ORGANIZATIONAL_SCAFFOLD_PENDING_OWNER_CONFIRMATION`; not treated as factual evidence).
- `step0/book_index_loader.py` (`load_book_md_index`).

Not inspected in depth: `step1/front_matter.py`, the existing Step 1 test files beyond the imports used here, and real runtime outputs under `runtime/step1/`. The legacy candidate `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` was not read.

Test isolation: tests stub `load_book_md_index` and `Step1Service._legacy`, so results do not depend on local runtime files. Tests write only under pytest `tmp_path`.

Coverage map (claim to source to test):
- Identity tuple (C1-01): `service.py:452-467` to TC-S1-01, TC-S1-02.
- Edition (C1-02): `service.py:468-483` to TC-S1-03.
- Readability (C1-03): `service.py:484-487` to TC-S1-04.
- Locators (C1-04): `toc_extractor.py:90-121`, `186-260` to TC-S1-05, TC-S1-06.
- Gaps (C1-05): `toc_extractor.py:186-260` to TC-S1-07.
- Skeleton kind and source map (C1-06): `skeleton_builder.py:126-151`, `340-372`, `service.py:503-507` to TC-S1-08, TC-S1-09.
- Blockers and disclosure (C1-07, C1-08): `service.py:509-529` to TC-S1-10, TC-S1-11.
- Owner pending step (C1-09): `service.py:530-532` to TC-S1-12.
- Legacy join (C1-10): `service.py:533-536` to TC-S1-13.
- HELD markers (C1-11): `service.py:537-539` to TC-S1-14.
- Dash check (C1-12): `service.py:540-543` to TC-S1-15.
- Meta consistency: this file and the test module to TC-S1-16.

## 2. User stories

- US-01 (identity): As a reviewer, I need every TOC book tied to a stable id, title, path and content hash, so I can trace each node to a source file.
- US-02 (edition): As a reviewer, I need the edition of each book recorded or explicitly marked as not run, so a later reader knows which printing was used.
- US-03 (readability): As a reviewer, I need an unreadable book to block progress, so no skeleton is built on silent failure.
- US-04 (locators): As a reader of the TOC, I need each node to carry its PDF sheet and the printed page label read from the ledger, so a learner can find the page.
- US-05 (gaps and skeleton): As an architect, I need unlocated headings marked as GAP with an empty source map, and located nodes marked COVERED with evidence, so gaps are never hidden.
- US-06 (blockers): As the Owner, I need every non-completed source to carry a reason and to be named, so missing coverage is visible.
- US-07 (legacy and gates): As a reviewer, I need legacy references to resolve to a real file, the HELD markers to be present, and the artifact to be free of forbidden dashes, before any acceptance step.
- US-08 (meta): As a maintainer, I need the story file, the index and the test functions to stay consistent.

## 3. Acceptance criteria

Each AC maps to one or more C1 criteria from the register. "Expected" is the required behaviour; the current code may differ (see section 7).

- AC-S1-00 (meta): The story file and the test index agree on every US, AC and TC id and on section order. Maps to C1-12 (artifact hygiene). Tested by TC-S1-16.
- AC-S1-01 (C1-01): Every in-scope book has id, title, relative path and md_sha256 before a C1-01 PASS. Tested by TC-S1-01 and TC-S1-02.
- AC-S1-02 (C1-02): Edition evidence is recorded for each in-scope book; if none is recorded the verdict is NOT_RUN, never PASS. Tested by TC-S1-03.
- AC-S1-03 (C1-03): A book whose extraction is not ready yields BLOCKED. Tested by TC-S1-04.
- AC-S1-04 (C1-04): Each located node carries an integer sheet_start and a printed_label taken from the ledger. A C1-04 PASS requires both locator fields to be observed. Tested by TC-S1-05 and TC-S1-06.
- AC-S1-05 (C1-05): A heading with no located sheet is GAP with a GAP record naming it. Tested by TC-S1-07.
- AC-S1-06 (C1-06): Skeleton nodes have an explicit kind; COVERED nodes have a non-empty source_map; GAP nodes have an empty source_map. Tested by TC-S1-08 and TC-S1-09.
- AC-S1-07 (C1-07): A non-completed source without a reason fails C1-07. Tested by TC-S1-10.
- AC-S1-08 (C1-08): Non-completed sources in scope are named in C1-08 evidence; none gives NOT_RUN. Tested by TC-S1-11.
- AC-S1-09 (C1-09): The skeleton-to-chapter agreement is PENDING until the Owner or architect records it; code alone never yields PASS. Tested by TC-S1-12.
- AC-S1-10 (C1-10): Each legacy reference joins to an existing source file; a failed join is not PASS. Tested by TC-S1-13.
- AC-S1-11 (C1-11): The artifact carries HELD_STEP2 or HELD_STEP3 markers as the criterion requires; without them C1-11 is not PASS. Tested by TC-S1-14.
- AC-S1-12 (C1-12): Neither the skeleton nor its titles contain a forbidden dash (U+2013 or U+2014). Tested by TC-S1-15.

## 4. Implementation questions

- IQ-01: Does C1-04 need the printed label from pages.json to be present, or is a PDF sheet alone enough? The register text should decide this; the code currently reuses the C1-03 ready list (`service.py:488-490`).
- IQ-02: C1-06 asks for an explicit kind on every topic. Does a status field count as a kind, or must a separate kind field exist? The code accepts status (`service.py:503-507`).
- IQ-03: C1-10 is currently PASS for any legacy entry (`service.py:533-536`). Should it check that source_file exists on disk and that the item joins the skeleton?
- IQ-04: C1-11 is a hardcoded PASS with no HELD marker check in code (`service.py:537-539`). Which artifact should carry the marker, and who writes it?
- IQ-05: C1-09 is always PENDING, and `accept_toc` blocks only on FAIL, NOT_RUN or BLOCKED. Should PENDING block acceptance?
- IQ-06: Are the canonical_topics scaffold and its PENDING owner confirmation a valid fallback for `_legacy` (`service.py:262` onward)?
- IQ-07: What is the required docstring format for TC functions? No spec was found in `testing/` or `work/factory/manuals/`. This file uses the format stated in the test module header.
- IQ-08: Which edition fields are authoritative (`edition`, `edition_year`, `edition_evidence`)? The code reads them from toc.json; the schema is not documented here.

## 5. Test cases

Each TC is a function in `step1/tests/test_story_acceptance_s1.py` with the same name. The test module is the source of truth for the exact assertions.

- TC-S1-01 (AC-S1-01, C1-01, US-01): Missing md_sha256 gives C1-01 not PASS.
- TC-S1-02 (AC-S1-01, C1-01, US-01): Complete identity tuple gives C1-01 PASS with identity evidence.
- TC-S1-03 (AC-S1-02, C1-02, US-02): No edition gives NOT_RUN; full edition gives PASS.
- TC-S1-04 (AC-S1-03, C1-03, US-03): md_ready False gives BLOCKED.
- TC-S1-05 (AC-S1-04, C1-04, US-04): Extracted nodes carry integer sheet_start and ledger printed_label.
- TC-S1-06 (AC-S1-04, C1-04, US-04): Ledger without printed_label gives C1-04 not PASS. Candidate defect.
- TC-S1-07 (AC-S1-05, C1-05, US-05): Heading before any sheet marker is GAP with a GAP record.
- TC-S1-08 (AC-S1-06, C1-06, US-05): Skeleton COVERED nodes have source_map; GAP nodes have empty source_map.
- TC-S1-09 (AC-S1-06, C1-06, US-05): Node with only status (no kind) gives C1-06 not PASS. Candidate defect.
- TC-S1-10 (AC-S1-07, C1-07, US-06): Non-completed source without reason gives FAIL; with reason gives PASS.
- TC-S1-11 (AC-S1-08, C1-08, US-06): Non-completed sources are named; none gives NOT_RUN.
- TC-S1-12 (AC-S1-09, C1-09, US-06): C1-09 is PENDING, never PASS from code.
- TC-S1-13 (AC-S1-10, C1-10, US-07): Legacy source_file missing on disk gives C1-10 not PASS. Candidate defect.
- TC-S1-14 (AC-S1-11, C1-11, US-07): Artifact without HELD markers gives C1-11 not PASS. Candidate defect.
- TC-S1-15 (AC-S1-12, C1-12, US-07): Forbidden dash gives FAIL; clean titles give PASS.
- TC-S1-16 (AC-S1-00, C1-12, US-08): Meta check of section order, id consistency, forbidden dashes and no network imports.

## 6. Execution

Command (from the package root):

    python -m pytest step1/tests/test_story_acceptance_s1.py -q

Result of this author session: see section 7 for the run status. The result is recorded as observed output, not as acceptance.

## 7. BLOCKED and known gaps

- BLOCKED: the required TC docstring format was not found in the repo (IQ-07). The module uses a documented fallback format.
- BLOCKED: the register does not state whether C1-04 requires the printed label (IQ-01), so TC-S1-06 expects a non-PASS verdict on a reasoned basis, not a verified rule.
- BLOCKED: the owner-confirmed meaning of the HELD markers (IQ-04) and of PENDING for acceptance (IQ-05) is not recorded, so TC-S1-14 and TC-S1-12 test the register text only.
- Not run: the real runtime outputs under `runtime/step1/`, the real repo evidence index, and the legacy candidate JSON. All tests use stubs.
- Not checked: `step1/front_matter.py` and the existing Step 1 tests beyond the imports used here.
- Peer observations, unverified and outside this file's tests: `step0/audit_log.py` `save_report` writes subject-scoped reports that `get_report` (about line 294) does not look for; `server.py` line 2186 uses `re.sub(r'[a-zA-Z0-9_.-]+', '_', rid)`, which appears to replace allowed characters. These belong to Step 0 or the server and are not tested here.
- Candidate defects (TC-S1-06, TC-S1-09, TC-S1-13, TC-S1-14) are unverified until the test run shows them. A failing test is evidence of a gap, not a final finding.
