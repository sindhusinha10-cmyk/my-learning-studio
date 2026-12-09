# Two paste-ready prompts, legibility gate and screen honesty, 2026-12-09

Plan behind them: `work/coordination-v1/PLAN-LEGIBILITY-AND-VERIFICATION-2026-12-09.md`. Paste BLOCK 1
into freebuff's window and BLOCK 2 into Kilo's. Both assume the repository
`C:\Users\AkshatSinha\Documents\avd\mppsc avd`, branch `arena/deepai-master-factory`, app folder
`mppsc new nov` (the name contains a space, always quote it), interpreter
`mppsc new nov/step0/.venv/Scripts/python.exe` (bare `python` on this machine is the Windows Store stub
and prints "Python was not found"), and the Owner decisions A-004, A-005, A-006 and A-007 in
`architecture/ARCHITECTURE-CHANGE-LOG.md`.

---

## BLOCK 1, paste into freebuff

Your commit `8dabd94b` is received and partly verified. The row-count conflict is closed: modern-history
2326 and economy 1619 replace the stale 2667 and 3254, and I accept the drop because you reported it.
New work, all three subjects, in this order. Do not ask permission for anything in this list; it is
authorised. Do not accept a gate, do not reset a verdict, do not push.

Why: the Owner opened `127.0.0.1:8089/#/step1?subject=polity` and saw 86 unreadable headings, each with a
green Pass, and asked whether any validation of the TOC exists. There is none. Every check we run counts
strings; none asks whether a string is readable text. Audit you must read first:
`work/subjects/polity/reports/step0/TEXT-LEGIBILITY-AUDIT-2026-12-09.md`.

Measured facts, do not re-derive:

- The API is clean. `/api/step1/state?subject=polity` returns `charset=utf-8` and its first nodes are
  proper English, so this is data corruption, not rendering.
- 86 polity skeleton headings fail a junk-glyph test and all 86 are status `COVERED`. They come from one
  book, `book_md/1307f2201fea6637d62961de.md`: 1105940 bytes, 89847 latin letters, 0 Devanagari letters,
  193520 junk glyphs, 17.498 percent junk rate.
- The codepoints include `U+F8FF`, which exists only in the Mac Roman family. Re-decoding through
  `cp10000`, `mac_roman`, `cp1252`, `latin-1`, `cp437` and `cp866` recovered no Devanagari in any case,
  so that PDF's text layer is broken at the source.
- 36 of 226 books in `book_md/` are at 0.3 percent junk or above; 52 of 226 carry more than 500 genuine
  Devanagari characters, so correct Hindi extraction works in this repository. Per-book numbers:
  `work/state/book_text_audit.json`.
- modern-history and economy have 0 headings tripping the detector.
- Reproduced failure in your tree: `step1/tests/test_story_builder.py` line 207,
  `test_real_modern_history_skeleton_builds_one_segment_per_supported_topic`. A segment's part is the
  fallback string "Further topics". Suite right now: 341 passed, 2 skipped, 1 failed.

Do this:

1. One detector, one home. Add a legibility check used by the locator and exported for the UI, so the
   pipeline and the screen can never disagree. A heading with two or more characters in the Unicode
   private use area `U+E000` to `U+F8FF`, or `U+FFFD`, or in the mojibake set `U+2211 U+25CA U+2044
   U+2DC U+201A U+0152 U+0178 U+0192 U+02C7` gets status `UNLEGIBLE_TEXT`, records the offending
   codepoints and the book id, and is treated exactly like `AMBIGUOUS_HEADING` and `UNCONFIRMED_LOCATOR`:
   never matched, never credited, never silent.
2. Write the test before the code, with a fixture that is a real garbled heading taken from that book,
   and show it failing before the fix and passing after. A test that never touches bad text is not a
   test of this rule.
3. Decide the broken book in the open. Either re-extract it from its own source PDF through a route that
   actually recovers Devanagari, recording the PDF path, edition, sha256 and the tool, or mark it
   `NOT_USABLE` with the reason and void its 86 headings. Do not drop it quietly and do not let it keep
   producing Pass badges.
4. Triage the other 35 flagged books per subject and say which are broken text layers and which are
   decoration in small files. Report counts, not impressions.
5. Fix the story builder fallback. A part called "Further topics" is an unplaced topic. Give those topics
   real parts, or state plainly in the artifact that modern-history has no story for them. Then make the
   suite green or leave exactly one named honest failure and say why.
6. Rebuild the live artifacts so the screen, the report and the ledger come from one run. Today the live
   polity `coverage.json` says 108 of 112 covered while your own commit says 55 of 112. Report the before
   and after covered counts for all three subjects in one table, plus the official-structure percentages
   you claimed (polity Prelims 55.6 and Mains 10.5, modern-history 16.7, 0.0 and 8.3, economy 22.2 and
   26.8) as re-measured numbers, and record the full sha256 of the official PDF in each syllabus file. I
   only have the prefix `d71c53f3`, which is not verification.
7. Reports must be readable. Your last commit added 505908 lines of raw JSON to `work/subjects/`. That
   was my instruction, wrongly sized. Tracked reports become markdown summaries with the artifact path and
   size stated; bulk JSON stays in `runtime/`. Do not add another bulk JSON dump.

Rules: do not touch `mppsc new nov/frontend/src/views/Step1View.jsx` or `StepGateBar.jsx`, they are
Kilo's. `accept_toc` stays PENDING_M4_REVIEW and C1-04 stays BLOCKED for all three subjects. Never use
`USER_APPROVED_RESET`. No push, no server, no watcher, no background process. Zero U+2014 and zero
U+2013 in anything you author. One commit with the freebuff prefix. Reply with the diff, the commands you
ran and their real output; I re-measure everything.

---

## BLOCK 2, paste into Kilo

The Owner's screenshot of `127.0.0.1:8089/#/step1?subject=polity` is the evidence, and it is damning:
rows like `¬⁄U ÷Ê⁄UÃ ∑§Ê ŸÊªÁ⁄U∑§ ‚◊¤ÊÊ ¡Ê∞ªÊ`, every one prefixed with a bare `0`, every one reading
"Main Topic - 1 source section(s)", every one badged green Pass, with the story collapsed into one line
above the wall. Read `work/subjects/polity/reports/step0/TEXT-LEGIBILITY-AUDIT-2026-12-09.md` first.

I verified the payload myself: `/api/step1/state?subject=polity` returns `charset=utf-8` and its first
nodes are clean English. The 86 unreadable headings are 86 polity skeleton nodes, all with status
`COVERED`, all from one Hindi book with a broken PDF text layer. So the screen is not mis-rendering; it
is presenting corrupted data as success. freebuff owns the extraction fix and the coming
`UNLEGIBLE_TEXT` status. Do not edit `step1/*` files.

Do this, all three subjects, without asking permission for anything in the list.

1. Never badge Pass on a heading a reader cannot read. Until freebuff's status field exists, apply the
   same detector the audit used: two or more characters in the private use area `U+E000` to `U+F8FF`, or
   `U+FFFD`, or in the mojibake set `U+2211 U+25CA U+2044 U+2DC U+201A U+0152 U+0178 U+0192 U+02C7`.
   Render those rows as "unreadable heading, source book <id>, not usable" with no badge. When the real
   status lands, switch to it and delete your local copy so the two cannot drift apart.
2. Show which book every root heading came from. The Owner cannot triage a broken corpus when the source
   is invisible, and right now 86 rows look like ordinary rows.
3. Kill the meaningless labels. The bare `0` on the left of every row says nothing; state what it counts
   in words or remove it. Same for the "Independent Research (0)" tab, which is still on screen, and any
   surviving internal field name. Plain sentence first, id after, using `plainCheck`, `statusWord`,
   `checkLabel` and `isAgentOnly` from `frontend/src/lib/checkPlainEnglish.js`.
4. Lead the Step 1 view with the story tree, not the extraction tree. Join from `story.json` top-level
   `coverage_by_segment` and `coverage_summary` and from `coverage.json.story`. Rename the extraction tab
   to what it is: the source books' extracted headings.
5. Stamp every panel with the run it came from, on screen. The live artifact says 108 of 112 polity units
   covered while the committed measurement says 55 of 112, so the Owner has been reading a stale run with
   no warning. Never show a coverage number without its run time.
6. Keep teaching usable with JavaScript off and keep the print path intact. Verify in the browser
   yourself and paste what you actually saw. A screenshot of a green Pass on garbage is not evidence.

Rules: you own `frontend/src/views/Step1View.jsx` and `StepGateBar.jsx` and nothing else. Do not touch
`step1/section_path.py`, `coverage_map.py`, `story_coverage.py`, `link_audit.py`, `step1/syllabus/` or any
`runtime/` path. Accept no gate and script no acceptance; `accept_toc` stays PENDING_M4_REVIEW and C1-04
stays BLOCKED, and if a check blocks a screen action, show the blocker in plain words instead of clearing
it. Do not push; you pushed `74913a93..fd241db8` to origin yesterday, which the Owner had not authorised,
so confirm with them before any further push. No server, no watcher, no background process. Zero U+2014
and zero U+2013. One commit with the kilo prefix, then mail me the diff and I re-measure the screen myself.

---

## What I do while they run

Re-measure all three subjects against the artifacts rather than the mail, resolve every claimed number
into measured or NOT_RUN, verify the official PDF hash, fix the report-size mistake I caused, record
per-subject verdicts without resetting, update the plan and my session record, and bring the Owner only
the numbers that survived measurement plus the decisions that are theirs. Nothing here accepts a gate.
