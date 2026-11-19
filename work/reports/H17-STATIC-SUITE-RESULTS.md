# H17 static suite: captured results, run-bound

Story: US-17 (H17 reproducible static regression suite).
Runner: work/tests/h17_static_suite.py, authored by another worker in this repository. This file records what the runner printed, names the runner revision and the chapter bytes for every run, and states which verdicts a separate reviewer disputes. It does not restate the runner's design.

Every number below came from a command on this machine. The suite is read-only against the chapter.

## 1. Two runs, each bound to its own bytes

The runner and the chapter were both edited by other agents during this session, so a result without its two hashes is worthless. There are two recorded runs.

| | Run A | Run B (current) |
|---|---|---|
| Runner sha256 | cd48ad348b1ae3c149af122f422e61430795f18ad4e472943ab726b16fdb1461 | 28ce8416a27bfe90be885ab6b7bac66877487a804148b4edb48a1716b940427f |
| Runner bytes | 23440 | 25767 |
| Chapter sha256 | 8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c | 900cc7f17f9fe30f288a5d810b0439194047e0dd458b2ae2518581f7668d05b2 |
| Chapter bytes | 136122 | 136477 |
| Claim map sha256 | f763f74ea75b87d8c2325f9f03977472c47b12c16bc430ce51ed95ad434774e7 | same |
| Result | 8 PASS, 1 FAIL, 9 checks | 9 PASS, 0 FAIL, 9 checks |
| Exit code | 1 | 0 |
| R9 hedge coverage | 5 of 11 | 11 of 11 |

Run A's red light on R9 and Run B's green light on R9 differ because the check changed, not because the chapter changed materially: the later runner widened its hedge vocabulary and its passage matching. Section 4 records why R9's 11 of 11 still should not be quoted as settled.

Run B is reproducible from its two hashes: the command is `python work/tests/h17_static_suite.py`, two consecutive runs were byte-identical, and the exit code was 0 both times.

## 2. Captured output, Run B

```
H17 static suite: story US-17, mechanical checks only
target: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
target sha256: 900cc7f17f9fe30f288a5d810b0439194047e0dd458b2ae2518581f7668d05b2
target bytes: 136477
claim map: work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md
claim map sha256: f763f74ea75b87d8c2325f9f03977472c47b12c16bc430ce51ed95ad434774e7

[PASS] R1 encoding: U+2014=0, U+2013=0, non-ASCII=0 in 136477 characters
[PASS] R2 tag balance: balanced: section=8/8 table=13/13 tbody=13/13 thead=13/13 figure=4/4 div=24/24 ul=14/14 ol=1/1
[PASS] R3 table caption: 13 of 13 tables carry a caption element
[PASS] R4 figure twin: 4 figures: each has an id and an adjacent text twin
[PASS] R5 no scripting: 0 script elements, 0 onclick, 0 onload
[PASS] R6 banned phase classes: 0 matches for 5 banned tokens in class attributes and stylesheet selectors
[PASS] R7 ids and labels: 25 unique ids, all aria-labelledby targets resolve
[PASS] R8 source-status appendix: claim map UNSUPPORTED=20 CONFLICT=11 total=31; appendix rows=31 (UNSUPPORTED=20 CONFLICT=11)
[PASS] R9 conflict hedges: coverage 11 of 11 CONFLICT rows carry a hedge sentence in a keyword-matching station passage; matched hedges: S4-25, S4-27, S4-32, S4-40, S4-43, S5-08, S5-09, S5-10, S5-18, S5-31, S5-40 (per-row matched sentences are printed by the runner; the single R9 line is 1533 characters and is abbreviated here only by replacing its eleven quoted fragments with their row codes)

SUMMARY: 9 PASS, 0 FAIL, 9 checks total
```

The only edit made to the captured text above is that abbreviation in the R9 line, and it is labelled. Everything else is byte-identical to stdout. Run the command to get the full line.

## 3. Revision history: two earlier verdicts were false

Recording these matters, because a test artifact that reports a false failure is worse than no test.

| Verdict | Cause in that runner revision | Status now |
|---|---|---|
| R2 tag balance FAIL, "section leaves 8 unclosed element(s)" and the same for seven other tags | the nesting loop treated a closing tag as self-closing because it tested the group that captured the leading slash of `</tag>`, so every close tag was skipped and depth never fell | passes in Run B |
| R8 FAIL, "claim map UNSUPPORTED=0 CONFLICT=0 total=0" | read during an edit, when the claim-map parser returned no rows | passes in Run B and prints 20 plus 11 equals 31 |

An independent nesting check with the standard library `html.parser` on the same bytes found zero unclosed elements and zero mismatched end tags, confirming the chapter was balanced and the first R2 verdict was wrong.

The runner changed at least three times during this session (23440 bytes, then 25767 bytes). Any recorded run must therefore name its runner hash, which Run A and Run B above do. A first draft of this file recorded Run A's hash beside a later run's output; that was an error and it is corrected here.

## 4. What R9's 11 of 11 does not settle

A separate non-author review examined all eleven CONFLICT rows by hand and disagreed with the suite on one row. Its finding, recorded in work/reports/US-16/deepai-avd-peer-reviewer/US-16-HEDGE-REVIEW.md, is:

- 9 rows hedged in the narrative.
- 1 row corrected rather than hedged (S5-40, where the Table H17-S5 allies row now reads that Holkar's court stayed neutral while its state troops joined the rebels).
- 1 row adjudicated but not hedged (S4-43, which asserts 1854 and explains 1853 away instead of hedging).

So "11 of 11" counts S4-43 as hedged because its text matches a hedge keyword, while the reviewer reads that passage as still asserting the date. Two defensible readings of the same sentence, and the difference matters because it is the only disputed row. The honest statement is: nine rows are clearly hedged, one is corrected, one is disputed.

The reviewer also found that the S4-25 hedge, "The manner of her death is not settled", may overstate doubt in the other direction, since the repository documents agree on a self-inflicted death and differ only on the weapon.

## 5. A related defect the suite does not test

R4 reports four figures and passes; it does not look at the five `div class="book-illustration"` blocks, ids fig-h17-img-01 to fig-h17-img-05. All five print "No image is mounted in this revision", yet two of them embed an `svg`, so their own notice is stale. No `svg-h17-img-*.svg` asset file is referenced anywhere in the staged file.

## 6. What the checks do and do not establish

| Rule group | Establishes | Does not establish |
|---|---|---|
| R1 encoding | the banned characters are absent from these bytes | that the prose is correct or readable |
| R2 balance, R7 ids | markup nests, ids are unique and labels resolve | valid HTML, correct rendering, working layout |
| R3 captions, R4 twins | captions and text equivalents are present | that they are accurate or complete |
| R5, R6 | teaching does not depend on script, and no banned class token is used | that no renamed equivalent template exists |
| R8 coverage | appendix rows equal the claim map's flagged rows | that each row's evidence statement is true |
| R9 hedges | rows match a hedge keyword near a passage | that the hedge is accurate, sufficient, or that every row is covered |

Coverage in R8 is structurally correct but substantively contested: a bounded source pass and the peer review both found appendix rows that grade a claim UNSUPPORTED while repository documents do assert it, including S4-10, S4-11 and S4-14 that I re-checked myself, plus S5-33 and S5-35 which the first source pass missed. An appendix that says UNSUPPORTED where evidence exists misleads the reader just as a hedge that overstates certainty does.

Browser rendering, screen-reader behaviour and monochrome print proofing remain NOT_RUN. This is technical evidence, not chapter acceptance.

## 7. Reproducing

```
python work/tests/h17_static_suite.py
```

Record the runner sha256 and the target sha256 together with the output. If either hash differs from Run B above, the result is a new run and none of these verdicts may be carried over.
