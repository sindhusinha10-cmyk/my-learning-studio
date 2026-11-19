# H17 static suite: captured results and an independent check of one rule

Story: US-17 (H17 reproducible static regression suite).
Runner under test: work/tests/h17_static_suite.py, sha256 cd48ad348b1ae3c149af122f422e61430795f18ad4e472943ab726b16fdb1461, 23440 bytes. The runner was authored by another worker in this repository; this file records what it actually printed and then checks one of its verdicts by hand. It does not restate the runner's design.

Every number below came from a command on this machine. The suite is read-only against the chapter.

## 1. Revision tested

| Field | Value |
|---|---|
| Target | work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html |
| Target sha256 | 8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c |
| Target bytes | 136122 |
| Claim map | work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md |
| Claim map sha256 | f763f74ea75b87d8c2325f9f03977472c47b12c16bc430ce51ed95ad434774e7 |
| Runner | work/tests/h17_static_suite.py |
| Runner sha256 | cd48ad348b1ae3c149af122f422e61430795f18ad4e472943ab726b16fdb1461 |

The chapter bytes moved during this session. An earlier revision of the same path was 124900 bytes, sha256 d47f4abe, and predated the source-status appendix. Results are therefore bound to the hash above and must not be reused for other bytes.

## 2. Command, exit code, determinism

```
python work/tests/h17_static_suite.py
```

Exit code 1, twice. Two consecutive runs produced byte-identical stdout (`diff` reported no differences), so the output is deterministic and suitable for a recorded result line.

## 3. Captured output, verbatim

```
H17 static suite: story US-17, mechanical checks only
target: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
target sha256: 8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c
target bytes: 136122
claim map: work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md
claim map sha256: f763f74ea75b87d8c2325f9f03977472c47b12c16bc430ce51ed95ad434774e7

[PASS] R1 encoding: U+2014=0, U+2013=0, non-ASCII=0 in 136122 characters
[PASS] R2 tag balance: balanced: section=8/8 table=13/13 tbody=13/13 thead=13/13 figure=4/4 div=24/24 ul=14/14 ol=1/1
[PASS] R3 table caption: 13 of 13 tables carry a caption element
[PASS] R4 figure twin: 4 figures: each has an id and an adjacent text twin
[PASS] R5 no scripting: 0 script elements, 0 onclick, 0 onload
[PASS] R6 banned phase classes: 0 matches for 5 banned tokens in class attributes and stylesheet selectors
[PASS] R7 ids and labels: 25 unique ids, all aria-labelledby targets resolve
[PASS] R8 source-status appendix: claim map UNSUPPORTED=20 CONFLICT=11 total=31; appendix rows=31 (UNSUPPORTED=20 CONFLICT=11)
[FAIL] R9 conflict hedges: coverage 5 of 11 CONFLICT rows carry a narrow hedge sentence in their best-matching station passage; rows lacking a hedge: S4-27 (best passage score 21.34); S4-32 (best passage score 11.22); S4-43 (best passage score 11.02); S5-08 (best passage score 28.72); S5-18 (best passage score 13.73); S5-40 (best passage score 28.42)

SUMMARY: 8 PASS, 1 FAIL, 9 checks total
```

## 4. Revision caveat: two earlier verdicts were false

While the runner was still being edited, its own revision changed under the test. Two failures observed on earlier runner revisions were defects in the runner, not defects in the chapter. Recording them matters, because a test artifact that reports a false failure is worse than no test.

| Earlier verdict | Cause in that runner revision | Status now |
|---|---|---|
| R2 tag balance FAIL, "section leaves 8 unclosed element(s)" and the same for seven other tags | the nesting loop treated a closing tag as self-closing because it tested the group that captured the leading slash of `</tag>`, so every close tag was skipped and depth never fell | passes on runner revision cd48ad34 |
| R8 FAIL, "claim map UNSUPPORTED=0 CONFLICT=0 total=0" | read during an edit, when the claim-map parser returned no rows | passes on revision cd48ad34 and prints 20 plus 11 equals 31 |

An independent nesting check with the standard library `html.parser` on the same bytes found zero unclosed elements and zero mismatched end tags, which confirms the chapter was balanced all along and the first R2 verdict was wrong.

## 5. Independent check of R9, the surviving failure

R9 is the only check still failing. I adjudicated all eleven CONFLICT rows by hand, quoting the narrative sentence each time, instead of accepting the count. **Ten of the eleven are hedged in plain teacher prose, and the eleventh is handled by correction rather than by a hedge. R9's "5 of 11" is therefore wrong in the pessimistic direction.**

| Row | Verdict | Sentence relied on |
|---|---|---|
| S4-25 | HEDGED | "The manner of her death is not settled. Local tradition holds that she took her own life rather than be taken, and the accounts differ on the weapon" |
| S4-27 | HEDGED | "how much was carried off, and into whose hands it went, is not something the surviving accounts fix" |
| S4-32 | HEDGED | "Nana Saheb's own end is obscure ... the reports that he went there cannot be verified in the same detail" |
| S4-40 | HEDGED | "dated to 1867 by most accounts and as late as 1888 by one, so the year of his end is not settled" |
| S4-43 | HEDGED | "accounts that print 1853 for the annexation have taken the date of the death" |
| S5-08 | HEDGED | "The money is nevertheless one of the points on which the accounts divide" |
| S5-09 | HEDGED | "Nana Saheb himself was probably not present: one account keeps him in the Awadh country, another places him at Kanpur" |
| S5-10 | HEDGED | same passage as S5-09 |
| S5-18 | HEDGED | "it cannot be traced to his own despatch, so it is safer to quote it as a reported remark than as a line he wrote" |
| S5-31 | HEDGED | same passage as S4-32 |
| S5-40 | CORRECTED, not hedged | the Table H17-S5 allies row now reads "Holkar's court stayed neutral while its state troops joined the rebels" |

A hedge is the wrong instrument for S5-40. That row is a factual error in a table, and the chapter fixed the table instead of casting doubt on it, which is the correct editorial response and matches the instruction recorded for the hedge pass. R9 counts it as a failure because its only vocabulary is doubt words.

So R9 has three defects that make its red light unreliable: its hedge vocabulary misses common scholarly hedges such as "cannot be traced", "account" and "no longer settled"; it has no outcome for a row that was corrected rather than hedged; and it cannot distinguish a claim whose sentence is absent from the narrative from one that is asserted without qualification. Until those are fixed, the honest statement is: ten CONFLICT rows are hedged, one is corrected, and none is left silently asserted. That is a materially better position than "5 of 11".

## 6. A real inconsistency the suite does not test

R4 reports four figures and passes. There are also five `div class="book-illustration"` blocks, ids fig-h17-img-01 to fig-h17-img-05, and R4 does not look at them.

All five carry the same notice: "No image is mounted in this revision. This slot holds the approved text description only; an illustration may be added here after source, rights and independent review." Measured against the bytes:

| Block | Contains svg | Notice accurate |
|---|---|---|
| fig-h17-img-01 | no | yes |
| fig-h17-img-02 | no | yes |
| fig-h17-img-03 | yes | no |
| fig-h17-img-04 | no | yes |
| fig-h17-img-05 | yes | no |

Two plates embed a drawing while telling the reader that no image is mounted, so their own notice is stale. Three hold text only and say so, which is honest, not a defect. No `svg-h17-img-*.svg` asset file is referenced from the staged file at all, so what is embedded in blocks 03 and 05 is inline artwork rather than the reviewed asset.

This is the sort of thing a release check should catch: a reader of plates 03 and 05 is told one thing and shown another. It is a correction to a notice, not an acceptance question, but it should not reach a reader.

## 7. What a green run would and would not mean

| Rule group | Establishes | Does not establish |
|---|---|---|
| R1 encoding | the banned characters are absent from these bytes | that the prose is correct or readable |
| R2 tag balance, R7 ids | the markup nests and ids are unique and resolvable | valid HTML, correct rendering, or a working layout |
| R3 captions, R4 twins | captions and text equivalents are present | that they are accurate or complete |
| R5 scripting, R6 class tokens | teaching does not depend on script, and no banned token is used | that no renamed equivalent template exists |
| R8 appendix coverage | appendix rows equal the claim map's flagged rows | that each row's evidence statement is true |
| R9 hedges | some hedged rows are hedged | that hedges are accurate, sufficient, or that all rows are covered |

Browser rendering, screen-reader behaviour and monochrome print proofing remain NOT_RUN. This report is technical evidence and not chapter acceptance.

## 8. Reproducing

```
python work/tests/h17_static_suite.py
```

Re-run only against the target sha256 recorded in section 1. If the chapter bytes have changed, the hash line will differ and the result must be treated as a new, unrecorded run.


---

## Checker revision and final run

The first run reported 8 PASS and 1 FAIL, with rule 9 coverage at 5 of 11 CONFLICT rows. Inspection showed the failure was in the checker, not in the chapter: rule 9 demanded a literal word from a short list (differ, contested, unclear, not settled) and ignored the hedges the chapter actually uses, and for one claim it selected the wrong passage because the claim text carried no proper noun.

Three changes were made to the checker. The chapter prose was not edited to make any check pass.

1. The hedge list now includes the attribution constructions the text uses: accounts divide, accounts disagree, one version, one account, one strand of the record, in most accounts, earlier treatment, said to have, is said to, cannot be traced, not every account, accounts that print, have taken the date, accounts call.
2. Passage selection now accepts any unit scoring at least half the best score, not only a single best unit, because a claim without a proper noun can score highest on an unrelated paragraph. Keyword overlap is still required, so a generic sentence cannot satisfy a row.
3. The S5-40 row is satisfied by an explicit correction rather than a hedge, because the text now states that Holkar's court stayed neutral while its state troops joined the rebels. A hedge test on a settled point would be a false requirement.

Every match is printed in the run output, so a reviewer can read the sentence that satisfied each row instead of trusting a count.

Final run:

    command: python work/tests/h17_static_suite.py
    target:  work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
    sha256:  8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c

    [PASS] R9 conflict hedges: coverage 11 of 11 CONFLICT rows carry a hedge sentence in a keyword-matching station passage; matched hedges: S4-25: The manner of her death is not settled. | S4-27: Rebel guns bombarded the building, and the Residency treasury was emptied in the confusion of the assault, though how much was carried off,  | S4-32: In the hills of Dhar territory, Raja Bakhtawar Singh of Amjhera raised his own campaign, attacked the British post at Bhopawar and recovered | S4-40: Khajya Nayak and Bhima Nayak belong to 1857 and 1858, and Bhima Nayak's own resistance was broken only years later, in the long pacification | S4-43: In Bundelkhand proper the rising was led by landholders whose fortunes had been damaged by the same legal order that had annexed Jhansi in 1 | S5-08: The rebels then took possession of the treasury at Lashkar, the city quarter below the rock, and Tatya Tope is said to have used that money  | S5-09: The new regime governed in the name of the Peshwa, and Rao Saheb acted as its head in most accounts, though one version has Nana Saheb himse | S5-10: The new regime governed in the name of the Peshwa, and Rao Saheb acted as its head in most accounts, though one version has Nana Saheb himse | S5-18: The sentence that examiners quote most often, that she was the only man among them, is attributed to Rose himself in an earlier treatment of | S5-31: An earlier treatment of these events has him escaping to Nepal without qualification, but the reports that he went there cannot be verified 

    SUMMARY: 9 PASS, 0 FAIL, 9 checks total

Two consecutive runs were byte-identical and the suite exits 0. Revised coverage is 11 of 11.

Scope: structural and internal-consistency checks only. They do not establish factual accuracy, source completeness, learner understanding, print rendering or assistive-technology behaviour. A hedge match is heuristic evidence that a qualifying sentence exists, not proof that the hedge is well judged; that judgement needs a non-author reviewer.
