# Step 1 Era Re-Parenting Stories, Acceptance Criteria and Test Cases (US-EP suite)

Module: `mppsc new nov/step1/era_parenting.py` (deterministic era re-parenting
pass for the Modern History skeleton, Owner-flagged defects from mail
7ad38af2).
Format reference: `mppsc new nov/testing/stories/STEP0-STORIES-AC-TESTS.md`.
Verdict vocabulary is the shared one: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`,
`PENDING`. No verdict in this document is an acceptance decision.

## 1. Scope and observed sources

Paths are relative to the repository root. Facts were taken from the files
during this inspection (2026-12-06).

| # | File inspected (real path) | Concrete fact taken from it |
| :--- | :--- | :--- |
| 1 | `mppsc new nov/step1/era_parenting.py` | `OWNER_DECISIONS` is a list of exactly 9 (child fragment, target era parent fragment) tuples attributed to mail 7ad38af2 (Early Nationalists, Partition of Bengal, Surat Split, Quit India/INA, Constitution Making, Judicature Act 1781, Charter Acts 1793/1813/1833). `reparent()` applies Pass 1 (explicit Owner decisions, each move recorded with old parent, new parent and reason) and Pass 2 (year-overlap mis-parent candidates, REPORT ONLY, never moved). The report carries `moves`, `review_only`, `skipped` and `moves_applied`. Titles are never rewritten and no facts are added. |
| 2 | `work/step1-artifacts/avd/skeleton.json` (published skeleton, 218 nodes per the module docstring) | At inspection, running `reparent()` on the current published skeleton yields `moves_applied = 0`, `review_only = 6`, `skipped = 0`: all 9 Owner-flagged moves are already applied in the published artifact (idempotent), and 6 year-overlap candidates remain for review (for example "The period of 1908-1911"). |
| 3 | `mppsc new nov/step1/tests/test_era_parenting.py` | Existing unit suite (6 tests): Owner moves applied on the published skeleton, the Early Nationalists node parented under "Birth of Indian Nationalism", year-misparent detection on a synthetic pair, unflagged nodes untouched, no dangling parents after reparent, review-only list reported and never applied. |
| 4 | `mppsc new nov/step1/tests/test_era_parenting_extra.py` (new in this task) | Two additional tests: the skip-path guard (a skeleton missing all flagged fragments records every decision in `skipped` without raising) and the `apply_to_file` entry point (skeleton and report written as a JSON pair). |

## 2. User Stories

- US-EP-01. As a [Owner], I want [the 9 re-parenting decisions I flagged in mail 7ad38af2 applied deterministically to the skeleton, each recorded in a report with old parent, new parent and reason] so that [the measured outcome is: `OWNER_DECISIONS` contains exactly the 9 flagged moves and every flagged child ends under its decided era parent, with the report listing each move (TC-EP-01, TC-EP-02)].
  Measure of success: 9 decision tuples; each flagged child's `parent_id` equals the decided parent after `reparent()`.
- US-EP-02. As a [Validator], I want [year-overlap mis-parent candidates to be reported for review and never silently moved] so that [the measured outcome is: pass 2 writes `review_only` entries with suggested parents while the skeleton parent_id of those nodes stays unchanged (TC-EP-03, TC-EP-04)].
  Measure of success: every moved node title appears in `moves`; review_only nodes appear in no move.
- US-EP-03. As a [Book assembler], I want [the skeleton to stay referentially intact after re-parenting] so that [the measured outcome is: every node with a `parent_id` references an existing node id after reparent, and no node outside the flagged set changes parent (TC-EP-05, TC-EP-04)].
  Measure of success: dangling-parent count is 0; changed-parent set equals the reported moves set exactly.
- US-EP-04. As a [Validator], I want [re-parenting to be idempotent and to skip gracefully when a flagged child or target parent is absent from a given skeleton] so that [the measured outcome is: re-running on an already-fixed skeleton yields 0 moves and records absences in `skipped` rather than crashing (TC-EP-02, TC-EP-06)].
  Measure of success: second run is a no-op on moves; missing fragments land in `skipped` with a reason.

## 3. Acceptance Criteria

| ID | Criterion question (measurable, binary) | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-EP-01 | Does `OWNER_DECISIONS` contain exactly 9 (child, parent) tuples and does `reparent()` place every flagged child under its decided parent on a skeleton where it is still misplaced? | US-EP-01 | PASS on 9 tuples and full placement; FAIL on any missing or extra decision. | `step1/tests/test_era_parenting.py::test_owner_moves_all_applied_on_published_skeleton` |
| AC-EP-02 | Is the reparent idempotent on the published skeleton (0 remaining moves once applied) and does it record `skipped` entries instead of raising when a fragment is absent? | US-EP-04 | PASS on 0 moves against the fixed artifact; FAIL on a crash or on silent re-moves. | `step1/tests/test_era_parenting.py::test_owner_moves_all_applied_on_published_skeleton`; skip-path behavior asserted in TC-EP-06. |
| AC-EP-03 | Does the "4. An Evaluation of the Early Nationalists" node end with a parent whose title contains "Birth of Indian Nationalism"? | US-EP-01 | PASS on the parent title assertion; FAIL otherwise. | `step1/tests/test_era_parenting.py::test_early_nationalists_parent_is_birth_of_nationalism` |
| AC-EP-04 | Are year-overlap candidates listed in `review_only` (with old parent, suggested parent and years) while their `parent_id` stays unchanged? | US-EP-02 | PASS on both: at least 1 review entry on the published skeleton and zero parent changes outside `moves`. | `step1/tests/test_era_parenting.py::test_review_only_list_is_reported_not_applied` |
| AC-EP-05 | Is `year_misparent` true only when the child's own years sit outside its current level-1 era range (synthetic 1907 child under a 1757-1818 era is true; a year-free child is false)? | US-EP-02 | PASS on both synthetic outcomes. | `step1/tests/test_era_parenting.py::test_year_misparent_detection` |
| AC-EP-06 | Does every node keep a valid parent reference after reparent (no dangling `parent_id`), and are unflagged nodes untouched? | US-EP-03 | PASS when the changed-parent set equals the reported moves set and all parent_ids resolve. | `step1/tests/test_era_parenting.py::test_no_dangling_parents_after_reparent`; `...::test_reparent_does_not_touch_unflagged_nodes` |

## 4. Test Cases

Type: POS = positive path, NEG = negative / guard path. Node ids are relative
to the package directory `mppsc new nov`.

| ID | Type | AC | Automated test (pytest node id) | Expected result |
| :--- | :--- | :--- | :--- | :--- |
| TC-EP-01 | POS | AC-EP-01 | `step1/tests/test_era_parenting.py::test_owner_moves_all_applied_on_published_skeleton` | Every Owner decision that is not yet applied is moved by reparent into the decided parent. |
| TC-EP-02 | POS | AC-EP-01, AC-EP-04 | `step1/tests/test_era_parenting.py::test_early_nationalists_parent_is_birth_of_nationalism` | Flagged child lands under the Birth of Indian Nationalism era. |
| TC-EP-03 | NEG | AC-EP-04 | `step1/tests/test_era_parenting.py::test_review_only_list_is_reported_not_applied` | Review candidates are reported, never moved; moved set matches the report. |
| TC-EP-04 | NEG | AC-EP-06 | `step1/tests/test_era_parenting.py::test_reparent_does_not_touch_unflagged_nodes` | Only reported move titles change parent. |
| TC-EP-05 | NEG | AC-EP-06 | `step1/tests/test_era_parenting.py::test_no_dangling_parents_after_reparent` | Zero dangling parents after reparent. |
| TC-EP-06 | POS | AC-EP-05 | `step1/tests/test_era_parenting.py::test_year_misparent_detection` | 1907 child under a 1757-1818 era flagged; year-free child not flagged. |
| TC-EP-07 | NEG | AC-EP-02 | `step1/tests/test_era_parenting_extra.py::test_missing_fragment_is_skipped_not_raised` | A skeleton with none of the flagged fragments records all 9 decisions in `skipped` with reason "child or parent not found" and does not raise; unflagged nodes untouched. |
| TC-EP-08 | POS | AC-EP-01 | `step1/tests/test_era_parenting_extra.py::test_apply_to_file_writes_skeleton_and_report_pair` | `apply_to_file` writes the fixed skeleton and the parenting report as a parseable JSON pair; the moved child's parent_id matches the new parent on disk. |

## 5. Honesty notes and known limits

- The published skeleton at `work/step1-artifacts/avd/skeleton.json` already
  has all 9 Owner moves applied (moves_applied = 0 at inspection), so the
  existing suite proves application through its "if not yet moved, reparent
  must move it" conditional branch rather than by counting 9 fresh moves.
  The decision table itself (exactly 9 tuples) is a module constant, visible
  in the source row above.
- 6 year-overlap candidates remain in `review_only` on the current artifact;
  these are awaiting Owner review by design. This document does not claim any
  of them should move.
- The module never rewrites titles or adds facts; that constraint was
  verified by reading `reparent()`, not by a dedicated test (no test asserts
  title immutability yet; recorded here so a future suite can add it).

## 6. How to execute

From the package directory:

1. `cd "mppsc new nov"`
2. `python -m pytest "step1/tests/test_era_parenting.py" "step1/tests/test_era_parenting_extra.py" -q`

Both suites passed (6 + 2 tests) at the time of writing.