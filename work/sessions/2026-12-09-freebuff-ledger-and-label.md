# Session 2026-12-09: freebuff, polity ledgers, ambiguity, two labels

Branch: `arena/deepai-master-factory`. No branch switch, no force push, no `git add -A`.
No gate accepted. `accept_toc` stays PENDING_M4_REVIEW.

## Request

Qoder's ordered list, carried to me: rebuild the page ledgers, re-cut the polity tree to
the printed headings as a draft and re-measure, clean the two honesty defects, explain the
684 ambiguous rows, give modern-history and economy locators without coverage numbers, and
put the authored-tree caveat where the number lives.

## What I found first

The "32 books lost their ledger" story was wrong in both directions. 40 of 41 books have a
`pages.json`; 32 of those hold `[]`. Only `ea5452a94bd40c8f595bc155` has none. So the wiring
was wrong (the code never looked in `work/subjects/*/books/`) and the file it would have
found had no pages. Both were fixed.

## What changed

- `step1/section_path.py`: `UNCONFIRMED_LOCATOR` for a heading seen only outside the 5
  sheet window; a row with no parent heading is its own `chapter_title`.
- `step1/coverage_map.py`: refusals applied on the override path as well as the scored
  path; the part rule no longer borrows the chapter title, records `part_check`, and counts
  `part_unchecked_units`; `part_labels`, `part_rule` and the syllabus caveat.
- `step1/story_coverage.py`: every placed unit names `story_segment_source`;
  `coverage_summary.placed_by`.
- `step1/toc_extractor.py`: page count from inline markers when a ledger holds no pages,
  disclosed in the book notes.
- `step1/syllabus.py`: `load_syllabus_file` for a second tree beside the registered one.
- `step1/syllabus/polity_official_draft.json` (new): the printed headings, draft status.
- `tools/run_step1_subject.py`: counts ledger pages not files, searches the work tree and
  rebuilt ledgers, adds `--locators-only` and `--ledgers-only`.
- `tools/rebuild_page_ledgers.py` (new): pdf to ledger, pypdf, no OCR text.
- `tools/explain_ambiguous_rows.py` (new): a cause for every ambiguous row.
- `tools/compare_syllabus_labels.py` (new): two trees by two rules on the same rows.
- Tests: 341 passed, 2 skipped.

## Numbers

- usable ledgers 9/41 to 41/41; 12,629 pages; 5,008 printed labels; rebuilt page counts
  equal the marker count for 41/41 books.
- ambiguous 684 before and after; unconfirmed 683 new; coverage 53/112 (47.3) to 55/112
  (49.1); part_conflict 53; part check not run 40.
- authored tree with the part rule off: 108/112 (96.4). Printed tree: 7/28 (25.0) with the
  rule, 14/28 (50.0) without.
- modern-history 2,326 rows and economy 1,619 rows: locators only.

## Open

1. Which label the number is measured against.
2. Whether the part rule stays. It is the full 47 point difference.
3. Whether to re-extract the 32 empty Step 0 ledgers, since the rebuilt ones are not Step 0
   evidence.
4. Whether modern-history and economy get coverage re-measured now.
5. The acceptance click, which is the Owner's, not mine.
