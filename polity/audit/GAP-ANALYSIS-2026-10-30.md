# Gap and missing analysis, 30 October 2026

**Measured at.** `arena/fee670f7-mp` = **`e624b49`**. Every number below is counted from that tree, the pack, or the blueprints. Nothing is carried over from an earlier report.
**Question asked.** Not "are the facts right" but "what is not there". Twelve gaps, ordered by what they cost a candidate.

---

## The inventory, in one table

| | Count |
|---|---:|
| Chapters specified | 28 |
| Chapters built | **23** |
| Chapters with no page at all | **5**: 24 Regulatory and Quasi Judicial Bodies, 25 Elections, 26 Administration and Governance, 27 Prelims Question Bank, 28 Mains Answer Lab |
| Stations served | 357 of 360 planned |
| Words served | 232,891 |
| Figures in the whole book | **15**, in 4 pages only |
| Pages from chapter 04 to 23 with **zero** figures | **20** |
| Mains answer skeletons on the served pages | **42**, all in chapter 01 |
| Mains skeletons in chapters 02 to 24 | **0** |
| Handwritten facsimile pages | **0** |
| MCQ items on the served pages with four options | **2** |
| PYQ items on the served pages with a verified paper and question number | **0** |
| Facts marked "to verify" | **100** in 15 pages |
| Article sweep sentences read | 278 of 774, **36 per cent** |

---

## Gap 1 · Two whole volumes do not exist, and they are the exam half

Chapters 27 and 28 are three quarters of what a candidate buys the book for. Both are **0 stations, 0 words, 0 figures**. The blueprints for them are complete and specify **10 stations across 5 files** for 27 and **9 stations across 5 files** for 28. The mains method page that 28 is meant to absorb, `polity/04-mains-answer.html`, **13 stations and 2,717 words**, is not in `polity/book/src`, is linked from nowhere, and does not appear in the served book at all. It is the only written material in the repository that no reader can reach.

## Gap 2 · Three content chapters are missing and one of them is elections

24 Regulatory and Quasi Judicial Bodies, 25 Elections, 26 Administration and Governance: blueprints with 5, 6 and 6 stations respectively, no pages. **Elections is the one a polity book cannot ship without**: Article 324, the Representation of the People Acts 1950 and 1951, disqualification, the 2023 appointment Act, and the State's own election facts are all unresearched in page form, while the book already references "chapter 27" seven times and "chapter 26" once.

## Gap 3 · Handwritten model answers, the clearest failure

The publisher's rule is that every mains model is a handwritten facsimile page with hand-drawn diagrams. **There are zero.** What exists is 42 outline skeletons, each reading "opening 25 words, argument 105, close 30, total 250 words, one diagram, 15 marks", and all 42 are in chapter 01. Chapters 02 to 24 carry **not one mains question**, so the book teaches the record of 1600 to 1950 and stops before it shows a candidate how to write about any of the remaining twenty chapters.

**The rule for what a model page must be is already written** in `polity/blueprints/chapters/28-handwritten-rule.md`: ruled sheet, red margin, handwriting face applied to real characters and never a picture of writing, a hand-drawn SVG diagram at the point where the argument turns, two or three struck words, and seven marks a reader can find in under a minute. **What is missing is a typeface and a template, not a specification.**

**Typography, measured.** The repository contains **no font file of any kind**, and the served pages carry no `@font-face`. So the handwriting face has to be either bundled or declared as a font stack. This is the single hardest technical item in the whole build, and it is one decision, made once, in one CSS file.

## Gap 4 · MCQ coverage is two items

Counting only items that print four options: **2**, both in chapter 01. Every other page discusses what "prelims tests" and never prints an item a candidate can solve. The book's own standard says a prelims drill is part of a station, and 22 of 24 content pages have none.

## Gap 5 · The PYQ material is a finder list, and the validation result is bad

**Seventy PYQ blocks** in `PACK-01/parts`. Measured:

| | Count |
|---|---:|
| Blocks naming UPSC | 44 |
| Blocks naming MPPSC | 26 |
| Blocks that say "the exact paper and question number are to verify" | **70 of 70** |
| Blocks naming a question number | 29 |
| Blocks printing options | **1** |
| Blocks carrying a stated answer | 32 |
| Blocks with an official source that has been opened | **0** |

**So the pack cannot populate a question bank.** Zero of seventy has the one thing an item needs, which is the paper, the year and the number it appeared at.

## Gap 6 · The MPPSC register is better and still not buildable

`00-MPPSC-PYQ-REGISTER.md` carries **189** questions from **30** years, 1990 to 2025, read off a 530 page compilation. Measured:

| | Count |
|---|---:|
| Question rows | 189 |
| Years covered | 30, 1990 to 2025 |
| Rows with a compiled key | **183** |
| Rows that print "no key printed" | **6** |
| Rows printing all four options | **0** |
| Rows printing one option only, usually "(a)" | **47** |
| Rows printing no options at all | **141** |
| Known wrong keys already flagged | **1** (2020, "last election under the Act of 1919", compiled key 1945; the 1919 Act's last election was 1934) |

**141 of 189 cannot become items without the paper being read**, because the compilation prints the stem and the key and drops the options. That is not a criticism of the register, which is honest about being a finder; it is the reason chapter 27 cannot be written from the shelf.

## Gap 7 · No official key has ever been checked against a commission

The standing rule is that each item prints the **official key beside the reasoned key where the two differ**. No page carries an official key, because the papers have not been obtained. One wrong compiled key is already known, and by the register's own arithmetic there are likely to be more: a compilation that drops options will also misfile a letter.

## Gap 8 · Figures: 15 drawings for 357 stations

| Pages | Figures |
|---|---:|
| `01b` | 6 |
| `01c` | 2 |
| `02` | 4 |
| `03a` | 3 |
| the other **25** pages | **0** |

The publisher's instruction is to cut prose and carry facts in SVG. Twenty five pages carry 200,000 words in prose and no drawing at all. Chapter 02 alone has **four** figures and six planned plates, so even the best served chapter is at a quarter of its plan.

## Gap 9 · The ledger has no headroom, so every new drawing must pay for itself

`figure_allow.tsv` is **95 lines against a cap of 95**. Nothing can be added without a line coming out. That is why the chapter 02 programme is built as four rewrites and two openers, and why the question volumes cannot be drawn with new figures unless they retire old ones.

## Gap 10 · The chapter numbers are one ahead, so the new volumes have no numbers to take

`data-chapter` runs 1, 2, 3, 5 to 24. Chapters 24, 25 and 26 as blueprints are display numbers that currently collide with pages printing 24 and above. **The renumbering sweep must land before the new chapters are created**, or the book will have two chapter 24s.

## Gap 11 · Research gaps that block the above

| Ask | Blocks |
|---|---|
| **R-25** the article sweep, 496 unread sentences | confidence in every page |
| **R-32** the community table of the 1946 return | plate 1's footer |
| **R-33** the Article 370 route and the 30 day review limit | chapter 15's two sentences |
| **R-34** official UPSC prelims papers, polity items, with keys, 2011 to 2025 | chapter 27 track one |
| **R-35** official MPPSC prelims papers, polity items, 1990 to 2025, with keys, and the four options the register lacks | chapter 27 track two |
| **R-36** official UPSC GS-II and MPPSC mains polity questions with year, paper and marks | chapter 28's two banks |
| **R-37** the marks to words to minutes table for both services, from the current notifications | chapter 28's budgets station |

## Gap 12 · What is genuinely finished, so that the list above is not read as despair

The prose of twenty three chapters is written, sourced and clean: **zero open findings**, **370 headings agreeing with their metadata**, the sweep instrument at **774 sentences indexed**, the article check at **278 read with two defects found and corrected**, and every correction of the last three rounds verified. **The book's text is done. Its exam layer, its drawings and three of its chapters are not.**

---

## Correction, same day: Gap 8 was measured on the wrong tree

**I counted figures in `polity/book/src`, which holds source pages with figure tokens. The served pages are `polity/book/*.html`, built by `tools/build_book.py`, and the figures are injected there from `tools/figures_all.py`.**

**The real count, at `e624b49`, on the built tree: 391 figures across 29 served pages.** Two files carry none and they are legacy stubs (`01a-historical-background.html`, `01b-crown-rule.html`), not chapters. The per-page spread is 1 to 116, with chapter 01 part C at 116 and chapter 03 part C at 1.

So **Gap 8 is withdrawn**: the book is not short of drawings, it is short of *specified* drawings only in the sense that about 20 of the 391 are the ones the chapter 02 programme wants rebuilt. **Everything else in this analysis stands**, and two of its counts were taken from the same wrong tree and are restated: figures are **391**, and "20 pages with zero figures" is **0 pages**, the two zeros being stubs.

**The lesson, and it is the third time this month**: measure the artefact the reader sees. `src` is a source, `book` is the book. Every figure count in this file before this correction was a source count, and a source count is not a book count.

---

## Correction two, same day: chapters 24, 25 and 26 are not missing, they are unserved drafts

**Gap 2 said three chapters do not exist. They do, outside the book.** Measured at `e624b49`:

| Draft | Words | Stations | Figures | Dashes |
|---|---:|---:|---:|---:|
| `polity/25-regulatory-quasi-judicial.html` | 1,785 | 6 | 3 | 0 |
| `polity/26-elections-rpa.html` | 1,805 | 6 | 3 | 0 |
| `polity/27-administration-governance.html` | 1,643 | 5 | 3 | 0 |

They carry their research (part-19, split 36, 34 and 35 blocks), they have figures, they are clean of dashes. **What they lack is the house station pattern, the blueprint anchors (`s24-*`, `s25-*`, `s26-*`), a contents link and an audit.** So the work is conversion and audit, not authoring, and it is cheaper than this file first said. **Gap 2 is restated, not withdrawn.**

**Chapters 27 and 28 remain genuinely unbuilt**, with `polity/04-mains-answer.html` (13 stations, 2,717 words) their only ancestor.

---

## Correction three, and it is against me: the MCQ count

**Gap 4 said "2 items".** The implementor measured the tree and is right: `01c-crown-and-transfer.html` carries **six exercise items**, not two.

| # | Item | Kind |
|---:|---|---|
| 1 | the Regulating Act, three statements, "which are correct" | statements item, keyed (i) and (iii) |
| 2 | the Act of Settlement | **four options, key (b)** |
| 3 | the Act that introduced open competition | **four options, key (b)** |
| 4 | dyarchy introduced by the Act of ___ and abolished by the Act of ___ | fill in the blank, 1919 and 1935 |
| 5 | the Communal Award of 1932 | **four options, key (c)** |
| 6 | not a feature of the Act of 1935 | **four options, key (c)** |

**So: 4 four-option MCQs with keys, one statements item, one fill in the blank, and zero of the six carries a paper, a year or a question number.** My count of 2 was wrong because I counted only the items my regex caught; the lesson is the same one as the figure count, and it is now the third time in one day: **count on the artefact, and count by opening it, not by pattern matching.**

**"Zero verified PYQ" stands, and it is still an assertion and not a measurement.** `check_exam_items.py` in R3 turns it into one.
