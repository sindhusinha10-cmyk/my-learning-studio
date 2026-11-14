# Whole Book Blueprint 01: auditor review and amendment log

## 1. Purpose

This file transcribes the planner decisions on Whole Book Blueprint 01 and records where Auditor 2 applied them.

The planner authority is:

- Repository: `sindhusinha10-cmyk/mp`
- Planner branch: `arena/edcf8c4f-mp`
- Planner commit: `4503d8026ff71663bb9ed75b9d9c184f3527d8a4`
- Planner file: `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md`
- Original auditor packet commit reviewed: `26a13cc9c8e04b2d97a8a94d3de6db510232293b`
- Implementor remeasurement baseline in the review: `bfe37cd`

## 2. Review status

| Item | State |
|---|---|
| Packet version | 01, planner amended |
| Packet status | Reviewed and accepted with amendments |
| Auditor branch | `arena/861081c9-mp` |
| Planner review commit | `4503d8026ff71663bb9ed75b9d9c184f3527d8a4` |
| Planner review file | `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md` |
| Findings | WB-F01 to WB-F08 all accepted |
| Decisions | WB-D01 to WB-D16 all decided |
| First authorised production wave | R3 only, eight items |
| Parallel work | Chapter 02 plate programme |
| Not authorised | Chapters 27 and 28 beyond proofs; any new allowance line; annotation before R3 closes; Chapter 01 surgery before R7; any report number without its command |

The planner independently reproduced the packet headline counts at implementor `bfe37cd`. The reproduced counts include 387 stations, 392 built SVG figures and 71 below the rendered floor. They also include Chapter 07 at 17 of 17 and Chapter 11 at 13 of 13. The Chapter 01 mega station, 93 allowance lines and entailment reading also reproduced.

## 3. Transcribed decisions WB-D01 to WB-D16

| ID | Planner decision | Exact adopted rule | May prompt use it now | Auditor application |
|---|---|---|---|---|
| WB-D01 | ACCEPT with additions | Seven station classes stand. Add an eighth class, **State case**, at 250 to 500 words. A station above 650 words splits before taking another fact and reports what was removed or moved. Archive is an instruction to divide; a station over 900 words may not remain one teaching unit. | YES | Applied in `04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md` section 3 |
| WB-D02 | ACCEPT | Class bands stand. Core remains 350 to 700 words. Sentence cap 45 words, one claim per sentence, jargon glossed and denominator beside every count. Reading time test is measurable through plate growth plus prose shrink. | YES | Applied in file 04 section 3 |
| WB-D03 | AMEND | Chapter 01 splits inside `01a-trading-company`, `01b-company-rule` and `01c-crown-and-transfer`; no recut and no new files. Divide the mega station first by subject. Renumber station IDs in document order inside each file; gaps are permitted, lettered suffixes and disorder are not after surgery. Carry `REPORT-IMAGES-01.md` so no plate holding a retired image fact is silently dropped. Chapter 01 goes last, in R8 after R7, unless the publisher overrides. | Rules YES; surgery not before R7 | Applied in file 01 G13 and file 03 Chapter 01. Auditor identity note: at `bfe37cd`, the production h2 is `p3-s6` and the legacy anchor named by the planner is `s1-12c`; the surgery report must print both |
| WB-D04 | ACCEPT | Figure identity is **station plus figure slug**, with the generator call recorded. Built ordinal is a report field only. Ordinal to slug migration is R3 work; until it lands, every renumber carries a row diff. | YES | Applied in file 06 section 6 and file 09 |
| WB-D05 | ACCEPT and named | Station counter is `tools/station_words.py`. Render counter will be `tools/check_render.py`, using rendered equals font size times display width divided by viewBox width, floor 11.00 at 980. `tools/book_status.py` must generate `polity/audit/GENERATED-STATUS-01.md`, committed and never hand edited. Every report number names its command. | YES | Canonical density figures adopted in file 01 and matrix file 02; tools named in files 06 and 07 |
| WB-D06 | AMEND | Do not create a second image register. `polity/audit/REPORT-IMAGES-01.md` at `bfe37cd` is the maintained register: 76 rows, 7 served, 34 retired and 35 unused. When maintained, statuses become `served`, `held: <round>, <station>`, `retired`, `deleted`; each file gains sha256; retired rows with a plate reason gain that plate sha256. | YES for path and statuses; no further image work in R3 | Applied in files 01, 04, 06 and 07. Proposed new CSV register withdrawn |
| WB-D07 | DEFER to publisher | The generating hand is undecided. Three rules bind now: no generated scene without an opened fact source and register row; a generated picture may not be the only home of a fact; nobody generates a scene for a station with no sourced fact to pin. Generated scenes say reconstruction. | NO for generation; YES for the three rules | Applied in files 04, 07 and 09 |
| WB-D08 | DEFER with standing default | Prelims default is **UPSC 2016 to 2025** and **MPPSC 2018 to 2025**. Other State commissions enter only where all options and an official key are opened, one column each. An unopened paper is a ledger row, never a card. Publisher may raise the range by amendment. | YES at the default | Applied in file 05 section 4.2 |
| WB-D09 | ACCEPT | Display Chapter 27 uses `28a-prelims-how-and-method`, `28b-prelims-upsc`, `28c-prelims-mppsc`, `28d-prelims-mocks`, `28e-prelims-ledger`, stations `28a-0` to `28e-1`. Display number comes from the blueprint and is checked against page data. Reports print file name and display number as a pair. | YES | Already in file 05; retained |
| WB-D10 | DEFER years; model count ruled | Build **12 facsimile models now**, each on a question posed by the book at the end of a served chapter. Every spine carries **"practice question, not a previous year question"**. A 50 to 70 set waits for R-36 with years, papers and marks. Hindi is at least half the priority set. | YES for 12 practice models within round authority | Applied in files 01, 03 and 05 |
| WB-D11 | ACCEPT | Display Chapter 28 uses `29a-mains-method` to `29e-mains-ledger`, stations `29a-0` to `29e-0`. Display 28 is not the elite document. | YES | Already in file 05; retained |
| WB-D12 | ACCEPT with font decision | Facsimile method is settled: cream `#fbf8f1`, rules every 26 px, margin 64 px, ink `#1c2b4a`, handwriting 16 to 19 px on 26 px leading; Kalam Regular 2.001 under OFL 1.1, two script subsets, `{{A}}` prefix per build, `check_fonts.py` guarding face URLs; answer remains selectable text; one diagram in a 10 mark answer and two in a 15 mark answer; HTML data twin; no arrow typed as a character. Nothing beyond the R4 proof until it passes five questions. | YES, proof only at R4 | Applied in file 05 section 5.4 |
| WB-D13 | AMEND | Pin data lives in `tools/figures_all.py` as one `PINS` table beside its figure. One table generates SVG, page panel and static key inside the same `<figure>`. No script in SVG. One delegated listener in `notes.js`, under 5 KB, keyboard path and `aria-live="polite"`. Three patterns only. `check_annot.py` enforces six fields, unique IDs, key coverage, source or `to verify`, rendered floor and no script survival. | YES as specification; no annotation production before R3 closes | Applied in files 01 and 04 section 10 |
| WB-D14 | ACCEPT with exact instruction | Delete the elite document row at `tools/build_book.py:130` and the matching row at `tools/build_polity.py:152`. Correct `tools/chapter_data_c.py:197` and `tools/make_prompts.py:54` in the same commit. Extend `check_numbering.py`: a planned row may not hold a display number another chapter owns. | YES, R3 item 3 | Applied in file 01 G04 and file 07 R3 list |
| WB-D15 | ACCEPT with E1 addition | Entailment order is E1 numbers, dates and legal absolutes; E2 mechanisms; E3 people and events; E4 interpretation. E1 begins with the **105 served `to verify` marks** and four **R-38** facts: Penal Code as submitted in 1837; March 1931; Karachi ratification of the Gandhi-Irwin Pact; Patel as Congress president in 1931. | YES | Applied in file 06 section 4 |
| WB-D16 | ACCEPT priority; AMEND build order | Priority is P0 truth, P1 missing products and visual floor, P2 explanation rebalance and Chapter 01. Build order is R3 instruments and truth, R4 facsimile proof, R5 Mains method, R6 models, R7 Prelims, R8 backfill plates and scenes with Chapter 01 last, then whole book measurement. Chapter 02 plates run in parallel. | YES | Applied in files 01, 03 and 07 |

## 4. Amendment record

| Amendment ID | Planner commit | Packet files changed by Auditor 2 | Nature of change |
|---|---|---|---|
| WB-A01 | `4503d8026ff71663bb9ed75b9d9c184f3527d8a4` | `00-README-AND-REVIEW-ROUTE.md` | Status changed from draft to planner reviewed; R3 only authority recorded; review and remeasurement baselines added |
| WB-A02 | Same | `01-GAP-ANALYSIS.md`; `02-CHAPTER-BLUEPRINT-MATRIX.csv` | Canonical `station_words.py` density and chapter counts adopted; stale checker and image positions corrected; fill order compressed to R3 to R8 |
| WB-A03 | Same | `03-CHAPTER-BY-CHAPTER-IMPROVEMENT-BLUEPRINT.md` | Chapter 01 surgery rule, Chapter 28 model count and WB-D16 priority/build order applied |
| WB-A04 | Same | `04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md` | State case class, 650 split trigger, deferred generation, maintained image register and `PINS` route applied |
| WB-A05 | Same | `05-MISSING-CHAPTERS-27-28-BLUEPRINT.md` | Prelims standing default, 12 practice models, R-36 gate and Kalam facsimile method applied |
| WB-A06 | Same | `06-RESEARCH-AUDIT-AND-QUALITY-GATES.md` | E1 opening set, canonical counters, slug identity, current checker state and single image register applied |
| WB-A07 | Same | `07-PRODUCTION-ROADMAP-AND-HANDOVER-SYSTEM.md`; `09-IMPLEMENTOR-PROMPT-TEMPLATE.md` | Nine waves replaced by R3 to R8; exact eight R3 items and stop conditions inserted |
| WB-A08 | Same | This file | Sixteen decisions and eight findings transcribed |

The amended auditor commit is the commit that introduces WB-A01 to WB-A08. Its full hash is supplied in the transmittal message to the publisher and planner, because a file cannot contain the hash of the commit that creates its own final bytes.

## 5. Findings WB-F01 to WB-F08

| Finding | Planner decision | Adopted consequence |
|---|---|---|
| WB-F01 counts differ across surfaces | ACCEPT | WB-D05 names counters and generated status |
| WB-F02 71 figures below floor | ACCEPT, confirmed exactly | `check_render.py` is R3 item 4. Eventual rewrite order: Chapter 11 (13), Chapter 23 (13), Chapter 10 (9), Chapter 07 (17 across three pages), Chapter 22 (6) |
| WB-F03 station density extremes | ACCEPT | WB-D01 classes and WB-D03 mega station surgery |
| WB-F04 scene counts unreconciled | ACCEPT | `REPORT-IMAGES-01.md` is the register; reconciled counts are 7 served, 34 retired and 35 unused |
| WB-F05 one bulk prompt would damage local structure | ACCEPT | One round and one bounded packet at a time; chapter packets stay local |
| WB-F06 Chapters 27 and 28 need proofs before scale | ACCEPT | Prelims gold item set and R4 facsimile proof precede scale |
| WB-F07 entailment is the largest truth gap | ACCEPT | WB-D15, opening with 105 marks and R-38 |
| WB-F08 prompts need full addresses | ACCEPT | Repository, planner branch and commit, auditor branch and commit, folder, implementor branch and baseline, page, stations, figure slugs, image IDs and blocks are mandatory |

## 6. First authorised production wave: R3

The planner authorises R3 only, with eight items in this order:

1. Repair `--stale` and prove it in both directions; correct or delete the two surfaces carrying the wrong 18 December 1783 date.
2. Build `tools/check_markers.py`; expand, convert or report the eight unexpanded `<!--PLATE:-->` markers.
3. Delete the elite document rows, correct the two additional string carriers, and extend the numbering check.
4. Build `tools/check_render.py`; order the 71 below floor figures by chapter count.
5. Migrate the allowance ledger from ordinals to station plus figure slug identity, with a row diff.
6. Build `tools/check_annot.py`; prove it on a plate with a pin stripped of its source.
7. Use `tools/check_plate_context.py --strict` for new plates only until R8 makes it green overall.
8. Build `tools/book_status.py` to generate `polity/audit/GENERATED-STATUS-01.md`.

No further image work sits in R3.

## 7. Prompt citation rule after this amendment

Every implementor prompt issued from this packet must cite:

- repository `sindhusinha10-cmyk/mp`;
- planner branch `arena/edcf8c4f-mp` and review commit `4503d8026ff71663bb9ed75b9d9c184f3527d8a4`;
- planner file `polity/blueprints/REVIEW-WHOLE-BOOK-BLUEPRINT-01.md`;
- auditor branch `arena/861081c9-mp`;
- the amended auditor commit supplied with this log, and the folder `polity/audit/WHOLE-BOOK-BLUEPRINT-01/`;
- implementor branch `arena/fee670f7-mp` and the remeasured baseline, beginning from `bfe37cd` unless the prompt records a later head;
- exact page, station IDs, figure slugs, image IDs and research blocks.

A section number without the commits is not an instruction.

## 8. Closure state

| Closure item in planner review | State |
|---|---|
| WB-D01 to WB-D16 decided | Complete in planner review |
| First production wave named | Complete: R3 |
| Auditor 2 transcribes decisions | Complete in this amended packet |
| First implementor prompt cites planner review commit | Pending planner prompt issuance |

No production authority is granted by this log beyond the planner review. In particular, Chapters 27 and 28 remain proof gated.
