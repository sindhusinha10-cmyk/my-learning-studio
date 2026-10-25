# Merge receipts, chapter 01

One section per change that removed, moved or rewrote something. A receipt names the fact,
the place it was, and the place it now is. A merge without a survivor is refused, so there
is no row here that says "deleted".

Rules applied: the move is verbatim wherever the text allowed it, receipts carry a section
anchor on both sides, and nothing is dropped on the grounds of length.

---

## R1. The ladder of self-government, moved 1A §1.6 to 1B §1.18D

**Why.** The block runs from 1861 to 1947 and sat between the Charter Act of 1793 and the
Charter Act of 1813, so a reader was sent thirty years forward and then thirty years back.
Nothing in it belongs to Company rule.

**What moved.** The whole subsection, heading included: `The second test: the ladder of
self-government, in eight stages`, its eight rung rows, and the two figures `ch01-seats-chart`
and `ch01-ladder` that carry it.

| fact | surviving place |
| --- | --- |
| the eight rungs, L0 to L7, with the date each held | 1B §1.18D, the ladder table, rows 1 to 8 |
| the definition of each rung's test | 1B §1.18D, column two of the same table |
| the price paid at each rung | 1B §1.18D, column three |
| the elected share at each rung, as a chart | 1B §1.18D, figure `ch01-seats-chart` |
| the rung diagram, drawn as steps | 1B §1.18D, figure `ch01-ladder` |

**Verified.** 20 register rows, all now located in §1.18D. `fact_register.py --check` finds
every quote on its page.

## R2. The demand audit, 1885 to 1947, moved 1A §1.6 to 1B §1.18D

**Why.** The same reason: a ledger of demands from 1885 sat inside the Company-rule part.

| fact | surviving place |
| --- | --- |
| every row of the demand audit: the demand, who asked, when, what was given, what was refused | 1B §1.18D, the demand audit table, in the original order |
| the three-column rule the table is read by | 1B §1.18D, the paragraph above the table |
| the note on which demands were conceded and which refused | 1B §1.18D, the verdict rows |

**Verified.** the table's rows are unchanged; no row was renumbered.

## R3. The pointer left behind in 1A §1.6

A receipt needs the reader to be told where the material went, so 1A §1.6 now carries one
note paragraph naming §1.18D. This is an addition, not a replacement: the six aspect
comparison, the category by category table and the verdict each of the six categories had
reached by 1858 all stay where they were.

## R4. The famine figure, stated once and no longer hedged

**Was.** Two statements of the same proportion, both hedged: "perhaps a third of the
province died of famine" in the narrative, and "killed perhaps a third of the province" in
the list of pressures.

**Now.** One statement, in the narrative, with its basis in the same sentence: a third of
the province died of famine, the proportion the standard accounts of 1770 give, and one the
Company's own returns, compiled by collectors paid out of the revenue, put lower. The list
of pressures keeps the famine and its consequence, the revenue base destroyed at the moment
the Company had borrowed against it, and does not repeat the number.

**Survivor.** Register row for the narrative sentence, 1A §1.1. The duplicate statement is
the only row in the register that changed wording; its fact is carried by the survivor.

## R5. The Joint Select Committee caption

**Was.** A scene caption attributed the chairmanship of the Joint Select Committee of 1933
to Sir Samuel Hoare, Secretary of State for India.

**Now.** The Marquess of Linlithgow chairs; Hoare, as Secretary of State, moves the bill
that followed. The body text was corrected in the previous round, the caption in this one,
so the two now agree.

**Survivor.** the scene `01-P11-HOARE-COMMITTEE`, its caption and its alt text. No fact lost;
one fact corrected.

## R6. Three orphaned image derivatives

**Removed.** `01-i1-buxar.webp`, `01-i2-revolt-1857.webp`, `01-i3-jallianwala.webp`.

**Why.** Nothing in either chapter page referenced them; the scenes that carry those three
events are `01-p04-buxar`, `01-p07-revolt-1857` and `01-p31-jallianwala`, which are in the
register with captions. A file on disk that no page serves is not a fact, it is a duplicate
of a picture.

**Survivor.** for each of the three events, the scene named above, registered in
`26-image-register.csv`.

## R7. Captions and dimensions, applied at the renderer

Not a merge, and recorded because it changes every picture: all 51 images now carry the
verbatim generated clause, real width and height, lazy loading and alt text, produced by
`figures_all.scene_html` and `plates.plate_html` rather than typed into 51 captions. Any
picture admitted later inherits the discipline.
