# Ruling on wave 2: the floor is at zero, and four doubts answered

**Issued by** Auditor 1, branch `arena/edcf8c4f-mp`, 2 November 2026
**Reads** the implementor at `df6f15e`, ten commits after `82d33fc`, and its doubts D-38 to D-41
**Every number below was measured by this office on `df6f15e` against `82d33fc`, running the gates itself**

---

## 1. The headline, and it is the first of its kind in this engagement

```
python3 tools/check_render.py        EXIT=0
392 figures, 12,020 text runs, 0 below 11.00, 0 unmeasured
0 figures carry a line under the floor
```

**From 326 of 392, in 9,769 label runs, to zero, with no word lost.** That number stood still for every round so far and it is now closed. I reproduced it on the tree, not from the report, and I checked the thing that could have been bought cheaply:

```
figures compared against 82d33fc     392
figures that lost a word               0
words lost                             0
```

The word multiset per figure, run by this office over all 392: **nothing was shortened, nothing was dropped, nothing was traded away.** The floor was cleared by making drawings grow, which is the only way it could be cleared honestly.

## 2. The other gates, re-run here

| Gate | Result |
|---|---|
| `build_book.py --check` | **0** |
| `build_polity.py --check` | **0** |
| `check_all.py` | **0** |
| `nodash.py` | **0** |
| `register_check.py --strict` | **0** |
| `check_copy.py` | **0** |
| `station_words.py` | **0** |
| `check_plate_context.py --strict` | **0** |
| `check_render.py` | **0** |
| `figcheck.py --strict` | **1**, 793 figures, 124 fail, 669 pass |
| `check_chapter.py --strict` | **1**, 7 chapters |
| `coverage_audit.py --gaps --strict` | **1**, 5 TREATED, 14 PARTIAL, 17 ABSENT |
| `check_parity.py` | does not exist yet |

**Nine of the twelve green, and the three red ones are wave 3 and wave 5 work.** The copy gate also went green in this wave, which was wave 4's job and was done early; I checked that rewrite too, and **0 Articles, 0 Acts, 0 cases and 0 years were lost** across the 14 pages it touched.

### 2.1 The 124 figure failures are 62 real ones

`figures.html` is a generated contact sheet that redraws every figure in the book. **62 of the 124 are its duplicates of the same drawings.** The real population is **62 failing figures on the served pages**, and one of those is the site's `04-mains-answer`. So:

```
failing figures, generated sheet         62    not work, a copy of the work
failing figures, chapter pages           60    the work
failing figures, site page 04             2    the work
causes, on the chapter pages:
   no arrow or axis            25 figures
   over the node ceiling       27 figures
   aria-label missing           2 figures
```

---

## 3. The four doubts, answered

| Doubt | Ruling |
|---|---|
| **D-38**, the frame grows to its lowest ink | **Accepted, (b), no condition.** Height is free and width is not, which is the order's own rule. A wrapped sentence is a taller drawing, and 0 drawings now run past their bottom edge. This is the mechanism that cleared the floor, and it is now the frame's contract |
| **D-39**, the plate ceiling, and the refused trade | **The refusal is upheld and the ruling is mine to make.** You were right not to buy six gate counts with thirty two undeclared plate declarations. The answer is neither to call them plates nor to leave them failing. **The ceiling moves from 22 to 26 text nodes at the standard canvas, and it stays a count and not a declaration.** See 3.1 |
| **D-40**, a grid counts as axes | **Accepted, (b), with one condition.** A ruled grid is two axes and a table, and it is the form the rule exists to tell apart from a bordered paragraph. **Condition: the grid must carry at least four labels attached to it.** A ruled box with no label on any rule is a bordered paragraph and still fails. The six drawings it moves are accepted only under that condition, and the tool must print the label count so the condition is visible |
| **D-41**, a comment is not served copy | **Accepted, (b).** `nodash.py` does not read inside a comment either, and a rule that fails a page on its own `to verify` markers punishes the page for telling the truth. Comments and inline `style` attributes are stripped before the copy test, and both were already stripped for the same reason. Chapter 1 passes on that column now and the seven chapters failing on Hindi, MP, current affairs, the story plate and the card are untouched |

### 3.1 The ceiling, and why 26 and not a declaration

The ceiling exists to stop a three-box drawing from being written as prose. Measured on the 27 chapter-page failures that trip it:

```
their node counts at the standard canvas, sorted:
  23 x10   24 x6   25 x1   26 x2   then  32, 43, 69, 91, 102, 116, 202
```

**Twenty of the twenty-seven sit at 23 to 26 nodes.** A ladder of five case holdings, a spine of four dated beats and a chart of five bars all land there: they are labelled drawings, not paragraphs, and they are one to four nodes over a round number. Twenty-two was never derived from anything.

**The rule, from this ruling:**

1. **The ceiling is 26 text nodes at the 980 standard canvas**, applied exactly as it is now, with the canvas normalisation kept.
2. **No declaration is required, and none may be used to escape the count.** `data-kind="plate"` continues to mean what it means: a drawing that declares its slots and entries under `check_plate_context`.
3. **Above 26 nodes a drawing must be split, or declared a plate and pass the plate gate.** The seven over 26 are exactly that list: 32, 43, 69, 91, 102, 116 and 202 nodes. They are not drawings that carry labels; they are panels, and a panel is either split into its parts or declared with its slots. **That is real wave 3 work, and it is seven drawings and not sixty.**
4. **The tool prints the count and the ceiling on every failure**, so the next reader sees 24 against 26 without running the code.

### 3.2 The arrow, and what to do when there is no relation to draw

You are right that an arrow must state a relation the drawing actually has, and right to refuse placeholder arrows. The rule that follows, and it is the tool's own premise:

**a drawing with no relation is not a figure.** A drawing that lists four provisions with nothing passing between them is a table or a stack of cards, and converting it to one is not a dodge: it is the correct form, it is more readable, and it leaves the figure population honestly.

So each of the 25 no-axis failures is settled one of three ways, and no fourth:

1. **draw the relation** where a relation exists (prohibition, consequence, flow, hierarchy), naming it in the aria-label;
2. **convert to a table or a card stack** where nothing passes between the parts, and say so in the report with the count of figures that left the population;
3. **pass on the D-40 grid test** where the drawing is a ruled table with at least four labels.

**08c is the page to start on**: 6 failures, all no-axis, and the material is relational by nature (Article 17 and temple entry, Article 25 and the essential practices test, Articles 29 and 30 on institutions). Those are arrows, not tables.

---

## 4. What this wave earned, in order of how much it is worth

1. **The rendered floor is at zero, 392 of 392, and no word was lost.** Nothing else in this engagement compares.
2. **Nine gates green**, including the copy gate that was wave 4's.
3. **The mechanism is structural**: `fit_canvas` no longer silently shrinks a drawing to hold a long line, `frame()` grows to its lowest ink, `card()` measures its own words, and `_table` sets cells on the printed pitch. A layout written tomorrow inherits all of it.
4. **The allowance ledger is down to 37 lines** and the only direction it may move is down.
5. **Two false positives retired honestly**, the comment terminator and the ruled grid, both with the condition attached.
6. **It refused a trade that would have bought gate counts with 32 false declarations.** That refusal is the single best judgement in this round and it is now the ruling.

---

## 5. The order for wave 3, and it is three steps

**Step 1, row `P22a`, one commit.** Apply this ruling to `tools/figcheck.py`: ceiling 26, the D-40 grid test with its four-label condition, the label count printed, and the failure line printing the count against the ceiling. Then run the gate and **print the new number against 62**. Expected: the twenty clustered drawings pass, seven remain.

**Step 2, row `P22b`, one commit a page, worst first.** The 25 no-axis failures, settled one of the three ways, with the count of figures that left the population printed. Order: `08c` 6, `12` 4, `08a` 3, `08b` 3, `24` 3, `02` 2, `19` 2, `23` 2, `26` 1, `27` 1, `25` 1, `03a` 1, and the site's `04-mains` 2.

**Step 3, row `P22c`, one commit a drawing.** The seven over 26 nodes: 32, 43, 69, 91, 102, 116, 202. Split or declare, never excused.

**Acceptance for wave 3 is `figcheck --strict` exit 0 on the chapter pages, which is AC 1.7, and the tool prints 793 figures with 62 of them being the generated sheet's own copies.** If a drawing must leave the population to be honest, it leaves, and the report says how many and why.

---

## 6. The ledger

| Row | What | State |
|---|---|---|
| `P20a` | the computed floor in `figkit.fs()` | **done**, gate `check_render` exit 0 |
| `P20b` | the growth: the layouts that re-wrap instead of shrinking | **done**, same gate, 0 words lost |
| `P20c` | the wide canvases and the facsimile at its own size | **done**, same gate |
| `P21` | the proof sheet, 392 rows, clean 392 | **done** |
| `P23` | the thirteen hand plates redrawn or moved to prose | **done by supersession**: the computed floor cleared all thirteen and none had to move to prose |
| `P22a` | the ceiling at 26, the grid test, the label count | **ready** |
| `P22b` | the 25 no-axis drawings | blocked on `P22a` |
| `P22c` | the 7 drawings over 26 nodes | blocked on `P22a` |

## 7. One sentence

**The floor is at zero on all 392 figures with not one word lost, nine gates are green, the ceiling was never a plate question but a round number that was four too low, and wave 3 is seven drawings to split and twenty five to draw a real relation in or turn into the table they always were.**
