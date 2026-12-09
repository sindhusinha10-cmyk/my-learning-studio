# Polity: rebuilt page ledgers, explained ambiguity, and two syllabus labels measured

Subject: polity. Run date: 2026-12-09, second pass. Agent: freebuff.
Supersedes the polity numbers in `A004-SECTION-PATH-2026-12-09.md`.
No gate was accepted. `accept_toc` stays PENDING_M4_REVIEW.

## 1. The page ledgers: the files were there, and they were empty

The earlier report said 32 of 41 polity books lost `pages.json` because
`runtime/step0/runs/` is gone. A second look, asked for by qoder, found the files:

- 9 books had a usable ledger at `mppsc new nov/runtime/step2/books/<book_id>/pages.json`.
- 32 books had a `pages.json` at `work/subjects/<subject>/books/<book_id>/pages.json`
  that exists and holds an empty list: `[]`.
- 1 book, `ea5452a94bd40c8f595bc155`, had no ledger anywhere.

So the file was present for 40 of 41 books and held zero pages for 32 of them. Counting
the file instead of its pages is what produced the "missing" wording. The locator code
was not looking in the wrong place only; the ledger it would have found had no pages in
it. Both readings were wrong in part, and the fix has to cover both.

### What was done

- `tools/run_step1_subject.py` now counts pages, not files: a candidate ledger counts
  only when it holds at least one page. It searches the compiled book directory, the
  markdown sibling, every `work/subjects/*/books/<book_id>/pages.json`, then a rebuilt
  ledger, then the Step 0 run directories.
- `tools/rebuild_page_ledgers.py` (new) reads the source PDF recorded in
  `runtime/step0/catalog.json` with pypdf and writes a ledger to
  `mppsc new nov/runtime/step1/<subject>/rebuilt_ledgers/<book_id>.pages.json`. It never
  writes over Step 0 evidence. It stores the page count, a printed label when the page
  prints a bare number line, the native character count and a route word. It stores no
  OCR text and no image path; page text still comes from `book.md`.
- `step1/toc_extractor.py` falls back to the inline sheet markers for a page count when
  a ledger holds no pages, and records that in the book notes.

### Measured result

- usable ledgers: 9 of 41 before, 41 of 41 after.
- rebuilt page counts equal the inline sheet marker count for 41 of 41 books, which is
  an independent agreement between the PDF and the extracted markdown.
- 12,629 pages in total, 5,008 printed page labels observed.
- every polity book record now carries `pages_total`, `sheets_mapped` and
  `unparsed_page_count`.

### What this did not do

The ambiguous count did not fall. It is 684 before and 684 after. The guess that missing
ledgers drive that count was wrong: 492 of the 684 rows sit in books that always had a
usable ledger, and sheet matching reads the body headings and the markdown markers, not
the ledger. The ledgers fixed a measurement defect of their own (page counts, labels and
unparsed pages), and that is all they fixed.

## 2. The 684 ambiguous rows, explained

`tools/explain_ambiguous_rows.py` (new) writes `ambiguous_rows.md` beside the artifacts.
It names a cause for every ambiguous row from that row's own recorded evidence.

| Cause | Rows | What separates it |
| --- | --- | --- |
| The title is printed on more than one sheet and the row's sheet matches none | 491 | nothing; the nearest printed sheet is named, the row still refuses |
| The title is OCR debris, not a chapter name | 146 | nothing; the book needs a re-read, not a rule |

A title that is not plain ASCII is shown in the report as question marks, so the report
stays ASCII; the original string stays in the TOC row.
| The same title and the same path on more than one row of one book | 47 | nothing; book identity and path are already equal |

So the 684 is bounded: 491 rows are one repeated-heading pattern, 146 are one OCR
quality defect in a small number of books, and 47 are one duplicate-path pattern. None
of the three can be resolved by a stricter rule; each needs either a better book text
or a human decision.

A second refusal class was added in the same pass. A row whose only sighting of its
title is more than 5 sheets from its computed sheet used to keep its computed sheet and
still earn coverage. It now carries `UNCONFIRMED_LOCATOR` and refuses credit. 683 rows
are in that class.

## 3. The two honesty defects in our own output

1. Rows with a path but no part or chapter title. 1,208 rows had `part_title` and
   `chapter_title` empty, so their path was just their own title with nothing to explain
   it. Now a row with no parent heading is its own chapter: `chapter_title` is its own
   title for 4,231 of 4,231 rows. The 1,208 rows that print no parent heading keep an
   empty `part_title` on purpose, and the part check now records `ROW_HAS_NO_PART`
   instead of borrowing the chapter title as if it were a part. 40 polity units are in
   that class and are counted in `part_unchecked_units`.
2. Units placed in a story segment with no placement route. 35 of 112 units named a
   segment and nothing else. Every placed unit now carries `story_segment_source`, and
   `story.json` `coverage_summary.placed_by` counts them: 70 by syllabus topic title,
   38 by the segment's own child chapter, 2 by sheet range, 0 unexplained.

## 4. The part rule, measured against both labels

`tools/compare_syllabus_labels.py` (new) measures the same 4,231 rows against two trees
and with the part rule on and off. Only the unit list and the rule change.

| Syllabus tree | Part rule | Units | Covered | Percent | PARTIAL | GAP | part_conflict | check not run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| authored tree (registered) | on | 112 | 55 | 49.1 | 57 | 0 | 53 | 40 |
| authored tree (registered) | off | 112 | 108 | 96.4 | 4 | 0 | 0 | 0 |
| official printed headings (draft) | on | 28 | 7 | 25.0 | 9 | 12 | 7 | 5 |
| official printed headings (draft) | off | 28 | 14 | 50.0 | 2 | 12 | 0 | 0 |

What this says, plainly:

- The whole fall from 96.4 to 49.1 is the part rule. Turn it off and the number returns
  to 96.4 on the same rows and the same code. The locator repair did not lower coverage;
  the part rule did.
- The official tree has fewer units and a low number: 12 of its 28 units are GAP, so the
  library genuinely does not hold them. That is a finding about the library, not about
  the rule.
- Neither number is official syllabus coverage. See the caveat below.

The draft tree is `step1/syllabus/polity_official_draft.json`, cut from the printed PDF
text layer: 9 Prelims topics from `PAPER-I GENERAL STUDIES` part 5, 19 printed Mains
bullets under `SECOND PAPER PART-(A)` UNIT-I to UNIT-V. Status stays
DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION. The authored tree is untouched and sits beside
it, so the two numbers compare instead of one silently replacing the other.

Wording source: `Exam_Plan_and_Syllabus_State_Service_Examination_2026_Dated_05_01_2026.pdf`,
46 pages, read on this host. Spacing was normalized and six obvious text-layer letter
errors were corrected (import^t, Fimction, Panehayati, Baekword, Scenerio, Secretaiy).
No topic was added, removed or reworded.

## 5. The caveat now sits with the number

`coverage.md` prints, directly under the percentage:

> What this percentage measures: coverage of MPPSC State Service Examination: Polity
> syllabus tree (step1/syllabus/polity.json, status
> DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION). It is a tree authored in this project and
> it is NOT the official MPPSC syllabus. Do not quote it as official syllabus coverage.

`coverage.json` carries the same fact in `syllabus.status` and `syllabus.title`. The
generated text is produced by `coverage_map._syllabus_caveat`, so it cannot drift from
the tree the run actually loaded.

## 6. Locators for modern-history and economy, without coverage numbers

`tools/run_step1_subject.py --locators-only` writes `locators.json` and changes no
existing artifact.

| Subject | Books | Rows | With chapter path | With part | Observed heading | Ambiguous | Unconfirmed | Books without a usable ledger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| modern-history | 26 | 2326 | 2326 | 1911 | 1073 | 285 | 454 | 0 |
| economy | 136 | 1619 | 1619 | 280 | 805 | 160 | 199 | 0 |

Their coverage numbers were not re-measured and are now stale against these locators.
That is deliberate: re-measuring them against our authored labels would be work the
Owner's decision can discard.

## 7. Polity numbers after this pass

| measure | A-004 report | now |
| --- | --- | --- |
| TOC rows | 4231 | 4231 |
| rows with a section path | 4231 | 4231 |
| rows with a chapter title | 3023 | 4231 |
| rows with a part title | 3023 | 3023 (1208 print no parent heading, counted separately) |
| rows COVERED | 3543 | 2860 |
| rows AMBIGUOUS_HEADING | 684 | 684 |
| rows UNCONFIRMED_LOCATOR | not measured | 683 |
| books with a usable page ledger | 9 | 41 |
| syllabus units | 112 | 112 |
| units covered | 53 (47.3%) | 55 (49.1%) |
| units PARTIAL | 59 | 57 |
| units GAP | 0 | 0 |
| part_conflict units | 55 | 53 |
| part check not run | not measured | 40 |
| units placed in a segment | 110 of 112 | 110 of 112 |
| placement route recorded | 75 of 110 | 110 of 110 |
| verdict FULL / PARTLY / NONE | 19 / 93 / 0 | 18 / 94 / 0 |

## 8. Artifact hashes (sha256)

The generated artifacts now include a caveat line, the new totals keys and the
`part_check` field, so every hash changed from the A-004 pass.

- `toc.json` 75821fa30700839a6f320710f9971d53fe4a46a528edf2980add0ebdcb9b45c8
- `skeleton.json` 2559bc4edf390cb1565f53b4b76bf5aa5c9e9613cd660f4b819374f67f40e57d
- `coverage.json` 1140ec490b966434d8dc08acaa41cdf6638b5296524207913c8cc90d5e7b0648
- `story.json` a49324fc78da051d803a20f2a3c07048b8ef79e91ae4b612f5d55b0e939c5e40
- `coverage.md` 96b270a2cc17a26c7f0d3e103844ee196357774b01412d7be318f7e23ac39412
- `ambiguous_rows.md` 0cdbb6af04b181615dfe551424537476ab456a4960d63b32f692ffeb0fd6461b
- `syllabus-label-comparison.md` fc9796bbddcc8fae4e08c31c45aaec181f934ac95e587346c414e10fd5f68c0e

## 9. Checks run

- `"mppsc new nov/step0/.venv/Scripts/python.exe" -m pytest "mppsc new nov/step1/tests" -q`:
  341 passed, 2 skipped. New cases: an unconfirmed locator refuses credit, an override
  cannot credit an ambiguous row, the part rule does not borrow the chapter title, and
  every placed unit names its placement route.
- Dash scan of every authored file: 0 U+2013, 0 U+2014.
- NOT_RUN: the Step 1 screen was not opened, so the story view is still unverified on
  screen. `frontend/src/views/Step1View.jsx` is Kilo's lane and was not touched.
- NOT_RUN: no gate was accepted, no verdict was downgraded, nothing was pushed.

## 10. Still open for the Owner

1. Which label the coverage number should be measured against: our authored tree, the
   official printed headings, or both, reported side by side. The numbers are above.
2. Whether the part rule stays, becomes a warning, or is dropped. It is the entire 47
   point difference on our own tree.
3. Whether to re-extract the 32 books whose Step 0 ledger is an empty file, so the
   original OCR record exists again. The rebuilt ledgers answer every Step 1 question,
   but they are not the Step 0 evidence.
4. Whether modern-history and economy get their coverage re-measured now, or after
   decision 1.
