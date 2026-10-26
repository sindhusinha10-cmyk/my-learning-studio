# Audit 07, the verification of `22ed03f` (round 2)

Head verified: `22ed03f`, "Chapter 01 round 2: walls split into the 40 to 90 band, cells one
clause a row, blocks 24 to 35, three drill pages and six model answers". Extracted to
`/tmp/t22n`.

| | `7c89026` | `22ed03f` |
|---|---|---|
| Gates | 39 pages, 636 diagrams, clean | 39 pages, **736** diagrams, clean |
| Dashes | 0 | 0 |
| Blocks passing `byhand_check` | 23 | **35 of 43** |
| Clarity, v3.1 | 33 | **3** |
| WALL | 15 | **0** |
| CELLPROSE | 15 | **0** |
| Drill pages | 0 | **3** |
| Model answers | 1 | **6** |
| Open probes | 92 | 92 |
| Rubric | 80 | **81** |

---

## 1. Every target, met

All five. WALL 15 to 0, CELLPROSE 15 to 0, blocks 35 of 43, three drill pages printed, six
model answers. Nothing was reported that the tools do not confirm, and the four counts I
reproduced independently agree with the submission, including the diagram total of 736.

The three self-caught breakages are the part worth praising: bold runs crossing row
boundaries in three places, and initials split as "T. B." and "6. 03" by the cell splitter.
A tool that breaks bold spans and a reviewer who notices is worth more than a clean run.

## 2. The model answer count: the implementor is right and I was wrong

I reported two chapter-01 model answers. There is one, at 4.2. The second match in my grep
belongs to `03c`, which is chapter 03's legacy section. Five were written, six now exist,
each stating its own word count. This is the fourth time a hand count of mine has been
wrong and a tool or a check has corrected it, and it belongs in the record for that reason.

## 3. The instrument, corrected a third time

Version 3 reported 11 flags at this head and four were LONG on blocks of 43, 45, 45 and 79
words. Three of those are single sentences at or under the ceiling, and the fourth is two
sentences inside the band: compliant prose, flagged. Version 3.1 of 26 October 2026 fixes
the last of it. LONG now fires only on a block over 45 words averaging over 40 a sentence.
NOBODY no longer applies to table cells, because a cell is a fragment by design. And
"skeleton" leaves the metaphor list, because every station now carries an answer skeleton
and the word is literal.

The counts at every head, under every version, are in `CLARITY-02.md` section 6. At this
head the chapter stands at **3 flags**, and they are the three figures of speech the editor
named in the first place: the longest shadow, the invisible fourth stream, and the
constitutional question reducing itself to mud and salt.

Three edits, not another instrument version, is what closes those.

## 4. The drill page question, answered

The implementor asks whether each part's drill page should print all twelve drawings, which
adds 36 figure instances and makes the drill the longest section in the book, or only the
drawings that part owns, with the other eight as named recipes.

**Neither, exactly.** The purpose of a drill page is practice at speed, and the purpose of
assessing all twelve in one view belongs at the end of the chapter, not three times over.
So:

| Page | Prints | Why |
|---|---|---|
| Drill, part 1 | the four that part owns, in sequence | a drill you can finish in five minutes |
| Drill, part 2 | the five that part owns | same |
| Drill, part 3 | all twelve, in sequence, with the timing beside each | the one full rehearsal, at the end, where the chapter's own spine plate already sits |
| In every case | the other drawings as named recipes, one line each, with the station reference | the candidate can draw them from the station; the recipe is enough |

That is 21 figure instances instead of 36, the twelve-in-one-view requirement is still met
once, and no part's drill runs longer than a page. It also fixes a thing the current
version cannot: a page that prints the same twelve drawings three times teaches the
candidate that the pages are interchangeable, which is the opposite of what a drill is for.

## 5. The rubric

| # | Category | Was | Now | Why |
|---|---|---|---|---|
| 1 | Causal problem statement | 9 | 9 | unchanged |
| 2 | Pillar 1, trade | 8 | 8 | unchanged |
| 3 | Pillar 2, London | 9 | 9 | unchanged |
| 4 | Pillar 3, council | 8 | 8 | unchanged |
| 5 | Pillar 4, legislature | 8 | 8 | unchanged from the round-1 correction |
| 6 | Pillar 5, purse | 7 | 7 | unchanged |
| 7 | Pillar 6, judicature | 8 | 8 | unchanged |
| 8 | The graft | 7 | 7 | unchanged |
| 9 | Subaltern and MP | 7 | 7 | the 92 probes did not move, and 12 movement, 14 women and 7 MP rows are still open |
| 10 | Typography and source discipline | 9 | 10 | zero walls, zero chained cells, three metaphors, zero dashes, six model answers with true word counts |

**81 of 100.** Category 10 is the first category to reach full marks, and it will stay there
only if the three metaphors are edited and no new one arrives.

## 6. What is left, and it is now short

| Item | Now |
|---|---|
| BY HAND blocks | 35 of 43, eight left, all named in the report sheet |
| Panel spreads | 0 of 45 |
| Images and figures | 736 diagrams, 51 generated scenes |
| Open probes | 92 of 241: 12 movement, 14 women, 7 MP, and the rest in part 2 |
| Metaphors | 3, all named |
| Drill pages | 3, to be re-shaped as in section 4 |

The next turn is three edits, eight blocks, and the drill reshape. That is a light round,
and it should be spent with a little of it on the eight open blocks rather than on anything
new.

The turn after that is the panel conversion, and it is the last large piece of chapter 01.
