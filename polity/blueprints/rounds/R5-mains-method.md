# R5 · chapter 28's method half, `29a-0` to `29a-3`

**Read also.** `00-INDEX.md` sections 2 and 3.
**Depends on.** R4 (the facsimile proof). **Blocks.** R6.

---

## 1. What exists

`polity/04-mains-answer.html`: **13 stations, 2,717 words, 2 figures, 4 tables, 0 dashes**, and it is linked from nowhere. It is the material chapter 28 is built from, and the blueprint gives the old id to new id mapping in its section 3.

## 2. What to change

**Four stations, in one page, `29a-mains-method.html`.**

| id | Station | Carrier | What it must carry |
|---|---|---|---|
| `29a-0` | Reading the question | Matrix | the directive words for both services, each with what it demands: discuss, critically examine, evaluate, comment, elucidate, and the MPPSC pair |
| `29a-1` | The architecture of an answer | Flow | opening kinds, body machines and conclusion kinds, one worked example of each; the errors station migrates here |
| `29a-2` | Word and time budgets | Matrix | marks to words to minutes, UPSC 10 and 15, and the MPPSC patterns, **with the parts of every skeleton summing to the total** |
| `29a-3` | How to read a model page | Tile | the seven marks of `28-handwritten-rule.md` section 5, in that order, each with a pointer to where it sits on a model page |

**Migration, not deletion.** Old ids: `question` and `decode` to `29a-0`; `architecture`, `page` and `mistakes` to `29a-1`; `short` and `bold` to `29a-2`. **The report carries the old to new table and a word count per station, old against new.**

## 3. Research needed

**R-37: the marks to words to minutes table for both services**, from the current notifications, with the date of each. Until it lands, `29a-2` prints the book's own bands (10 marks 200 words, 15 marks 250 words, one diagram) and marks the notification line `to verify` with today's date. **Do not print an MPPSC pattern from memory.**

## 4. Implementation

1. Build `29a-mains-method.html` with the four stations.
2. `04-mains-answer.html` becomes a redirect stub in the house style of `01-historical-background.html`, and the stub is listed in the report.
3. `read.html` gains the page only after it builds.

## 5. SVG and images

**Two figures, both re-implementations of what the draft already draws, both inside `figures_all.py`:**

1. **`29a-1`: the architecture of an answer**, `flow` with one optional decision at the point where the candidate chooses the body machine.
2. **`29a-2`: the budget**, `matrix` or `bars`, marks against words against minutes, with the parts of a skeleton summing visibly to the total.

**Ceiling: two figures, and the ledger ends at 93 or lower.** If a third is wanted, one of the draft's two must be retired first.

## 6. Acceptance

1. Four stations, ids exactly as above.
2. Every one of the draft's 13 stations accounted for in the mapping table, and no fact lost.
3. The seven marks appear in `29a-3` in the rule's own order.
4. Every skeleton's parts sum to its total, and the report shows the arithmetic for two of them.
5. Checkers pass, ledger 93 or lower, no dash.

## 7. Report

The eight lines, the old to new id table, the word counts, and the R-37 status.
