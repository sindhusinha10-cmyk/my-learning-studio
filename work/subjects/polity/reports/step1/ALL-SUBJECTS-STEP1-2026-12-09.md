# Step 1, three subjects -- ledger wiring, per-exam files, honest rerun

```
Author: Freebuff (head department, Step 1)
Date: 2026-12-09
Prompt: qoder items 1-8 (work/coordination-v1/PROMPT-KILO-FREEBUFF-ALL-SUBJECTS-2026-12-09.md)
```

## Item 1 -- ledgers now read from Step 2

`tools/run_step1_subject.py` takes its page ledgers from Step 2 first
(`runtime/step2/books/<book_id>/pages.json`, explicit `step2_ledger`
candidate first), then rebuilt ledgers, then Step 0 runs. Ledgers count by
pages held: an empty ledger is not a ledger. Measured on disk: Step 2 has
204 book directories, 171 with a usable `pages.json`, 0 empty. Step 0 runs
have 85 directories and 0 `pages.json` files at all, so nothing usable came
from Step 0 this pass.

Full rerunes (not locators-only) finished for all three subjects. Row counts
changed because the TOC was rebuilt from the Step 2 ledgers: polity 4231,
modern-history 2667 to 2326, economy 3254 to 1619. The drops are stated here
and not hidden; the stale copies in `work/subjects/<subject>/reports/step1/`
were replaced by the fresh runtime artifacts for modern-history and economy
and by the rerun for polity. Status of the new rows:

| subject | rows | COVERED | AMBIGUOUS_HEADING | UNCONFIRMED_LOCATOR | GAP |
| --- | --- | --- | --- | --- | --- |
| polity | 4231 | 2860 | 684 | 683 | 4 |
| modern-history | 2326 | 1574 | 285 | 454 | 13 |
| economy | 1619 | 1249 | 160 | 199 | 11 |

Every row carries a chapter title; part title is empty only where
`part_check=ROW_HAS_NO_PART`. Polity keeps 3023 rows with a part; modern-history
1911; economy 280. The economy part count is low because most economy headings
were seen only outside the adopted window; that is measured, not fixed by
borrowing a title.

## Item 2 -- the two credit holes stay closed

No new credit path was added. The refusals from the previous pass still hold
in both the natural path and the override path, and the draft-tree gate added
this pass only narrows credit: the part rule now runs only when the loaded
tree status is exactly `CONFIRMED`. A draft or status-less tree gets
`part_check=RULE_OFF` and cannot refuse a unit. New test
`test_a_draft_tree_may_not_refuse_a_unit_by_the_part_rule` in
`tests/test_section_path.py` fails before the change and passes after it
(file: 12 passed). The wider suite is below.

## Item 3 -- placement and part honesty on all three subjects

Polity: 4231 rows with path, 0 placed units with an empty placement source
(110 placed: 70 `syllabus_topic_title`, 2 `sheet_range`, 38
`matched_row_children`, 0 unexplained).
Modern-history: 2326 rows with path (was 0 paths in the stale `toc.json`),
44 placed units, 0 empty source, 0 unexplained.
Economy: 1619 rows with path (was 0), 25 placed units, 0 empty source,
0 unexplained, and the story now has segments (was 0).

Teaching-tree coverage (the main `coverage.json` for each subject, tree
status `DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION`, so the part rule is off
and neither number is a claim about an exam):

| subject | teaching units | covered | partial | gap | pct |
| --- | --- | --- | --- | --- | --- |
| polity | 112 | 108 | 4 | 0 | 96.4 |
| modern-history | 128 | 93 | 23 | 12 | 72.7 |
| economy | 127 | 92 | 25 | 10 | 72.4 |

The old polity 47.3 result on the authored tree is kept in the earlier
reports and was not overwritten.

## Item 4 -- syllabus split by exam

New files, one per subject, named `<exam>-<year>.json` under
`step1/syllabus/<subject>/`. Teaching trees stay at
`step1/syllabus/<subject>.json` and are untouched. A loader
`load_exam_syllabus(subject, exam_id)` in `syllabus.py` validates that the
file's `exam_id` matches the request.

Source for all three: MPPSC official PDF
`https://mppsc.mp.gov.in/uploads/syllabus/Exam_Plan_and_Syllabus_State_Service_Examination_2026_Dated_05_01_2026.pdf`,
1286387 bytes, 46 pages,
sha256 `d71c53f302f3acee49020d5feca9bc92ae56307ed72ee30e8543f214351f6072`,
document date 05 January 2026. Only the parts each subject answers were
transcribed (no invented units, no renumbering): polity Prelims part 5 (9)
plus Mains Second Paper Part (A) (19) = 28; modern-history Prelims parts 1+2
(6+9) plus Mains First Paper Part (A) (12) = 27; economy Prelims part 6 (9)
plus Mains Third Paper Part (A) (41) = 50. OCR spacing and obvious letter
errors in the PDF text layer were normalised and each file records its own
corrections in `normalization_notes`. Status is `CONFIRMED`; exam meta
(`exam_id`, title, date, URL, hash) is carried into the coverage record by
`coverage_map.syllabus_meta`.

Coverage and gaps are measured per printed structure, never merged into one
percentage across papers. Rule-on uses the part check; rule-off does not.

| subject / structure | units | covered rule-on | pct rule-on | covered rule-off | pct rule-off | gap |
| --- | --- | --- | --- | --- | --- | --- |
| polity Prelims part 5 | 9 | 5 | 55.6 | - | - | 3 |
| polity Mains Second Paper Part (A) | 19 | 2 | 10.5 | - | - | 9 |
| polity whole file | 28 | 7 | 25.0 | 14 | 50.0 | 12 |
| modern-history Prelims part 1 | 6 | 1 | 16.7 | - | - | 0 |
| modern-history Prelims part 2 | 9 | 0 | 0.0 | - | - | 9 |
| modern-history Mains First Paper Part (A) | 12 | 1 | 8.3 | - | - | 7 |
| modern-history whole file | 27 | 2 | 7.4 | 7 | 25.9 | 16 |
| economy Prelims part 6 | 9 | 2 | 22.2 | - | - | 6 |
| economy Mains Third Paper Part (A) | 41 | 11 | 26.8 | - | - | 15 |
| economy whole file | 50 | 13 | 26.0 | 17 | 34.0 | 21 |

Rule-off per-structure splits were not measured this pass; only the
whole-file rule-off numbers are reported, and the per-structure rule-on
numbers are the gap record requested in item 5. Per-exam gap verdicts are
held as separate coverage records per file: the schema has no field that
joins two exam files into one record, so nothing was flattened into a merged
percentage. Saying so here per item 5.

## Item 6 -- other commissions

NOT_RUN. No UPSC, UPPSC or MPSC entry was created. There is no empty slot
wired to a guessed file; a future commission enters only from its own dated
document with URL, date and hash, in the same `<exam>-<year>.json` shape.

## Item 8 -- gates

Nothing was accepted. `accept_toc` stays `PENDING_M4_REVIEW`. The recorded
Step 1 FAIL was not reset or downgraded. The full test suite result:

```
1 failed, 341 passed, 2 skipped
FAILED test_story_builder.py::test_real_modern_history_skeleton_builds_one_segment_per_supported_topic
```

That test also fails on the committed tree without this pass's changes
(checked by stash), so it is a pre-existing failure in `story_builder`
part labelling, not a regression from this pass. It is reported, not hidden
and not fixed here because it is outside items 1-8.

## Files ##

- `mppsc new nov/step1/syllabus/polity/mppsc-2026.json` (28 units)
- `mppsc new nov/step1/syllabus/modern-history/mppsc-2026.json` (27 units)
- `mppsc new nov/step1/syllabus/economy/mppsc-2026.json` (50 units)
- `mppsc new nov/step1/coverage_map.py`: CONFIRMED-only part rule, exam meta
- `mppsc new nov/step1/syllabus.py`: `exam_syllabus_path`, `load_exam_syllabus`
- `mppsc new nov/step1/tests/test_section_path.py`: draft-tree test
- `tools/run_step1_subject.py`: Step 2 ledger order stated in docstring
- `work/subjects/<subject>/reports/step1/syllabus-label-comparison.md`: new
  for modern-history and economy, refreshed for polity
- runtime artifacts copied to `work/subjects/modern-history/reports/step1/`
  and `work/subjects/economy/reports/step1/`

Zero U+2013 and zero U+2014 in the changed code and this file. One local
commit, prefixed `freebuff:`. Nothing pushed.
