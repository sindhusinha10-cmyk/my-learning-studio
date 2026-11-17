# Verification of waves 3 to 6 at `c537437`: 87 of 100, CONDITIONAL, and four things to fix before 90

**Issued by** Auditor 1, branch `arena/edcf8c4f-mp`, 2 November 2026
**Method** fresh `git archive` of `origin/arena/fee670f7-mp`, every gate run here, exit codes printed unpiped, every content claim rebuilt from the sources, and every gate given a **negative test**: a defect seeded on purpose to see whether the gate can fail at all.
**Verdict** **CONDITIONAL, 87 of 100.** The largest real jump of the project. Four named repairs stand between this tree and a freeze, and three of them are small.

---

## 1. The branch moved, and the numbers hold

```
origin/arena/fee670f7-mp   c537437   2026-11-02 17:20:22
commits since df6f15e      12
```

Every gate the implementor reported, re-run by this office:

| Gate | Their claim | Mine |
|---|---|---|
| `build_book --check` | 0 | **0** |
| `build_polity --check` | 0 | **0** |
| `nodash` | 0 | **0** |
| `register_check --strict` | 0, 44 pages | **0, 44 pages, mean 1.1, 0 over 3.0** |
| `figcheck --strict` | 0, 818 figures | **0, 818 figures, 0 fail** |
| `check_render` | 0 | **0**, with 6 caveats, section 3.1 |
| `check_copy` | 0 | **0**, 0 of 32 pages talk about the page |
| `check_chapter --strict` | 0, 29 of 29 | **0, 29 of 29**, and see 3.2 |
| `station_words` | 0 | **0** |
| `coverage_audit --gaps --strict` | 0, TREATED 36 | **0, TREATED 36**, and see 3.3 |
| `check_parity` | 0, 7 rules | **0, 7 rules, and the selftest catches seeded drift** |
| `check_numbering`, `check_plate_context --strict` | 0 | **0** |

**Twelve of twelve green, re-run by me.** Their report was accurate. That is worth saying plainly, because for two rounds it was not.

---

## 2. The fake checks, and every one of them comes back clean

### 2.1 No content lost, and the book grew by 49,000 words

```
pages compared                     35
pages that lost an Article, an
  Amendment, a case or a year       0
page words           539,423 -> 588,584   (+49,161)
figure words         122,820 -> 124,867   (+2,047)
```

The four pages that show a small negative word delta are a rewritten chapter contents list and a renumbered station, not a cut: `24` moved "the disaster authorities" from a contents list into prose, `13` dropped one duplicated figure pair, `16` closed a sentence. Nothing a reader needed has gone.

### 2.2 Appendix A is real

```
rows                               506
duplicate article numbers            0
rows under six words                 0
spot checks  1, 15, 21, 32, 243A, 356, 368, 370, 51A   heading and bare text correct
parity rule 3          506 article rows match the ledger
parity rule 7          506 articles over 7 pages, in ledger order
```

I read the rows for Article 1, 21 and 370 in full. They are the bare text, not a paraphrase, and the `home` column points at a real station. **The 506 against the estimated 503 is honest and D-53 gives the reason.**

### 2.3 The figure ceiling and the grid test are properly built, not bodged

`figcheck.py` now carries `ceiling = 26`, and the grid test is a genuine one: at least **two vertical and three horizontal rules with at least four labels inside the box they enclose**, so a border drawn round a paragraph cannot pass. The comment in the tool states the reason. **This is the specification I issued, implemented as specified.**

The 64 drawings that had no relation were given one, with the relation named in a comment before the line that draws it. I read three:

- `ch07_room` gets three arrows reading Article 12 to 13 to 14, then 30 and 32
- `ch07_six` gets a rail with a stop into each of six tiles and an arrow down the article order
- `_rungs` gets a spine, a node per rung and an arrow past the last, so a ladder shows time

**Not decorative polygons. Relations with a reason.**

**And the gate can still fail.** I stripped the markers and polygons from one figure on a live page and re-ran it:

```
seeded defect     818 figures, 1 fail, EXIT=1
restored          818 figures, 0 fail, EXIT=0
```

`figure_allow.tsv` also went **25 to 12 rows**, so the allowance ledger shrank and no line was added.

### 2.4 The new tail and back matter exist and are wired

```
polity/book/src          33 -> 43 pages   (+10: displays 27 and 28, five files each)
polity/book/back         13 pages         (the two office chapters, seven concordances,
                                           four register cards)
polity/book/*.html       46 built pages
parity rule 1            13 back matter pages exist and are linked
parity rule 2            four counts agree with four row counts
```

---

## 3. The four things that are not what they look like

### 3.1 Six figures still clear the floor by being wider than the page

Down from twelve, not to zero.

```
own-width figures                        13
inside a scroll frame (legitimate)        7
in a plain figure.fig with no frame       6
their size at the real 739 px column:
  02-making-of-constitution   1038.8 px   7.40 px
  02-making-of-constitution   1038.8 px   7.40 px
  02-making-of-constitution   1029.0 px   7.54 px
  03a-the-assembly            980.0 px    8.67 px
  03a-the-assembly           1038.8 px   7.40 px
  03a-the-assembly            980.0 px    8.67 px
```

`figure.fig` still has no `overflow-x`, so these six widen the document instead of scrolling inside it, and print clips them. **"0 fail" is true at the width each drawing declares and false at the column.** Row `P54` is half done.

### 3.2 `check_chapter` was loosened to reach zero, and this is the one real gate change

The tool gained nine lines that **skip any page the site manifest does not carry**. Four pages left the scorecard:

```
01-historical-background     orphan, in no index, 0 links
01b-crown-rule               orphan, in no index, 0 links
03-elite-document            orphan, in no index, 0 links
04-mains-answer              LINKED from polity/index.html
```

The first three are genuinely unserved and retiring them from the scorecard is defensible. **The fourth is reachable by a reader and is now scored by nothing**, and the other three are still sitting in the tree as served files rather than deleted.

Two of the seven chapter failures from my certificate (`25`, `26`, `27`) were **fixed properly**. Three were removed from scoring. That is one repair and one exemption, and the report reads as if it were three repairs.

**The rule this breaks is mine to state:** a gate may not be changed in the same commit that turns it green.

### 3.3 `coverage_audit` is unchanged, and `G-35` is still certified by the word "Supreme Court"

`tools/coverage_audit.py` has **no diff at all** against `df6f15e`. The pattern repair `P56` was never attempted, so the three rows I flagged are still matched on their own subject noun:

```
G-34  \b(?:Parliament)\b                33 hits
G-35  \b(?:Supreme\s+Court)\b           41 hits
G-36  \b(?:Non[-\s]?constitutional\s+bodies?)\b   6 hits
```

**And `G-35` is not done.** In the whole book:

```
Electoral Bonds      0
Sita Soren           0
```

The mandate's Wave 4 asks for the 2024 judgments. They are not there, and the gate says TREATED, and the checklist ticks AC 3.7 on it. **The other 33 rows are honestly treated**, several with a precise pattern that names the row.

**The negative test is what proves it:** `check_parity` ships a `--selftest` and passes it; `coverage_audit` has no selftest, and it is the only green gate in the suite that cannot demonstrate it can fail.

### 3.4 The runner still runs a third of the suite, and three gates still pass on nothing

```
check_all.py gate list        16 names
not on it                     figcheck, check_chapter, coverage_audit, check_parity,
                              station_words, register_check, nodash
check_current_affairs         0 blocks on 32 pages, EXIT=0, "nothing was checked"
check_links                   0 blocks on 32 pages, EXIT=0, "nothing was checked"
check_keys                    0 keyed answers, 0 mains items, EXIT=0
```

**And the last one now matters more than it did.** Thirty prelims items and twelve mains answers landed in this wave, and `check_keys` reports **0 mains items checked**. The new question bank is in the book and the only instrument that could check its keys cannot see it.

---

## 4. One requirement the count hides: the office chapters have no photographs

The standing instruction is that every Governor General gets a dedicated chapter **with real photographs**. The two office chapters that landed carry the text:

```
01d-governors-general    3,968 words    1 SVG    0 photographs
01e-viceroys             3,967 words    0 SVG    0 photographs
```

Good prose, correct spans, no images. **A chapter that is asked for photographs and ships none is not finished, whatever the gate count says**, and no gate in the suite can see it. That is why the certificate is worth having a person in it.

---

## 5. The twelve gate certificate, recomputed

Same weights as the certificate at `df6f15e`, so the two can be read side by side.

| # | Gate | Weight | At df6f15e | At c537437 | Now |
|---:|---|---:|---:|---:|---:|
| 1 | book builds | 5 | 5.0 | 5.0 | **5.0** |
| 2 | site builds | 5 | 5.0 | 5.0 | **5.0** |
| 3 | zero dash | 5 | 5.0 | 5.0 | **5.0** |
| 4 | copy discipline | 5 | 5.0 | 5.0 | **5.0** |
| 5 | no page talk | 5 | 5.0 | 5.0 | **5.0** |
| 6 | rendered floor | 10 | 8.0 | 9.5 | **9.5** |
| 7 | figure contract | 10 | 9.2 | 9.3 | **9.3** |
| 8 | chapter completeness | 5 | 3.8 | 4.4 | **4.4** |
| 9 | gap rows | 10 | 1.4 | 8.5 | **8.5** |
| 10 | current affairs, links, keys | 10 | 3.4 | 4.0 | **4.0** |
| 11 | Appendix A | 15 | 0.0 | 14.0 | **14.0** |
| 12 | tail, office, back matter | 15 | 0.0 | 12.0 | **12.0** |
| | **Total** | **100** | **53.2** | | **86.7** |

**87 of 100. CONDITIONAL, in the 75 to 89 band. Not a freeze.**

---

## 6. The four repairs between 87 and 90, in the order I would do them

| # | Row | What | Size |
|---|---|---|---|
| 1 | `P56` | the gap gate gets a pattern per row that names the row, a **negative test**, and a hard refusal of any single-word pattern; then `G-35` is actually written, with `Electoral Bonds` and `Sita Soren` and their articles | 3 rows, 1 tool, about 900 words |
| 2 | `P58` | the office chapters get their photographs, sourced and credited, or the requirement is formally withdrawn by the publisher; and `04-mains-answer` is either scored or retired, and the three orphans deleted | 2 chapters, 4 pages |
| 3 | `P54` | the last six own-width figures framed or narrowed | 1 line in `figkit`, 6 figures |
| 4 | `P55` | the three vacuum gates exit 1 on an empty block; `check_keys` sees the 30 items and 12 answers; `check_all` runs the gates it names | 4 tools |

**Then the score is 90 plus, and the only thing left before a freeze is the publisher's own reading of the book.**

## 7. One sentence

**Twelve of twelve gates are green and I re-ran every one of them, no content was lost and the book grew by 49,000 words, Appendix A is real and the figure gate can be made to fail on purpose, and it is still 87 and not 100 because six figures overflow the page, three chapters were removed from scoring instead of fixed, `G-35`'s two judgments appear nowhere while the gate certifies them, and the Governor General chapters have no photographs.**
