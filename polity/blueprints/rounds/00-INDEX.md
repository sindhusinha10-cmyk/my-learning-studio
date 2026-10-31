# The rounds: the implementor's whole instruction set, in nine files

**Written.** 30 October 2026, planner, `arena/edcf8c4f-mp`.
**Measured against.** `arena/fee670f7-mp` = **`e624b49`**.
**Replaces as an instruction set.** Everything under `polity/prompts/` and every `PROMPT-*.md` before 15. Those are history. `PROMPTS.md` says which is which.

---

## 1. How to read this

**Nine files, read in this order, one round at a time.**

| File | Round | What it delivers |
|---|---|---|
| `00-INDEX.md` | this | the rules, the gates, the report form, the do-not list |
| `R1-numbering.md` | **R1** | the twenty pages whose chapter number is one too high |
| `R2-three-drafts.md` | **R2** | chapters 24, 25, 26: three drafts that exist and are not served |
| `R3-checkers.md` | **R3** | the two new instruments, `check_exam_items.py` and `check_facsimile.py` |
| `R4-facsimile.md` | **R4** | the handwritten model page, one proof, before any bank |
| `R5-mains-method.md` | **R5** | chapter 28's method: `29a-0` to `29a-3` |
| `R6-mains-banks-and-models.md` | **R6** | chapter 28's banks and the facsimile models |
| `R7-prelims-bank.md` | **R7** | chapter 27, the prelims bank |
| `R8-backfill.md` | **R8** | one MCQ drill and one mains skeleton on every content station |

**Read your round's file, and the two sections of this file that never change (2 and 3). Nothing else.** Each round file is self-contained: what exists, what to change, what research it needs, what code, what SVG, what must be accepted, what to report.

## 2. The six rules, identical in every round

1. **Measure the built tree.** `polity/book/src` holds source pages with figure tokens; **`polity/book/*.html` is the book**, with the figures injected from `tools/figures_all.py`. Every count you report is a count of the built tree. A count of `src` is not a count of the book.
2. **The allowance ledger may only shrink.** `tools/figure_allow.tsv` is at **93** live lines after plate 1. A round that ends above 93 fails, whatever it built.
3. **No printed fact without an opened source.** No item without paper, year, number, four options and an official key. No model labelled a previous year question without the paper. Where the source is missing, print `to verify` with the date, report the count, and that is a pass.
4. **Zero em dashes and zero en dashes**, in every file, including tool comments, ledger notes and the margins of a facsimile page.
5. **One round, one commit, one report.** Do not land two rounds together, and do not open a second chapter inside a round.
6. **Do not merge the planner branch, and do not copy its files into yours.** Read by `git show`. It is a specification, not a source.

## 3. The report, eight lines, every round

1. Round number, files created or edited, commit.
2. The baseline re-run: `check_numbering.py` tail, `figure_allow.tsv` count, figures and stations counted on the built tree.
3. Stations against the blueprint count, and every station whose text is `to verify` only.
4. Items, models, plates or pages this round was meant to produce, and the count actually produced.
5. Every checker run, with its exit code pasted.
6. `figure_allow.tsv` before and after.
7. Any number in this plan that your tree contradicts, named, with the difference. **This line has caught three of my own errors and it is the most useful line in the report.**
8. Dash count per file touched.

## 4. What was just found, and it changes R2

**Chapters 24, 25 and 26 are not missing. They exist as drafts in `polity/`, outside the served book.** Measured at `e624b49`:

| Draft | Words | Stations | Figures | Tables | Dashes |
|---|---:|---:|---:|---:|---:|
| `polity/25-regulatory-quasi-judicial.html` | 1,785 | 6 | 3 | 1 | 0 |
| `polity/26-elections-rpa.html` | 1,805 | 6 | 3 | 2 | 0 |
| `polity/27-administration-governance.html` | 1,643 | 5 | 3 | 0 | 0 |
| `polity/04-mains-answer.html` | 2,717 | 13 | 2 | 4 | 0 |

They carry the research the station map gives them (part-19, 105 blocks, split 36, 34 and 35), they have figures, and they are clean of dashes. **What they lack is the house station pattern, the anchors the blueprints specify (`s24-*`, `s25-*`, `s26-*`), a link from the contents rail, and an audit.** So R2 is a conversion and an audit, not a writing job, and it is cheaper than this plan first said.

**Chapters 27 and 28 genuinely do not exist in any form.** `04-mains-answer.html` is their only ancestor, and it is a draft in the same way.

## 5. The order, and why it is this order

**R1 before everything**: three new chapters cannot take display numbers 24, 25 and 26 while twenty pages print 24 and above.
**R2 before R3**: the chapters give chapter 27 something to link to.
**R3 before R4**: an instrument that fails a broken sample is worth more than a template nobody can check.
**R4 before R5 and R6**: the facsimile is the hardest item and it is one decision; settle it on a proof sheet, not in five files.
**R5 before R6**: the method teaches the reader how to read the pages R6 builds.
**R7 before R8**: the bank is the ledger the backfill draws from.
**R8 last**: a drill printed before the ledger exists is an invented item.

## 6. What each party owes

| Party | Owes |
|---|---|
| **Implementor** | R1 to R8, one report each, in the eight line form |
| **Researcher** | R-29, R-32, R-33, R-34, R-35, R-36, R-37, and R-25's remaining 496 sentences |
| **Second auditor** | the return audit of plate 1 (landed), then the facsimile audit at R4, then each chapter at R2 |
| **Planner (me)** | verify each round against its acceptance list, correct the record when a count is wrong, keep this index current |

## 7. Do not, in any round

- Do not invent a question, a year, a key, a date or a source.
- Do not print an item from an MPPSC register row that lacks its options. **141 of its 189 rows are in that state.**
- Do not build a facsimile as an image, a canvas, a PDF or an SVG of glyph outlines.
- Do not add an allowance line. The cap is 93 and it falls.
- Do not renumber twice, and do not invent a station id for a chapter that has a blueprint.
- Do not index a page in `read.html` before the page exists.

## 8. Decision: the blueprints go onto the implementor branch, pinned

**Asked by the implementor**: `polity/blueprints/chapters/` lives on the planner branch, so the blueprint rule runs only with `--blueprints DIR` against an extraction, and a gate that needs an external directory silently skips.

**Decision: copy them, deliberately, once, and pin the copy.**

1. Copy **`polity/blueprints/chapters/`** from the planner branch at **`6abada8`** into the same path on the implementor branch. It is **28 chapter blueprint files plus `00-INDEX.md`**, and they are **specification, not content**.
2. Add **`polity/blueprints/SPEC-PIN.md`** with four lines: the source branch, the source commit, the date, and the rule below. Nothing else.
3. **Those files are read only on the implementor branch.** A blueprint change comes from the planner with a commit hash, is copied whole, and the pin is updated in the same commit. An implementor that edits a blueprint to make a check pass has changed the specification to fit the build, which is the one thing this whole arrangement exists to prevent.
4. `check_numbering.py` reads the local directory by default once the pin exists, and **fails when the directory is missing** rather than skipping. A gate that can be absent is not a gate.
5. The report's line 7 gains a fourth item: **the pin, and whether the local blueprints still match the pinned commit**.

**Why not a 28-row TSV of display numbers?** Because it is a second source of truth for the same fact, and the first drift would be invisible. The blueprints already state the display number and the file name together; the copy carries that pair intact.

## 8b. One line added to the report form, after the planner got it wrong

**A pasted exit code comes from the command itself.** No pipe, or `set -o pipefail`, or `${PIPESTATUS[0]}`. A command piped into `tail` reports `tail`. **The planner reported `--stale` as exit 0 for exactly this reason and the implementor was right to correct it.**

**R3's numbered items are in `polity/blueprints/R3-WORK-ORDER.md`**, which governs the round and answers "which four checkers".

## 9. Decisions the planner has already taken, so the rounds do not re-open them

| Decision | Where it is written | What it removes from your round |
|---|---|---|
| The blueprints are copied to your branch, pinned at `6abada8`, and are **read only** | this file, section 8 | the "missing directory" skip, and any argument about which blueprint is current |
| The handwriting face is **Kalam Regular 2.001, OFL 1.1**, self hosted, two script subsets, 131,656 bytes | `polity/research/FONT-DECISION-01.md` | R4's question 1, and R6's Devanagari fallback clause |
| A face URL carries a `{{A}}` token because the CSS is inlined at two depths | same file, section 5 | the silent fallback that looks correct and is not |
| Figures are counted on the **built** tree only | this file, section 2, rule 1 | the `src` token count, which is not a figure count |
| **A plate may not carry fewer facts than the table it replaces**, and every entry carries what it was, who is named, what it produced, the number and why it matters | `PLATE-CONTEXT-STANDARD-01.md` | the thin plate, and the argument about whether a name belongs on the drawing |
| **A scene may be annotated**: the image inside an SVG, six to ten numbered pins, the five slots on each, a dated chain, and a key that repeats every word with no script | `INTERACTIVE-SVG-SPEC-01.md` | the argument about whether an interactive plate is allowed at all, and the hover only tooltip |
| **A reader never leaves the page**: every fact on a plate is also readable as text, every abbreviation expanded at first use, every person introduced before acting, every term glossed in brackets | `SELF-CONTAINMENT-STANDARD-01.md` | cutting an explanation to save words, and any "see the report" |
| **A page is scored on seven flags** (one line answer, trap pair, source block, word band, the State, an item, a figure per four stations), and the book scores **3.73 of 7** | `IMPROVEMENT-ANALYSIS-01.md` | the argument about whether a page is "good enough" without a measurement |
| Chapters 27 and 28 are specified in **`BLUEPRINT-CH27-28-TAIL.md`**, and the display number is one above the file prefix | that file, section 0 | indexing a page under the wrong number |
| The station word band is **350 to 700**, the book's own median being **445** on a heading-exclusive count | `RULINGS-R2-01.md` section 2.4 | chapters measured against a band the served book itself never met |

**A round that finds one of these inconvenient reports it in line 7 and carries on.** It does not decide the opposite in a commit, because a decision changed inside a round is invisible to every later round.

## Rounds added by the omnibus audit, 31 October 2026

| Round | Question it answers | File |
|---|---|---|
| **R11** | are the books actually read, and mapped? | `polity/blueprints/R9-R11-WORK-ORDER.md` |
| **R9** | is the current affairs there to press? | the same file |
| **R10** | is every chapter joined to the subject it belongs to? | the same file |

**The order is R3, R4, R11, R9, R5, R6, R7, R10, R8, and R8 is last because it deletes the images.**
**The evidence base is `polity/audit/GAP-ANALYSIS-03-OMNIBUS.md`: 0 of 32 pages carry a cross reference block, 20 of 47 checked current affairs events are absent, 859 pages of three volumes have never been OCR'd, and two .docx volumes were never opened.**

## R12, chapter 04, added 31 October 2026

| Round | Question it answers | File |
|---|---|---|
| **R12** | can a reader name the purpose of any of the 503 Articles and say what reads it? | `polity/blueprints/CHAPTER-04-ARTICLES.md` |

**Display 04 is the only vacant number, so this chapter costs no renumbering. It closes the 67 Article rows the missing facts register found absent.**

## R8F, the figure floor, added 31 October 2026

| Round | Question it answers | Authority |
|---|---|---|
| **R8F** | can a reader read every label at the size the page actually gives? | `polity/blueprints/RULINGS-R4-01.md` sections 2 to 4 and 6 |

**325 figures below 11.00 at the real 739.0 column, not 71. A 1.5 type scale clears 304 of them, 21 need a hand fix, and 13 hand plates are redrawn or their detail moves into prose. R8F sits after R12 and before R8.**
