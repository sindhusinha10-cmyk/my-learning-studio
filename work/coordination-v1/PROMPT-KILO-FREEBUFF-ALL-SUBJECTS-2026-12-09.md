# One paste-ready prompt for freebuff and one for Kilo, all three subjects, 2026-12-09

Paste the block for each agent into that agent's own window. Both blocks assume the repository
`C:\Users\AkshatSinha\Documents\avd\mppsc avd`, branch `arena/deepai-master-factory`, project
`mppsc new nov`, and the Owner decisions recorded as A-004, A-005 and A-006 in
`architecture/ARCHITECTURE-CHANGE-LOG.md`.

---

## BLOCK 1, paste into freebuff

Work all three subjects: polity, modern-history, economy. Do not stop after polity. Do not ask
permission for anything in this list; it is authorised. Do not accept a gate, do not push, do not
reset the recorded verdict.

Rules that came from the Owner and are not yours to reinterpret:
- The book serves any commission: "ours will be the book for any psc mppsc uppsc upsc mpsc etc".
  Nothing may hard-code MPPSC.
- Coverage denominators are official printed structures, tagged, never merged into one percentage.
- A syllabus file whose status is `DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION` may inform layout and
  must not refuse a unit.

Do this in order, per subject, then move to the next subject.

1. Ledger wiring. `runtime/step0/runs/` exists with 85 subdirectories and zero page ledgers. The
   ledgers are at `runtime/step2/books/<book_id>/pages.json`, 171 present. Point the locator code at
   where they actually are and rebuild. Report the new ambiguous count per subject.
2. Close the two places where an unproven location still earns coverage. In `step1/section_path.py`
   the ambiguous filter is only in `_natural_row` (lines 181 to 184); the override path (297 to 308,
   `_first_override_row` 158 to 166) checks only `source_map` and never `status`, and a row whose
   heading was seen 6 or more sheets away falls to `heading_seen_elsewhere` (228 to 236), keeps its
   computed sheet, is not marked ambiguous and still gets credit. Fix both, each with a test that
   fails before the fix. The existing ambiguous test passes no overrides, so it does not test its
   own name.
3. Finish your own output. Polity has 1208 of 4231 rows with `section_path` but no `part_title` or
   `chapter_title`, and 35 of 112 units with an empty `story_segment_source`. Give each either a
   real value or a stated reason it has none. Do the equivalent measurement for modern-history
   (2667 rows) and economy (3254 rows).
4. Syllabus layout keyed by exam. Move to `step1/syllabus/<subject>/<exam>-<year>.json`. First
   entries: `polity/mppsc-2026.json` and the same shape for modern-history and economy. Each file
   carries exam id, document title, date, URL, content hash, and the printed structures tagged by
   paper. For MPPSC 2026 polity the verified structures are Prelims Paper I part 5 "Constitutional
   System of India and Madhya Pradesh" with 9 topics, and Mains Second Paper Part (A) "Constitution,
   Governance, Political and Administrative Structure" with UNIT-I to UNIT-V. Source read directly:
   `https://mppsc.mp.gov.in/uploads/syllabus/Exam_Plan_and_Syllabus_State_Service_Examination_2026_Dated_05_01_2026.pdf`,
   1286387 bytes, 46 pages, metadata date 05 January 2026. Keep wording verbatim, normalise only the
   OCR spacing artifacts such as "ofIndia" and record that you did. The printed header is "PAPER-I
   GENERAL STUDIES"; there is no "Essay" in the extractable text.
5. Keep the teaching tree exam-neutral and keep the old draft numbers beside the new ones. Do not
   overwrite the 47.3 result; report it as coverage of a tree we authored, next to the official
   numbers.
6. Do not invent other commissions. Add a UPSC, UPPSC or MPSC entry only if you read that
   commission's own dated document and record its URL, date and hash. An empty slot beats an
   invented one. If you have no network route for it, write NOT_RUN and say what is missing.
7. Gap verdicts become per exam, not per subject. If the schema cannot hold that, say so in your
   reply instead of flattening it.
8. Then run the whole thing for all three subjects and report, per subject: rows with section paths,
   locator method histogram, ambiguous count, units total, covered, partial, refused by the part
   rule, and coverage against each tagged official structure.

Facts already measured, do not re-derive: polity 4231 rows, 684 ambiguous, contents_offset down to
10, 112 units, 53 covered, 59 partial, 55 part_conflict, 20 story segments, 110 of 112 units placed,
2 unplaced both State Executive with an honest fiction frame. Modern-history 2667 rows and its
tracked Step 2 report is real while Steps 3 to 5 are placeholders. Economy 3254 rows, no canonical topic tree of its own,
and it already carries a Step 2 FAIL, a Step 3 FAIL and a Step 5 BLOCKED; the draft syllabus files
for modern-history and economy were authored by qoder and are unconfirmed. The B L
Grover source that looked missing is at `runtime/step2/books/7fe31002d6daa656812c03fc/book.md`,
164333 bytes, and is absent from `book_md`.

Baselines: `pytest step1/tests/test_section_path.py -q` 8 passed in 0.05s; `pytest step1/tests -q`
338 passed and 2 skipped in 59.50s. Do not report a node total as coverage. Zero U+2013 and zero
U+2014 in anything you author. One commit with the freebuff prefix, no push. Reply with the diff and
the real numbers; qoder re-measures.

---

## BLOCK 2, paste into Kilo

You own `frontend/src/views/Step1View.jsx`. Work all three subjects; the Owner's complaint is that
Step 1 reads as a coverage checklist instead of the storytelling TOC they asked for.

1. Lead the Step 1 view with the story tree, not the extraction tree. The join data is at
   `story.json` top level: `coverage_by_segment`, 20 entries with segment id, order, title, part and
   beat, plus `coverage_summary`; and `coverage.json.story` with `units`, `full`, `partly`, `none`,
   `segments`, `unplaced_units` and `unplaced`. It is not inside each segment object. Rename the
   current tree tab, line 1085 "Syllabus & Book TOC Tree", to what it is: the source books' extracted
   headings.
2. Stop badge-ing a book heading as Pass. `nodeBadgeStatus` at line 145 turns status COVERED into
   PASS on 4005 of 4030 polity nodes. Show the kind instead: from book, syllabus topic, no source
   yet. Reserve Pass for a check that has a verdict.
3. Plain words on screen. Replace "12 MD source section(s)" at line 1572 with "12 passages from the
   source books", and fix "Independent Research (0)" and any other internal field name that reaches
   the Owner. Never print a bare check id: write the sentence first, id after, using
   `plainCheck`, `statusWord`, `checkLabel` and `isAgentOnly` from `frontend/src/lib/checkPlainEnglish.js`,
   which exists with 92 codes and 9 status words and is imported by nobody. Delete the duplicate
   `plainCheckText` at line 166 when you wire it.
4. Add an exam selector, because the book serves MPPSC, UPSC, UPPSC, MPSC and other commissions.
   Coverage must display per exam and per paper, tagged, never merged into one number. While an exam
   has no verified syllabus file, show "no official syllabus loaded for this exam yet", not zero.
5. Show the two denominators side by side when both exist, and label which is which. Show the
   draft-tree percentage only if it is labelled as coverage of a tree we authored.
6. Say honestly when a number is not measured. `text_checked`, `fully_covered` and the verdict fields
   in `coverage.json` are the words to use; a title match is not coverage.
7. Keep teaching usable with JavaScript off and keep the print path intact. Verify in the browser
   yourself and report what you actually saw, not what the build produced.

Do not touch `step1/section_path.py`, `step1/coverage_map.py`, `step1/link_audit.py`,
`step1/story_coverage.py`, `step1/syllabus/` or any `runtime/` path; freebuff owns those and is
changing them now. Do not accept a gate, do not script an acceptance, do not push. `accept_toc`
stays PENDING_M4_REVIEW for all three subjects and C1-04 stays BLOCKED; if a check blocks a screen
action, show the blocker in plain words instead of clearing it. Zero U+2013 and zero U+2014. One
commit with the kilo prefix. Reply with the diff and I re-measure the screen myself.

---

## What qoder does while they run

Re-measure both lanes when they return, record the per-subject verdicts through
`tools/pipeline_state.py` without resetting anything, update the plan and session record, and bring
the Owner only the numbers that survived measurement. Nothing in this prompt accepts a gate.
