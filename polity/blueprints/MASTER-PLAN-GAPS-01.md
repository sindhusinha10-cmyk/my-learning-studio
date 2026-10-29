# Master plan: every open gap, in the order it can actually be closed

**Written.** 30 October 2026, planner, `arena/edcf8c4f-mp`.
**Measured against.** `arena/fee670f7-mp` = **`e624b49`**, where **plate 1 has landed and passes my six tests** (see section 2).
**The per-round instruction set is in `polity/blueprints/rounds/`**, nine files, one per round, each carrying what exists, what changes, the research it needs, the code, the SVG requirement, the acceptance list and the report form. `PROMPTS.md` is the index of every prompt in the repository and says which are live.

**Rule of the plan.** One round at a time. Every round ends with two checker runs, a report in the eight line form, and a verification by me before the next round starts. **No round opens a second front.**

---

## 1. What is open, in the order it blocks something else

| # | Gap | Blocks |
|---:|---|---|
| G1 | The printed chapter numbers run 1, 2, 3, 5 to 24 | three new chapters cannot take 24, 25, 26 |
| G2 | Chapter 25 **Elections** does not exist | a polity book shipping without it |
| G3 | Chapters 24 Regulatory and 26 Administration do not exist | chapter 27's links, syllabus coverage |
| G4 | Chapter 27 the Prelims bank: 0 stations | the exam half |
| G5 | Chapter 28 the Mains lab: 0 stations, and **0 handwritten facsimile pages** | the exam half, and the publisher's clearest rule |
| G6 | MCQ coverage: **2 items** in the whole book | chapter 27's feed from content pages |
| G7 | Mains skeletons: **42, all in chapter 01** | chapter 28's banks |
| G8 | **100 "to verify" markers** in 15 pages | print |
| G9 | Article sweep **496 of 774 sentences unread** | confidence in the text |
| G10 | Research **R-25, R-29 to R-37** open | chapters 27 and 28 above all |
| G11 | The 42 chapter 01 mains skeletons are asserted, not tested to the mark band | chapter 28's credibility |

## 2. Plate 1: closed, and checked

At `e624b49`, the plate at `s2-2` on the **built** tree:

| Test | Result |
|---|---|
| 1. Four groups print and sum to 389 | **pass**, 207 + 73 + 16 + 93, printed not implied |
| 2. The eleven community numbers survive | **pass**, the strip prints 163, 80, 31, 6, 6, 4, 3, 3 and the footer carries 210, 78, 296, 292 |
| 3. No text under 11 px at 980 | **pass**, smallest is 11.0 |
| 4. 73 never alone | **pass**, the absence panel prints 89, 73 and 16 in one sentence |
| 5. Four allowance counts | **pass**, 95 to 93 globally, 7 to 5 for chapter 02 |
| 6. Disclaimers, title, desc, data twin | **pass**, nine `data-` attributes and the count symbol sentence |

**One note for the record**: the plate draws **416 rects for 389 seats**, the extra 27 being panel furniture, so a rect count is not a seat count. The same trap as counting circles for seats, and it is why the check is the printed arithmetic and not the geometry.

## 3. The rounds

| Round | What | Owner | Gate to pass before the next round |
|---:|---|---|---|
| **R1** | The renumbering sweep, `PROMPT-13-NUMBERING-OFFSET.md` | implementor | `data-chapter` runs 1 to 23 with no hole, and the checker reads the blueprints |
| **R2** | Chapters 24, 25 and 26: **convert three existing drafts** in `polity/` into served chapters, then audit. `rounds/R2-three-drafts.md` | implementor | three pages, 18 stations, every draft fact preserved, the nine figures converted or retired |
| **R3** | The two new checkers, `check_exam_items.py` and `check_facsimile.py`, built and failing on an empty tree | implementor | both run, both exit non zero on a deliberately broken sample |
| **R4** | **The facsimile template**, one model page, on a proof sheet not a served page | implementor with me | font decision recorded with its licence, seven marks findable, no image in the DOM |
| **R5** | Chapter 28's method half: `29a-0` to `29a-3` | implementor | 4 stations, budgets tested against the mark bands |
| **R6** | Chapter 28's banks and models: `29b-0`, `29c-0`, `29c-1`, `29d-0`, `29e-0` | implementor, research gated | 12 models if no PYQ papers, 50 to 70 if they arrive; nothing labelled as PYQ without a paper |
| **R7** | Chapter 27, the Prelims bank, `28a` to `28e` | implementor, research gated | items printed only with paper, year, number, four options, official key |
| **R8** | The backfill: MCQ drills into the 22 content pages, mains skeletons into chapters 02 to 24 | implementor | one item and one skeleton per content station, drawn from the ledger, never invented |

**R2 before R3 to R7, and R8 last.** A question bank that links to chapters which do not exist is a list of dead links, and a drill printed on a page before the ledger exists is an invented item.

## 4. The two gates that keep this honest

**Gate A, the ledger.** `figure_allow.tsv` may only shrink. It is at **93** after plate 1. Every new figure in R2 to R8 must either trip nothing or retire an old line. The report gives the count before and after for each round.

**Gate B, the source.** No printed item without an opened official source; no printed model labelled a previous year question without the paper; no number without a return. A round that cannot meet it prints `to verify` and reports the count, and **that is a pass, not a failure**.

## 5. What each party owes, and none of it overlaps

| Party | Rounds | Deliverable |
|---|---|---|
| **Implementor** | R1 to R8 | the eight rounds above, one report each |
| **Researcher** | parallel | R-34 and R-35 (papers with keys) unblock R6 and R7; R-36 and R-37 unblock the mains banks; R-29 and R-32 finish plate polish; R-25 the remaining 496 sentences |
| **Second auditor** | parallel | the return audit on the plate already landed, and the facsimile page audit at R4 |
| **Planner (me)** | each round | verify the round against the six tests, correct the record when a count of mine is wrong, and keep the prompts current |

## 6. The measure of done, so it is not a feeling

| | Now | Done |
|---|---:|---:|
| Chapters built | 23 | **28** |
| Stations | 357 | **360 plus 18 new and 18 exam** |
| Handwritten model pages | 0 | **50 to 70 UPSC, half the MPPSC set in Hindi** |
| Printed MCQ items with four options and a key | 2 | **every item the ledger verifies** |
| "to verify" markers | 100 | **below 20, each dated** |
| Article sweep | 278 of 774 | **774 of 774** |

**The book is done when a candidate can read the last chapter, attempt the last paper, and turn the page without hitting something that says "to verify".**
