# Chapter 01, round 2: the two prose backlogs, twelve blocks, three drill pages

Every count below was read from a CSV the instrument wrote, not counted by hand. The scan is
version 3, taken unchanged from `6c2c59c` on the auditor's branch and run with
`CLARITY_OUT`; `polity/audit/` is not edited in this branch. The tree begins at `7c89026`.

| Measure | Before | After | Command |
|---|---|---|---|
| WALL | 15 | **0** | `python3 tools/split_walls.py /tmp/v3.csv --write` |
| CELLPROSE | 15 | **0** | `python3 tools/split_cells.py --write` |
| Flags, v3, total | 38 | **11** (LONG 4 · NOBODY 2 · METAPHOR 5) | `python3 polity/audit/prototypes/clarity_scan.py .` |
| SENT45 · HEDGE · DEBRIS | 0 · 0 · 1 | 0 · 0 · 0 | same CSV |
| BY HAND blocks | 23 of 43 | **35 of 43** | `python3 tools/byhand_check.py` |
| Drill pages | 0 | **3** | `python3 tools/drill_pages.py` |
| Model answers | 1 found | **6** | `grep -c 'class="answer"' polity/book/src/01*.html` |
| Pages and diagrams | 39 · 636 | 39 · **736** | `python3 tools/check_polity.py` |
| Dashes | 0 | 0 | `python3 tools/nodash.py` |
| Numbers | 131 under 89 labels, 13 disagree, 0 new | same | `python3 tools/numbers_agree.py --strict` |
| Figures | 639 · 70 · 569 | 739 · 70 · 669 | `python3 tools/figcheck.py` |
| Fact register | 1414 rows, 0 not found | 1620 rows, 0 not found | `python3 tools/fact_register.py --check` |

## 1. The fifteen walls, split at their own sentence boundaries

`tools/split_walls.py` cuts only at a full stop, and only where the tag depth is zero; where a
bold or a superscript would have been crossed, the tag is closed and reopened, which changes no
word. Where no set of sentence boundaries lands every paragraph inside the 40 to 90 band, the
tool breaks one long sentence at a semicolon or a colon first, by the grammar `split_long.py`
already uses. Two blocks needed one hand rewrite each, recorded below. Proof, from the CSV text
against the rebuilt source, digits and capitalised non-initial names:

| # | Station | Words before | Paragraphs after | Digits | Names |
|---|---|---|---|---|---|
| 1 | p3-s3 | 163 | 3 | 4 to 4 | 23 to 23 |
| 2 | p3-s23 | 205 | 3 | 10 to 10 | 40 to 40 |
| 3 | p3-s8 | 201 | 4 | 0 to 0 | 13 to 13 |
| 4 | p3-s8 | 200 | 3 | 0 to 0 | 14 to 14 |
| 5 | p3-s23 | 177 | 3 | 13 to 13 | 38 to 38 |
| 6 | p3-s19 | 173 | 3 | 12 to 12 | 13 to 13 |
| 7 | p3-s11 | 165 | 3 | 5 to 5 | 19 to 19 |
| 8 | p2-s9 | 163 | 3 | 12 to 12 | 7 to 7 |
| 9 | p3-s23 | 154 | 3 | 6 to 6 | 24 to 24 |
| 10 | p3-s23 | 154 | 3 | 12 to 12 | 31 to 31 |
| 11 | p3-s30 | 153 | 3 | 26 to 26 | 10 to 10 |
| 12 | p3-s6 | 152 | 3 | 6 to 6 | 18 to 18 |
| 13 | p3-s22 | 144 | 3 | 17 to 17 | 24 to 24 |
| 14 | p3-s11 | 143 | 3 | 7 to 7 | 10 to 10 |
| 15 | p3-s23 | 143 | 3 | 3 to 3 | 17 to 17 |

Three edits beyond the cut, each printed at the time it was made:

* p3-s3, the paper currency sentence: "with a commission at Calcutta" became "The commission sat at Calcutta", one added word, so that the sentence had a joint inside 40 to 90.
* p3-s22, the Governor sentence: "acting under Article 163" became "He acts under Article 163", one added word, for the same reason.
* p3-s23, the Nagpur patent sentence: the coordinator "and" was dropped at the cut, which is the rule `split_long.py` already follows.

## 2. The fifteen cells that chained clauses

Each cell became as many rows as it had clauses; the label is printed on the first row and the
rest carry an empty label. No word moved, and the proof in the tool compares the word multiset of
the row before and after. Cells now hold at most one sentence stop.

| # | Cell, by its opening words | Words before | Rows after |
|---|---|---|---|
| 1 | p2-s6 The Company may raise its dividend to ten per cent | 110 | 8 |
| 2 | p3-s6 the raid, the siege and the first firing at Tirurangadi | 108 | 6 |
| 3 | p3-s6 the crop fails | 90 | 11 |
| 4 | p3-s6 Khilafat Day, observed with fasts | 82 | 10 |
| 5 | p3-s6 the enhancement notified at about twenty two per cent | 80 | 5 |
| 6 | p3-s6 the picket, the beating and the burning of the thana | 80 | 5 |
| 7 | p3-s6 he reaches Motihari and begins recording statements | 79 | 10 |
| 8 | p3-s6 Tinkathia bound every tenant to plant three kathas | 77 | 6 |
| 9 | p3-s13 Seats reserved for the Depressed Classes | 66 | 8 |
| 10 | p3-s14 The office is abolished and its functions transferred | 55 | 4 |
| 11 | p2-s9 Title becomes Governor-General of India | 46 | 6 |
| 12 | p3-s6 The enhancement fell from about twenty two per cent | 45 | 6 |
| 13 | p3-s16 The Act carried no bill of rights | 43 | 3 |
| 14 | p3-s30 reports of the Excluded and Partially Excluded Areas | 35 | 3 |
| 15 | p3-s28 The executive had five members in 1861 | 33 | 5 |

Two repairs were needed while this ran, both found by `check_polity` and both fixed rather than
reported green: a bold run crossed a row boundary in three places (the Malabar wagon, the 1833
Macaulay row, and the Kheda outcome row), and the first pass split "T. B. Macaulay" and "6. 03"
at their stops. The tool now closes and reopens any tag across an item and the initials are set
closed up as T.B., which leaves the cell with one stop and keeps both facts.

## 3. The Act of 1786

One line, in 2.5, after Pitt's Act is described and before the renaming paragraph: "The Act of
1786 is treated here and not in a station of its own. It amended this Act to give Lord Cornwallis
the last word over his council, and the Charter Act of 1793 made that power permanent and
general." No station is renumbered and no cross reference moves. The block at 2.5 carries the
same answer in its skeleton, so the line and the note card do not disagree.

## 4. Blocks 24 to 35

`tools/byhand_round6.py` places twelve blocks: p1-s1, p1-s2, p2-s2, p2-s5, p2-s8, p3-s1, p3-s3,
p3-s4, p3-s7, p3-s15, p3-s16, p3-s19. `byhand_check` reports **35 of 43**, and all three rules
hold on every one: six bullets under sixty words, a sketch of eight words and two numbers, marks
that add to the question. Twenty remain after this round, and the eight left are p2-s4, p3-s22,
p3-s25, p3-s26, p3-s27, p3-s28, p3-s29 and p3-s30.

Three drawings were added to the bank because the existing twenty-one had nothing for them: a
chamber with a seat added (1861), six roads into one door (the strategies), and a two column
ledger (the demands). All three are drawn with the same seeded pen and each was rendered and
looked at before it was placed.

## 5. The drill pages and the model answers

`tools/drill_pages.py` closes each part with one drill page: the twelve drawings in sequence, each
with what it answers and the order it is drawn in, and every drawing that exists in the bank
printed in the page. Three pages, and the twelve appear in one view in each.

The tree held **one** model answer in chapter 01, at 4.2 (15 marks), not two. `03c-the-legacy.html`
holds another, but that is chapter 03. Five were written to reach six: two in part 1, two in part 2,
one in part 3 at ten marks, with 4.2 as its fifteen mark pair. Each is written to the skeleton of
its own part, states its own word count in the label rather than a round number it does not meet,
and carries the diagram its block already uses.

## 6. What the new prose cost, and what was fixed

Writing five answers and twelve blocks raised three flags of its own before they were cleared:
one sentence of 47 words in the 1786 answer, one stacked hedge in the budget answer, and two
number labels that collided inside p3-s1. All three were rewritten, and `numbers_agree` is back to
13 labels disagreeing, 0 of them new. The eleven flags that remain are the ones this round did not
take: four LONG rows, two NOBODY and five METAPHOR, all of them older than round 2.

The panel conversion is not started, as instructed. Nothing in `polity/audit/` was edited.
