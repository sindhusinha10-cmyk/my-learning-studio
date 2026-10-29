# Verification of the third fix list, at `cba5af2`

**Verified by.** Planner, `arena/edcf8c4f-mp`. **Tree.** `arena/fee670f7-mp` = **`cba5af2`**, "Third fix list: fifteen corrections on chapters 02, 03 and 12, s3a-9 built, four pointers reworded".
**Method.** Extracted tree, every correction re-tested against the exact string the fix list named. Not read from the implementor's report.

---

## 1. The numbers first

| Measure | At `aeed28c` | At `cba5af2` |
|---|---:|---:|
| Headings checked by `check_numbering.py` | 369 | **370** (the `s3a-9` station) |
| Printing a number that disagrees | 0 | **0** |
| Lettered labels | 0 | **0** |
| Reference tokens | 162 | **158** (four were per cent figures, reclassified as magnitudes) |
| Pointing nowhere | 4 | **0** |
| Checker exit code | 1 before the sweep, 0 after | **0** |
| `figure_allow.tsv` lines, cap 95 | 95 | **95**, chapter 02 still 7 |
| Pages, stations | 29, 356 | 29, **357** |
| Article sweep, sentences | 774, 535 number bearing | 774, **534** |

**The four "pointing nowhere" are gone and the reason is honest.** They were never references: `7.52 to 7.22` and `7.85 to 7.35` in chapter 19 are a percentage range, and the magnitude test now knows a number that opens a "to" range. The implementor changed its own instrument rather than the page, and said so. I checked the direction of that change: the 143 station references are untouched and the 15 magnitudes are all percentages in chapter 19 and 18. **It is a correction, not a loosening.**

## 2. The fifteen corrections, each re-tested against its own string

| # | Page | What the list asked | What the page now prints | |
|---:|---|---|---|---|
| 1 | 02 `s2-5` | four days, not five | "**Four days** after the first sitting, on 13 December 1946" | pass |
| 2 | 02 `s2-5` | the block's two counts | "debated over **eight sitting days** ... **forty days** after it was moved" | pass |
| 3 | 02 `s2-18` | the card stops restoring 1934 | "The demand ran from the **Indian draft of 1895** ... **1934** is when M. N. Roy gave it its **institutional form**" | pass |
| 4 | 02 | 211 flagged, not explained | "**to verify** against volume 1" | pass |
| 5 | 02 | Hindu Code Bill marked | "in 1948, **to verify**: the accounts differ" | pass, see 3.2 |
| 6 | 02 `s2-18` | the card keeps the unfilled seats | "**most of them never filled**" | pass |
| 7 | 02 `s2-2` | 03A's franchise fractions | "**between a fifth and a quarter**" of adults in 1946 | pass |
| 8 | 03A dek | eleven, and the table is in 3B | "and, **in 3B**, the **eleven** amendments that were moved and defeated" | pass |
| 9 | 03B dek | eleven | "the **eleven** defeated amendments" | pass |
| 10 | 03C card | eleven | "**Eleven** defeated amendments ... every division of them **to verify**" | pass |
| 11 | 03B.7 | heading stops claiming the record | "3.16 The defeated amendments: **what the shelf does not carry, and what the record holds**" | pass |
| 12 | 03B.7 | divisions sourced or flagged | every unsourced division carries "to verify" | pass |
| 13 | 03A | "never filled" bounded | "**the 1946 scheme** never filled the 93 ... the states sent **70** representatives by a different process" | pass |
| 14 | 03C.2 | the 208 against 211 box | "207 were present ... 211 is a later count of membership" | pass, with one deletion declared |
| 15 | 12 | the CAG clause | "appointed by the President by warrant under Article 148(1), **removable only like a Supreme Court judge**, and given his duties by statute" | pass |
| 16 | 03A | `s3a-9` built, under that id | `id="s3a-9"`, heading "3.9 The salient features, each with a home in the text", a table with **12 data rows**, four columns | pass |
| 17 | 03A.0 | the sourcing claim bounded | "Every number is sourced, **except the three franchise estimates below**" | pass |

**Seventeen of seventeen, and the station count moved from 356 to 357 exactly as planned.**

## 3. Three things I am recording as defects of the round, none of them fatal

### 3.1 The addendum's two corrections are not in, and the round shipped before it landed
`cba5af2` carries **fifteen** corrections and was committed four minutes after my addendum. `PROMPT-12-ADDENDUM.md` items **16 and 17 are still open**: `03b` still prints "173 million were registered and about **106** million voted", and `08b` still prints "Article 21 is **seventeen words**" over its own quotation of eighteen. **They are the two SW findings from `AUDIT-ARTICLE-SWEEP-01.md` and they are the next round's first two items.**

### 3.2 A "to verify" was printed as `1928 , to verify :` with the spaces the page's markup leaves
The correction is in, the punctuation is not: the page reads "introduced in the Assembly's legislative capacity in **1948 , to verify :** the accounts differ". The house style prints numbers tight to their punctuation, so a colon after a space reads as a typo to a reader and as a broken marker to a checker. **Cosmetic, and it should be swept in the next round rather than sent back for its own commit.**

### 3.3 The checker now has a rule with no test in the fix list
`check_numbering.py` gained a "to" range rule in this commit, which is correct, and it is a change to an instrument made while using it to declare a pass. **Not a challenge to the result**: I re-ran it at `cba5af2` and got 370 headings, 0 disagreeing, 158 tokens, 143 at stations, 15 magnitudes, 0 nowhere, exit 0. **But an instrument that changes in the round it certifies should be named in the report, and it is.** That is the standard I hold the other auditor to and it is met here.

## 4. What the round leaves

- **Chapter 02 is now clean of the six findings in my audit** (F-01, F-02, F-04, F-05, F-06 closed, F-03 bounded to the sixteen strings in R-31, which the researcher owes).
- **Chapter 03 is clean of all eight.** The eleven count agrees in four places, the divisions are marked, `s3a-9` exists, and the franchise fraction matches 03A's own arithmetic.
- **Chapter 12 is clean.** The CAG sentence now survives the article it cites.
- **Chapter 02 has one new number to protect.** `s3a-9`'s twelve rows carry textual homes, and every one of them is a sentence naming an article: the article sweep's next run will pick up twelve new claims. That is the sweep doing its job, and the twelve go into its queue rather than into a new problem.
- **Open, in full: 2 findings (SW-01, SW-02), 1 research gate on plate 5 (R-29), 1 on plate 6 (R-30), R-31's sixteen strings, R-32's community table, and the 40 provisions of the research pack.** Nothing else.
