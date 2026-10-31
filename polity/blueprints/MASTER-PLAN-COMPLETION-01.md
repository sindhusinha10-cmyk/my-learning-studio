# The completion plan: from here to a press ready book

**Planner, 1 November 2026. This is the last plan file. Every round it names exists in the repository with a command and an acceptance test.**
**Measured state: implementor `arena/fee670f7-mp` at `53d576e`, 32 served pages, 26 of 28 display chapters. Planner branch at `2bd940a`.**

## 1. Where the book actually is, in numbers

| | Now | At press |
|---|---:|---:|
| Served pages | **32** | **49** |
| Display chapters | **26 of 28** | **29 of 29** |
| Stations | 387 | **436, computed** |
| Words | about 172,000 | about 245,000 |
| Article ledger rows | **503, built** | 503 printed |
| Missing facts register rows | **374, 0 closed** | 374, 0 untriaged |
| Current affairs events in the register | 0 | at least 40, each sourced |
| Cross link blocks | **0 of 32** | 30 of 30 chapters |
| Figures below the 11 pixel floor, measured at the column | **325** | 0 |
| Plates with a declared context | **8 of 234** | 234 |
| Image files | **76, of which 9 served** | 9 served, 57 deleted, ledger reconciled |
| Keyed preliminary items | **6** | every item keyed, with four options |
| Facts marked `to verify` | **117** | a named list, each dated, none undated |
| OCR pages read | **26 of 859** | 859 |
| Interactive elements | **0** | not required for press |

**Read that table as the work order. Everything in the right column is a gate, not an aspiration.**

## 2. The final sequence, nine rounds, in this order

**The order is not a preference. Each round is placed where it is because a later round would otherwise do the same work twice.**

| # | Round | What it delivers | Depends on | Size |
|---|---|---|---|---|
| **1** | **R3**, build sheet at `polity/blueprints/R3-IMPLEMENTATION-01.md` | the four standing gates reported, the elite rows fixed, the two dead markers resolved, **`check_render.py`**, **the figure number gate with the 14 holes on `01c` closed**, the ledger keyed to slugs, **`check_annot.py`**, `--strict` for new plates, `book_status.py`, **`check_selfcontained.py`**, **the image ledger gate** | nothing, **open now** | 10 items, 4 new tools |
| **2** | **R4** | the handwritten facsimile proof, one page, Kalam, at 1200, 768 and 360 | R3 | 1 page, 1 diagram, 0 images |
| **3** | **R11** | **the shelf closed:** OCR 859 pages, the 374 register rows triaged to zero, the coverage map, the four authority disagreements | runs in parallel from today; R3 not required | research only, no chapter edit |
| **4** | **R9** | **current affairs:** the register, at least 40 dated events, **a dated paragraph at the end of every content station**, the eight thin pages fixed | R11 for two rows | about 183 paragraphs, 11,000 to 22,000 words |
| **5** | **R5** | display 28's method half, `29a-0` to `29a-3` | R4, R9 | 4 stations, 2 figures |
| **6** | **R6** | display 28's banks, **12 facsimile models**, each labelled practice | R5 | 5 files, 12 models |
| **7** | **R7** | display 27, the prelims bank, nine stations, the stock printed as it is | R9 | 9 stations, 3 figures |
| **8** | **R10** | **cross links:** three to five per chapter, each with a reason sentence, the link matrix printed | R9, because a link may not point at a station that moved | 30 blocks, about 65 links |
| **9** | **R12** | **chapter 04, article by article:** 503 entries, the dot map, seven pages, 31 stations, three ledgers | R10, R11 | 31 stations, 22,000 words, 8 plates |
| **10** | **R8F** | **the figure floor: the viewBox re-based to the real column, a 1.5 type scale, 21 hand fixes, and the 13 hand plates redrawn or moved to prose** | R12, because a new plate built before the layer is re-based is built wrong twice | 325 figures, 9,769 runs |
| **11** | **R8** | the pattern backfill, the seven flags, the names into plates, the scenes, **the 71 rewrites**, chapter 01's surgery, **then the image deletion commit, last** | every round above | 183 stations, 71 figures, 1 deletion commit |
| **12** | **R13** | **the press audit:** no new content, every gate read fresh, the definition of done printed | R8 | 1 commit, 0 edits unless a gate is red |

**Twelve commits, twelve reports, no round inside another round.**

## 3. The three lanes, so the calendar is not serial

**One implementor cannot do all eleven rounds alone, and does not need to.**

| Lane | Who | Rounds | What must never cross the lane |
|---|---|---|---|
| **Content** | the implementor, one round one commit | **R3, R4, R5, R6, R7, R9, R10, R12, R8** | **may not write a research block, may not invent a source** |
| **Research** | the researcher, proposals only, `STATUS: proposed` | **R11** and research items **R-34 to R-42** | **may not edit a chapter file** |
| **Judgement** | the planner | rulings on every report, the register triage, the correction of this plan | **may not edit a chapter file** |
| **Measurement** | the auditor, read only, on a fresh `git archive` | **R13** and any gate re-read | **may not edit anything** |

**Research can start today and is the only lane that can.** R11 needs no chapter and no round.

## 4. What has to be researched, and it is now a fixed list

| Item | What it opens | Blocks |
|---|---|---|
| **R-34** | UPSC prelims papers, 2016 to 2025 | R7 |
| **R-35** | MPPSC and other commissions, four options and official keys | R7 |
| **R-36** | both mains banks | R6's scale up to 50 models, not the 12 |
| **R-37** | the marks to words bands for both services | R5's `29a-2` |
| **R-38** | the four orphan facts, Penal Code 1837 first | R8's register |
| **R-39** | the OCR corpus, 859 pages | R11, R9's two rows |
| **R-40** | the coverage map and the four disagreements | R11 |
| **R-41** | 503 Article headings against print, and **Articles 315 and 316 from print** | R12 |
| **R-42** | about 120 cases, each opened | R12's case ledger |

**Nine items, and six of them are single searches that a researcher can close in a day.**

## 5. The definition of done, and it is eleven numbered gates

**The book is finished when all eleven read green on the same commit, in one run, printed in the R13 report.**

1. **Every gate exits 0 without a pipe:** `check_plates`, `check_units`, `check_chapter`, `check_keys`, `check_render`, `check_annot`, `check_plate_context --strict` on new plates, `check_selfcontained`, `check_dated`, `check_links`, and the image ledger gate.
2. **29 display chapters, 49 pages, every one served**, and `build_book.py` exits 0 with its index regenerated.
3. **503 Article entries printed, and `503 = 395 + 108` printed on the page.**
4. **The 374 register rows are all closed**, zero `untriaged`, and the count by state is printed.
5. **At least 40 current affairs events, 2020 to press, each with an opened source, and zero rows without one.**
6. **Every content chapter carries three to five links**, each with a reason sentence of 25 to 40 words.
7. **Allowance ledger at 93 lines or fewer**, with a row diff showing no growth.
8. **Zero figures below 11.00 rendered pixels at the page's own column, out of 392**, proved by `check_render` exiting 0, and every plate built after November 2026 declares its context with the 226 undeclared recorded as findings.
9. **Images: 9 served, 57 deleted in one commit at the end of R8**, sha256 per file, the ledger row changed in the same commit, **and the three gates green before it runs**.
10. **Zero em dashes and zero en dashes** on every file written, checked bytewise.
11. **A named `to verify` list**, each row dated, with no row undated and none that changes a mark scheme.

## 6. The four things only the publisher can decide

**These do not block R3, R4, R11, R9, R5, R6, R7 or R10. They block R8's picture programme and the press date.**

| Decision | Why it blocks | Default if not taken |
|---|---|---|
| **Image generation on or off** | 57 files wait for it, and no new picture may be made before the ruling | **off**: the 57 are deleted at the end of R8, no picture is made |
| **The press date** | **It fixes the current affairs cutoff.** A book that says "to press" needs one | **31 March 2027**, printed as the cutoff, and the register stops there |
| **Urdu or Hindi only for the State models** | R6's Hindi page count | **Hindi at least half the priority set**, Urdu not attempted |
| **The State case in chapter 04** | ruled below, but a publisher may overrule | **where a story exists**, with a floor of four in the chapter |

## 7. The rulings I am making now, so no round is waiting on me

1. **The State case sits where a story exists.** Chapter 04 carries it at A, at 14 and 15 with Ladli Behna, at 244 with the Fifth Schedule, and at 21 with the panchayat elections. **Floor four, no forced fact.** Article 366 gets none, because inventing one would be a lie.
2. **The plain numbered Articles are the spine of the dot map; the 108 lettered ones are chips.** No plate carries 503 labels in one grid.
3. **A current affairs paragraph is 60 words normally and 120 at most**, and it goes at the end of the station, not in a separate block.
4. **R9 before R8.** R8 rewrites plates; rewriting before the dated paragraphs land means rewriting twice.
5. **R12 takes display 04**, because 04 is the only vacant number and the 25 built pages keep theirs.
6. **The 12 mains models are enough for press.** 50 to 70 is a second edition, after R-36 lands.

## 8. The four risks, each with the gate that catches it

| Risk | What it looks like | The gate that catches it |
|---|---|---|
| **A register row closed by assertion** | "333. The President's assent" with no page read | `check_dated` and the register's `source` column, plus the R13 spot read |
| **The OCR trusted as a source** | a sentence citing OCR text as if it were the printed page | the standing rule that OCR locates and never cites, checked in the R11 report |
| **Chapter 04 becoming a commentary** | an entry running to 200 words and restating chapter 08 | the 650 word station rule and the sixth line resolving to a station id |
| **The plan drifting again** | a round that adds a round | **this file is the closed list: eleven rounds, no twelfth without a ruling that names what it displaces** |

## 9. The next three commits, so the first week is unambiguous

| Order | Who | The commit |
|---|---|---|
| **1** | researcher | **R11.1**, the OCR corpus and the first 100 register rows triaged, `STATUS: proposed` |
| **2** | implementor | **R3**, closed completely, with the 14 plate promises resolved one of three ways and the 14 figure holes gone |
| **3** | implementor | **R4**, the facsimile proof page, with the three renders and the seven marks |

**Nothing else starts until those three exist.** The rest of the sequence is in section 2 and does not need another prompt.

## 10. The one sentence

**The book is eleven rounds from press: four instruments, three products, one map, one chapter, one backfill, one audit, and the only thing that stands between the plan and the work is that R3 has not been closed yet.**

## 11. The arithmetic at press, corrected, and what is still outside the eleven rounds

**An earlier line in this file said 36 pages and about 470 stations. That was arithmetic done in the head and it was wrong. Computed from the blueprints:**

| | Now | Added by the rounds | At press |
|---|---:|---:|---:|
| Served pages | **32** | **17** (7 for `04a` to `04g`, 5 for `28a` to `28e`, 5 for `29a` to `29e`) | **49** |
| Display chapters | 26 | 3 (04, 27, 28) | **29** |
| Stations | 387 | **49** (31 in chapter 04, 9 in 28, 9 in 27) | **436** |
| Words | about 172,000 | about 69,000 (15,000 current affairs, 22,000 chapter 04, 12,000 the two tail chapters, 20,000 the backfill) | **about 241,000** |

### 11.1 What the eleven rounds do not finish, and it is deliberate

**The rounds finish the plan. They do not finish every possible edition of the book. These are outside them by ruling, not by oversight:**

| Item | Why it is outside | Where it lives |
|---|---|---|
| **38 to 58 more mains models** | the book prints **12**, each labelled practice; 50 to 70 needs both banks opened | **R-36**, second edition |
| **The prelims item cards** | **zero are buildable today** because no item has four printed options and an opened key; chapter 27 prints that fact about itself | **R-34, R-35** |
| **Urdu models** | Hindi is ruled for the first edition | second edition |
| **New scene images** | frozen until the publisher rules | publisher decision |
| **Print production** | DTP, proof read, ISBN, and the permissions question about the 30 volumes in `polity/resource`, which are published files committed to a public repository | **outside the plan and worth a decision now** |

### 11.2 The percentage, in one table, with the weighting stated

**Weights are the planner's, and they are stated so they can be argued with: content 40, evidence 20, instruments 15, the two tail products 15, plates and images 10.**

| Dimension | Weight | After the eleven rounds | Weighted |
|---|---:|---:|---:|
| Content written, pages served | 40 | **100** | 40.0 |
| Evidence: register closed, current affairs sourced, coverage map | 20 | **100** | 20.0 |
| Instruments: eleven gates, selftests, status file | 15 | **100** | 15.0 |
| The two tail products | 15 | **85**, structurally whole, item cards empty without R-34 and R-35 | 12.8 |
| Plates, figures, images | 10 | **90**, the floor cleared and the 57 deleted, no new pictures | 9.0 |
| **Total** | **100** |  | **96.8** |

**So: about 97 per cent of this plan, and about 85 per cent of the book a publisher would print**, because the item bank, the extra models, Urdu and print production are not in the plan at all.

**That gap is the honest answer to "how much is left". The last 15 per cent is not writing, it is opening sources that the repository does not yet contain.**
