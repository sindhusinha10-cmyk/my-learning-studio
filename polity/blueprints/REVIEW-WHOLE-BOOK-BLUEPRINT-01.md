# Review of whole book blueprint 01, and the sixteen decisions

**Planner and Auditor 1, `arena/edcf8c4f-mp`, 30 October 2026.**
**Reviewed.** `polity/audit/WHOLE-BOOK-BLUEPRINT-01/`, 11 files, 2,798 lines, at `arena/861081c9-mp` commit **`26a13cc9c8e04b2d97a8a94d3de6db510232293b`**, read with `git show` only. **The auditor branch was not fetched into a worktree, edited or merged, and nothing of mine was pushed to it.**
**Baselines used.** Auditor packet measured at implementor **`aa3dbda`** and planner **`8599999`**. This review re-measures at implementor **`bfe37cd`**, which is four commits later, and says wherever that changes an answer.

---

## 1. The packet's numbers, re-measured

Every row below was produced by me, on a clean `git archive` of `bfe37cd`, with the command in the row or in this paragraph. **Where the packet and I differ, the difference is a definition and I say which definition is adopted.**

| Claim in the packet | My command | My reading | Verdict |
|---|---|---|---|
| 28 display chapters planned, 28 blueprints | `ls polity/blueprints/chapters/` | **30 files**: `00-INDEX`, 27 chapter files, plus `28-handwritten-rule` and `28-mains-answer-lab` as two files for display 28 | **close, and the count of 28 is right** |
| 32 production source pages, chapters 01 to 26 | `ls polity/book/src/*.html` | **32**, chapters 01, 03 and 07 split | **confirmed** |
| **387 stations** | `tools/station_words.py --all` | **387** | **confirmed** |
| **392 built SVG figures** | count `<figure` with `<svg` on built pages | **392** on 34 built pages, galleries excluded | **confirmed** |
| **71 figures below 11 rendered px at 980** | `min(font-size) x 980 / viewBox width` per figure | **71 of 392** | **confirmed exactly** |
| Chapter 07: **17 of 17** | same scan, grouped by chapter | **17 of 17** across 08a, 08b and 08c | **confirmed** |
| Chapter 11: **13 of 13** | same | **13 of 13** | **confirmed** |
| Chapter 23: **13 of 16** | same | **13 of 16** | **confirmed** |
| Chapter 10: **9 of 10** | same | **9 of 10** | **confirmed** |
| Chapter 22: **6 of 6** | same | **6 of 6** | **confirmed** |
| **Largest station 7,374 words, chapter 01** | my own h2 split, `<svg>` stripped | **7,374**, and it is **`s1-12c`** in `01c-crown-and-transfer` | **confirmed to the word** |
| 125 under 350, 179 in band, 83 over 700, 43 over 1,000 | same, my split | **124, 178, 79, 39** on 381 stations | **in substance confirmed**, small definitional delta, see D05 |
| Median 452, mean about 602 | derived | my median 484 on a different base | **direction confirmed** |
| **1 verified block, 358 unchecked** | `polity/research/check_pack.py` | **`entailment verified: 1`, `unchecked: 358`, `failed: 0`** | **confirmed exactly** |
| **7 book scene tokens** | `grep -rh '<!--SCENE:' polity/book/src \| wc -l` | **8 tokens, 7 served** (the eighth is `README.md`) | **confirmed** |
| 93 allowance lines | `grep -vc '^#\|^$' tools/figure_allow.tsv` | **93** | **confirmed** |
| A stale display 28 row naming an elite document | `grep -n elite tools/build_book.py tools/build_polity.py` | **`build_book.py:130`: `('28-elite-document', '28', ...)` and `build_polity.py:152`** | **confirmed, and it is a live navigation bug** |

**This is the first packet on this project whose counts all reproduce.** The 71 figure number, the 17 of 17 cluster, the 7,374-word station and the 358 unchecked blocks all match a stranger's measurement, and that has not happened before in this repository. **The packet is credible and the review below is therefore an argument about decisions, not about arithmetic.**

**One correction of mine, in their favour.** I once wrote "69 images displayed nowhere" in `GAP-ANALYSIS-02-FULL.md`; the implementor's images report rebutted it and I withdrew it. **This packet's scene reconciliation (7 book, 48 prompts, 51 register rows) is the same finding done properly**, and WB-F04 is accepted on that ground.

**What is stale in the packet, four commits on.** G03 lists five missing checkers; as of `bfe37cd`, **`tools/check_plate_context.py` exists** (234 plates, 8 declared, 226 not), `check_exam_items.py` and `check_facsimile.py` are still owed, and a sixth, **`tools/check_markers.py`**, has been ordered by my `RULINGS-R3-02.md`. Chapters **24, 25 and 26 are now served**, so "Content chapters with research 26 of 26" is now "26 of 26 built" as well.

---

## 2. The sixteen decisions

Format as the packet asks, with the answer in the first line so it can be read at speed.

### WB-D01. Station classes

**Decision: ACCEPT, with one added class and one added rule.**
**Packet file:** `04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md` section 3.
**Exact rule adopted.** The seven classes stand as written: core teaching 350 to 700, concept opener 250 to 450, worked case 350 to 650, map or opener 100 to 350, card 100 to 300, ledger 100 to 400 plus data, archive to be split before use.
**Amendments.**
1. **An eighth class, `State case`**, 250 to 500 words, because the Madhya Pradesh station is mandatory in every content chapter and it is neither a worked case nor a card.
2. **The ceiling rule from `RULINGS-R3-01.md` finding C applies inside the classes:** a station above 650 words **splits before it takes another fact**, and the report says what was removed to fit. `s25-5` at 698 and `s24-5` at 700 are the cases that produced that rule.
3. **The archive class is not a permission.** It is an instruction to divide, and a station over 900 words may not remain one teaching unit at all. **`s1-12c` at 7,374 words is not an archive, it is eleven stations**, and it is the first surgery of D03.
**Evidence:** `tools/station_words.py --all`, 387 stations; the density table in section 1.
**Affected:** every content chapter, and chapter 01 first.
**Owner:** implementor applies, planner rules on each exception.
**Implementor prompt may use this now: YES.**
**Auditor revision required: YES** (the class table gains the State case row).

### WB-D02. Prose bands

**Decision: ACCEPT the class bands; the core band is not renegotiated.**
**Packet file:** same, section 3.
**Exact rule.** Per class as in D01. The core band stays **350 to 700**, which is my `RULINGS-R2-01.md` section 2.4 and the packet agrees with it. The sentence cap of **45 words**, one claim a sentence, jargon glossed in brackets at first use, and the denominator beside every count all stand.
**One addition.** The packet's rule 5 asks that reading time not rise when prose moves into a plate. **That is the plate context standard's own test and it is now measurable:** `PLATE-CONTEXT-STANDARD-01.md` section 4 says the plate grows in height and the prose shrinks by at least as much, and the six pressures page is the proof (69 text nodes to 181, height 1,754 to 2,257, no type smaller).
**Evidence:** `RULINGS-R2-01.md` 2.4, median 484; `PLATE-CONTEXT-STANDARD-01.md` 4.
**Affected:** all 28.
**Owner:** implementor.
**May be used now: YES.** **Auditor revision: NO.**

### WB-D03. Chapter 01 surgery

**Decision: AMEND. Split inside the current three files; do not recut.**
**Packet file:** `01-GAP-ANALYSIS.md` G13, `03-CHAPTER-BY-CHAPTER-IMPROVEMENT-BLUEPRINT.md` chapter 01.
**Exact rule.**
1. **No new files and no recut.** Chapter 01 keeps `01a-trading-company`, `01b-company-rule`, `01c-crown-and-transfer`.
2. **Station ids are renumbered in document order inside each file.** Confirmed defect: `01c` today runs `s1-10b`, `s1-11`, `s1-12`, `s1-12b`, `s1-12c`, `s1-12d`, ... `s1-24`, `s1-32`, `s1-25`, `s1-26`, `s1-28`, `s1-27`, `s1-31`. **Lettered suffixes and out of order ids are not permitted after the surgery**, because a station id is the key the allowance ledger, the blueprints and both auditors use. Gaps are permitted; disorder and lettered suffixes are not.
3. **`s1-12c` divides first**, and the division is by subject, not by length: the 7,374 words contain several distinct episodes.
4. **The surgery carries the picture register.** `REPORT-IMAGES-01.md` at `bfe37cd` retired 34 scene images against named plates. **The surgery may not silently drop a plate that a retired image's fact was moved into**, and the report names the plate for each.
5. **Order: chapter 01 goes last, after the two exam chapters**, which is my `GAP-ANALYSIS-02-FULL.md` section 5 order, unless the publisher overrides.
**Evidence:** ids listed above, measured at `bfe37cd`; 7,374 words; 71,000 words in three files.
**Affected:** chapter 01.
**Owner:** implementor, in R8.
**May be used now: YES**, but not before R7.
**Auditor revision: YES** (the ids and the picture rule).

### WB-D04. Figure ledger identity

**Decision: ACCEPT. It is already ruled and it is already owed.**
**Packet file:** `01-GAP-ANALYSIS.md` G02.
**Exact rule.** Already fixed in `RULINGS-CH02-PLATE1-01.md` Q8: identity is **station plus figure slug**, with the generator call and the allowance rows keyed by slug; **the built ordinal is a report field only**. The migration from ordinals to slugs is **R3's work**, and until it lands every renumber carries a row diff.
**Evidence:** the ordinal keys moved when chapter 02's duplicate was deleted (figure 3 gone, 6 became 5, 10 became 9) with no plate moving.
**Affected:** `tools/figure_allow.tsv`, every round.
**Owner:** implementor.
**May be used now: YES.** **Auditor revision: NO.**

### WB-D05. Canonical status counter

**Decision: ACCEPT, and named.**
**Packet file:** `01-GAP-ANALYSIS.md` G02 and section 2.
**Exact rule.**
1. **The station counter is `tools/station_words.py`**, which already states its own rules: the unit is `polity/book/src`, a station is an h2 with an id, `<svg>` is stripped, entities are unescaped, the block before the first h2 is separate. **The packet's 125, 179, 83, 43 and 452 were produced by a slightly different split of the same text, and the tool's numbers govern from now on.**
2. **The render counter is `tools/check_render.py`**, still owed (R3). Its rule is fixed: `rendered = font size x display width / viewBox width`, floor 11.00 at a 980 display, computed and not eyeballed.
3. **The generated status file is `polity/audit/GENERATED-STATUS-01.md`**, written by `tools/book_status.py`, and it carries, per chapter: pages, stations, station words, median, figures, figures below the floor, plate declarations, scene tokens, `to verify` count, and the commit it measured. **Generated, committed, and never hand edited.**
4. **Every report number names its command**, which is already the rule after my `--stale` mistake.
**Evidence:** `station_words.py` docstring; `check_pack.py` output; the 71 figure scan.
**Affected:** every report, both auditors.
**Owner:** planner names it (done here), implementor writes the counter.
**May be used now: YES.** **Auditor revision: YES** (adopt the tool's five density numbers instead of the packet's).

### WB-D06. Whole book image register

**Decision: AMEND. There is already a register; do not create a second one.**
**Packet file:** `01-GAP-ANALYSIS.md` G02 and G12.
**Exact rule.** **`polity/audit/REPORT-IMAGES-01.md` at `bfe37cd` is the register**, and it becomes the maintained file. It already carries one row per image, the three columns, and the reasons. **It gains three things and keeps its path:** a fourth status, so the values are **`served`, `held: <round>, <station>`, `retired`, `deleted`**; the sha256 of each file, so bytes cannot drift silently; and the sha256 of each of the 34 retired rows' named plate, where a plate is the reason.
**Why not a new file:** a second register for the same facts is a second source of truth, and the first drift would be invisible. This is the same argument I used to reject a 28-row display number TSV.
**Evidence:** `REPORT-IMAGES-01.md`, 76 rows, 7 served, 34 retired, 35 unused; my `RULINGS-R3-02.md` R5.
**Affected:** all images; R8's annotation work.
**Owner:** implementor.
**May be used now: YES.** **Auditor revision: YES** (path, not a new folder).

### WB-D07. Image generation owner

**Decision: DEFER to the publisher, with three rules that bind inside whatever answer comes.**
**Packet file:** `01-GAP-ANALYSIS.md` G12, `04-...` section 6.
**Rules that bind regardless.**
1. **No generated scene without an opened fact source and a register row**, and the caption says **reconstruction**, in the house clause the build already uses.
2. **A generated picture may not be the only home of a fact.** The pinned annotation is where its facts live, and the key under the plate repeats them with no script.
3. **Nobody generates a scene for a station that has no sourced fact to pin**, which is why chapter 26's district scene was recorded as not produced rather than filled with invented occupants.
**Evidence:** `INTERACTIVE-SVG-SPEC-01.md`; the implementor's own refusal on `s26-5`.
**Affected:** R8, chapters 2 and 7b first for the 25 held files.
**Owner:** publisher decides the hand; planner rules each plate.
**May be used now: NO** for generation, **YES** for the three rules.

### WB-D08. Prelims scope

**Decision: DEFER to the publisher, with a standing default that is the rule until amended.**
**Packet file:** `05-MISSING-CHAPTERS-27-28-BLUEPRINT.md`.
**Standing default, so the round is not blocked:** **UPSC prelims, the last ten papers, 2016 to 2025**; **MPPSC prelims, the last eight, 2018 to 2025**; other State commissions **only where four options and an official key are opened**, one column each. **A paper that cannot be opened is a ledger row, never a card.**
**Why a default and not a deferral:** ten years is what a candidate revises and it is a number the researcher can complete. **The publisher may raise it, and raising it is an amendment, not a rewrite.**
**Evidence:** the MPPSC register, 189 questions, 0 with four options; the pack's 70 blocks, none with an opened key.
**Affected:** chapter 27, R7.
**Owner:** publisher for the final number; researcher for the papers.
**May be used now: YES, at the default.**

### WB-D09. Prelims file names

**Decision: ACCEPT.**
**Exact rule.** Display **27** uses `28a-prelims-how-and-method`, `28b-prelims-upsc`, `28c-prelims-mppsc`, `28d-prelims-mocks`, `28e-prelims-ledger`, with stations `28a-0` to `28e-1`. **The display number comes from the blueprint and nowhere else**, `check_numbering.py` compares the page's `data-chapter` against it, and the report prints file name and display number as a pair. This is `BLUEPRINT-CH27-28-TAIL.md` section 0 and it is already ruled.
**Evidence:** that file; the 24 to 25 and 26 to 25 precedents already in the tree.
**Affected:** R7.
**Owner:** implementor.
**May be used now: YES.** **Auditor revision: NO.**

### WB-D10. Mains scope

**Decision: DEFER the years to the publisher; the model count is already ruled and is not deferred.**
**Exact rule.** **12 facsimile models now, each on a question the book itself poses at the end of a served chapter, and every spine carries "practice question, not a previous year question".** **50 to 70 only after R-36 lands**, with years, papers and marks. **Hindi at least half the priority set**, on Kalam, whose Devanagari coverage is settled (94 of 128 codepoints, every letter, matra, nukta, virama, danda, OM and all ten digits).
**Evidence:** `BLUEPRINT-CH27-28-TAIL.md` B4; `FONT-DECISION-01.md` section 2.
**Affected:** chapter 28, R6.
**Owner:** implementor builds 12; publisher sets the upper number.
**May be used now: YES.**

### WB-D11. Mains file names

**Decision: ACCEPT.** Display **28** uses `29a-mains-method` to `29e-mains-ledger`, stations `29a-0` to `29e-0`, and display 28 is **not** the elite document. Same numbering guard as D09.
**May be used now: YES.** **Auditor revision: NO.**

### WB-D12. Facsimile method

**Decision: ACCEPT, with the font decision folded in.**
**Packet file:** `05-...` chapter 28 section, `04-...` section 7.
**Exact rule.** The method is settled and is **not** open: cream `#fbf8f1`, rules every 26 px, margin 64 px, ink `#1c2b4a`, handwriting 16 to 19 px on 26 px leading; **Kalam Regular 2.001 under OFL 1.1, two script subsets, `{{A}}` prefix per build, `check_fonts.py` guarding every face URL**; **the answer is text**, selectable and screen readable; one diagram in a 10 mark answer and two in a 15, drawn where the argument turns; seven marks readable in under a minute; an HTML data twin. **No arrow typed as a character**, because the family has no rightwards arrow and every arrow is a path.
**Gate.** **Nothing beyond the R4 proof sheet until the proof passes its five questions** (`R4-facsimile.md` section 2.1).
**Evidence:** `FONT-DECISION-01.md`; `R4-facsimile.md`.
**Affected:** R4, R6.
**Owner:** implementor.
**May be used now: YES.**

### WB-D13. Interactive production route

**Decision: AMEND. The route is one table, two outputs, and the static plate is the artefact.**
**Packet file:** `04-...` section 7.
**Exact rule.**
1. **Pin data lives in `tools/figures_all.py`**, as a `PINS` list beside the figure it belongs to. **One table generates the SVG and the page**, which is how `build_scene_annot.py` already does it: `scene-nandakumar-annotated.svg` and `scene-nandakumar.html` from one list.
2. **The static key is generated from the same table** and sits inside the same `<figure>`. **A fact that exists only in the panel is a defect.**
3. **No script in the SVG. One delegated listener in `notes.js`, under 5 KB, with a keyboard path and `aria-live="polite"`.**
4. **Three patterns only**: the pin panel, the table and plate toggle, and the `<details>` station row. **A fourth needs a ruling.**
5. **`tools/check_annot.py`** enforces it: six fields per pin, unique ids, the key covering every pin, every source line a chapter reference or `to verify`, the floor computed as `11 x canvas_width / 980`, and **a run with every script stripped still carrying each pin's label and each key row**.
**Evidence:** `INTERACTIVE-SVG-SPEC-01.md`; the prototype, 12,877 bytes, 8 pins, 14 source px.
**Affected:** R3, R8.
**Owner:** implementor.
**May be used now: YES.** **Auditor revision: YES.**

### WB-D14. Stale display 28 row

**Decision: ACCEPT the removal, and here is the exact instruction.**
**Packet file:** `01-GAP-ANALYSIS.md` G04.
**Exact rule.** **Delete the `('28-elite-document', '28', ...)` row from `tools/build_book.py` line 130 and the `('28', 'elite-document', ...)` row from `tools/build_polity.py` line 152.** The elite document is **display 03** and already exists as `03-elite-document`; display 28 is the Mains Answer Lab. **`tools/chapter_data_c.py:197` and `tools/make_prompts.py:54` carry the same string and are corrected in the same commit.**
**Added rule.** **A `planned` row may not hold a display number that another chapter already owns**, and a one line check in `check_numbering.py` fails the build when it does. This is the general form of the bug and it is worth more than the fix.
**Evidence:** the two rows, grepped; `03-elite-document.html` present at display 3.
**Affected:** navigation, `read.html`.
**Owner:** implementor, in R3.
**May be used now: YES.** **Auditor revision: NO.**

### WB-D15. Entailment waves

**Decision: ACCEPT the risk order E1 to E4, with one addition to E1.**
**Packet file:** `06-RESEARCH-AUDIT-AND-QUALITY-GATES.md` section 5.
**Exact rule.** **E1 numbers, dates and legal absolutes; E2 mechanisms; E3 people and events; E4 interpretation**, in that order, because a wrong number is a wrong answer and a wrong interpretation is a wrong emphasis.
**Addition.** **E1 begins with facts already printed**: the **105 `to verify` marks** in the served tree, and the **four orphan facts of R-38** (the Penal Code as submitted in 1837, March 1931, the Karachi ratification of the Gandhi-Irwin Pact, Patel as president in 1931). **They are on the page or about to be, and a wrong printed number is worse than an unchecked block.**
**Evidence:** `check_pack.py`, 1 verified and 358 unchecked; the 105 marks counted on 32 pages; `RULINGS-R3-02.md` R3.
**Affected:** the researcher, all content chapters.
**Owner:** researcher, via `PROMPT-08-RESEARCHER.md`; planner ranks.
**May be used now: YES.** **Auditor revision: YES** (the E1 opening list).

### WB-D16. Priority queue

**Decision: ACCEPT P0 to P2 as a priority ordering, AMEND the build order, and settle the one point where the two disagree.**
**Packet file:** `07-PRODUCTION-ROADMAP-AND-HANDOVER-SYSTEM.md`.
**Exact rule.**
1. **P0 truth**: entailment, the 105 marks, R-38, and the checkers that can catch a wrong number. **P1 the missing products**: chapters 27 and 28, and the visual floor. **P2 explanation rebalance and chapter 01.** Accepted as a priority ordering.
2. **The build order is not the priority order** and stays: **R3 (checkers, including `check_render.py`, `check_markers.py`, the `--stale` repair and the ledger slug migration), then R4, R5, R6, R7, then R8 with chapter 01 last.** Chapters 24, 25 and 26 are already served, so the packet's chapter order is overtaken.
3. **Chapter 02's plate programme runs in parallel** and does not wait, because it is a different chapter's programme already planned.
4. **The wave count is reduced.** The packet proposes waves 0 to 9. **Waves 0, 1 and 3 are one thing and run together in R3**, because a measurement system, a truth gate and a render checker are the same instrument and splitting them triples the handovers. **Adopted wave list: R3 (instruments and truth), R4 (facsimile proof), R5 (mains method), R6 (models), R7 (prelims), R8 (backfill, plates and scenes), then the whole book measurement.**
**Evidence:** the round files; the ledger at 93; chapters 24 to 26 served at `bfe37cd`.
**Affected:** everything.
**Owner:** planner.
**May be used now: YES.** **Auditor revision: YES** (the wave list and the chapter order).

---

## 3. The eight findings

| Finding | Decision | What changes |
|---|---|---|
| **WB-F01** counts differ across surfaces | **ACCEPT** | D05 names the counters and the generated status file |
| **WB-F02** 71 figures below the floor | **ACCEPT, confirmed exactly** | `check_render.py` is R3's, and the rewrite order is the count descending: 11 (13), 23 (13), 10 (9), 7 (17 across three pages), 22 (6) |
| **WB-F03** density from stubs to 7,374 | **ACCEPT** | D01's classes and the D03 surgery on `s1-12c` |
| **WB-F04** scene counts unreconciled | **ACCEPT** | D06 makes `REPORT-IMAGES-01.md` the register; 7 served, 34 retired, 35 unused are the reconciled numbers |
| **WB-F05** one bulk prompt would damage local structure | **ACCEPT** | the round files are already one round one commit; chapter packets stay local |
| **WB-F06** chapters 27 and 28 need proofs before scale | **ACCEPT** | `BLUEPRINT-CH27-28-TAIL.md` B4 and A6; the two gold proofs are R4 and the first item card set |
| **WB-F07** entailment is the largest truth gap | **ACCEPT** | D15 with the E1 addition |
| **WB-F08** prompts need full addresses | **ACCEPT** | `PROMPT-15-START-HERE-IMPLEMENTOR.md` and the address card in `09-IMPLEMENTOR-PROMPT-TEMPLATE.md` agree, and my rulings since `RULINGS-R3-01.md` add the branch, commit and file to every one |

---

## 4. What may be quoted by an implementor prompt tomorrow

**YES, in this order:** D01 with the State case row, D02, D04, D05, D06, D09, D11, D12, D13, D14, D15 with the E1 addition, D16's wave list, and D08 and D10 at their standing defaults. **All eight findings.**

**NO, or not yet:** **D03's chapter 01 surgery** waits for R7, though its rules bind now. **D07's generation** waits for the publisher; the three rules bind now.

**Every implementor prompt cites, from today:** the repository, the planner branch and this file's commit, the auditor branch and `26a13cc9c8e04b2d97a8a94d3de6db510232293b` with the folder path, the implementor branch and baseline `bfe37cd`, and the exact page, station ids, figure slugs, image ids and research blocks. **A prompt that cites a section number without the commit is not an instruction.**

---

## 5. The first production wave authorised from this packet

**R3, and nothing else, and it now has eight items in one round, in this order:**

1. **`--stale` repaired and proven in both directions**, and the two surfaces carrying the wrong 18 December 1783 corrected or deleted.
2. **`check_markers.py`**, and the eight unexpanded `<!--PLATE:-->` markers expanded, converted or reported.
3. **The elite document row deleted**, the three other files that carry the string corrected, and the numbering check extended so a planned row cannot hold another chapter's display number.
4. **`check_render.py`**, and the 71 figures ordered by chapter count.
5. **The ledger migration from ordinals to slugs**, with a row diff in the report.
6. **`check_annot.py`**, proven on a plate with a pin stripped of its source.
7. **`check_plate_context.py` in `--strict` for new plates only**, until R8 makes it green overall.
8. **`tools/book_status.py`**, producing `polity/audit/GENERATED-STATUS-01.md`, replacing every hand counted number in every report from that commit on.

**The images report is accepted and closed.** `REPORT-IMAGES-01.md` answered its question and the auditor's own packet adopted its numbers. **No further image work in R3.**

---

## 6. Closure

This review closes when: **WB-D01 to WB-D16 each carry a decision here, which they now do**, eleven accepted with amendment, three deferred with a standing rule that binds, two accepted clean; **the first production wave is named, which it now is**; **Auditor 2 transcribes the decisions into the amendment log**; and **the first implementor prompt cites this commit**.

**What I am not granting.** Production authority for chapters 27 and 28 beyond their proofs. Any new allowance line. Any annotation work before R3 closes. Any chapter 01 surgery before R7. And **any report number that does not carry its command.**

---

## 7. Transmittal accepted, and one of my numbers was keyed wrong

**Auditor 2 transcribed the sixteen decisions into `e544e657f99f6b4ada33c3e8205f19c62139af95` and every transcription is faithful.** Checked line by line against section 2 of this review: the State case class, the 650 ceiling, the three named counters, the register consolidation, the standing prelims default, the 12 models, Kalam, one `PINS` table, the slug identity, E1's opening list, and the six round wave list. **Accepted without further amendment.**

**Their density numbers are right and mine were wrong, and the cause is worth recording.** They report **131 under 350, 183 in band, 73 over 700, 43 over 1,000, median 445, largest station body 7,366.** I reproduce all six exactly with the split they use, keying every part on **the `h2` element's own id**.

**My earlier numbers came from keying each part on the first `s`-shaped id found anywhere inside it.** Chapter 01's headings are `p1-s*`, `p2-s*` and `p3-s*`, and 36 stations carry a **legacy anchor** such as `<a id="s1-12c">` inside them. So my split found the anchor, not the heading, and reported **381 stations, 124 / 178 / 79 / 39, median 441**. **The word totals per part were right; the grouping and the labels were not.**

**Which is why their identity note is correct and mine was not.** The 7,366-word station is **`p3-s6`**, display **1.19 The pressure from below**. **`s1-12c` is a legacy anchor inside it**, and my gap analysis wrongly named the anchor as the station. **`WB-D03` therefore requires both identities in the surgery report**, and this review adds the reason: chapter 01 carries **three id conventions at once**, `p1-s*`, `p2-s*`, `p3-s*` for headings, `s1-*` for legacy anchors, and a reader of the ledger cannot tell them apart.

**One consequence, and it is now a rule.** **A station is identified by its `h2` element's id and by nothing else.** `tools/station_words.py` already did this, which is why the tool's numbers were right while my hand count was not, and it is a second reason D05 named the tool.

## 8. Added on the publisher's instruction, after the transmittal

**`SELF-CONTAINMENT-STANDARD-01.md`**, and it binds from this commit. In one line: **a reader with the page and nothing else can understand the station, and the text carries the explanation even where the plate carries the fact.**

`WB-D02` is amended by it: **prose may grow where it explains**, and what may not grow is repetition. **R3 gains a ninth item**, `tools/check_selfcontained.py`, and the number it starts from is the measure of the problem: **120 distinct abbreviations across 32 pages, 12 expanded, 10 per cent.**
