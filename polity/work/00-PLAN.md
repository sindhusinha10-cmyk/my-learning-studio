# Plan for the polity course · from 24 October 2026

Written against `00-AUDIT-2026-10-24.md`. The audit says five chapter parts meet the standard and
twenty four do not, that two thirds of the figures fail their own contract, and that the one thing
which made chapter 03 good, a mined corpus, exists for exactly one chapter. The plan fixes
those three facts in that order.

---

## 0. Decisions of 24 October 2026

Four decisions were taken after the validation pass, and they govern everything below.

1. **Chapter 02 becomes the narrative, 03A stays the evidence file.** The two are to be merged, so
   that the same events are not told twice in two voices: the telling in 02, the quotations, numbers
   and citations in 03A, with 02 pointing to it. The object of the merge is being confirmed before
   the restructuring starts.
2. **Superseded material is archived, never deleted.** `polity/archive/` is the shelf, with a table
   in its README naming what each file was superseded by and when.
3. **Preliminary and mains questions move to the end of the course**, in one block after the last
   chapter, instead of sitting inside each chapter's exam section. The per-chapter sections keep
   their technique, their traps and their one-line answers; the question sets themselves migrate.
4. **No word limit.** The 2,500 to 5,500 band is withdrawn, in this file, in `check_chapter.py` and
   in the habit of compressing a chapter to fit. Nothing is shortened to hit a number.

---

## 1. The standard: one contract for every chapter

Chapter 03 is the reference. Everything below is the checklist a chapter must pass before it is
called written. It becomes `tools/check_chapter.py` in pass one, so that the standard is a test and
not a memory.

| # | Rule | Test |
|---|---|---|
| 1 | **Length** no ceiling. A chapter runs as long as its subject needs; the old 2,500 to 5,500 band was withdrawn on 24 October 2026, and the checker counts words without capping them | counted, not capped |
| 2 | **Parts** three where the subject has a record, an argument and a legacy; two where it does not | heading structure |
| 3 | **Figures** at least one per 400 words, minimum six, every one passing `figcheck` | `figcheck` |
| 4 | **Figure kinds** at least four distinct layouts, and no two consecutive figures of the same kind | registry |
| 5 | **Story plate** one per chapter, with why it happened, the outcome and what followed written inside the frame | `data-kind="plate"` |
| 6 | **Card** one revision card with a Hindi gloss line, and inline Hindi glosses on the technical terms | `data-card`, `.hi` |
| 7 | **Madhya Pradesh** MP-1 to MP-8, or an explicit statement that the chapter has no MP angle and why | section |
| 8 | **Current affairs** two windows, 2020 to 2024 and 2024 to today, each item with date, instrument and one line on what it proves | section |
| 9 | **Sourcing** every number with a source or a flag; disagreements printed, not smoothed; a declared-gaps paragraph | scan |
| 10 | **Prose** no dash used as punctuation, no invented scene, dialogue or figure, no adjective standing in for evidence | scan |
| 11 | **One source of truth** the chapter exists once, in `book/src/`, and the site is generated from it | build |
| 12 | **Build** `build_polity`, `build_book`, `check_polity` and `figcheck` all green for that chapter | build |

Two rules are about honesty rather than form. Rule 9 means a chapter may be published with gaps,
declared, and may not be published with guesses, hidden. Rule 10 is the correction the user made
most often and it is the one that most needs a machine behind it.

---

## 2. Pass one, the foundation (before any new chapter)

These four jobs are done once and pay for themselves over twenty four chapters.
**Status on 24 October 2026: P1 and P2 done, P4 done, P3 and P5 outstanding.** `chapter_specs.py`
holds the specs for 03 and 05 and `extract_chapter.py --chapters` lists them;
`check_chapter.py` scores every chapter against the twelve rules; the two orphan pages are in
`polity/archive/`.

**P1 · Generalise the miner.** `extract_chapter.py` holds chapter 03's twelve subtopics as a
literal. Move every chapter's subtopics and anchor patterns into `tools/chapter_specs.py`, one
entry per chapter, and make `--books` report coverage per chapter. Until this is done no chapter
can be researched the way 03 was.

**P2 · Write the contract checker.** `tools/check_chapter.py` implements the twelve rules and
prints a per-chapter scorecard. Add it to the build in report-only mode for two passes, then make
it fail the build.

**P3 · Unify the source of truth.** Every chapter is authored in `polity/book/src/`, with a
one-line stub in `polity/src/` exactly as 01b and 03 already do. This removes the second
convention, makes the book and the site incapable of drifting, and makes rule 11 testable.

**P4 · Clear the structural debt.** Archive `polity/03-elite-document.html` and
`polity/08-fundamental-rights.html` out of the served root; fold `polity/src/01-historical-
background.html` into the book source and delete the duplicate; resolve `00-index` so the build
warning is real again; record in `work/` when the `_old-03` archive may be deleted.

**P5 · Visual verification.** There is no headless browser, so no one has ever looked at a figure
as a reader sees it. Install `resvg-py` into `/tmp/vp` each session and add `tools/plate_sheet.py`
to render a chapter's figures to one PNG contact sheet. Reading it catches collisions that
`figcheck` cannot.

**P6 · Rebuild 01 and 01b to the contract.** They are the two longest chapters and they fail rules
6, 7 and 8. This is a top-up, not a rewrite: an MP block, a card with a Hindi line, a recorded
decision on current affairs for the historical chapters, and three failing figures redrawn.

---

## 3. The queue, in waves

Order is by exam weight and by dependency, not by chapter number. Each wave is researched,
arranged, approved, written, checked and committed as a unit, so that a wave can be stopped without
leaving a half chapter.

| Wave | Chapters | Why here | Depth |
|---|---|---|---|
| **0** | **02 done** | the mainline chapter, rewritten on 24 October 2026 as narrative with 3A as its evidence file | full |
| **1** | 08b, 08c, then 08a topped up | the worst pages in the course, and the highest value: Articles 14 to 30 | 4,500 · 4,000 · 5,600 |
| **2** | **05 done**, then 06, 07 | the Preamble, citizenship, territory: short subjects, each with a live current affairs edge | 3,500 |
| **3** | 09, 10 | directive principles and amendment: the two chapters every Mains answer borrows from | 4,000 |
| **4** | 04 | the mains lab, written last in M2 because it must draw on all of them | 3,500 |
| **5** | 11 to 15 | system of government, the two executives, the two legislatures | 3,500 |
| **6** | 16 to 18 | Supreme Court, High Courts, emergency | 4,000 |
| **7** | 19 to 22 | centre state, inter state, local government, UT and tribal areas | 3,000 |
| **8** | 23 to 27 | the bodies, elections and governance chapters: necessary, less examined | full |

**Twenty four chapters, about fifty five working passes.** A pass here means one of the nine
stages: mine, verdict, record, argument, exam and present, arrangement, write, build, ledger. Two
passes per chapter, plus one shared pass per wave, plus the six foundation jobs.

**Wave 0 is deliberately first.** Chapter 02 is the one chapter where the audit finds an argument
about identity rather than a gap: it narrates the Assembly, and 3A now holds the same record as
evidence. Rewriting 02 as narrative and leaving 3A as the evidence file is the cleanest division
and it also fixes the course's worst structural overlap.

---

## 4. What each pass produces

Same artefacts as chapter 03, in `polity/work/<chapter>/`:

`00-PLAN.md` the thesis and the section table · `01-corpus.md` the mined shelf · `02-shelf-verdict.md`
what each book gives and gets wrong · `03-record.md` Pass A · `04-argument.md` Pass B ·
`05-exam-and-present.md` Pass C · `06-arrangement.md` the section by section build with its fact
register · `07-ledger.md` what was used, what is missing, what was declared.

The gates stay where chapter 03 put them: **the arrangement is approved before prose is written**,
and a finished draft is read before it is built. Chapter 03 is the one chapter where the first gate
was passed over; the plan does not repeat that.

---

## 5. The figure programme

The current repertoire has eleven layouts. That is not enough for twenty four chapters, and the
audit shows what happens when a chapter needs a shape that does not exist: it becomes a panel.

New layouts needed, in the order the waves need them: **case ladder with holding and dissent** (08,
16), **map** for territory and states reorganisation (07, 22), **article tree** with clause counts
(08a, 09), **two column compare** for the president and the governor (12, 14), **money chain** for
the budget (13), **bench composition** for the collegium and the emergency (16, 18), **flow with a
veto** for ordinary, money and constitutional amendment bills (10, 13), and **calendar strip** for
the election cycle (26).

Each new layout is added to `figkit.py` with a demo, so `python3 tools/figkit.py` keeps working as
the sample sheet.

---

## 6. Risks, and what is done about them

| Risk | Effect | Response |
|---|---|---|
| The miner does not know a chapter's subtopics | research returns the wrong passages | P1, and a shelf verdict gate before any prose |
| Current affairs rot | a 2026 chapter cites 2024 as "today" | every chapter's window is refreshed at write time, and the ledger records the date it was closed |
| Figures are never seen | collisions ship | P5 contact sheets, one per chapter, kept in `work/<chapter>/preview` |
| Scope creep in M6 | eighteen months on bodies nobody examines | write five chapters, not fifteen; length is set by the subject |
| Hindi glosses are decorative | the gloss line becomes a list of nouns | the checker requires glosses on technical terms in the body, not only in the card |
| The old pages are silently served | readers find a stale chapter 03 | P4 archives them and a link check runs in the build |

---

## 7. Decisions this plan needs

Each is a real fork, with the cost of the wrong choice stated.

**Q1 · Chapter 02 and 3A.** (a) Rewrite 02 as pure narrative and keep 3A as the evidence file.
(b) Merge 02 into 3A and drop the separate page. (c) Leave both as they are.
*Recommendation: (a).* It preserves a story chapter that a beginner needs and an evidence chapter
that an answer needs, and it removes the repetition.

**Q2 · The old pages.** (a) Archive them out of the served root now, delete after one wave.
(b) Delete now. (c) Leave them served.
*Recommendation: (a).* Nothing is lost, the site stops serving a superseded chapter 03, and the
decision to delete is taken with the wave 0 evidence in hand.

**Q3 · Wave order.** (a) As tabled, exam weight first, 02 then the rights cluster. (b) Strict
chapter order, 02 to 27. (c) Finish M2 entirely before touching M3.
*Recommendation: (a).* The rights cluster is the worst written and the most examined; the order in
the book is preserved anyway, because the waves fill gaps in sequence rather than rewriting it.

**Q4 · Depth in M6.** Answered on 24 October 2026: no compacting, so all five get the full
treatment and the old band is withdrawn. The question is kept for the record.
*The answer: (a), the full treatment for all five.*

---

## 8. What this plan will not do

It will not rewrite twenty four chapters from the plan alone. It will not delete a source PDF, an
old page or a prompt without asking. It will not let a chapter be called finished because the build
passed; it is finished when the contract scorecard says so and the ledger names its gaps.
