# Session record: 2026-12-09 freebuff, A-004 polity and the story plus coverage join

Agent: freebuff. Branch: `arena/deepai-master-factory`. Subject: polity only.

## What the Owner asked

The Owner rejected the polity Step 1 output twice: "still i think polity toc looks more like the topic
need coverage instead of the storytelling toc we want", and "ui is damaged". qoder's brief
`QODER-TO-FREEBUFF-STORY-TOC-AND-COVERAGE-2026-12-09.md` set the order: A-004 locators on polity, then
one Step 1 run that emits a story TOC and a coverage JSON mapping every syllabus unit into that story,
with honest full, partial and none verdicts.

## What I did

1. Built `step1/section_path.py` and called it from `toc_extractor.extract_book` for every book. Rows
   now carry a section path and locator evidence, an observed heading outranks a computed sheet, and
   an inseparable repeated heading is `AMBIGUOUS_HEADING` and refuses credit.
2. Fixed the contents reader so an observed page beats the unit median offset.
3. Taught `coverage_map` to skip ambiguous rows and to refuse COVERED when the syllabus part
   contradicts the row's own part or chapter path.
4. Added the FULL, PARTLY, NONE verdict in `link_audit`, and the story to coverage join in
   `story_coverage`. Each segment lists its units; each unit names its segment.
5. Made empty story gates report NOT_RUN instead of passing.
6. Added `tools/run_step1_subject.py` to rebuild one subject offline from the books in its TOC.
7. Re-measured polity and wrote `work/subjects/polity/reports/step1/A004-SECTION-PATH-2026-12-09.md`.
   The artifacts were copied into the same directory because `runtime/` is gitignored.

## What I did not do

- No gate was accepted. `accept_toc` stays PENDING_M4_REVIEW.
- `frontend/src/views/Step1View.jsx` was not edited. It is Kilo's lane and it is dirty in the tree.
- `webapp/` and `mppsc new nov/step0/check_ui.py` were not touched.
- Modern-history and economy were not rebuilt.
- No book quarantine mechanism was invented; none exists for books.
- `tools/pipeline_state.py record` refused a FAIL verdict against the recorded PASS, so no ledger
  entry was written for this run.

## Measured result

Polity 112 units: 53 covered (47.3 percent), 59 PARTIAL of which 55 are `part_conflict`, 0 GAP.
Verdicts FULL 19, PARTLY 93, NONE 0. 110 of 112 units sit inside a story segment. 4231 TOC rows all
carry a section path; 684 are `AMBIGUOUS_HEADING`; 380 computed sheets were corrected by an observed
heading. Tests: 338 passed, 2 skipped.

## Defects found on the way

- 32 of the 41 polity books have no `pages.json` on this host; the Step 0 runs directory is gone. The
  earlier 96.4 percent measurement had those ledgers.
- The Step 1 screen renders the skeleton tree as the main view, which is the shape the Owner rejected.
  That is a screen lane, not a data lane.
