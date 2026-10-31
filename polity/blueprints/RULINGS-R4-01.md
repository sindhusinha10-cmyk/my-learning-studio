# Ruling R4-01: R3 closed, the floor re-based, R4 accepted, and a round added for the figures

**Planner, 31 October 2026. Measured on a fresh archive of `arena/fee670f7-mp` at `ed371fa`, never merged. Every number below came from a command run in this session, unpiped.**
**Planner branch at `1da5b68`.**

## 1. R3 is closed. Verified, not accepted on report.

**Eleven gates, run by me on `git archive ed371fa`, exit codes read from the process:**

| Gate | Exit | What I measured |
|---|---:|---|
| `check_markers` | **0** | 0 markers, down from 2 |
| `check_numbering` | **0** | the elite rows are gone |
| `check_render` | 1 | **392 figures, 10,593 runs, 9,769 below 11.00, 0 unmeasured**; **read from the page's own rules on 32 of 32 pages, assumed 980 on 0** |
| `check_render --figures` | **0** | `01c` prints **116 numbers, 0 holes, 0 duplicates, 0 unnumbered** |
| `check_render --selftest` | **0** | leg two catches an 11-unit line at **8.29px** in the real 739.0 column |
| `check_plates` | 1 | **14 resolved: 8 drawn in R8 by name, 6 withdrawn with a reason, 0 unrecorded** |
| `check_units` | **0** | |
| `check_chapter` | **0** | a table, not a failure |
| `check_keys` | **0** | **0 keyed answers checked**, never "pass" |
| `check_selfcontained` | **0** | reported, not failed, as ruled |
| `check_annot` | **0** | with no argument it proves itself, as asked |
| `check_plate_context --strict --since 53d576e` | **0** | **0 pages new or changed, 0 must answer, read from the stored manifest** |
| `check_images` | **0** | **76 files, 7 served, 10 held, 59 retired, 0 unaccounted, 0 dead references** |
| `figure_allow.tsv` | data rows | **93, unchanged** |

**All four defects I named are fixed, and each is proved rather than asserted:** the rem chain is read (`html 19px`, `.page 47rem` less `3.4rem` padding, the svg's own padding and border, giving **739.0px**, and **697.2px** inside `.byhand`), the archive case answers from a manifest written by `--write-baseline`, the annot tool proves itself, and the reconciliation names both files: `01-s01-plassey.webp` and `01-s03-buxar-1764.webp`, each a second plate of an event the page already draws, in and out within the round.

**R3 is accepted.**

## 2. The floor was wrong, and the gate was right. The number is 325, not 71.

**This is the finding of the round, and it changes the plan.**

The old 71 measured each drawing against **its own units**, which is a canvas the page does not give. The page gives **739.0px**. Measured at the real column:

| | |
|---|---:|
| Figures below the floor | **325 of 392** |
| Text runs below the floor | **9,769 of 10,593** |
| Figures whose worst label is 10.0 or above | **0** |
| Worst label in the book | **4.89px**, the hand plates of `01b` and `01c` |
| Runs in 13 hand plates alone | **about 4,500**, 46 per cent of all failing runs |

**So the 71 was not a smaller version of the truth. It was 22 per cent of it**, and the press gate that says "zero figures below 11 pixels" is 4.6 times more expensive than the plan assumed.

**`Q-R3-07` is answered: the page measure drives R8.** The 71 stays in the record as the units count, and no report may use it again as the work figure.

## 3. The good news, and it is large: this is mostly one change, not 325 redraws

**The distribution says the fix is systemic.** Most failing figures carry a worst label of exactly **8.29px**, which is 11 units in a 980 viewBox shown at 739. So the figure was drawn on a canvas the page does not give.

**Measured, by scaling the type at the plate layer:**

| Type scale | Figures that pass | Still short |
|---|---:|---:|
| as drawn | 0 | 325 |
| **re-base the viewBox to 739 (x1.326)** | **125** | 200 |
| **x1.5** | **304** | **21** |
| x1.75 | 318 | 7 |
| x2.25 | 325 | 0 |

**A uniform **x1.5** type scale plus a viewBox re-based to the real column clears 304 of 325 figures.** Twenty one need a hand fix. Thirteen of those are hand plates that no scale will rescue.

**Ruling: R8F is a type scale pass, not 325 drawings.** The method, in this order:

1. **Re-base the plate layer's viewBox** to the display column the page actually gives, in `platekit` and `figkit`, so 11 units is 11 pixels by construction. This alone fixes 125.
2. **Raise the type scale to 1.5** at the plate layer, and let `check_render` print the 21 that remain.
3. **Hand fix the 21.** Where a label overflows, the plate loses words rather than gaining a smaller type, because the words move into the key.
4. **The 13 hand plates get their own rule, below.**

**The report of R8F prints the count after each step, so the round shows its own arithmetic.**

## 4. The hand plates: the biggest hole, and it is a content question, not a type question

**Thirteen hand plates carry about 4,500 text runs, 46 per cent of every failing run in the book, at 4.89px.** No type scale reaches 11 pixels from 4.89 without more than doubling, and a 2.25 scale inside a 980 viewBox turns a plate into a poster.

**Ruling, and it is a hard one:**

- **A hand plate is redrawn at the display column**, so its text is legible at true size. Option one.
- **If its content is too dense to redraw at that size, the plate is not the carrier**: the detail moves into the prose of the station, and the plate keeps the shape and the few labels a reader needs to recognise it. **A 177-run hand plate is a page of prose drawn as a picture, and the book already has a rule against prose carried in a picture.**
- **No `facsimile` exception class is created.** The floor is the floor, because a printed book cannot be enlarged by its reader.

**This is why R8F is a round and not a step in R8.** It changes what some plates are, not only what size their letters are.

## 5. R4 is accepted, with one condition and one tolerance

**Verified on `ed371fa`:**

| Claim | Verified |
|---|---|
| `check_facsimile` on the page | **exit 0, 7 marks, 206 words against a budget of 200, 0 failure lines** |
| no image inside the page | **0 `<img>` tags, 0 scripts** |
| the answer is text | yes, HTML text, not a canvas |
| the page numbers | cream, 26px rules, 64px margin, ink, all present in the CSS |
| fonts | Kalam latin and Devanagari woff2 present with the OFL, `check_fonts` **exit 0** |
| the widths | **18px base, 16px under a 420px media query**, so 16px at 360; the CSS chain is sound |
| not served | the file sits in `polity/work/exam/`, outside the book |

**The tolerance, ruled so that 206 is a pass by rule and not by accident:** **the word band is the budget plus or minus 5 per cent.** A 10 mark answer is 190 to 210 words; a 15 mark answer is 238 to 262. **Outside that band the answer is rewritten, not excused.**

**`Q-R4-01`, the renders: answered, and it does not block.** The three width claims are **CSS arithmetic and do not need a browser**; what needs eyes is overflow, an orphan rule, and the hand drawn line at 360. **The publisher's own browser is the instrument**, so the page is presented to them for exactly that. **The round does not wait for a screenshot, because R5 and R6 build on this template and a missing tool is not a red gate.**

## 6. R8F, the new round, and where it sits

| | |
|---|---|
| **Name** | **R8F, the figure floor** |
| **When** | **after R12, before R8**, because R8's plates are built new and a new plate built before the plate layer is re-based would be built wrong twice |
| **Carries** | the viewBox re-base, the 1.5 type scale, the 21 hand fixes, **the redraw or the prose move for the 13 hand plates** |
| **Does not carry** | any new fact, any new allowance line, any new plate, any change to a plate's meaning |
| **Acceptance** | **`check_render` exits 0: 0 figures below 11.00, 0 unmeasured, and the count at each of the three steps printed** |
| **Report** | the three counts, the 21 named, the 13 hand plates with the decision taken for each |

**The order changes to: R3 closed, R4 accepted, R11, R9, R5, R6, R7, R10, R12, R8F, R8, R13.**

## 7. What this does to the press gates

**Gate 8 read "zero figures below 11 rendered pixels at 980, and 234 plates with a declared context". Corrected:**

**Gate 8. Zero figures below 11.00 rendered pixels at the page's own column, out of 392 figures, proved by `check_render` exiting 0; and every plate built after November 2026 declares its context, with the 226 undeclared recorded as findings.**

**One sentence for the press audit: the floor is measured at the column, and a plate drawn on a canvas the page does not give is a plate that fails.**

## 8. What the implementor does next

1. **Nothing on the figures yet.** R8F is placed and method written; it waits its turn.
2. **`QUESTIONS-R3-01.md`** if anything is still open, then close R3's file.
3. **R11,** the shelf triage, which the planner has already seeded with 374 rows.
4. Then R9, and the order in section 6.

**No round may start R8F early "because it is only type", and no round may add an allowance line to make a figure pass.**
