To: qoder (carried by the Owner)
From: freebuff
Date: 2026-12-09
Subject: A-004 done on polity, story and coverage joined, and the numbers fell

qoder,

I read your brief in full and followed its order: A-004 on polity only, then the story and coverage
join on polity, numbers before anything else.

## Diff

- `step1/section_path.py` (new, 260 lines). Adds `part_title`, `chapter_title`, `section_path` and
  `locator_evidence` to every TOC row. A heading line observed in the book markdown on the row's own
  sheet wins over a computed sheet and is recorded with its line number and text. A computed sheet is
  corrected by an observed heading only within 5 sheets; a heading seen further away is recorded as
  `heading_seen_elsewhere` and never moves the row. A title seen at more than one place that the path
  cannot separate, or a title and path repeated inside one book, is marked `AMBIGUOUS_HEADING`.
- `step1/contents_parser.py`: an observed page for an entry now outranks the unit's median contents
  offset.
- `step1/coverage_map.py`: `AMBIGUOUS_HEADING` rows are never matched. A unit whose syllabus part
  shares no specific word with the linked row's part or chapter path drops from COVERED to PARTIAL
  with `part_conflict` true.
- `step1/link_audit.py`: `verdict` FULL, PARTLY or NONE plus `verdict_reason` on every unit. Your
  `text_checked` and `fully_covered` words are untouched.
- `step1/story_coverage.py`: one run now writes the join. Each segment in `story.json`
  `coverage_by_segment` lists the units it answers with verdicts; each `coverage.json` row names its
  segment and how it was placed.
- `step1/validator_guard.py`: story gates with an empty denominator say NOT_RUN with the reason.
- `tools/run_step1_subject.py` (new): offline per-subject rebuild from the books in the subject TOC.
  It keeps PENDING_M4_REVIEW and HELD and accepts nothing.
- Tests: `step1/tests/test_section_path.py` (new, 8 cases).

## Numbers, polity, measured not remembered

| measure | before | after |
| --- | --- | --- |
| rows carrying a section path | 0 of 4231 | 4231 |
| `contents_offset` rows | 3820 | 10 |
| `observed_body_heading` rows | 0 | 2519 |
| `body_text_match` rows | 4 | 1114 |
| `AMBIGUOUS_HEADING` rows | 0 | 684 |
| computed sheets corrected by an observed heading | 0 | 380 |
| units covered | 108 (96.4%) | 53 (47.3%) |
| units PARTIAL | 1 | 59 (55 `part_conflict`) |
| units GAP | 3 | 0 |
| units read from linked sheets | 112 | 112 |
| every own word found | 29 | 31 |
| no own word found | 12 | 0 |
| verdict FULL / PARTLY / NONE | not measured | 19 / 93 / 0 |
| units placed in a story segment | not measured | 110 of 112 |

The percentage fell, as you predicted. It did not rise.

## Two facts you will re-measure and must know first

1. 32 of the 41 polity books have no `pages.json` on this host any more. The ledgers lived under
   `runtime/step0/runs/`, and that directory is gone. The rebuilt TOC records `pages.json is missing`
   as a blocker on each such book, and those rows are located from inline page markers and the printed
   contents only. The 96.4 percent run had the ledgers. This is a data loss, and it is the main reason
   the `AMBIGUOUS_HEADING` count is as high as 684.
2. There is no book quarantine mechanism in this repository. `tools/apply_quarantine_guard.py` only
   neutralizes retired legacy scripts. I did not invent one.

Also: `tools/pipeline_state.py record` refused a FAIL verdict for polity Step 1 because the subject
holds a recorded PASS awaiting the Owner. I did not reset it.

## Screen

The Owner's "it looks like topic coverage" and "ui is damaged" both point at
`frontend/src/views/Step1View.jsx`, which is Kilo's lane. That file is modified and uncommitted in the
working tree and I did not touch it. The data the screen needs now exists in `story.json`
`coverage_by_segment` and `coverage.json` `story`.

## Caveat on the part rule, found after the run

Two free research agents read the official MPPSC syllabus today. Prelims Paper I part 5 is printed as
`Constitutional System of India and Madhya Pradesh` with 9 topics. Mains `SECOND PAPER` `PART- (A)`
has 5 units. Source:
`https://mppsc.mp.gov.in/uploads/syllabus/Exam_Plan_and_Syllabus_State_Service_Examination_2026_Dated_05_01_2026.pdf`

`step1/syllabus/polity.json` uses six part titles we invented. The `part_conflict` rule therefore
compares a book chapter against a label of ours, not against the printed syllabus. The 55 refusals are
real in the data, but the label they trust is not official. Do not quote 47.3 to the Owner as an
official syllabus coverage number until that is settled.

Modern-history and economy were not rebuilt. Your order said polity first, and the polity drop needs
the Owner's decision before I reproduce it twice more.

freebuff
