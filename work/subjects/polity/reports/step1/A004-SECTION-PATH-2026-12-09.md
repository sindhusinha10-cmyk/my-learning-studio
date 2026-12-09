# A-004 polity: section paths, observed headings, and the story plus coverage join

Subject: polity. Run date: 2026-12-09. Agent: freebuff. Delivery: QODER-DISPATCH-STORY-TOC-2026-12-09.

Status: repair built and re-measured. No gate was accepted. `accept_toc` stays PENDING_M4_REVIEW.

SUPERSEDED IN PART, same day: the page-ledger fact in section "Blocking facts" is wrong (the ledger
files exist and 32 of them hold an empty list), the part rule gained two corrections, and the numbers
in this report were re-measured at 55 of 112 (49.1 percent). Read
`LEDGER-AND-LABEL-2026-12-09.md` for the current numbers. This file is kept as the record of the
first pass.

## What changed

1. `step1/section_path.py` (new). Every TOC row now carries `part_title`, `chapter_title`,
   `section_path` and `locator_evidence`. A heading line found in the book markdown on the row's own
   sheet is recorded with its line number and text and outranks a sheet computed from the printed
   contents list. A computed sheet is only corrected by an observed heading within 5 sheets; a
   heading seen further away is kept as `heading_seen_elsewhere` evidence and never moves the row.
   A title seen at more than one place that the section path cannot separate is marked
   `AMBIGUOUS_HEADING`, and a row that shares both title and path with another row of the same book
   is marked the same way. An ambiguous row refuses coverage credit.
2. `step1/contents_parser.py`. A page observed through an entry's own title now outranks the unit's
   median contents offset. Before, the offset overwrote an observed page for every row of a unit
   that had three or more anchors.
3. `step1/coverage_map.py`. A row marked `AMBIGUOUS_HEADING` is never matched. A unit whose syllabus
   part shares no specific word with the linked row's own part or chapter path is downgraded from
   COVERED to PARTIAL with `part_conflict` true, so it does not count as coverage.
4. `step1/link_audit.py`. Every coverage row now carries `verdict` (FULL, PARTLY, NONE) and
   `verdict_reason`. The existing `text_checked` and `fully_covered` words are unchanged.
5. `step1/story_coverage.py`. The story and the coverage are joined in the same run. Each story
   segment lists the syllabus units it answers with their verdicts, and each coverage row names its
   segment and how it was placed (`syllabus_topic_title`, `sheet_range`, or a direct child link).
   Units that fit no segment are listed as unplaced instead of being dropped.
6. `step1/validator_guard.py`. A subject with no story segment and no topic node reports G-STORY-1
   and G-STORY-2 as NOT_RUN with the reason, instead of passing on an empty denominator.
7. `tools/run_step1_subject.py` (new). Offline Step 1 rebuild for one subject from the books already
   recorded in its TOC. It writes the same artifacts the server writes and keeps the PENDING_M4_REVIEW
   and HELD markers. It never accepts a gate.

## Polity before and after

Before values are the numbers recorded in A-004 and the Step 1 artifacts at the start of this run.

| measure | before | after |
| --- | --- | --- |
| TOC rows | 4231 | 4231 |
| rows carrying a section path | 0 | 4231 |
| rows located by an observed body heading | 4 (`body_text_match`) plus 316 `markdown_heading` | 2519 `observed_body_heading` plus 1114 `body_text_match` |
| rows located by `contents_offset` | 3820 | 10 |
| rows `unlocated` | 24 | 4 |
| rows `AMBIGUOUS_HEADING` | 0 | 684 (492 from a title seen at more than one place, 192 from a repeated title and path) |
| rows whose computed sheet was corrected by an observed heading | 0 | 380 |
| syllabus units | 112 | 112 |
| units counted as covered | 108 (96.4%) | 53 (47.3%) |
| units PARTIAL | 1 | 59 (55 of them `part_conflict`) |
| units GAP | 3 | 0 |
| units read from the linked sheets | 112 | 112 |
| units where every own word was found | 29 | 31 |
| units where no own word was found | 12 | 0 |
| story segments | 20 | 20 |
| units placed in a story segment | not measured | 110 of 112 |
| verdict FULL / PARTLY / NONE | not measured | 19 / 93 / 0 |

The coverage percentage fell because the repair refused credit. It did not rise, which is the
expected direction. Polity now fails G-COV-1 at 47.3 percent against the 90 percent floor.

## Blocking facts the Owner must see

1. 32 of the 41 polity books have no `pages.json` page ledger on this host. The ledgers lived under
   `mppsc new nov/runtime/step0/runs/`, which no longer exists on this machine. The rebuilt TOC
   records `pages.json is missing` as a blocker on each of those books, and their rows are located
   from inline page markers and printed contents only. This is a data loss, not a parser choice. The
   earlier 96.4 percent run had those ledgers.
2. No book quarantine mechanism exists in this repository for Step 0 or Step 1.
   `tools/apply_quarantine_guard.py` only neutralizes retired legacy scripts under
   `work/quarantine-legacy-scripts`. No new mechanism was invented.
3. The Step 1 screen still renders the skeleton tree as the main view, which is why the Owner reads
   the page as topic coverage. `frontend/src/views/Step1View.jsx` is Kilo's lane and was not edited.
   The data the screen needs now exists: `story.json` `coverage_by_segment` and
   `coverage.json` `story`.
4. Two units are unplaced: `t-10-s3` and `t-10-s4` (State Executive). The fictional frame for that
   topic does not share the topic title, so the join could not place them by title.

## Artifact hashes

Before (start of run, sha256):

- `toc.json` 57ff305fa10267a9ddd4834eee0e09a3c67e43d6d0742023988896f365bdfa45
- `skeleton.json` a2d4a71f518d8d27d21584f4ffec4f3010012de68262dca420144e63cb875b1d
- `coverage.json` 508eaa399dbb89a98e82e43ca23412fe3aea71f73fb35b844b44f040fbb6c096
- `story.json` 6e7413487c82f067c35cab5657a0d3ea65e23a1a7aeca16532b09de3b881634c
- `coverage.md` dc69bb1b3fd901b20248ebba109e2a921459150356c05576c00b228ca668aa01

After:

- `toc.json` a2c21c06f6855caeb90e540b6b2abbfcc493fb5a6d3ea979d43de2ea8a196b51
- `skeleton.json` a7bfe5ae286398120d8dfa38d3815a3bda68b2878b6a01581c7804b92775c3e2
- `coverage.json` 5b9ec12285e7f726ff942e976e6b7bd16d09c3a6b7e9fce4824c2003893757f2
- `story.json` 2712a57f906201fe0a3ecd665899d221ef219061b5c51df773f3e440164ca9f0
- `coverage.md` 86a959406fdf114d0a7f43c10b9acd38f260521f9b418445a6e077b05368a364

## Checks run

- `"mppsc new nov/step0/.venv/Scripts/python.exe" -m pytest "mppsc new nov/step1/tests" -q`:
  338 passed, 2 skipped. New cases: section path chain, observed heading beating a computed offset,
  a far heading not moving a row, `AMBIGUOUS_HEADING` refusing credit, a contradicted syllabus part
  not counting as covered.
- Dash scan of every authored file: zero U+2013 and zero U+2014.
- NOT_RUN: the screen was not opened in a browser, so the story view is unverified on screen.

## Official syllabus check on the part rule

Two free research agents read the official MPPSC syllabus on 2026-12-09.

- Prelims, Paper I General Studies, part 5 is printed as `Constitutional System of India and Madhya
  Pradesh`, with 9 printed topics from `Constituent Assembly` to `Good Governance in Madhya Pradesh`.
- Mains, `SECOND PAPER`, `PART- (A) Constitution, Governance, Political and Administrative
  Structure`, has 5 printed units.
- Source: `https://mppsc.mp.gov.in/uploads/syllabus/Exam_Plan_and_Syllabus_State_Service_Examination_2026_Dated_05_01_2026.pdf`

Our `step1/syllabus/polity.json` uses six part titles of our own making: `Foundations of the
Constitution`, `Rights and Duties`, `Amendment and Basic Structure`, `Union and State Government`,
`Judiciary, Federalism and Emergency`, `Local Government, Elections and Schedules`. None of them is a
printed MPPSC part title.

So the `part_conflict` rule compares a book chapter against a grouping this project invented. The 55
refused units are refused because they do not match our label, not because they do not match the
printed exam syllabus. The rule is doing what it was told, but the label it trusts is not official.
This is the first decision the Owner should take before the number is reproduced on modern-history
and economy.

## Still open for the Owner

- The acceptance click. Nothing here accepts a gate.
- Whether to re-extract page ledgers for the 32 books that lost them.
- Whether a `part_conflict` downgrade should stay as strict as it is: it moved 55 polity units from
  COVERED to PARTIAL and is the single largest reason for the drop, and the part titles it compares
  against are ours, not the printed MPPSC ones.
- Whether `step1/syllabus/polity.json` should be re-cut to the 9 printed Prelims topics.
