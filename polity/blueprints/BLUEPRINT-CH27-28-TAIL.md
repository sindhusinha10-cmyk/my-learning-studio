# Blueprint for the tail: chapter 27 the prelims bank, and chapter 28 the mains lab

**Planner, 30 October 2026.** The two chapters the book does not have, specified in full: the files, the stations, what each station carries, the figures, the research each needs, the acceptance test, and the honest branching when research has not arrived.

**The round files R5, R6 and R7 remain the work orders.** This file is the blueprint they implement, and where the two disagree this file governs the **content** and the round files govern the **order of work**.

---

## 0. The one thing to read before anything else: the number on the page and the number in the file are one apart

| Display number, what the reader sees | File names | Station prefixes |
|---:|---|---|
| **27**, the prelims bank | `28a-prelims-how-and-method`, `28b-prelims-upsc`, `28c-prelims-mppsc`, `28d-prelims-mocks`, `28e-prelims-ledger` | `28a-*`, `28b-*` ... |
| **28**, the mains lab | `29a-mains-method`, `29b-mains-upsc-bank`, `29c-mains-models`, `29d-mains-mppsc`, `29e-mains-ledger` | `29a-*` ... |

**Why it is like this.** The existing book already carries this offset: `polity/02-making-of-constitution.html` is display 2 and it is fine, but `polity/26-elections-rpa.html` is display **25** and `polity/27-administration-governance.html` is display **26**, because chapter 1 is three pages. **The offset is a fact of the tree and it is not worth a rename**, because station ids are referenced by the blueprints, the allowance ledger and two auditors.

**The risk, and the guard.** An implementor can index a page under the wrong number and the contents rail will be wrong on a page nobody opens twice. **Guard: a page's display number is read from its blueprint and nowhere else**, `check_numbering.py` compares the page's `data-chapter` against the blueprint, and the report prints the pair, `file name` and `display number`, for every new page.

---

# Part A. Chapter 27, the prelims bank

## A1. What it is for

A candidate buys this book to answer questions. Today it has **6 four option items in 238,070 words**, on one page of thirty. Chapter 27 is where every question lives: the method, the two services' papers, the State commissions, the mocks, and a ledger that says exactly what is verified and what is not.

## A2. The five files and the nine stations

| File | Station | Headline | Carrier | What it must carry |
|---|---|---|---|---|
| `28a-prelims-how-and-method` | `28a-0` | How to use this bank | Tile | the three tracks (UPSC, MPPSC, other commissions), how an item is laid out, and **the honesty rule**: a compiled key is never printed as an official key |
| | `28a-1` | Method that earns marks | Flow | elimination, the negative marking arithmetic for both services, the time per item, and when to leave a question |
| `28b-prelims-upsc` | `28b-0` | The UPSC track | Roster | item cards, by chapter cluster, each with year, paper, number, four options, official key with URL and read date, and a four line solution |
| | `28b-1` | How a solution is written | Matrix | the four lines: the answer in one, the reason in two, the trap in one, with a worked example |
| `28c-prelims-mppsc` | `28c-0` | The MPPSC track | Roster | the State's own items on the same card |
| | `28c-1` | The other State commissions | Matrix | one column per commission, **only for commissions whose papers have been read** |
| `28d-prelims-mocks` | `28d-0` | Two timed mocks | Flow | the structure, the timer arithmetic and the negative marking, with real items only when 20 verified items per service exist |
| `28e-prelims-ledger` | `28e-0` | The ledger | Roster | papers covered, years, items, and **the count of rows that cannot be printed, with the reason** |
| | `28e-1` | Disputed keys | Matrix | every disputed key printed with **both** the official and the reasoned answer, and the one known wrong compiled key named |

## A3. The stock, measured, and what may be printed

| Stock | Number | May it be an item card |
|---|---:|---|
| PYQ blocks in the pack | **70** (44 UPSC, 26 MPPSC) | **no**: every one says the exact paper and number are to verify, one prints its options, none has an opened official key |
| The MPPSC register | **189** questions, 30 years, 1990 to 2025 | **no as cards**: 183 compiled keys, 6 with none, **0 rows with all four options**, 47 with one, 141 with none |
| Items with paper, year, number, four options and an opened key | **0** | this is the number the chapter is built to print honestly |

**So the buildable stock today is zero cards, and the chapter is built to say so on the page.** Nine stations, of which five are buildable now (`28a-0`, `28a-1`, `28b-1`, `28e-0`, `28e-1`) and four fill when research lands.

**The line that makes it worth reading on day one:** "189 questions across 30 years, 183 with a compiled key, 6 with none, 0 with four options printed, 1 known wrong key." That paragraph tells a candidate what a compilation is worth, and no competitor prints it.

## A4. Figures

| Station | Layout | What it shows |
|---|---|---|
| `28a-1` | `flow` | the decision at an unknown question: answer, eliminate, or leave, with the negative marking arithmetic on the branches |
| `28e-0` | `matrix` or `bars` | 30 years by count of questions, shaded by whether the four options are known, the six missing keys visible |
| `28b-1` | `tiles` | the four line solution, one tile per line, with a worked item beside it |

**Ceiling: two allowance lines out and zero in**, because these are new plates and the ledger must not rise. Where a layout already exists, use it.

## A5. Research, and the branching

| Ask | What it closes | If it lands | If it does not |
|---|---|---|---|
| **R-34**, UPSC prelims papers with year, number, four options and the official key | the UPSC track | `28b-0` carries cards | `28b-0` carries the method and the ledger and reports **zero items** |
| **R-35**, MPPSC and other State commission papers, same fields | the State track | `28c-0` and `28c-1` carry cards | ledger rows with `to verify`, dated |
| **The disputed keys register** | `28e-1` | both answers printed | the one known wrong key is printed alone, with its correction |

## A6. Acceptance for chapter 27

1. Five files, nine stations, display **27**, and the blueprint rule passes on every page.
2. **Every printed item carries all six fields**; any shorter row is a ledger row, not a card.
3. **Zero items printed without an opened official key**, and the count of those withheld is on the page.
4. The ledger states the four numbers in A3, dated.
5. Two figures, and the ledger did not rise.
6. Zero dashes; all checkers green.

---

# Part B. Chapter 28, the mains lab

## B1. What it is for

The mains paper rewards architecture, not recall. Chapter 28 teaches the architecture, shows the budget, and then shows **what a written answer physically looks like** as a facsimile page with seven marks visible. **No competitor shows a candidate the object they are being asked to produce.**

## B2. The five files and the stations

| File | Station | Headline | What it carries |
|---|---|---|---|
| `29a-mains-method` | `29a-0` | Reading the question | the directive words for both services, each with what it demands: discuss, critically examine, evaluate, comment, elucidate, and the MPPSC pair |
| | `29a-1` | The architecture of an answer | opening kinds, body machines, conclusion kinds, one worked example of each; the errors station migrates here |
| | `29a-2` | Word and time budgets | marks to words to minutes for both services, **with the parts of every skeleton summing visibly to the total** |
| | `29a-3` | How to read a model page | the seven marks, in order, each pointing to where it sits on a model page |
| `29b-mains-upsc-bank` | `29b-0` | Every UPSC GS-II polity question | verbatim, by chapter cluster, with year, paper, marks, a three to five line demand decode, and a skeleton with part word counts |
| `29c-mains-models` | `29c-0` | The models | facsimile pages |
| | `29c-1` | One model, full size | teaching how to read it |
| `29d-mains-mppsc` | `29d-0` | The State's questions | the same grid, with Hindi models for at least half the priority set |
| `29e-mains-ledger` | `29e-0` | What repeats | themes counted from the ledger, and the 90 day protocol |

## B3. The facsimile page, and the numbers that make it real

**Settled in R4 and `FONT-DECISION-01.md`, and not open for reinterpretation:**

- cream paper `#fbf8f1`, ruled lines every **26 px**, red margin at **64 px**, ink `#1c2b4a`, handwriting **16 to 19 px** with line height **26 px**;
- **Kalam Regular 2.001, OFL 1.1**, two script subsets, 22,336 bytes Latin and 109,320 Devanagari, `{{A}}` prefix per build, `check_fonts.py` guarding it;
- **the answer is text**, selectable and screen readable, never an image;
- **one diagram in a 10 mark answer, two in a 15**, drawn in place where the argument turns, never at the top as decoration;
- two or three struck words, one bracketed insertion, one arrow into the margin, word count and minutes in the corner;
- an HTML data twin carrying `data-question`, `data-marks`, `data-words`, `data-source`;
- **no arrow typed as a character**: the family has no rightwards arrow, so every arrow is a path.

## B4. How many models, and the honest branching

| If | Then |
|---|---|
| **R-36 has landed** (official mains papers with year, paper and marks) | **50 to 70** UPSC facsimile pages at 150 and 250 words, plus the MPPSC set |
| **R-36 has not landed** | **12** facsimile pages, each on a question **the book itself poses** at the end of a served chapter, and **every spine carries "practice question, not a previous year question"** |

**Twelve, not fifty.** An invented question labelled as a previous year question is the one unrecoverable failure in this plan, and twelve honest models teach the architecture as well as fifty labelled badly.

## B5. Figures

| Station | Layout | What it shows |
|---|---|---|
| `29a-1` | `flow`, one optional decision | the architecture, branching where the candidate chooses the body machine |
| `29a-2` | `matrix` or `bars` | marks against words against minutes, and the parts of a skeleton summing visibly to the total |

**The diagrams inside the facsimile pages are hand drawn SVG in the body**, not figkit layouts, and they do not count against the allowance ledger because they are part of a model page, not a plate. **Ruling: a model page's diagram is not a figure** for the purposes of the ledger, and the report says how many it carries.

## B6. Research

| Ask | Closes | If absent |
|---|---|---|
| **R-36** | both banks, verbatim with year and marks | 12 practice models, labelled |
| **R-37** | the marks to words to minutes table for both services, from current notifications | `29a-2` prints the book's own bands (10 marks 200 words, 15 marks 250 words, one diagram) and marks the notification line `to verify` with the date |

## B7. Acceptance for chapter 28

1. Five files, display **28**, nine stations, the blueprint rule green.
2. `29a-0` to `29a-3` served before any model is built, because the method is what the models demonstrate.
3. At least **12** facsimile pages, or 50 to 70 if R-36 lands, each with the seven marks readable in under a minute.
4. Every spine states service, paper, marks and whether the question is a previous year question.
5. The font is wired with the right prefix for both builds and `check_fonts.py` is green.
6. The Hindi models render with correct conjuncts, **checked by printing one page**, not by inspecting the font.
7. Zero dashes; all checkers green; the ledger did not rise.

---

# Part C. How the two chapters bind to the rest of the book

## C1. Every content chapter links forward

**Each of the 28 content pages gains, at its foot, one line in the house voice:** "Questions on this chapter: chapter 27, cluster N. Model answers: chapter 28, cluster N." **That line is the whole difference between a book of chapters and a course.** It costs a sentence a page and it is R8's work.

## C2. The clusters

| Cluster | Content chapters | The bank's rows |
|---|---|---|
| **A. The transfer, 1600 to 1857** | 1a, 1b | the Company's charters, the Regulating Act, the Amending Act |
| **B. The Crown and the claim, 1858 to 1947** | 1b, 1c | the councils, the Morley Minto and 1919 and 1935 Acts, the missions |
| **C. The making** | 2, 3a, 3b, 3c, 4 | the Assembly, the committees, the Preamble |
| **D. Rights** | 5, 6, 7a, 7b, 7c, 8, 9 | citizenship, Articles 12 to 35, the Directive Principles, the amendment power |
| **E. The machine** | 10, 11, 12, 13, 14, 15, 16, 17 | the executive, the legislature, the courts |
| **F. The federal frame** | 18, 19, 20, 21, 22, 23 | centre and State, emergency, local government, the territories, the bodies |
| **G. Elections and administration** | 24, 25, 26 | the regulators, the election law, the services |

**Nine stations across two chapters, seven clusters across 28 pages.** Every cluster has at least one served chapter to link to, and every link must resolve or the checker fails.

## C3. The schedule, and the gates between

| Step | Work | Gate that must be green first |
|---|---|---|
| 1 | R3's four checkers, each proven on a deliberately broken sample | none |
| 2 | R4, the facsimile proof at `polity/work/exam/facsimile-proof.html` | R3 |
| 3 | R5, the method half, `29a-0` to `29a-3` | R4 |
| 4 | R6, the models, 12 or 50 to 70 | R5 |
| 5 | R7, the prelims bank, nine stations | R3, and chapters to link to |
| 6 | R8's forward links, a line at the foot of every content page | 27 and 28 served |

## C4. What these chapters may never do

1. **Print a compiled key as an official key.** The word "official" appears only beside a URL and a date.
2. **Print an invented question as a previous year question.** Every practice question says so on its spine.
3. **Print a model answer that is an image.** The page is text, with ruled lines drawn behind it.
4. **Print a number the research has not opened**, including a marks to words table from memory.
5. **Hide the ledger.** The count of questions that cannot be printed is on the page, not in a report.
6. **Break the seven marks.** A model page that looks handwritten and does not reward the reader with structure is decoration.
