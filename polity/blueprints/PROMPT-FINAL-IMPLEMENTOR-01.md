# The final implementor prompt: one file, the whole remainder

**Planner, 31 October 2026. Written against planner commit `21d7c19`. Implementor branch `arena/fee670f7-mp` at `ed371fa`. Auditor branch `arena/861081c9-mp` at `f2c1529`.**
**This file supersedes `PROMPT-SET-01.md` as the thing to paste.** `PROMPT-SET-01.md` stays as the record of the earlier rounds; **where the two disagree, this file wins and the documents it names win over both.**

## 0. The one prompt

```
You are the implementor of a UPSC GS-II and MPPSC polity book, 29 display chapters,
26 served, 3 to build. Work the eleven items in section 2 of the file below, in order,
one item per commit, one report per item, and stop where the file says stop.

  repo            sindhusinha10-cmyk/mp
  your branch     arena/fee670f7-mp     at ed371fa
  planner branch  arena/edcf8c4f-mp     at 21d7c19
  auditor branch  arena/861081c9-mp     at f2c1529

  git fetch origin arena/edcf8c4f-mp
  git show 21d7c19:polity/blueprints/PROMPT-FINAL-IMPLEMENTOR-01.md

Read that file whole before you touch anything. It carries the standing rules,
the eleven items with their gates, the evidence a return needs, the question
protocol and the stop conditions. Never merge the planner branch. Never push to it.
Never write a planning document. File your questions in QUESTIONS-<ITEM>-01.md.
```

---

## 1. The standing rules, all of them, once

**A return that breaks one of these fails whatever else it does.**

1. **One item, one commit, one report.** Never two items in one commit.
2. **Every number in a report carries the command that produced it.** An exit code comes from the process, **never from a pipe**.
3. **Zero em dashes and zero en dashes**, byte checked before every commit.
4. **A fact enters only with a source opened for it.** `to verify` with the date is a pass. An assertion from memory is a failure.
5. **A judgment is cited as the judgment**, never as a newspaper summary of it. **No Wikipedia, no coaching material, no YouTube.**
6. **The allowance ledger is 93 lines and may only shrink.** A new plate that trips a structural check **retires a line**, and the report names the plate it paid with.
7. **No text renders below 11.00 px at the page's own column**, which is **739.0 px** on this build and **697.2 px** inside a byhand block. **980 is not a denominator any more.**
8. **Every plate answers the ten fields of `IMAGE-AND-SVG-POLICY-01.md` section 3 and the five of `RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` section 4.** Where they overlap the stricter line wins.
9. **Every fact on a plate is also readable as text inside the same figure.**
10. **A station is its `h2` id and nothing else.** A station above 650 words **splits before it takes another fact**.
11. **No prose is cut until its fact rows carry a destination.** The gloss never goes: brackets, places, people, abbreviations.
12. **No raster image is made.** 7 images are served, 10 held, 59 retired, and the deletion is one commit at the end of R8.
13. **No research block of your own.** Proposals only, `STATUS: proposed`, in `polity/research/proposals/`.
14. **The question protocol binds:** defaults on everything, questions in a file, never in chat.
15. **Display numbers come from the blueprint.** Never derive one from a file name. **Display 24 is `25-regulatory-quasi-judicial.html`; display 12 is `13-union-legislature.html`.**

---

## 2. The eleven items, in order

**Each item gives: what to read, what to do, the gate, the stop, the report. Do not read the next item before the current one's report is written.**

### Item 1. Return 1, the truth repair and the two checkers

**Read:** `RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` sections 5 and 6, and the auditor's `04-CURRENT-AFFAIRS-2020-TO-2026-AUDIT.md` finding CA-03.

**Do, and only this:**

1. **Correct `18-emergency.html`.** The sentence in `s17-12` saying the question of Article 356 was not seriously raised for a state **is deleted, not softened.** "Manipur" appears **0 times** on that page today and must appear at **`s17-6`** and **`s17-7`**: President's Rule under Article 356 proclaimed **13 February 2025**, the assembly in **suspended animation**, four days after the Chief Minister resigned, sourced to the Ministry of Home Affairs notification, with the source opened before the sentence is written.
2. **Build `tools/check_current_affairs.py`**: the 17 fields of ruling 8.1 on every current block, `WINDOW` derived from the date and never hand set, an expired `REVIEW_BY` failing, a Bill never using held language, a referred question never printed as decided.
3. **Build `tools/check_links.py`**: the 12 fields of ruling 8.2, the target resolving, the reason sentence 25 to 40 words, the eight relation values and no others, the generated return link.
4. **Both tools carry a broken fixture** in `tools/fixtures/`, and the report shows each failing on it and passing on the clean tree.
5. **Correct the 1935 model's word count**: labelled 250 words, body measures 448.

**Not in this item:** the render checker extension. `check_render` already measures at the column and needs nothing added. **The visual pilot does not begin here.**

**Gate:** both checkers exit 0 on the tree and exit 1 on the fixture; `check_render` and `check_selfcontained` still exit as before; "Manipur" count on `18-emergency.html` goes **0 to at least 2**.

**Stop.** Report, then stop.

### Item 2. Return 2, the Hindi facsimile proof

**Read:** `rounds/R4-facsimile.md`, `SELF-CONTAINMENT-STANDARD-01.md`, and the accepted English page `polity/work/exam/facsimile-proof.html`.

**Do:**

1. **One Hindi facsimile page**, same template, same geometry, **Kalam Devanagari**, on a question the book itself poses in the State set.
2. **Read every conjunct on that page before a second Hindi page exists.** Report what you read and any glyph that failed.
3. **`check_fonts.py` and `check_facsimile.py` each get a broken fixture** and the report shows the failure.
4. **The word band is the budget plus or minus 5 per cent.** 10 marks is 190 to 210 words, 15 marks is 238 to 262. Outside the band the answer is rewritten, not excused.
5. **Seven marks present as `data-mark` 1 to 7**, one hand drawn diagram at the turn, **no image inside the page**.

**Gate:** `check_fonts` 0, `check_facsimile` 0 on both pages, both fixtures proving a failure, conjunct reading recorded.

**Stop.** Report, then stop. **R5 waits for this.**

### Item 3. R11, the shelf closed

**Read:** `R9-R11-WORK-ORDER.md` part R11.

**Do:**

1. **Commit the OCR corpus** under `polity/research/sources/ocr/`: Basu 248 complete, **Vision Governance 98 from the auditor workspace** (it is complete there and a workspace is not a corpus), **Basu 513 marked sampled, never complete**, and the two handwritten volumes excluded with the reason.
2. **Triage all 374 rows** of `MISSING-FACTS-REGISTER-01.md` to `printed`, `substance carried, number added`, `artefact`, or `not owed`. **Zero untriaged.**
3. **Write `polity/research/COVERAGE-MAP-01.md`**: 28 chapter rows naming the two authorities that own each, 30 volume rows capped at five missing facts each, and the four authority disagreements with two printed page citations each.
4. **Re-run `shelf_coverage.py`** with the OCR text added and print the row count before and after. **A register that does not move means the OCR failed.**
5. **Correct the shelf record:** the 550 page file named for J. N. Pandey is **not Pandey** (0 hits, 0 Devanagari codepoints, legacy encoding), it is **page images only**, and the lawful current copy becomes acquisition gap **R-43**.

**Gate:** `grep -c untriaged` returns **0**; every `printed` row resolves to a station id that exists; the row count before and after is printed; the shelf row is corrected.

**Stop.** Report, then stop.

### Item 4. R9, current affairs placement

**Read:** `R9-R11-WORK-ORDER.md` part R9, ruling 8.1, and `polity/current-affairs/CA-REGISTER-01.tsv`, 163 rows, **122 of them `to verify`**.

**Do:**

1. **Convert the register into research blocks with the 17 fields.** `WINDOW` is derived, never set. `REVIEW_BY` follows the volatility: a person in office 90 days, a Bill or a pending reference 120, a judgment or a statute 365.
2. **Give every block a `SUBJECT_HOME` that exists**, zero or more secondary homes, and **one digest home in Appendix A only**. A digest row is a pointer and never a home.
3. **Close or date all 122 `to verify` rows.** A row that cannot be opened carries its review date and is not printed.
4. **Write the dated paragraph at the end of each content station**, 60 words normally, 120 at most, five parts: the date, what happened, the instrument or bench, how the reading changes, the 1950 link.
5. **Named digests** for chapters 10, 19, 22, 24, 25 and 26, and **a signed, date stamped nil return** for every chapter that genuinely has none.
6. **Split every station over 650 words before inserting.**

**Gate:** `check_current_affairs.py` exits 0; every Window B row carries date, status and as-of; the eight thin pages of the omnibus audit are no longer thin; the count by year, chapter and status is printed.

**Stop.** Report, then stop.

### Item 5. R10, cross links

**Read:** ruling 8.2 and `R9-R11-WORK-ORDER.md` part R10.

**Do:** one block per display chapter, **three to five links**, each with the 12 fields, **at least one link out of GS-II**, one to the State case, and every content chapter linking to display 27 and 28. **A link restates the thing inside its own paragraph.** Two sentences of other chapter content is the ceiling. **The return link is generated, never hand maintained.**

**Gate:** `check_links.py` exits 0 on all 30 content chapters and fails on a removed target; the link matrix and the three most linked pairs are printed.

**Stop.** Report, then stop.

### Item 6. H2, Pilot A, display 24

**Read:** `13-NEXT-PLAN-VISUAL-FIRST-HANDOVER.md` sections 4 and 5, `RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` section 2, `IMAGE-AND-SVG-POLICY-01.md`.

**Measured baseline you must beat:** **5 stations, 667 / 694 / 710 / 712 / 717 words, 3 figures, 3,419 station words.**

**Do:**

1. **Split to seven teaching stations or more, no station over 650 words.** **`s24-4` does not exist on this page**: the renumber prints an old to new table and leaves no hole, and `check_numbering` stays green.
2. **Build three proof plates.** Plate 1 the regulator anatomy: creation, appointment, tenure, removal, powers, appeal, accountability. Plate 2 the tribunal route: entry, bench, order, appeal, independence pressure points. **Plate 3, the digital regulation map, only after the Gazette or the official source for the Data Protection Board, the intermediary grievance route and the gaming authority is opened**; otherwise it is deferred by name with the reason.
3. **Every plate answers the ten fields and the five**, and **no text below 11.00 px at 739.0**.
4. **The representation map** at `polity/work/25/VISUAL-PILOT-REPRESENTATION-MAP.csv`, one row per fact, old location, source, new destination from the five allowed, and a row marked `no unique fact` before any generic wording is removed.
5. **Station words before and after**, and where every removed fact went.

**Not in this item:** Pilot B, any other chapter, and any new allowance line.

**Gate:** no station over 650; every inventoried fact has a destination row; `check_render` shows no touched figure below the floor; `check_plates` and `check_plate_context --strict --since` green for the new plates.

**Stop.** Report, then stop. **If the auditor rejects the method, Pilot B does not start.**

### Item 7. H3, Pilot B, display 12

**Read:** ruling section 3. **Measured: 16 stations, 5,370 words, 335 a station, 12 figures, none of them a room.**

**Do:** one Parliament room and proceeding plate: who sits where, the order business moves, **the document that leaves the room**, the point where committee referral can occur, and **the Deputy Speaker vacancy at the officers home**, sourced to House records or marked `to verify` with the date.

**Gate:** the room plate's three extra fields answered; the Bill's route and the referral point drawn; the page's figures all above the floor.

**Stop.** Report, then stop.

### Item 8. R5, display 28's method half

**Do:** `29a-mains-method.html`, four stations `29a-0` to `29a-3` per `rounds/R5-mains-method.md`: the directive words matrix, the one decision flow, marks to words to minutes with the parts summing visibly, and the seven marks in tiles. **Migrate ids, do not delete:** `question` and `decode` to `29a-0`; `architecture`, `page` and `mistakes` to `29a-1`; `short` and `bold` to `29a-2`, with the old to new table printed. **Two figures, two allowance lines out, zero in. No images.**

**Until R-37 lands**, `29a-2` prints the book's own bands and marks the notification line `to verify` with the date. **Do not print an MPPSC pattern from memory.**

**Gate:** the page builds and is served; `check_plate_context` green for its two plates; the migration table is in the report.

### Item 9. R6, display 28's banks and the twelve models

**Do:** `29b`, `29c`, `29d`, `29e`. **Twelve facsimile models, not fifty**, each on a question the book itself poses, each spine carrying **"practice question, not a previous year question"** unless the question is quoted with its exam, year and paper. **Hindi for at least half the priority set.** Every model has its own hand drawn diagram in the body. **No image inside a facsimile. Three plates at most, allowance zero in.**

**Gate:** `check_facsimile` green on every model page; the word band respected; the Hindi pages read; the twelve named.

### Item 10. R7, display 27, the prelims bank

**Do:** `28a` to `28e`, nine stations. **Buildable today: `28a-0`, `28a-1`, `28b-1`, `28e-0`, `28e-1`.** The four item stations get items **only where an item carries year, paper, number, four options and an opened key**. **The chapter prints its own stock:** 189 MPPSC questions over 30 years, 183 with a compiled key, 6 with none, **0 with four options printed, 1 known wrong key, 0 buildable item cards.** Three figures, allowance zero in, no images.

**Gate:** `check_keys.py` reports its first non-zero count, or prints `0 keyed answers checked` and why; the stock line is on the page; the disputed key is printed with both readings.

### Item 11. R12, chapter 04

**Do:** display 04, seven pages, `04a` to `04g`, **31 stations, never more than twenty Articles in one**, from `ARTICLE-LEDGER-01.tsv`, **503 rows**. **Six lines per Article and no seventh:** quoted heading, what it does, why it is there, what changed, the case that reads it, **where it is explained in depth**. **Eight plates**, the first the dot map with **395 plain dots and 108 named chips**. **R-41 first:** Articles 315 and 316 are absent from the transcript and are **read from print**. **The State case where a story exists, floor four, none forced on Article 366.**

**Gate:** the page prints **503 = 395 + 108**; every heading matches the ledger byte for byte; every sixth line resolves to a station id that exists; the eight plates clear 11.00 at 739.0; **the 67 Article rows of the register close as `printed`.**

### Item 12. R8F, the figure floor

**Do, in three steps, printing the count after each:**

1. **Re-base the plate layer's viewBox to the column the page gives**, in `platekit` and `figkit`, so 11 units is 11 pixels by construction. **This alone clears 125 of 325.**
2. **Raise the type scale to 1.5** at the plate layer. **This takes the count to 304 of 325 clear.**
3. **Hand fix the 21 that remain**, and **where a label overflows, the plate loses words into its key rather than gaining a smaller type.**
4. **The 13 hand plates get their decision**: redraw at the column, or **move the detail into the prose of the station and keep the shape**. **A 177-run hand plate is a page of prose drawn as a picture.** **No facsimile exception class.**

**Gate:** `check_render` exits 0: **0 figures below 11.00, 0 unmeasured**, and the three step counts printed. **No allowance line added in this item.**

### Item 13. R8, the residual and the deletion

**Do, in this order:** the pattern backfill, one drill and one skeleton per content station, ceiling two items and 120 words; the seven flags of `IMPROVEMENT-ANALYSIS-01.md`; **the cluster visual batches V1 to V5** per File 13 section 6, with the current affairs used at their subject homes; **chapter 01's surgery** per `WB-D03`, ids renumbered in document order, `p3-s6` first, legacy anchors retired, the picture register carried; **then the deletion commit, last.**

**Before the deletion commit, three gates printed:** `check_plate_context --strict` green on every plate a retired row names; chapter 01's surgery done; `check_images` green with 7 served, 10 held, 59 retired. **A red gate moves the commit and the report names the gate.**

**In the deletion commit:** one file per line with its sha256 and its quoted reason, the ledger row changed in the same commit, served and held printed unchanged before and after.

### Item 14. R13, the press audit

**Write no content.** Run every gate fresh, unpiped, paste each exit code from the process, and print the eleven press gates of `MASTER-PLAN-COMPLETION-01.md` section 5 with pass or fail and the command for each. **If any gate fails, the report names it and the round does not close.**

---

## 3. The evidence every return needs, ten items

**From File 13 section 8, adopted as mine.**

1. Branch and commit hash.
2. Files changed.
3. Findings closed by id.
4. Commands and exit codes.
5. Station word counts before and after.
6. Figure count and floor result for touched pages.
7. The representation map for visual work.
8. Primary sources opened.
9. Screenshots at phone and print widths.
10. Remaining gaps and stop conditions.

**A screenshot alone does not prove information transfer. A word count alone does not prove clarity. A report that says "done" without items 4 and 5 is not a return.**

---

## 4. When you are unsure

1. **Take the default**, mark it `assumed, see Q-<item>-nn` in the report, and continue.
2. **At the end of the item**, write `polity/audit/QUESTIONS-<ITEM>-01.md` on your own branch, at the sha you built: eight fields, **at most three blocking**, **a default on every question**.
3. **Never ask in chat.** A question that is not in the file does not exist.
4. **Answers** arrive as `polity/audit/ANSWERS-<ITEM>-01.md` on `arena/861081c9-mp` or `arena/edcf8c4f-mp`; read them by `git show`, apply them in the **next** commit, never an amend, and mark the question `applied at <sha>`.
5. **If an answer contradicts this file, the answer wins and the report says so.**

---

## 5. What is not yours

- **A chapter file is yours. A research block is not.** Proposals only.
- **A planning document is not yours.** No new `.md` plan, ever.
- **A raster image is not yours.**
- **A merge of the planner or the auditor branch is not yours.**
- **A completion claim is not yours.** The auditor accepts a round; you return it.

---

## 6. The order in one line

**Return 1 truth and checkers, Return 2 Hindi proof, R11 shelf, R9 current affairs, R10 links, Pilot A, Pilot B, R5, R6, R7, R12, R8F, R8, R13.** Fourteen commits. **Every one of them ends with a report and a stop.**

**The single sentence that governs the whole engagement: one item, one commit, one report, every number with its command, and no fact without a source opened for it.**
