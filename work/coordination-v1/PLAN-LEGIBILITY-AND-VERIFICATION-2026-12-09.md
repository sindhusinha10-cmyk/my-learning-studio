# Plan: make Step 1 output readable, honest and validated, 2026-12-09

Trigger: the Owner's screenshot of `127.0.0.1:8089/#/step1?subject=polity` showed 86 unreadable
headings badged green Pass, a bare `0` on every row, the story collapsed into one line, and a coverage
panel from a stale run. Their question was whether any real validation of the TOC exists. It does not.
This plan closes that, then verifies what the two builders have already returned.

Companion prompts, paste-ready: `work/coordination-v1/PROMPT-LEGIBILITY-GATE-2026-12-09.md`.

## Goal

One sentence: a reader can read every heading the pipeline credits, and nothing unreadable, unproven or
stale can be presented as success.

## What is already measured, so nobody re-derives it

| item | value | source |
| --- | --- | --- |
| polity TOC rows | 4231: COVERED 2860, AMBIGUOUS 684, UNCONFIRMED 683, GAP 4 | freebuff `8dabd94b` |
| modern-history rows | 2326: 1574, 285, 454, 13 (was a stale 2667) | freebuff `8dabd94b` |
| economy rows | 1619: 1249, 160, 199, 11 (was a stale 3254) | freebuff `8dabd94b` |
| teaching-tree coverage | polity 96.4, modern-history 72.7, economy 72.4 | freebuff, claimed |
| official MPPSC 2026 polity | Prelims 55.6 (5 of 9), Mains 10.5 (2 of 19) | freebuff, claimed |
| official MPPSC 2026 modern-history | Prelims part1 16.7, part2 0.0 with 9 gaps, Mains 8.3 | freebuff, claimed |
| official MPPSC 2026 economy | Prelims 22.2, Mains 26.8 | freebuff, claimed |
| unreadable polity headings | 86, all status COVERED, all from one book | qoder, measured |
| that book | `book_md/1307f2201fea6637d62961de.md`, 1105940 bytes, 193520 junk glyphs, 0 Devanagari | qoder, measured |
| other flagged books | 36 of 226 at junk rate 0.3 percent or above | qoder, measured |
| healthy Hindi books | 52 of 226 with more than 500 real Devanagari characters | qoder, measured |
| test suite | 341 passed, 2 skipped, 1 failed | qoder, reproduced |
| the failing test | `test_story_builder.py::test_real_modern_history_skeleton_builds_one_segment_per_supported_topic`, segment part is the fallback string "Further topics" | qoder, reproduced |
| live polity coverage artifact | 108 of 112 covered, older than the committed 55 of 112 | qoder, measured |
| tracked report size | `8dabd94b` added 505908 lines of raw JSON to `work/subjects/` | qoder, measured |

Everything marked "claimed" is a freebuff assertion I have not yet re-measured.

## Phase 1, freebuff: legibility becomes a gate that fails closed

1. One detector, one place. A heading with two or more characters in the private use area, `U+FFFD`, or
   the Mac Roman mojibake set is `UNLEGIBLE_TEXT`, records the codepoints and the book id, and is never
   credited, never matched, never silent. Same treatment as `AMBIGUOUS_HEADING` and `UNCONFIRMED_LOCATOR`.
2. Test written first, using a real garbled heading copied from that book, shown failing before the fix.
3. The broken Hindi book decided in the open: re-extracted from its own source PDF with a route that
   recovers Devanagari, recording PDF path, edition, hash and tool, or marked `NOT_USABLE` with the
   reason and its 86 headings voided. Silently dropping it is not an option, and neither is keeping the
   Pass badges.
4. Triage the other 35 flagged books by subject and report which are broken text layers and which are
   decorative glyphs in small files.
5. Fix the story builder fallback. A segment whose part is "Further topics" is an unplaced topic, and
   the failing test is correct to refuse it. Either give those topics real parts or say plainly that
   modern-history has no story for them.
6. Rebuild the live artifacts so the screen and the reports come from the same run, and report the
   before and after covered counts for all three subjects.

Evidence: the new test, the suite green or a named honest failure, `git show --stat` proving no Kilo
file touched, and the re-measured table.

## Phase 2, Kilo: the screen stops presenting failure as success

1. No Pass badge on a heading the reader cannot read. Until the status field lands, use the same
   detector and render "unreadable heading, source book <id>, not usable".
2. Show the source book for every root heading, so a broken corpus is visible instead of invisible.
3. Remove or explain the bare `0`, the "Independent Research (0)" tab label, and any surviving internal
   field name.
4. Lead the view with the story tree. The story must not sit collapsed above a wall of extraction rows.
5. Stamp every panel with the run it came from. A number without a timestamp is presented as current
   when it may be days old.
6. Verify in the browser and paste what was actually seen.

Evidence: browser observation, not a build exit code.

## Phase 3, qoder: verify, record, and stop inflating the repository

1. Re-measure all three subjects against the artifacts, not the mail. Resolve every "claimed" row above
   into measured or NOT_RUN.
2. Confirm each credit rule with a test that fails when the rule is reverted in a scratch copy.
3. Verify the official syllabus files carry the full hash, date, URL and verbatim printed headings; the
   hash prefix `d71c53f3` is currently an unverified assertion.
4. Report hygiene. `8dabd94b` put 505908 lines of raw JSON into tracked reports because I told the agent
   to publish real reports. That was my instruction and it was wrong at that size. Tracked reports become
   human-readable summaries with a stated artifact path and size; the bulk JSON stays in `runtime/` or
   moves to an explicit data path with a ceiling. I own the correction and will state the size before
   anything else is committed.
5. Record per-subject verdicts through `tools/pipeline_state.py`. No reset.
6. Session record and, if the shape changed, an architecture entry. Dash check, commit, no push.

## Phase 4, decisions only the Owner can make

1. Authorise the ledger downgrade so polity Step 0 reads FAIL. The tool refuses without the Owner's own
   phrase, so the recorded PASS currently contradicts the audit.
2. The fate of the broken Hindi book: OCR re-extraction, or excluded as unusable.
3. Whether the failing story-builder test blocks Step 1 acceptance.
4. Whether the 5 unpushed commits are pushed, knowing Kilo already pushed once without authorisation.
5. Whether the teaching tree stays the main denominator now that official printed structures are
   measured beside it at 55.6 and 10.5 for polity.

## Stop conditions and rules that do not change

No gate accepted by any agent. `accept_toc` stays PENDING_M4_REVIEW, C1-04 stays BLOCKED. No push, no
reset, no background tasks or servers, no edits outside a lane, zero U+2013 and zero U+2014, no
credential or free-model config access. The repository prints commit-graph and object errors on every
commit and still succeeds; that noise is known and is not a reason to attempt destructive repair
without the Owner.
