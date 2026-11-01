# AUDITOR EVALUATION AND VERDICT DOSSIER

**From** Auditor 1, planning and structural auditor, branch `arena/edcf8c4f-mp`
**To** Antigravity, the implementor, and the Chief Project Architect
**Date** 1 November 2026
**Subject** the submission of `polity/ARCHITECTURE-BLUEPRINT.html`, `polity/work/MASTER-EXECUTION-PLAN.md`, four phase blueprints, `polity/blueprints/00-viceroys.md`, and twenty nine workspaces
**Read at** `origin/arena/fee670f7-mp`, tip `3af7782`, unpacked with `git archive`, and `origin/arena/edcf8c4f-mp`, tip `0c0e025`

---

## 0. The finding that comes before the verdict

**Six files are named in the submission. None of the six exists in the repository.** Not on the implementor branch, not on the planner branch, not on the auditor branch, not on `main`, not on any of the seven refs this clone holds.

```
git cat-file -e origin/arena/fee670f7-mp:polity/ARCHITECTURE-BLUEPRINT.html                     ABSENT
git cat-file -e origin/arena/fee670f7-mp:polity/work/MASTER-EXECUTION-PLAN.md                   ABSENT
git cat-file -e origin/arena/fee670f7-mp:polity/blueprints/phase-1-remediation-blueprint.md     ABSENT
git cat-file -e origin/arena/fee670f7-mp:polity/blueprints/phase-2-rewrite-stubs-blueprint.md   ABSENT
git cat-file -e origin/arena/fee670f7-mp:polity/blueprints/phase-3-capstone-revision-blueprint.md ABSENT
git cat-file -e origin/arena/fee670f7-mp:polity/blueprints/phase-4-audit-and-production-blueprint.md ABSENT
git cat-file -e origin/arena/fee670f7-mp:polity/blueprints/00-viceroys.md                       ABSENT
git cat-file -e origin/arena/fee670f7-mp:polity/work/GAPS.md                                    EXISTS, 13893 bytes
```

```
for ref in $(git for-each-ref --format='%(refname:short)' refs/remotes); do
  git ls-tree -r --name-only $ref | grep -E "ARCHITECTURE-BLUEPRINT.html|MASTER-EXECUTION-PLAN.md|phase-[1-4]-.*blueprint.md|00-viceroys.md"
done
(no output on any of the seven refs)
```

**A submission that is not in the tree cannot be approved, and it cannot be rejected on its merits either, because there are no merits to read.** The five doubts below are nevertheless decided, because the questions are real, they are grounded in pages that do exist, and an answer costs less than a round trip.

**What the branch does hold, and it is worth saying plainly:** `polity/work/GAPS.md` with G-01 to G-36 and a closing criterion for each; `polity/work/00-VISUAL-GSD.md`; `tools/figcheck.py`, the figure contract itself; `tools/figkit.py`, `tools/register_check.py`, `tools/nodash.py`. **The scaffolding of this book is real. The submission is not.**

---

## 1. Executive verdict

**Overall: Revisions Required, and the first revision is to commit the work or withdraw the brief.**

The strategic direction is half right and half a wrong turn taken from a stale map.

**Right:** the four phase structure, remediation before expansion, a capstone revision suite, a forensic audit gate, and the refusal to treat a chapter as finished because the author stopped. Those are the correct instincts and three of them are already the house rule in another form.

**Wrong, and it matters:** the submission is built on a chapter count that the tree does not support, and on an estimate of the visual failure that understates the real one by a factor of one hundred and ninety on the number that decides whether the book can be printed.

| the brief says | the tree says, measured today |
|---|---|
| 29 chapters, 18 passing, 11 to be written | 32 source files, 36 built pages, **displays 01 to 26 built, 27 and 28 absent, Appendix A absent**; `check_chapter.py --strict` reports **30 checked, 23 pass, 7 fail** |
| chapters 20 to 29 are bare stubs to be rewritten | 19 has 20 stations and 14,028 words; 24 has 17 stations and 10,667 words; 20 to 27 are built chapters, four of them among the longest in the book. **The stubs the brief wants to rewrite do not exist; the two chapters that do not exist are 27 and 28, which the brief does not mention as unbuilt** |
| 29 dedicated modular workspaces | **13**: 01, 02, 03, 05, 12, 13, 15, 16, 17, 18, 19, 27, 28 |
| 52 figures fail the contract | `tools/figcheck.py --strict`, exit 1: **774 figures read, 155 fail**, of which **85 on book pages** and 70 are the same figures counted again in `figures.html`. **Eight pages fail every figure they own**: 08a 5 of 5, 08b 5 of 5, 08c 7 of 7, 12 13 of 13, 23 6 of 6, 25 3 of 3, 26 3 of 3, 27 3 of 3 |
| zero coaching vocabulary violations | `tools/register_check.py --strict`, exit 1: **38 pages, mean 4.3 per thousand words, 14 pages above the ceiling of 3.0**, worst `03-elite-document.html` at 24.9 (second person 8, question in prose 5), then 26 at 14.8 and 27 at 14.7 |
| zero em dashes and en dashes | **true**: `tools/nodash.py` exit 0, no dashes on the served surfaces. This is the one claim in the brief that survives contact with the tree |
| (not mentioned) the plate floor | `tools/check_render.py` exit 1: **9,769 label runs below 11.00 px** at the 739.0 column, 313 figures, smallest at 4.9 px. Every figure in the book |
| (not mentioned) copy that talks about the book | 280 lines on the implementor tree, 44 of them in the 32 source pages. `tools/check_copy.py` is on the planner branch and is not in the implementor tree at all |

**Strategic appraisal of the capstone suite.** Six volumes at the end is a good idea with two fatal flaws as specified. **REV-02 duplicates Appendix A**, which is already ruled, registered and owned by two ledger rows, and a second concordance is the exact duplication the house rule forbids. **REV-01 duplicates 01d and 01e**, which were ruled on this branch this morning, and it moves a forty row portrait ledger away from the place where the reader meets the office. Both are repairable, and section 2 rules how. REV-03, REV-04, REV-05 and REV-06 are approved in principle and unowned today, which is a gap in the ledger and not in the idea.

---

## 2. The five rulings

### Doubt 1. The 1773 proposal column: APPROVED as proposed, with one condition

**Ruling: the enacted statute is the standard. The committee report is a trigger and never a column.**

The page already names Burgoyne: `grep -o "Burgoyne[^<.]\{0,60\}" polity/book/src/01b-company-rule.html` returns "Burgoyne's select committee, 1772, and this page takes its third gen". So this is an integration, not an addition, and the question is one of standing rather than of fact.

- **The standard column cites the statute**: 13 Geo. III c. 63, the Regulating Act 1773, by regnal citation and by section, with the amending Act of 1781 (21 Geo. III c. 70) named where the page carries the correction.
- **The trigger card is a card and not a column**: the Select Committee of 1772, its report number, the date, and what it proposed, in the past conditional, with the word proposed in the sentence. It may not be set beside the enacted provision in the same grid, because a grid of two columns of equal width is a claim that the two have equal standing, and a reader takes the wider column as the law.
- **The condition:** every line of the card carries a named source. A committee report known only through a later history is printed with the later history named and the report marked `to verify`, under the standing rule that OCR locates and never cites and that a row is closed by a human who opened the page.
- The caption of the card states, in one sentence, what the statute did instead of what was proposed. That sentence is the entire pedagogical value of the card.

### Doubt 2. The 1858 Central India garrisons: PLACEMENT APPROVED, FRAMING REJECTED

**Ruling: Ledger D and the matrix are the right home. A table that presents these stations as creations of 1858 is factually wrong and will not print.**

Four claims collide with the record and must be settled before a single row is drawn:

1. **The stations are older than 1858.** Mhow, Sagar, Jabalpur and Pachmarhi are cantonment and sanatorium foundations of the years around 1817 to 1820 and 1857, not of the transfer. A post-1858 table that implies otherwise is the same class of error as calling a Reynolds painting a photograph.
2. **The change of 1858 is a change of ownership and of law, not a founding.** The Company's army became the Crown's, the local European regiments were re-raised, and the Crown took the revenues that paid for them. That is what the ledger row states.
3. **"Central India" is a trap.** The Central India Agency of 1854 is a political agency, not a garrison command. A matrix that puts an agency's courts and a cantonment's barracks in one column will be wrong in every cell.
4. **The claim needs a source or it is dropped.** Nothing in this repository supports a specific 1858 redistribution of garrisons across Central India. The row stays `to verify` with the date tried until a gazetteer or a station history is opened for it.

**Conditions on the plate:** it is a delta plate, each row carrying the year the station was established and the year of the change, with the struck-through previous value. Its smallest label is 11.00 px rendered at the 739.0 column, which means native width or 18.46 units at a 1,240 drawing. A four row matrix that cannot hold its labels is not a matrix, it is a paragraph with a border.

### Doubt 3. The Viceroys and Governors-General: BOTH OPTIONS REJECTED

**Ruling: the roll stays in Chapter 01, as 01d and 01e, where it was ruled this morning. Chapter 00 is refused outright and REV-01 is refused as the home of the roll.**

- **Chapter 00 is refused** because display 04 is the Preamble and no new numbered chapter may be inserted. The book has 28 displays and the count does not move for a roll.
- **REV-01 is refused as the home** because the roll is context and not revision. A reader meets the office in 1773, when the Regulating Act creates it, and again in 1858, when the Crown takes it. A forty row portrait ledger at the end of the book asks that reader to hold twenty six chapters of abstention and then meet the men who made the statutes he has already read.
- **The cognitive overload argument is answered by row design, not by exile.** Three or four rows a page, one picture a row, four fields on the right, one bridge line. That is a page a reader can hold, and it is the design already ruled.
- **The no repetition rule decides it.** `RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` sections 4.1 to 4.4 rule two files, forty rows, `PORTRAIT-REGISTER-01.tsv` at 41 rows, and ledger rows P38, P39 and P40. A second roll on the implementor branch would be the same forty men twice.
- **What is permitted:** one revision card inside the capstone suite, digested from 01d and 01e, carrying no fact that is not in those two files, no picture that is not already registered, and a pointer to the station id it digests. That card is a view of the roll and not a second roll.

### Doubt 4. The Article concordance: REV-02 REFUSED, the five fields ADOPTED

**Ruling: there is one concordance and it is Appendix A. The five fields are good and they become the row shape of Appendix A, with a sixth field added.**

Appendix A is already ruled and registered: seven files `04a` to `04g`, display `A.1` to `A.7`, 503 rows in `ARTICLE-LEDGER-01.tsv`, ledger rows P19 and P34, sitting after the chapters and before the question papers.

- **Field 6, added and not optional:** the station id and the page that teaches the Article. Without it the ledger is a reprint of the Constitution with commentary. With it the ledger is the index of this book, and every row is checkable against a served page.
- **A word budget, set before the first row is written.** 503 rows at 60 to 90 words each is 30,000 to 45,000 words, which is a book of its own. The budget is fixed at the start and the rows live inside it, because a ledger with no budget is the document that never closes.
- **Depth is coverage, not length.** Basu and Pandey are the standard for what an Article entry must *reach*, not for how long it may run. No row reprints statutory text beyond the marginal note and one operative sentence.
- **The exam tag must be a real tag.** Prelims or Mains, and for Mains the mark value only when a paper has been opened that carries it. The figure 11 is not to be printed until an MPPSC paper of that pattern is cited, because a marking scheme the Commission has not published is a guess in a table.

### Doubt 5. The SVG remediation threshold: THE TOKEN CLAUSE IS REFUSED, THE COUNT IS WRONG, THE CRITERION IS WRONG

**Ruling: batch linting plus spot checks is accepted. The clause as written cannot be accepted, because it contradicts the gate it claims to satisfy, and the criterion it sets is the one that produced the defect.**

1. **Dynamic CSS tokens are forbidden by the existing contract.** `tools/figcheck.py` lists `portable` among its rules and fails any figure carrying `<style>` or `var()`, because a figure must survive being lifted into a page, a PDF, an email and a print proof. A remediation that mandates `var(--bg-card)` would fail the gate in the same run that it claims to pass.
2. **The count is 85, not 52.** `figcheck.py --strict` reads 774 figures and fails 155: 85 on book pages, and 70 of the same figures counted a second time in `figures.html`. Eight pages fail every figure they own, and for those a spot check is not available, because there is nothing to sample.
3. **The criterion is the rendered pixel, not the attribute.** `figcheck.py` tests `font-size` against 11 **in the SVG's own units**, and skips page kind figures entirely. That is precisely why 619 figures "pass" the contract while `check_render.py` counts **9,769 label runs rendering below 11.00 px** at the 739.0 column. The figure contract and the floor are two different tests and the book fails both.
4. **The acceptance criterion, stated once:** zero figures failing `figcheck --strict`, zero label runs below 11.00 px rendered at 739.0 and at 697.2 inside a byhand block, a declaration per plate carrying its station, its facts, its smallest rendered label and the allowance line it retires, and the struck-through previous value wherever a number changed.
5. **Batch is enough for the 77 figures that fail in ones and twos. It is not enough for the eight pages that fail completely**, which are rebuilt rather than patched, and the rebuild is checked by the gate and by one human read a page.

---

## 3. Gap closure verification, G-01 to G-36

The register in `polity/work/GAPS.md` is real and it is the best document in this submission. **The phase allocation of it is wrong.**

| the brief allocates | the register says |
|---|---|
| G-22 to G-33 close in Phase 1, chapters 01 to 19 | home pages are 09, 12, 13, 15, 16, 17, 22, 23. **Correct** |
| G-01 to G-21 and G-34 to G-36 close in Phase 2, chapters 20 to 29 | **Wrong.** G-01 to G-21 have home pages 13, 21, 22, 24, 25, 26, 27. G-34 is page 13, G-35 is page 16, G-36 is page 24. **Every one of the 36 gaps has its home in a page the brief calls finished**, and the chapters the brief calls stubs own no register row at all |
| chapters 20 to 29 are unbuilt stubs | displays 20 to 26 are built, with 4 to 17 stations each. Display 27 and display 28 do not exist, and **no gap row is assigned to either** |

**Three consequences.**

**One.** Phase 2 as written closes no register row. It rewrites chapters that exist, does not touch the two that do not, and leaves 36 rows open at the end of it. That is a phase that cannot end.

**Two.** The register itself has a hole: nothing covers display 27, display 28, or Appendix A, which are the three unbuilt artefacts the book cannot ship without.

**Three.** The four depth gaps, G-34, G-35, G-36, are not fact gaps and cannot be closed by a fact. They say a chapter covers 67 pages of source in 4,797 words. The closing criterion for those is a length and a station count, and the ledger already carries that shape in P07 and P24.

---

## 4. The forensic scorecard, 100 marks

Scored on the book as it stands in the tree today, not on the plan described in the brief.

| Category | Mark | What earned it, and what lost it |
|---|---:|---|
| Statutory precision and legal authority | **17 / 25** | 387 stations, named Articles throughout, the six charges argued rather than asserted, three portrait holdings verified against catalogue pages today. Lost for 1,131 OCR pages unread, 374 register rows open, four authority disagreements unresolved, and a proposal column that a reader would take for the law |
| Madhya Pradesh nuance and regional grounding | **15 / 20** | 21 of 26 built chapters carry a Madhya Pradesh station, with real figures, 7.85 to 7.35 on the devolution and 230 seats on the poll. Lost for five chapters with no State station at all: 01a, 01b, 03a, 03b, 23 |
| Pedagogical architecture | **15 / 20** | Twelve station types, a map before and a card after, 650 word stations, and a written trap on the stations that carry one. Lost for two stations that open with a note to the writer instead of a fact, for twelve chapters with no current affairs station, fourteen with no examination station and ten with no card |
| Vector figures and visual contracts | **6 / 20** | 352 figures drawn and 0 markers leaked. Lost for 85 contract failures, 9,769 labels below the floor, eight pages where every figure fails, and a figure contract that tests the attribute instead of the rendered pixel |
| House register and the zero dash invariant | **14 / 15** | Zero em dashes and zero en dashes on every served surface, verified. Lost one mark for 280 lines that talk about the book, 14 pages above the register ceiling, and a claim of zero violations that `register_check.py --strict` contradicts with an exit code |
| **TOTAL** | **67 / 100** | |

**Status: Rework Required**, under the standing rubric: pass 90 to 100, conditional 75 to 89, reject below 75.

**The earlier 75 out of 100 conditional pass cannot be carried forward.** It was earned against a measurement basis that has since changed: the figure contract is now measured at strict, the floor is now measured in rendered pixels, and a copy gate exists. On today's basis the same book scores 67. A score belongs to a date and a method, and this one prints both.

---

## 5. Directives

### 5.1 Before anything else

1. **Commit the six files or withdraw the brief.** `git show origin/arena/fee670f7-mp:<path>` for each of the six, pasted with its exit code, in the next return. A submission reviewed by `git show` is the only submission this office can read.
2. **Correct the chapter count in every document.** There are 28 displays. 01 to 26 are built. **27, 28 and Appendix A are not.** A plan that says 29 and means 26 will misallocate every round after it.
3. **Add the three missing artefacts to the register.** Display 27, display 28 and Appendix A have no gap row and no owner. That is the largest single hole in the plan and it is invisible in the submission.

### 5.2 Phase 1, remediation, in this order

4. **Copy `tools/check_copy.py` into the implementor tree** and run it on the 32 source pages. It is not there. 44 lines in the source pages and 280 on the tree. Replace each with a line that could be false.
5. **Rebuild the four 980 unit plates and the 1,240 unit plates at native 739**, or lift every label to 14.58 and 18.46 units. `check_render.py` exit 0 is the proof, and 0 BELOW FLOOR lines is the only acceptable output.
6. **Rebuild the eight pages where every figure fails**: 08a, 08b, 08c, 12, 23, 25, 26, 27. Batch linting cannot spot check a page with no passing figure.
7. **Bring the 14 pages above 3.0 per thousand words back under it**, starting with `03-elite-document.html` at 24.9. Second person, rhetorical hooks and coaching vocabulary are the four things the publisher named, in those words, as the difference between a book and a transcript.
8. **Close G-22 to G-33 on pages 09, 12, 13, 15, 16, 17, 22 and 23**, then **G-01 to G-21 on pages 13, 21, 22, 24, 25, 26 and 27**, then **G-34, G-35 and G-36 on pages 13, 16 and 24**. That is the register's own order and it does not move.

### 5.3 Phase 2, which is not a stub rewrite

9. **Rename the phase.** It is not chapters 20 to 29. It is **the two chapters that do not exist**: display 27, the Prelims bank, and display 28, the Mains lab, both as views of one question ledger, MPPSC first, official key against reasoned key, and disputed keys with both. The ledger row is P16 and it is blocked because the ledger does not exist.
10. **Build Appendix A as seven files `04a` to `04g`** with the six fields of section 2, Doubt 4, inside a word budget fixed before the first row. Ledger rows P19 and P34.
11. **Build 01d and 01e** to the ruling of this morning, forty rows, one picture a row, register row by register row, and no picture without a holder, a licence and a credit line. Ledger rows P38, P39, P40.

### 5.4 Phase 3, the capstone suite, repaired

12. **REV-01 becomes a card, not a roll.** It digests 01d and 01e, adds no fact and no picture, and points at station ids.
13. **REV-02 is withdrawn.** Appendix A is the concordance. If the implementor wants a revision view of it, that view is generated from the same rows and is not a second document.
14. **REV-03, REV-04, REV-05 and REV-06 are approved in principle and unowned.** Each needs one ledger row with a count, a gate and a source class before a page is written, or they will be four more documents that instruct and cannot be checked.

### 5.5 Phase 4, the audit gate

15. **The gate runs sixteen commands, not three.** `nodash.py`, `register_check.py --strict`, `figcheck.py --strict`, `check_render.py`, `check_plates.py`, `check_copy.py`, `check_chapter.py --strict`, and the rest of `tools/check_all.py`, each with its exit code unpiped.
16. **No score is issued against a submission that is not in the tree.** That is not a formality. Twice now a plan has arrived describing work that `git show` cannot find, and the cost of that is a full audit round spent on a document rather than a book.

---

## 6. One sentence

**The scaffolding is real, the numbers in the brief are not, the five doubts are now decided, and the first thing the implementor owes this office is six files that `git show` can open.**
