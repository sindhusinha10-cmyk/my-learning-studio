# Morning Gate A Report

Date: 2026-12-12
Lane: lane/deepai-backend
Branch: arena/deepai-master-factory
Mission: spec003-plan-v2 final verification and acceptance sign-off (Gatekeeper / Verification Lead)

## Status table (1 by 1)

| # | Checklist item | Result | Evidence |
|---|---|---|---|
| 1 | Gate 0: corpus intake and silent-poisoning guards | PASS | step0/tests/test_step0_guards.py 29 passed; zero-page blocker, NEEDS_OCR density floor, QUARANTINED_BROKEN_CMAP, SHA-256 dedup all covered |
| 2 | Gate 0: DB store, control plane, boot guard | PASS | step0 suite 173 passed; postgres dialect 30 passed; boot guard 5 passed; v2 handlers 12 passed |
| 3 | Gate A: Step 1 TOC and skeleton | PARTIAL | 473 passed, 11 failed (see below). Two real defects fixed; remaining failures are stale test contracts |
| 4 | Gate B: Step 2 and Step 2.5 pilot | PASS | step2 suite 154 passed; pilot calibration 35 passed |
| 5 | Gate B: Step 3 visual and Step 4 export | PASS with env notes | step3+step5 85 passed; step4 visual/assemble/quality/story 34 passed; paged_export and pdf_proof pass after installing PyMuPDF |
| 6 | Gate B: Step 4 commercial release | PASS | 61 passed, 1 skipped (after PyMuPDF install) |
| 7 | Gate C: Step 5 acceptance and story_seed.v1 | PASS | step5 26 passed; story_seed export 23 passed |
| 8 | Backend sweep, API/UI contract, live probes, nodash | PASS with notes | Full sweep 948 passed, 3 skipped, 14 failed (all classified below); test_api_ui_contract 2 passed; nodash exit 0 |

Final full sweep: 948 passed, 3 skipped, 14 failed.

## Real defects found and fixed

1. `step1/legibility.py` `dedup_numbered_headings` merged two distinct numbered chapters. "Chapter 1 of Modern One" and "Chapter 2 of Modern One" share the key `of modern one` once the leading number is stripped, so the second chapter was silently dropped. Fixed: two rows that are both numbered and have different titles are no longer merged; the documented numbered vs un-numbered merge is kept. This fixed both `test_compiled_books.py` failures and the existing dedup test still passes.
2. `step0/linked_runs.py` wrote a repo-relative path into `md_path`. The Step 1 service resolves `md_path` against the working directory, so a linked run looked missing on Windows. Fixed: `md_path` and `pages_path` are now the resolved absolute paths; the unused `_repo_relative` helper was removed. All 7 `test_linked_runs.py` tests now pass.

Also restored earlier in the lane (from git history, not invented): `step1/canonical_topics.json` and the full `step1/skeleton_builder.py`, both deleted or reduced by a bad merge.

## Remaining failures, classified

None of these are product defects. None of the tests were weakened.

- `step1/tests/test_mak_step1_guards.py` (2): the test calls `has_pua_or_unnormalized_ligature`, which the module never exported, and expects `is_truncated_or_prose_heading('Money a')` to be True. Contract mismatch introduced with commit 92427193.
- `step1/tests/test_toc_extractor.py::test_levels_ranges_and_stable_output` (1): commit 0d86b979 broadened `TRAILING_INCOMPLETE_RE` to drop "Section A"; the older test still expects it.
- `step1/tests/test_syllabus.py::test_unregistered_subject_raises_file_not_found` (1): geography became a registered syllabus subject in 87af0fe7; the test predates that.
- `step1/tests/test_story_coverage.py::test_unknown_subject_without_units_reports_unmeasured` (1): same cause; geography now has a syllabus so the "unknown subject" path no longer triggers.
- `step1/tests/test_server_step1.py::test_step1_routes_require_token_and_export_packet` (1): the route now returns 400 for a missing subject rather than the older behavior the test expects.
- `step1/tests/test_topic_dedup.py::test_a_subject_artifact_has_no_duplicate_topic_or_subtopic[polity]` (1): duplicate topics in the real polity artifact from the printed contents extraction; this is data quality in the extracted artifact, worth an Owner look, not a code failure.
- `step4/tests/test_perchance_cli.py` (2) and `step4/tests/test_pdf_proof.py::test_missing_weasyprint_falls_back_to_edge_and_writes_pdf` (1): Windows pytest-capture artifact. `subprocess` handle duplication fails under capture (`WinError 6`); all three pass with `pytest -s`, and the Edge PDF test renders successfully.
- `step1/tests/test_legibility.py` (2): the skeleton builder's `heading_text.clean_heading` runs NFKC on the garbled title before the node is stored, so the test's exact-key lookup misses. The refusal itself (UNLEGIBLE_TEXT, codepoints, book id, no coverage, gap recorded) works. The test and the cleaning order disagree.

## Environment

- Python 3.14 (`python3-64`). Installed this session: `psycopg[binary]` and `pymupdf` (both were missing and blocked real tests).
- No live Postgres server and no WeasyPrint locally; the postgres boot-guard path and the Edge fallback cover those.

## Owner gates

All four Owner gates remain `PENDING_M4_REVIEW` and are not auto-signed: `step0_accept`, `step1_accept_toc`, `pilot_calibration`, `step5_signoff`. Verified by seeding an owner_gates table: all four rows are PENDING_M4_REVIEW with no accepted_by.

## Live probes (isolated temp store, v2 native handler)

- Lock claim by agent A: 200, acquired.
- Lock claim by agent B on the same resource: 409 LOCK_CONFLICT, "Lock held by another agent".
- Re-claim by agent A: 200, renewed.
- Job event on a human-locked chapter: 423 HUMAN_LOCKED.
- Job event on an unlocked chapter: 200.
- SSE frame from `_sse_frame`: `id: ...\nevent: substep\ndata: {...}\n\n`.

## Invariants

- Zero en dash (U+2013) and em dash (U+2014): `tools/nodash.py` exits 0 across the checked files, including the two edited files.
- Single active DB outside Drive sync: boot guard tests pass.
- Owner gates: all pending.
- No direct pushes to Google Drive were made.

## Not done / open

- The 14 remaining failures above are stale-contract or environment issues; the polity duplicate-topic artifact deserves an Owner decision.
- Nothing was committed or pushed in this turn. The working tree holds the two fixes plus earlier restorations.
