# Implementor pack: every round, in full, in one place

**Planner, 30 October 2026. This is the file a chat prompt points at.**
**Planner branch `arena/edcf8c4f-mp`. Implementor baseline `arena/fee670f7-mp` at `53d576e`. Auditor 2 `arena/861081c9-mp` at `e544e65`.**
**Take the planner commit from `git log -1 -- polity/blueprints/IMPLEMENTOR-PACK.md` rather than from this line**, because a hash written inside a file is stale the moment the file changes, which has already happened once here.

**Read `polity/blueprints/LIVE-INDEX.md` first: it names the thirteen documents that instruct. Everything else records.**

**Questions go in `polity/audit/QUESTIONS-<ROUND>-01.md` on your branch after the commit, per `polity/blueprints/QUESTION-PROTOCOL-01.md`. Plates and SVGs may be made by planner or implementor, per `polity/blueprints/IMAGE-AND-SVG-POLICY-01.md`. The R3 build sheet is `polity/blueprints/R3-IMPLEMENTATION-01.md`.**

**The final sequence, the definition of done and the four publisher decisions are in `polity/blueprints/MASTER-PLAN-COMPLETION-01.md`. This file carries the detail of each round; that file carries the order and the press gates.**

**How to use this file.** Section 1 is the one screen a chat prompt carries. Sections 2 to 10 are one round each, and each says the same seven things: **the files to change, the stations, the figures and SVG, the images, the research it needs, the acceptance, and the report.** Section 11 is the standing rules that no round repeats. Section 12 is the address list, so nothing has to be guessed. **Section 13 is Auditor 2's sixteen decisions, each mapped to the round that carries it**, so no implementor has to read a second packet to know what was accepted. **Sections 14, 15 and 16 are the three rounds added by the omnibus audit: R11 the shelf deep read, R9 current affairs, R10 cross links. Section 17 is chapter 04, the article by article chapter, which takes the one vacant display number.**

**One rule about the whole pack.** If a chat message and this file disagree, **this file wins**. If this file and a ruling disagree, **the ruling wins and this file is corrected in the same commit**.

---

## 1. The one screen

```
READ THIS FILE FIRST, THEN YOUR ROUND:
  polity/blueprints/IMPLEMENTOR-PACK.md        (this file)

  repo    sindhusinha10-cmyk/mp
  planner branch  arena/edcf8c4f-mp   commit bff087e
  your branch     arena/fee670f7-mp   baseline 53d576e
  auditor branch  arena/861081c9-mp   commit e544e65

READ THE PLANNER BRANCH, NEVER MERGE IT:
  git fetch origin arena/edcf8c4f-mp
  git show bff087e:polity/blueprints/IMPLEMENTOR-PACK.md

YOUR ROUND IS R3. Its numbered items are in
  polity/blueprints/R3-WORK-ORDER.md
and this file's section 5 summarises them.

ORDER OF WORK: one round, one commit, one report.
Do not start the next round in the same commit.
```

---

## 2. What the book is, in numbers, so no round starts blind

Measured by the planner at implementor `53d576e` on a clean archive.

| | |
|---|---:|
| Served pages | **32** |
| Display chapters built | **26 of 28** |
| Missing display chapters | **27 the prelims bank, 28 the mains lab** |
| Stations | **387** |
| Station words, median | **445** |
| Largest station | **7,366**, `p3-s6`, display 1.19 |
| Figures on built pages | **392** |
| Figures below 11 rendered px, at the page's column | **325** |
| Scene images on served pages | **7** |
| Image files on disk | **76** |
| Allowance ledger lines, cap | **93, may only shrink** |
| Facts marked `to verify` | **105** |
| Keyed preliminary items | **6** |
| Distinct abbreviations, expanded | **120, of which 12** |
| Interactive elements | **0** |

---

## 3. The rounds, and which one is open

| Round | What it is | State |
|---|---|---|
| **R1** | numbering: 20 pages to display 1 to 23, no hole | **done** |
| **R2** | chapters 24, 25, 26 converted and served | **done** |
| **R3** | **the instruments and the truth gates** | **OPEN, this round** |
| R4 | the handwritten facsimile proof, one page | next |
| **R11** | **the shelf deep read: OCR, the coverage map, the four disagreements** | after R4, research only |
| **R9** | **current affairs 2020 to press: the register and the dated paragraph** | after R11 |
| R5 | chapter 28's method half, `29a-0` to `29a-3` | after R9 |
| R6 | chapter 28's banks and 12 facsimile models | after R5 |
| R7 | chapter 27, the prelims bank, nine stations | after R6 |
| **R10** | **cross links: three to five per chapter, with a reason sentence** | after R7 and R9 |
| **R12** | **chapter 04, the article by article chapter: 503 entries, the dot map, three ledgers** | after R10, before R8 |
| R8 | backfill, plates, scenes, the 71 rewrites, and the image deletion | last |

**Why R9 and R10 sit before R8:** R8 rewrites plates. A plate rewritten before a link block or a dated paragraph lands must be rewritten twice, and R8's report would then be false.

---

## 4. The five documents that decide the writing

**No round may set a rule of its own where one of these already rules.** Each is in `polity/blueprints/` unless stated.

| Document | What it decides | The line to remember |
|---|---|---|
| **`SELF-CONTAINMENT-STANDARD-01.md`** | the reader never leaves the page | every fact on a plate is also readable as text, inside the same figure |
| **`PLATE-CONTEXT-STANDARD-01.md`** | what a plate carries | a plate may not carry fewer facts than the table it replaced |
| **`INTERACTIVE-SVG-SPEC-01.md`** | scenes and interaction | the static plate is the artefact, the panel repeats it |
| **`FONT-DECISION-01.md`** (in `polity/research/`) | the handwriting face | Kalam 2.001, OFL 1.1, `{{A}}` prefix per build |
| **`BLUEPRINT-CH27-28-TAIL.md`** | chapters 27 and 28 | display 27 lives in `28a` to `28e` files, display 28 in `29a` to `29e` |

---

## 5. R3, the open round

**Full item list: `polity/blueprints/R3-WORK-ORDER.md`. Ten items. This is the summary, and the file governs.**

| Item | What | Files | Acceptance |
|---|---|---|---|
| **0.1 to 0.4** | the four standing gates reported | `tools/check_plates.py`, `check_units.py`, `check_chapter.py`, `check_keys.py` | each exit code read from the process, not from a pipe; the 14 plate promises resolved one of three ways and recorded; only the "no base within a sentence" unit rows fixed; `check_chapter` wired as a printed table; `check_keys` reported as **0 keyed answers checked** |
| **3.1** | the elite document rows | `tools/build_book.py` line **131**, `tools/build_polity.py` line **152**, `tools/chapter_data_c.py` line **197**, `tools/make_prompts.py` line **54** | display **28 is the Mains Lab**, the elite document is display **03**; and `check_numbering.py` gains **a `planned` row may not hold a display number another chapter owns** |
| **3.2** | the two remaining markers | `polity/book/src/01a-trading-company.html` line 275 `<!--PLATE:Plassey-->`, `01b-company-rule.html` line 14 `<!--PLATE:Buxar 1764-->` | each expanded to a `FIG:` or a `SCENE:`, or deleted with a reason; **no allowance line added, cap 93** |
| **4.1** | the render gate | `tools/check_render.py`, new | computed floor, `font size x 980 / viewBox width`, fails under **11.00**, prints page, slug, label, size. **The 71 rewrites do not happen this round** |
| **4.2** | printed figure numbers | `tools/check_render.py` or beside it, plus `01c` | fails on a hole, a duplicate or an unnumbered figure; **the 14 holes on 01c closed**: 79, 87 to 98, 105 |
| **5** | the ledger to slugs | `tools/figure_allow.tsv`, `tools/figures_all.py` | keys become `(page, figure slug, problem)`, **93 lines before and after**, row diff in the report |
| **6** | the annotation gate | `tools/check_annot.py`, new, proven on the prototype | six fields a pin, unique ids, key covers all, source or `to verify`, floor `11 x canvas / 980`, no script in the SVG, **and a run with every script stripped still carrying every label and key row** |
| **7** | plate context strict | `tools/check_plate_context.py` | `--strict` for **new plates only**; the 226 undeclared stay counted, not failing |
| **8** | the status file | `tools/book_status.py`, new, writing `polity/audit/GENERATED-STATUS-01.md` | per chapter: pages, stations, words, median, figures, below floor, plates declared, scene tokens, `to verify`, and **the commit measured** |
| **9** | self containment | `tools/check_selfcontained.py`, new | every abbreviation expanded at first use, no bare reference as a whole sentence, every SVG figure with a caption of 15 words and a text key, cross references restated. **Starting number 120 used, 12 expanded** |
| **10** | the image ledger gate | new gate beside `check_markers.py` | every file in `polity/assets/img` has a status row; every `<img src>` and `SCENE:` id resolves **from that page's own directory** |

**R3 does not do:** any new plate or allowance line, any annotation of a served scene, any chapter edit beyond the two markers, chapter 01's surgery, chapters 27 and 28, and any rewrite of the 71 figures below the floor. **The checker lands this round; the rewrites are R8.**

**The 57 images, settled:** rows change to `retired, deletion scheduled: end of R8`, the 10 held become `held: R8, <station>`, a count reconciliation is filed, and **no file moves**. Deletion is one commit at the end of R8 behind three gates (`RULINGS-R3-03.md`).

---

## 6. R4, the facsimile proof

**Instruction: `polity/blueprints/rounds/R4-facsimile.md`. One page, not a chapter.**

| What | Detail |
|---|---|
| **File** | `polity/work/exam/facsimile-proof.html`, **not in the served book** |
| **Content** | a real question from chapter 01's served mains stations, answered at its own word budget **from facts the page already carries** |
| **Page numbers** | cream `#fbf8f1`, rules every **26 px** at 1 px `#d9e2ea`, margin at **64 px** `#e0a0a0`, handwriting **16 to 19 px** on **26 px** leading, ink `#1c2b4a` |
| **Font** | **Kalam 2.001**, `polity/assets/fonts/`, `{{A}}` prefix, `tools/check_fonts.py` green |
| **Diagram** | one, drawn in the body **where the argument turns**, wobbly, labels in the face |
| **Figure count** | **a model page's diagram is not a figure** for the ledger, and the report says how many it carries |
| **Images** | **none.** A printed scene may not sit inside a handwritten page |
| **Five questions to answer** | which face and licence and size; does it survive 360 px; is it selectable text; does the diagram sit at the turn; do the seven marks read in under a minute |
| **Research** | none for the template |
| **Report** | the five answers, the byte cost, the render at 1200, 768, 360, and the seven marks with a numbered overlay or side panel |

---

## 7. R5, chapter 28's method half

**Instruction: `polity/blueprints/rounds/R5-mains-method.md`. Four stations in one page, `29a-mains-method.html`, display 28.**

| Station | Carrier | What it carries |
|---|---|---|
| `29a-0` | matrix | the directive words for both services, each with what it demands |
| `29a-1` | flow, one decision | opening kinds, body machines, conclusion kinds, one worked example each; the errors station migrates here |
| `29a-2` | matrix | marks to words to minutes, **the parts of every skeleton summing visibly to the total** |
| `29a-3` | tiles | the seven marks, in order, each pointing to where it sits on a model page |

**Migration, not deletion:** old ids `question` and `decode` to `29a-0`; `architecture`, `page` and `mistakes` to `29a-1`; `short` and `bold` to `29a-2`. **The report carries the old to new table and a word count per station.**
**Figures:** two, both figkit layouts inside `figures_all.py`. **Allowance: two lines out, zero in.**
**Images:** none.
**Research:** **R-37**, the marks to words table for both services. Until it lands, `29a-2` prints the book's own bands (10 marks 200 words, 15 marks 250, one diagram) and marks the notification line `to verify` with the date. **Do not print an MPPSC pattern from memory.**
**Also:** `polity/04-mains-answer.html` becomes a redirect stub in the house style, and `read.html` gains the page only after it builds.

---

## 8. R6, chapter 28's banks and models

**Instruction: `polity/blueprints/rounds/R6-mains-banks-and-models.md` and `BLUEPRINT-CH27-28-TAIL.md` Part B.**

| File | Station | Carries |
|---|---|---|
| `29b-mains-upsc-bank.html` | `29b-0` | every UPSC GS-II polity question, by cluster, verbatim, with year, paper, marks, a demand decode and a skeleton with part word counts |
| `29c-mains-models.html` | `29c-0` | the facsimile models |
| | `29c-1` | one model full size, teaching how to read it |
| `29d-mains-mppsc.html` | `29d-0` | the State's questions on the same grid, Hindi models for at least half the priority set |
| `29e-mains-ledger.html` | `29e-0` | what repeats, counted, and the 90 day protocol |

**How many models.** **12 now**, each on a question the book itself poses, and **every spine carries "practice question, not a previous year question"**. **50 to 70 only after R-36 lands.** Twelve, not fifty, because a labelled invented question is the one unrecoverable failure.
**Figures:** every facsimile page carries its own hand drawn diagram in the body. **The two stations' plates are three at most, allowance zero in.**
**Images:** none inside a facsimile.
**Research:** **R-36** both banks; **R-37** the budgets.
**Hindi:** Kalam covers Devanagari, **94 of 128 codepoints**; the fallback clause does not fire; **still print one Hindi page and read every conjunct.**

---

## 9. R7, chapter 27 the prelims bank

**Instruction: `polity/blueprints/rounds/R7-prelims-bank.md` and `BLUEPRINT-CH27-28-TAIL.md` Part A.**

**Five files, display 27:** `28a-prelims-how-and-method`, `28b-prelims-upsc`, `28c-prelims-mppsc`, `28d-prelims-mocks`, `28e-prelims-ledger`. **Nine stations:** `28a-0`, `28a-1`, `28b-0`, `28b-1`, `28c-0`, `28c-1`, `28d-0`, `28e-0`, `28e-1`.

| Station | Buildable today |
|---|---|
| `28a-0` how to use the bank | yes |
| `28a-1` method, elimination, negative marking, time | yes |
| `28b-1` how a solution is written, the four lines | yes |
| `28e-0` the ledger | yes |
| `28e-1` disputed keys, including the one known wrong key | yes |
| `28b-0`, `28c-0`, `28c-1`, `28d-0` | **only with items that carry year, paper, number, four options and an opened key** |

**The stock, and it is the number the chapter must print:** 189 MPPSC questions over 30 years, 183 with a compiled key, 6 with none, **0 with four options printed, 1 known wrong key**. **Buildable item cards today: zero.** The chapter is built to say so.
**Standing default until the publisher says otherwise:** UPSC 2016 to 2025, MPPSC 2018 to 2025, other commissions only where four options and an official key are opened.
**Figures:** three, `flow` for the decision at an unknown question, `matrix` for 30 years shaded by whether the options are known, `tiles` for the four line solution. **Allowance zero in.**
**Images:** none.
**Research:** **R-34** UPSC papers, **R-35** MPPSC and other commissions.

---

## 10. R8, backfill, plates, scenes, and the deletion

**Instruction: `polity/blueprints/rounds/R8-backfill.md`, with `IMPROVEMENT-ANALYSIS-01.md` as the page list.**

**The order inside the round:**

1. **The pattern backfill**, one drill and one skeleton per content station, **ceiling two items and 120 words**. Chapter 01 last.
2. **The seven flags**, per page, from `IMPROVEMENT-ANALYSIS-01.md` section 2, which names the first fix for every page. **Cheapest win: `10-amendment-basic-structure`, 2,831 words, 11 stations, no pattern.**
3. **The names into plates**, per `PLATE-CONTEXT-STANDARD-01.md`, cheapest first, **the twelve organisations page is the worked example**.
4. **The scenes**, per `INTERACTIVE-SVG-SPEC-01.md`, **seven served, then the held ones**, six to eight pins, `PINS` in `figures_all.py`, both outputs from one table.
5. **The figure floor is R8F, a round of its own and not this step**: 325 figures below 11.00 measured at the column of 739.0, of which **304 clear by a 1.5 type scale at the plate layer**, 21 need a hand fix, and 13 hand plates must be redrawn or their detail moved into prose.
6. **Chapter 01's surgery** (`WB-D03`): split inside the three files, **renumber ids in document order**, `p3-s6` first, legacy anchors retired, **and the picture register carried**.
7. **The deletion commit**, last, behind three gates.

**Not in R8:** anything from R4, R5, R6 or R7, and any new allowance line.

---

## 11. The standing rules no round repeats

**These bind in every round and every report, and a violation fails the round whatever else it does.**

1. **Zero em dashes and zero en dashes**, checked bytewise on every file written.
2. **No fact without an opened source, and `to verify` with the date is a pass**, not a failure. **Nothing enters a page from a caption.**
3. **The allowance ledger, 93 lines, may only shrink.** A round that adds a line fails.
4. **Eleven rendered px at a 980 display** is the floor, computed and never eyeballed.
5. **A plate may not carry fewer facts than the table it replaced**, and every plate's facts are also readable as text inside the same figure.
6. **Every abbreviation expanded at first use, every person introduced before acting, every place placed, every term glossed in brackets.**
7. **A station is its `h2` element's id and nothing else.** Chapter 01's headings are `p1-s*`, `p2-s*`, `p3-s*`, and `s1-*` are legacy anchors inside 36 of them.
8. **A station above 650 words splits before it takes another fact**, and the report says what was removed to fit.
9. **Every number in a report carries the command that produced it**, and **an exit code comes from the process, never from a pipe**.
10. **One round, one commit, one report.** Never two rounds in one commit.
11. **No third party coaching or YouTube attribution, no Wikipedia as a source.**
12. **Question paper material goes last.** Chapters 27 and 28 are the tail.
13. **Mains answers look handwritten with handmade diagrams, and the text stays text.**
14. **Every chapter carries the State's own case**, named and dated.
15. **The implementor may not write its own research blocks.** Proposals only, `STATUS: proposed`.

---

## 12. The address list

**Every path below is on the planner branch at `bff087e` unless it says otherwise.**

| What | Path |
|---|---|
| this file | `polity/blueprints/IMPLEMENTOR-PACK.md` |
| the round index, the six rules and the eight line report | `polity/blueprints/rounds/00-INDEX.md` |
| R3 in full, ten items | `polity/blueprints/R3-WORK-ORDER.md` |
| R1 to R8, one file each | `polity/blueprints/rounds/R1-numbering.md` to `R8-backfill.md` |
| the five writing standards | `SELF-CONTAINMENT-STANDARD-01.md`, `PLATE-CONTEXT-STANDARD-01.md`, `INTERACTIVE-SVG-SPEC-01.md`, `FONT-DECISION-01.md`, `BLUEPRINT-CH27-28-TAIL.md` |
| the whole book gaps, measured | `polity/audit/GAP-ANALYSIS-02-FULL.md` |
| every page's score and first fix | `polity/blueprints/IMPROVEMENT-ANALYSIS-01.md` |
| the rulings, newest first | `RULINGS-R3-03.md`, `RULINGS-R3-02.md`, `RULINGS-R3-01.md`, `RULINGS-R2-01.md`, `RULINGS-CH02-PLATE1-01.md` |
| chapter 02's ruling set, for the plate programme | `RULINGS-CH02-PLATE1-01.md` |
| Auditor 2's packet and my review | `polity/audit/WHOLE-BOOK-BLUEPRINT-01/` and `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md` |
| the prompts index | `polity/blueprints/PROMPTS.md` |
| the chapter blueprints, 28 files, **read only** | `polity/blueprints/chapters/`, pinned at `6abada8` |
| the working prototype for scenes | `polity/audit/prototypes/build_scene_annot.py` and `scene-nandakumar.html` |
| the worked plate with context | `polity/audit/prototypes/build_page_lag2.py` and `page-lag-2.svg` |
| on **your** branch: the images ledger | `polity/audit/REPORT-IMAGES-01.md` |
| on **your** branch: your own R3 reports | `polity/audit/REPORT-R3-01.md` to `REPORT-R3-04.md` |

---

## 13. Auditor 2's sixteen decisions, and where each one lands here

**Source.** `polity/audit/WHOLE-BOOK-BLUEPRINT-01/` at `arena/861081c9-mp` commit **`e544e657f99f6b4ada33c3e8205f19c62139af95`**, the amended packet, transcribed from my review at `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md`.

**Why this section exists.** The pack carried the rounds and the rulings, and it did **not** carry the sixteen accepted amendments as a list. An implementor reading only the pack could not have told whether the State case class, the 650 rule or the slug identity were binding. **They are, and this is the list.**

**Every row is accepted. Eleven were amended, three deferred with a rule that binds now, two accepted clean.**

| Decision | What was decided | Where it lands in this pack |
|---|---|---|
| **WB-D01** station classes | seven classes accepted, **plus a `State case` class at 250 to 500 words**, and **a station above 650 words splits before it takes another fact** | standing rule **8** in section 11; the word bands in `rounds/R2-three-drafts.md` and every round's acceptance |
| **WB-D02** prose bands | per class; core stays **350 to 700**; 45 word sentence cap; **reading time may rise where it explains, never for repetition** | standing rules 5, 6 and 8; `SELF-CONTAINMENT-STANDARD-01.md` |
| **WB-D03** chapter 01 surgery | **split inside the three files, no recut; renumber ids in document order; `p3-s6` first; both identities printed; the picture register carried** | **R8 step 6**, section 10 |
| **WB-D04** figure identity | **station plus figure slug**, generator recorded, **ordinal a report field only** | **R3 item 5**, section 5 |
| **WB-D05** canonical counters | `tools/station_words.py` counts stations, `tools/check_render.py` counts rendered pixels, `tools/book_status.py` writes the status file | **R3 items 4.1 and 8**, section 5 |
| **WB-D06** image register | **`polity/audit/REPORT-IMAGES-01.md` is the register**, not a new folder; four statuses `served`, `held: <round>, <station>`, `retired`, `deleted`; sha256 per file | **R3 item 10**, and the 57 image ruling, section 5 |
| **WB-D07** image generation | **deferred to the publisher**, and three rules bind now: no scene without an opened source and a register row, **no fact whose only home is a picture**, no scene for a station with no sourced fact | section 11 rule 2; **R8 step 4** |
| **WB-D08** prelims scope | **deferred, standing default UPSC 2016 to 2025 and MPPSC 2018 to 2025**, other commissions only with four options and an official key | **R7**, section 9 |
| **WB-D09** prelims file names | display **27** lives in `28a` to `28e`, stations `28a-*` to `28e-*`, **the display number comes from the blueprint and nowhere else** | **R7**, section 9; standing rule 7 is the identity form of it |
| **WB-D10** mains scope | **12 practice models now**, each labelled **"practice question, not a previous year question"**; **50 to 70 only after R-36**; Hindi at least half the priority set | **R6**, section 8 |
| **WB-D11** mains file names | display **28** lives in `29a` to `29e` | **R5** and **R6**, sections 7 and 8 |
| **WB-D12** facsimile method | the settled page numbers, **Kalam 2.001 with `check_fonts.py`**, the answer is text, one diagram in a 10 and two in a 15, seven marks in under a minute | **R4**, section 6; `FONT-DECISION-01.md` |
| **WB-D13** interactive route | **one `PINS` table in `tools/figures_all.py` builds the SVG, the panel and the static key**; three patterns only; `check_annot.py` enforces it | **R3 item 6**; **R8 step 4** |
| **WB-D14** the elite row | **delete the row at `build_book.py` 131 and `build_polity.py` 152**, correct `chapter_data_c.py` 197 and `make_prompts.py` 54, and add **a planned row may not hold another chapter's display number** | **R3 item 3.1**, section 5 |
| **WB-D15** entailment waves | **E1 numbers, E2 mechanisms, E3 people, E4 interpretation**, and **E1 opens with the 105 `to verify` marks and the four R-38 facts** | **R3 item 9's** measurement is the page half; the research half is `PROMPT-08-RESEARCHER.md` |
| **WB-D16** priority and waves | truth first, then the missing products, then explanation; **nine packet waves compress to six rounds**; **chapter 01 last** | sections 3 and 10 |

**The eight findings, all accepted:** `WB-F01` counts unified by D05; `WB-F02` 71 figures below the floor, ordered 11, 23, 10, 7, 22, rest, **rewritten in R8 and only measured in R3**; `WB-F03` density, answered by D01 and D03; `WB-F04` scene counts reconciled in the image register; `WB-F05` chapter packets stay local, one round one commit; `WB-F06` the two gold proofs before scale, which are R4 and the first item cards; `WB-F07` entailment, D15; `WB-F08` full addresses, this section and section 12.

**The bindings that an implementor is most likely to get wrong, collected in four lines:**

1. **A station above 650 words splits before it takes another fact.**
2. **A `State case` station is 250 to 500 words and every content chapter has one.**
3. **A figure is identified by station plus slug, never by its ordinal in the ledger.**
4. **No image file is deleted before the plate that absorbed its fact proves the fact is on the plate.**

---

## 14. R11: the shelf deep read, and the coverage map

**Full order: `polity/blueprints/R9-R11-WORK-ORDER.md`, part R11. Research only. It may not edit a chapter.**
**Why it is not optional: `polity/audit/GAP-ANALYSIS-03-OMNIBUS.md` found that only a shelf measurement exists and no map of what the volumes contain.**

| What | Detail |
|---|---|
| **The two .docx** | `Polity Notes.docx` and `Polity short Notes.docx` were never opened, 3,763 words. **Give both a shelf row.** |
| **The count** | the shelf says **forty six files**; the disk has **40 PDFs in 7 duplicate groups, 30 unique, and 2 .docx**. **Correct the row and close the arithmetic.** |
| **The OCR** | **859 pages in three volumes, unread:** Basu 248 pages, Basu 513 pages, Vision Governance 2021 98 pages. Output to `polity/research/sources/ocr/`. **The two handwritten volumes are excluded with a reason.** |
| **The OCR test** | ten proper nouns on one random page, and **more than three wrong makes the corpus unusable**. The citation stays **the printed page, never the OCR string**. |
| **The map** | `polity/research/COVERAGE-MAP-01.md`: a 28 row chapter table, a 30 row volume table capped at five missing facts each, and **a missing list that names the station where each fact is owed**. |
| **The four disagreements** | Basu against Laxmikanth on amending a fundamental right; J.N. Pandey against S.G. Subramanian on one case; the earlier Laxmikanth against the 8th edition on page transfer; the Constitution against a finder on one proviso. **Two citations each, landing on a named station.** |

**Acceptance:** the arithmetic closes, the OCR exists or is deferred with a reason, the missing list is closed or carries a named round, and the four disagreements are printed.

---

## 15. R9: current affairs, 2020 to press

**Full order: `R9-R11-WORK-ORDER.md`, part R9.**
**Measured today: 627 year mentions, and 20 of 47 checked events absent, 16 of them owed. 2021 has 21 mentions against 2026's 129.**

| What | Detail |
|---|---|
| **The register** | `polity/research/CA-REGISTER-01.md`, nine fields, and **a row without "why it changes the reading" is not a row** |
| **The floor** | **every display chapter carries three dated events from 2020 or later, one of them 2024 or later; the book carries forty** |
| **The paragraph** | one per content station: **date, what happened, which article or bench, how it changes the reading, the 1950 link.** Sixty words normal, **120 the cap** |
| **The sixteen owed** | data protection 2023, SC sub classification 2024, Assam delimitation 2023, UAPA and PMLA 2024 to 2025, SIR 2025 to 2026, same sex judgment 2023, One Nation One Election and the Kovind report, the 106th Amendment, Viksit Bharat, AI and deepfake regulation, Covid orders 2020 to 2021, Ladli Behna, Ken Betwa, the 18th Lok Sabha, Bihar 2025, CBI consent, Places of Worship. **Sources opened, or `to verify` with the date** |
| **The eight thin pages** | `02`, `03a`, `06`, `07`, `10`, `20`, `23`, `26`. **`20` and `26` first** |
| **The gate** | new `tools/check_dated.py`: an owed station without a dated event, an event without a row, a printed row without its string, a paragraph over 120 words, a date past press, a row without a source |
| **May not** | create a current affairs chapter; print a judgment from a newspaper summary; exceed 120 words; use the paragraph to smuggle back prose that R8 is cutting |

**Acceptance:** the gate is green and the register prints **rows by year, by chapter, by status**, with the thin years named and answered.

---

## 16. R10: cross links

**Full order: `R9-R11-WORK-ORDER.md`, part R10.**
**Measured today: 0 of 32 pages carry a cross reference block; GS tags 1 hit; geography 0; economy 2 pages; ethics 7.**

| What | Detail |
|---|---|
| **The block** | `What this chapter connects to`, after the last content station, before the question material |
| **A link is four things** | the target **chapter plus station**, the **subject tag** from `GS-I history`, `GS-I geography`, `GS-II polity`, `GS-III economy`, `GS-III environment`, `GS-IV ethics`, a **reason sentence of 25 to 40 words**, and **one way or both** |
| **The floor** | **three to five links per chapter; at least one out of GS-II; one to the State case; and every content chapter links to display 27 and display 28** |
| **The gate** | new `tools/check_links.py`: count, a target that does not exist, a missing or unknown tag, a reason under 25 or over 40 words, a self link, a chapter with no GS-II link |
| **May not** | restate the other chapter (**two sentences is the ceiling**); link to a station R9 moved without moving the link in the same commit |

**Acceptance:** green on all 30 content chapters, and the report prints the link matrix and the three most linked pairs.

---

## 17. R12: chapter 04, the article by article chapter

**Full blueprint: `polity/blueprints/CHAPTER-04-ARTICLES.md`. Built on `polity/research/ARTICLE-LEDGER-01.tsv`.**

**The number is 04 because 04 is the only vacant display number**, and it costs no renumbering of the 25 built pages. Display 27 and 28 stay the tail. **The book becomes 29 chapters.**

| What | Detail |
|---|---|
| **The ledger** | **503 rows: 395 plain Articles, 108 lettered, 470 in force, 31 spent, 168 touched by an amendment.** Nine columns, and **the heading column is quoted from the Constitution, never paraphrased** |
| **Two transcript gaps** | **Articles 315 and 316 are missing from the archive's Part XIV** and must be read from print. They are in the ledger marked `transcript gap` |
| **The eleven purposes** | A to K, with the counts that teach: **146 for the States, 104 for the Union, 68 property and services, 51 rights** |
| **The dot map** | `polity/audit/prototypes/article-dotmap.svg`, already generated: **395 dots, 20 to a row, numbered, 11 pixel labels, hollow where spent**, and the 108 lettered Articles as named chips |
| **The pages** | seven: `04a` the dot and the key, `04b` Articles 1 to 51, `04c` 52 to 151, `04d` 152 to 243ZT, `04e` 244 to 323B, `04f` 324 to 360, `04g` 361 to 395 |
| **The stations** | **31, never more than twenty Articles in one**, so the 650 word rule holds |
| **The entry** | six lines and no seventh: quoted heading, what it does, why it exists, what changed, the case that reads it, **where it is explained in depth** |
| **The three ledgers** | case ledger about 120 rows, amendment ledger 106, **reverse index about 120 topic to Article rows** |
| **Research** | **R-41** the 503 headings against print, and the two gaps; **R-42** the about 120 cases, each opened |
| **Why it earns its place** | it prints **the 67 Articles the missing facts register found absent**, closing most of those rows in one chapter |
| **May not** | become a commentary, invent a heading or a case, restate a deep chapter, add an allowance line, or change another chapter's number |

**Acceptance: the chapter prints 503 = 395 + 108, every heading matches the ledger byte for byte, every sixth line resolves to a station id that exists, the eight plates clear 11 pixels, and the register's 67 Article rows close as `printed`.**
