# R6 · chapter 28's banks, and the handwritten models

**Read also.** `00-INDEX.md` sections 2 and 3, `R4-facsimile.md` (the settled template), `polity/blueprints/chapters/28-handwritten-rule.md`.
**Depends on.** R4 and R5. **Blocks.** R8's mains half.

---

## 1. What exists

**Nothing.** No bank, no model, no facsimile page. `polity/04-mains-answer.html` has one "model" station which is a layout sketch, not an answer.

## 2. What to change

**Four pages and five stations.**

| File | Display | Station | What it carries |
|---|---:|---|---|
| `29b-mains-upsc-bank.html` | 28 | `29b-0` | every UPSC GS-II polity question, by chapter cluster, verbatim, with year, paper and marks, a 3 to 5 line demand decode, and a skeleton with part word counts |
| `29c-mains-models.html` | 28 | `29c-0` | the models, as facsimile pages |
| | | `29c-1` | one model page, full size, teaching how to read it |
| `29d-mains-mppsc.html` | 28 | `29d-0` | the State's questions on the same grid, Hindi models for at least half the priority set |
| `29e-mains-ledger.html` | 28 | `29e-0` | which themes repeat, counted from the ledger, and the 90 day protocol |

### 2.1 How many models, and the honest branching

- **If R-36 has landed** (official UPSC and MPPSC mains papers with year, paper and marks): **50 to 70** UPSC facsimile pages at 150 and 250 words, and the MPPSC set.
- **If it has not**: **12** facsimile pages, each from a question **the book itself poses** at the end of a served chapter, and every spine carries the words **"practice question, not a previous year question"**. **Twelve, not fifty**, because an invented question labelled as a PYQ is the one unrecoverable failure in this plan.

### 2.2 What each facsimile page carries

Everything settled in R4, plus: the spine's year, service, paper and marks; the seven marks; one diagram in a 10 mark answer and two in a 15; the corner word count and minutes; two or three struck words; and an HTML data twin with `data-question`, `data-marks`, `data-words`, `data-source`.

**The diagram is drawn in the body at the point where the argument turns.** A model whose diagram sits at the top as decoration is a failure.

### 2.3 The MPPSC half

Devanagari in the same facsimile. **The face is settled and it covers Devanagari**: Kalam Regular, 94 of the 128 U+0900 to U+097F codepoints, including every letter, matra, anusvara, visarga, nukta, virama, danda, double danda, OM and all ten digits, plus U+20B9. `polity/research/FONT-DECISION-01.md` section 2 lists the 34 absent codepoints so no page meets one. **The fallback clause therefore does not fire**, and the report says so. **Still test it**: print one Hindi model page and read every conjunct, because a font that has a matra is not a font that shapes it correctly.

## 3. Research needed

**R-36** (both banks, verbatim, with year and marks) and **R-37** (the budgets, already used in R5). **Without R-36 the round runs on 12 practice models and says so.**

## 4. Implementation

1. The ledger first: `polity/work/exam/question-ledger.csv` gains the mains rows, ids `M-U-YYYY-NNN` and `M-M-YYYY-NNN`, with status.
2. Pages next, models last, because the models are the expensive item and the ledger proves which questions are real.
3. `check_facsimile.py` and `check_exam_items.py` both wired and passing.

## 5. SVG and images

**One hand-drawn diagram inside every model, two in a 15 mark answer.** No generated image, no stock photograph, no bitmap paper. **No figure enters `figure_allow.tsv` for a facsimile**: an SVG inside a facsimile block is not a plate and must not be counted as one. If `check_units.py` treats it as a figure, **the checker is wrong and gets a rule, not the book an allowance line.**

## 6. Acceptance

1. The five stations, the four pages, and the ledger rows.
2. Every model passes `check_facsimile.py`, and its word total is inside the band.
3. No model labelled a PYQ unless the ledger row names the paper and the question number.
4. The Hindi set: at least half the priority questions, and the face tested on Devanagari.
5. `check_numbering.py` exit 0, ledger 93 or lower.

## 7. Report

The eight lines, plus: models built and their marks, the word total of each against its band, the diagram count per model, the Devanagari coverage read off the page and not off this file, and the R-36 status.
