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

---

## R8. The split, stage 0.a: two pages become three, and 41 sections move whole

**Why.** The structure file of 26 October fixes three parts at two dates: 1600 to 1757, 1757
to 1857, 1857 to 1947, with the apparatus after them. The chapter was cut in two at 1858, so
the part boundary at 1857 had nothing behind it and the boundary at 1757 did not exist.

**What moved, and where it landed.**

| old page | old sections | new page | new sections | new numbers |
| --- | --- | --- | --- | --- |
| `01-historical-background.html` | 10, s1-0 to s1-9 | `01a-trading-company.html` | s1-0 to s1-1 | 1.1 to 1.2 |
| `01-historical-background.html` | 10, s1-0 to s1-9 | `01b-company-rule.html` | s1-2 to s1-9 | 2.1 to 2.8 |
| `01b-crown-rule.html` | 31, s1-9b to s1-31 | `01c-crown-and-transfer.html` | s1-9b to s1-20 | 3.1 to 3.20 |
| `01b-crown-rule.html` | 31, s1-9b to s1-31 | `01c-crown-and-transfer.html`, apparatus | s1-21 to s1-31 | 4.1 to 4.11 |

**The proof that nothing was lost or rewritten.** `tools/split_ch01.py --prove` compares each
section's words before and after: 39 of 41 sections are byte for byte, and two carry a
declared repair. `tools/figure_map.py` matches all 139 figures to their new ids by caption,
with 0 unmatched. `check_polity.py` counts 578 diagrams before and after. `gap_scan.py`
returns 37 absent, 18 thin, 84 present, the same three numbers it returned before the move.
The running text measures 79,812 words before and 79,969 after, and the 157 are the three
cards and the repairs listed below, not a fact.

**The 18 repairs, in full.** Each is a reference to the chapter's own furniture: a part
number, a section number or a phrase about halves. None touches a fact about India.

| # | was | now | why |
| --- | --- | --- | --- |
| 1 | the forward half of this comparison now lives | the forward part of this comparison now lives | two pages, not two halves |
| 2 | They have moved to part 1B at §1.18D | They have moved to part 3 at §3.17 | the destination moved |
| 3 | Its opening is the subject of the second half of this chapter | Its opening is the subject of part 3 | the second half is part 3 |
| 4 | from the 1860s, outside this half | from the 1860s, outside this part | as above |
| 5 | status: outside this half, and the point of departure for the next | status: outside this part, and the point of departure for part 3 | as above |
| 6 | The map for this half of the chapter, in two pages | The map for this part, in two pages | a heading |
| 7 | data-nav: The map, second half | data-nav: The map, part 3 | the same heading, in the sidebar |
| 8 | The first half closed with the Company dissolved and the Crown in its place. This half opens with the same three aids the first half used | Part 2 closed with the Company still in place and its charter running out. This part opens with the same three aids that part 1 used | the Company is dissolved inside part 3 now, so the old sentence described the wrong page |
| 9 | It is the second half of the same map | It is the other part of the same map | two pages, not two halves |
| 10 | The second half as a timeline | Part 3 as a timeline | a caption |
| 11 | The eight numbers of this half | The eight numbers of this part | a subheading |
| 12 | Carry these, with the first half's twelve | Carry these, with the twelve in part 2 | the twelve are in part 2 under the new numbering |
| 13 | the category ledgers at 1.18B, the graft at 1.19 and 1.20, and the examination material at 1.21 and beyond | the same sentence with 3.15, 3.18, 3.19 and 4.1 | four section numbers, renumbered from the map |
| 14 | Chapter 1A kept a ledger of the demands made from 1892 | Part 2 kept a ledger of the demands made from 1892 | the ledger is in part 2 |
| 15 | Moved here from part 1A, section 1.6 | Moved here from part 2, section 2.5 | from the map |
| 16 | Section 1.19 gave the borrowing ledger | Section 3.18 gave the borrowing ledger | from the map |
| 17 | After every Act section in 1A and 1B | After every Act section in parts 2 and 3 | a coverage table |
| 18 | the Section cell reading 1.12, 1.13 | 3.5, 3.9 | the eight-numbers table, two cells |

**What was not touched, and is checked.** Every other `§` reference in the chapter, 93 of them,
was renumbered by the same map and not by hand. The six category items in the 1858 ledger are
still numbered 1.1 to 1.6, because they are item numbers in a list and not section references,
and a bulk find and replace would have destroyed them. The one number that looks like a
section number and is not, "1.4 million pounds", is also still there.

**Verified.** `fact_register.py` rebuilds 1,137 rows from the three pages and finds every one.
Against 1,136 before the split: one row more, because the canonical sources line is counted
once per page and there is now one more page. Two rows differ, and they are repairs 5 and 14.
`nodash.py` passes on nine served surfaces instead of seven. `platekit.py --test` passes.
**Survivor.** All 41 sections, all 139 figures, all 51 images, all 1,136 facts of the register.
