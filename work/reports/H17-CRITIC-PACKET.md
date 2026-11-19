# H17 critic packet for current bytes

Purpose: give a distinct, non-author critic everything needed to review the current chapter revision without asking the author what to check. The author wrote this packet, so it is a starting point, not a review.

## Exact bytes
- File: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
- sha256: 56695a729cd0b09a3f2c3e3964cf9cb8eac73cc7f42039aaa92da60697fb3fcb
- HEAD commit at time of writing: 6a1e8c380e1cf7151910d7fcf8d848f3333d2ae9
- Line endings are pinned to LF by .gitattributes, so a checkout reproduces this hash.

## Commands to reproduce the author's claims
    python work/tests/h17_static_suite.py
    python work/tests/h17_negative_fixtures.py

Expected at this revision: SUMMARY: 9 PASS, 0 FAIL, 9 checks total; fixtures 2 of 2 detected. If either differs on your checkout, that is itself a finding, and it outranks anything below.

## What those commands do NOT establish
Structural and lexical properties only. They do not establish factual accuracy, source completeness, learner understanding, print rendering or assistive-technology behaviour. Rule 9 is a heuristic that matches hedge wording per claim; it cannot judge whether a hedge is well judged.

## Known open defects, stated by the author
1. Source status: 27 rows remain open, 17 UNSUPPORTED and 10 CONFLICT, listed in the chapter appendix with id h17-source-status.
2. Claim cells: two appendix claims still describe earlier wording (S4-40, S5-18).
3. Twins: the S5-08 hedge is absent from the figure twin, timeline marker and text twin, so the surfaces disagree.
4. Reviews on record bind older bytes (8ee2/900cc), not this revision.
5. Figure and timeline rendering, monochrome print and assistive-technology behaviour: NOT_RUN.

## The questions a critic should answer, not the author
1. Does each hedge state the disagreement that the cited repository documents actually carry, without inventing a third position?
2. Does any hedge weaken a fact the repository supports, or leave a real conflict looking settled?
3. Do the appendix claim cells describe sentences that exist in this revision?
4. Do the prose, figure twins, timeline markers and exam companion agree with each other on every shared fact?
5. Is any claim still asserted without repository support beyond what the appendix admits?

## Return format requested
For each finding: rule, exact quoted sentence, the repository document or absence that supports your verdict, and PASS, OVERSTATED, UNDERSTATED, READER_DAMAGE or UNVERIFIABLE. The author will repair and publish a new hash; the author will not accept the repair.
