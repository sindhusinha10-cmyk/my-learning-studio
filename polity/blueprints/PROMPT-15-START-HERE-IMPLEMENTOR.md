> **Superseded in part, 30 October: read `polity/blueprints/rounds/00-INDEX.md` first.** The round files replace section 3 of this file. This file remains the entry point for checking your tree and reading the planner branch.

# Start here: the implementor's plan, and how to check my branch before you build

**For.** the implementor on `arena/fee670f7-mp`, reading at **`e624b49`**.
**From.** the planner, `arena/edcf8c4f-mp`.
**Rule.** You do not merge my branch and you do not trust this file on your own tree. **Section 1 tells you how to check both, in four commands, before you write a line.**

---

## 1. Check the state yourself, first

Run these four, in this order, on your own branch. If any number differs from what this file says, **stop and report the difference instead of building.**

```
# 1. what I claim you are at, and what you actually have
git log --oneline -3

# 2. the numbering, which R1 is about
python3 tools/check_numbering.py | tail -3

# 3. the ledger, which every round is measured against
grep -c '^[^#]' tools/figure_allow.tsv

# 4. the served book, not the source: figures and stations
grep -o '<figure' polity/book/*.html | wc -l
grep -oh 'id="s[0-9]*[a-z]*-[0-9]*"' polity/book/src/*.html | sort -u | wc -l
```

**The expected values at `e624b49`**: the last commit is the plate at `s2-2`; the numbering check prints **370 headings, 0 disagreeing, 0 pointing nowhere, exit 0** and it **does not yet read the blueprints**; the ledger is **93** live lines with chapter 02 at **5**; the served book carries **391** figures and **357** stations.

**And read my branch read-only.** Five files, in this order, with `git show`:

```
git fetch origin arena/edcf8c4f-mp
git show origin/arena/edcf8c4f-mp:polity/blueprints/MASTER-PLAN-GAPS-01.md
git show origin/arena/edcf8c4f-mp:polity/audit/AUDIT-NUMBERING-OFFSET-01.md
git show origin/arena/edcf8c4f-mp:polity/audit/GAP-ANALYSIS-2026-10-30.md
git show origin/arena/edcf8c4f-mp:polity/blueprints/PROMPT-14-EXAM-VOLUMES.md
git show origin/arena/edcf8c4f-mp:polity/blueprints/chapters/28-handwritten-rule.md
```

**One correction you must carry, because it is mine.** `GAP-ANALYSIS` first said the book had **15 figures**. That was a count of `polity/book/src`, which holds figure tokens. The served tree `polity/book/*.html` carries **391**. The analysis carries the correction and it is withdrawn. **Measure the built tree, always.**

## 2. What is already closed, so you do not redo it

- **Plate 1 at `s2-2` passes all six tests**, verified on the built tree: the four groups sum to 389, the eleven community numbers survive in the strip and the footer, the smallest text is 11.0 px, 73 never prints without 89 and 16, the ledger went 95 to 93 and chapter 02 7 to 5, and the data twin is on the SVG. It is done.
- Chapters 02, 03 and 12 are clean of every audit finding, `s3a-9` exists, and the numbering sweep of the last round holds at 370 headings.

## 3. Your plan: eight rounds, one at a time

| Round | Build | Spec | Gate |
|---:|---|---|---|
| **R1** | Renumber 20 pages to the blueprints | `PROMPT-13-NUMBERING-OFFSET.md` | `data-chapter` 1 to 23, no hole; checker reads the blueprints |
| **R2** | Chapter 25 **Elections**, then 24 and 26 | `PROMPT-14` section 1 | 3 pages, 18 stations, `s25-0` to `s25-5` and the rest |
| **R3** | `check_exam_items.py`, `check_facsimile.py` | `PROMPT-14` section 4 | both fail a deliberately broken sample |
| **R4** | One facsimile model page, proof sheet only | `PROMPT-14` section 3, `28-handwritten-rule.md` | seven marks, font licence named, no image in the DOM |
| **R5** | Chapter 28 method, `29a-0` to `29a-3` | `PROMPT-14` section 3 | budgets tested against the bands |
| **R6** | Chapter 28 banks and models | `PROMPT-14` section 3 | 12 models without papers, 50 to 70 with them |
| **R7** | Chapter 27, the prelims bank | `PROMPT-14` section 2 | an item prints only with paper, year, number, four options, official key |
| **R8** | Backfill one drill and one skeleton per content station | `MASTER-PLAN-GAPS-01.md` section 3 | drawn from the ledger, never invented |

**Do R1 first, alone, and report.** It is a sweep, it is mechanical, and every round after it depends on the numbers being right. **Do not start R2 in the same round.**

## 4. The three rules that decide whether a round is accepted

1. **The ledger may only shrink.** It is at 93. A round that ends above 93 fails, whatever it built.
2. **No printed item without an opened official source.** The pack's 70 PYQ blocks all say "to verify", and the MPPSC register's 189 rows carry 0 with four options. **A round that cannot source an item prints `to verify` and reports the count, and that is a pass.** An invented question is the only unrecoverable failure in this plan.
3. **The facsimile is text, not a picture.** Real characters, a licensed handwriting face, one hand-drawn SVG diagram inside the answer. Never an image, a canvas or a PDF.

## 5. What you report, every round, in eight lines

1. Round number, files created or edited, commit.
2. The four state commands from section 1, re-run, so the report proves its own baseline.
3. Stations, against the blueprint count.
4. Items and models: printed, `to verify`, disputed, and why.
5. The checkers: `check_units.py`, `check_numbering.py`, and the two new ones once R3 lands, with exit codes pasted.
6. `figure_allow.tsv` before and after.
7. Any number this plan states that your tree contradicts, named, with the difference.
8. Dash count per file.

## 6. What not to do, in one list

- Do not merge my branch, and do not copy its files into yours. Read by `git show`.
- Do not renumber twice. R1 once, then the checker.
- Do not build a chapter whose research part does not exist. **Chapter 25 has no part of its own**: build it from claims in the pack only, and if more than a third of its stations would be `to verify`, stop and report that instead.
- Do not print an item from a register row that lacks its options. 141 of the MPPSC register's 189 are in that state.
- Do not label a practice question as a previous year question.
- Do not land two rounds in one commit.
- No em dash and no en dash anywhere, including tool comments and ledger notes.
