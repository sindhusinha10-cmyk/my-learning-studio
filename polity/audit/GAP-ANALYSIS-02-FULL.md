# Gap analysis 02, the full one: what the book has, what it has not, and what it needs

**Planner, 30 October 2026. Measured at `2609ff2`, the implementor head, with every count produced by a command that is printed here.**
This replaces `GAP-ANALYSIS-2026-10-30.md` as the working gap file. That file's four corrections stay valid and are carried forward; this one is the complete picture across all 28 chapters, and it is the first one that measures the pages rather than the plan.

**Read with.** `IMPROVEMENT-ANALYSIS-01.md` (how to raise each chapter) and `BLUEPRINT-CH27-28-TAIL.md` (how to build the two that do not exist).

---

## 1. The book in eight numbers

| Measure | Value | How it was counted |
|---|---:|---|
| Served source pages | **30** | `ls polity/book/src/*.html` minus `README.md` |
| Display chapters built | **23 of 28** | the highest `data-chapter` is 25, and 24 and 26 are drafted but unserved, so the served run is 1 to 23 plus display 25 |
| Words | **238,070** | strip tags, `wc -w` |
| Stations | **364** | unique ids matching `s\d+[a-z]?-\d+` |
| Figures | **392** | `<figure` on the **built** pages |
| Scene images | **7** | `<img` on the built pages |
| Tables | **126** | `<table` in source |
| Preliminary items with four options and a key | **6** | the pattern `(a)...(b)...(c)...(d)` |
| Facts marked `to verify` | **105** | case insensitive grep |
| Interactive elements | **0** | `<details` anywhere in the tree |

**Median words per station: 484. Range 257 to 2,739.** The band in `RULINGS-R2-01.md` is 350 to 700, which most chapters meet and none of the heavy ones do.

---

## 2. The chapter table, measured

`w/st` is words per station. `MP` is mentions of Madhya Pradesh, a rough proxy for the State's case being carried. `tv` is `to verify`.

| # | Page | Words | St | w/st | Figs | Img | Tab | MCQ | MP | tv |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 01a-trading-company | 2,939 | 2 | 1,470 | 16 | 2 | 3 | 0 | 0 | 0 |
| 1 | 01b-company-rule | 16,297 | 8 | 2,037 | 42 | 2 | 18 | 0 | 0 | 0 |
| 1 | 01c-crown-and-transfer | 54,777 | 20 | 2,739 | 116 | 3 | 75 | 4 | 35 | 13 |
| 2 | 02-making-of-constitution | 7,816 | 19 | 411 | 12 | 0 | 2 | 0 | 8 | 3 |
| 3 | 03a-the-assembly | 3,978 | 10 | 398 | 9 | 0 | 2 | 0 | 0 | 0 |
| 3 | 03b-the-charges | 4,861 | 11 | 442 | 6 | 0 | 2 | 0 | 0 | 9 |
| 3 | 03c-the-legacy | 3,078 | 7 | 440 | 1 | 0 | 4 | 0 | 8 | 1 |
| 4 | 05-preamble | 5,671 | 12 | 473 | 8 | 0 | 4 | 0 | 10 | 0 |
| 5 | 06-citizenship | 4,347 | 13 | 334 | 8 | 0 | 0 | 0 | 11 | 2 |
| 6 | 07-union-and-territories | 3,072 | 10 | 307 | 7 | 0 | 0 | 0 | 12 | 0 |
| 7 | 08a-architecture-of-rights | 6,426 | 13 | 494 | 5 | 0 | 0 | 0 | 17 | 5 |
| 7 | 08b-equality-and-freedom | 8,790 | 14 | 628 | 5 | 0 | 1 | 1 | 9 | 6 |
| 7 | 08c-exploitation-religion-minorities | 7,301 | 13 | 562 | 7 | 0 | 0 | 1 | 11 | 6 |
| 8 | 09-dpsp | 3,729 | 11 | 339 | 6 | 0 | 0 | 0 | 9 | 2 |
| 9 | 10-amendment-basic-structure | 2,831 | 11 | 257 | 6 | 0 | 0 | 0 | 8 | 0 |
| 10 | 11-system-of-government | 6,001 | 11 | 546 | 10 | 0 | 0 | 0 | 12 | 3 |
| 11 | 12-union-executive | 8,996 | 15 | 600 | 13 | 0 | 0 | 0 | 10 | 11 |
| 12 | 13-union-legislature | 5,520 | 16 | 345 | 12 | 0 | 0 | 0 | 10 | 0 |
| 13 | 14-state-executive | 3,421 | 11 | 311 | 8 | 0 | 1 | 0 | 15 | 0 |
| 14 | 15-state-legislature | 5,707 | 13 | 439 | 9 | 0 | 1 | 0 | 11 | 0 |
| 15 | 16-supreme-court | 10,488 | 16 | 656 | 11 | 0 | 4 | 0 | 16 | 2 |
| 16 | 17-high-courts | 10,050 | 17 | 591 | 8 | 0 | 3 | 0 | 13 | 7 |
| 17 | 18-emergency | 4,265 | 14 | 305 | 10 | 0 | 1 | 0 | 9 | 0 |
| 18 | 19-centre-state-relations | 14,028 | 20 | 701 | 19 | 0 | 5 | 0 | 18 | 11 |
| 19 | 20-inter-state-relations | 3,644 | 7 | 521 | 4 | 0 | 0 | 0 | 10 | 2 |
| 20 | 21-local-government | 3,938 | 10 | 394 | 6 | 0 | 0 | 0 | 11 | 0 |
| 21 | 22-uts-scheduled-tribal-areas | 3,814 | 9 | 424 | 5 | 0 | 0 | 0 | 19 | 1 |
| 22 | 23-constitutional-bodies | 7,432 | 8 | 929 | 6 | 0 | 0 | 0 | 2 | 4 |
| 23 | 24-non-constitutional-bodies | 10,667 | 17 | 627 | 16 | 0 | 0 | 0 | 14 | 12 |
| 25 | 26-elections-rpa | 4,186 | 6 | 698 | 1 | 0 | 0 | 0 | 14 | 5 |
| | **Total** | **238,070** | **364** | **484** | **392** | **7** | **126** | **6** | | **105** |

**Two rows do the talking.** Display 25, the newest page, has **one figure for six stations** and is the only chapter in the book with fewer than four. Chapter 1's third page has **116 figures, 54,777 words and a station of 2,739 words**, which is five and a half times the median.

---

## 3. The ten gaps, in the order they hurt a candidate

### Gap 1. The two exam chapters do not exist, and they are the reason the book is bought

**Chapter 27, the prelims bank, and chapter 28, the mains lab: zero pages, zero items, zero models.** Blueprints exist (`chapters/27-prelims-question-bank.md`, `chapters/28-handwritten-rule.md`, `chapters/28-mains-answer-lab.md`), and the round files R5, R6 and R7 specify them in full. **Nothing is built.**

**What the book has instead: 6 preliminary items in 238,070 words, on one page out of thirty.** A candidate buying a polity book with no question bank is buying three quarters of what was promised.

**Blueprint: `BLUEPRINT-CH27-28-TAIL.md`, filed with this analysis.** It is the full specification of both chapters, station by station, with the research each needs and the buildable stock measured.

### Gap 2. Chapter 1 is 31 per cent of the book and it is not in the house pattern

**Three pages, 74,013 words, 30 stations, 174 figures, average 2,468 words per station.** There is no station pattern: **zero "answer in twenty seconds", 7 traps in 74,000 words, 6 source blocks, and 4 exam items.** It is a history of the Company and the Crown written as continuous prose, and it is more than twice the length of the fourteen chapters that follow it put together.

**This is the single largest improvement available in the book, and it is not a rewrite.** The material is good and it is already divided into 30 stations. What it lacks is the pattern: a one-line answer per station, a trap pair, a source line and one drill. That is the R8 backfill at scale, and it is the one place where the backfill earns more than it costs.

### Gap 3. 34 scene images are missing from the served chapter 1, and nobody has said why

**Measured, and this is an audit finding, not an improvement note.**

| | main `9bb93b6` | implementor `2609ff2` |
|---|---:|---:|
| Chapter 1 pages | 2 | 3 |
| Chapter 1 words | 50,107 | 70,162 |
| Chapter 1 figures | 128 | 174 |
| **Chapter 1 scene images** | **41** | **7** |

The scene tokens on main sit in `01a-historical-background` (12) and `01b-crown-rule` (29). On the implementor branch chapter 1 has been re-cut into `01a-trading-company` (2), `01b-company-rule` (2) and `01c-crown-and-transfer` (3). **Thirty four pictures that were on served pages are not on served pages now.**

**Either they were retired with a reason, in which case the reason is owed in a report and the images should be named one by one, or they are lost.** The stale built files `polity/book/01a-historical-background.html` and `polity/book/01b-crown-rule.html` still exist with zero images, which suggests a rebuild that emptied them.

**This must be answered before any scene annotation is commissioned**, because annotating seven scenes while thirty four are missing is polishing the wrong three.

### Gap 4. The house station pattern is present on about twelve pages and absent on eighteen

Measured by symptom across the 30 pages:

| Symptom | Pages affected |
|---|---:|
| No "answer in twenty seconds" line | **18** |
| No trap pair | **11** |
| No source block | **18** |
| No exercise item of any kind | **27** |
| Fewer than 5 mentions of Madhya Pradesh | **5** |

### Gap 5. 105 facts are printed with `to verify` against them

**Thirteen of them are in chapter 1's third page, twelve in chapter 24, eleven each in 12 and 19, nine in 03b, seven in 17.** They are honest, and they are 105 open questions. **Their owner is the researcher, not the implementor**, and `RESEARCH-ASKS-2026-10-30.md` holds the ones that have been asked.

### Gap 6. The plates carry less than their tables, and the scenes carry nothing

392 figures, and `PLATE-CONTEXT-STANDARD-01.md` now says what each must carry. **No audit has yet checked a single plate against its table.** The scene layer is emptier: **7 images on served pages, all bare illustrations**, while `INTERACTIVE-SVG-SPEC-01.md` specifies the annotation and `scene-nandakumar.html` proves it. **Zero annotated scenes in the book.**

### Gap 7. Nothing in the book is interactive

**Zero `<details>` elements in 238,070 words.** The three patterns are specified and none is used. The cheapest use is the exam station: a question that opens where it stands costs no script at all.

### Gap 8. Chapters 24 and 26 are drafted and unserved, and 25 is too long per station

Chapter 25 is served at **698 words per station** with **1 figure**. Chapters 24 (10,667 words, 17 stations, 16 figures) and 26 (draft in `polity/`) are the last two content chapters. This is R2's remaining work and it is already ordered.

### Gap 9. Five chapters carry the State thinly

**23-constitutional-bodies has 2 mentions of Madhya Pradesh in 7,432 words**, 01a and 03a have none, 08b and 09 have nine each, and 18-emergency has nine. For an MPPSC paper this is the difference between a chapter that travels and one that does not. **Every chapter carries the State's case is a standing instruction and it is unmet on five pages.**

### Gap 10. The book cannot be trusted to say what it has

There is no single file that says, for each chapter, what it contains and what it is missing, in numbers. **This file is the first attempt, and it should be regenerated by a script, not by hand.**

---

## 4. What done looks like, chapter by chapter

**Done, for a content chapter, at the moment all eight of these are true:**

1. Every station 350 to 700 words, and every station carries the seven pattern elements.
2. Every station has an answer in twenty seconds and, where a confusion exists, a trap pair.
3. Every printed number has a source line or a `to verify` with a date and an ask id.
4. The State's case is on at least one station, named and dated.
5. Every plate carries the five slots of `PLATE-CONTEXT-STANDARD-01.md`, and no plate carries fewer facts than the table it replaced.
6. At least one scene is annotated, with a key that works without script.
7. One drill and one skeleton per station, per R8.
8. Zero dashes, and every checker green.

**Done, for the book, when** chapters 1 to 28 are all served, the prelims bank holds at least 100 verified items, the mains lab holds at least 12 facsimile models, and the whole book measurement has been run once with no chapter unranked.

---

## 5. The order of work, and the reason for the order

| Step | Work | Why here | Owner |
|---:|---|---|---|
| 1 | Answer the 34 missing images | it is a possible fact loss, and everything else waits on it | implementor, before R3 |
| 2 | Chapter 26 served, then 24, at 350 to 700 per station | the last two content chapters, and R2 is open | implementor |
| 3 | Chapter 25 tightened to about 550 per station, 3 to 5 figures | it is the newest and the thinnest | implementor |
| 4 | R3: the four checkers, each proven on a deliberately broken sample | no improvement is trustworthy until it is measurable | implementor |
| 5 | R4 and R5: the facsimile proof, then chapter 28's method half | the mains lab cannot be built before the page is settled | implementor |
| 6 | R6: the models, 12 without R-36 and 50 to 70 with it | the largest single block of missing value | implementor |
| 7 | R7: chapter 27, the prelims bank, with the ledger printed honestly | it is the chapter a candidate turns to first | implementor |
| 8 | R8: backfill, chapter 1 first, then the pattern and the annotation | by then the checkers exist to prove it | implementor |
| 9 | Whole book measurement, then the ranked improvement pass | last, because a measurement before the checkers measures nothing | auditor |

**The reason chapter 1 goes last and not first is a judgement and it is worth stating.** It is the largest gap and the least urgent, because it is teaching and not examining: a candidate loses marks to a missing question bank today, and loses nothing to a chapter that has no trap pair. **It is also the largest single job, and starting with it would delay the two chapters that justify the book.**

---

## 11. Gap 3 answered, and the answer changes the number without changing the gap

**`REPORT-IMAGES-01.md` at `bfe37cd` answers it. 76 files: 7 served, 34 retired, 35 unused, one row each.**

**The 34 were retired, not lost.** Twenty nine name at least one plate, 24 distinct plates; five name prose that survives and a plate that was never drawn. The reasons come from the record: commit **`5204034`** drew the rooms as plates and capped generated pictures at three a page, and its message says the pictures were not deleted. Four duplicate pairs showed one event twice, and the book now shows each once.

**My "69 images displayed nowhere" was arithmetically true and analytically wrong**, and the report says so: 69 was 76 minus the 7 served, which files 34 files that had served at a named station under "unused". **The three-way split is the fact; the subtraction was not.**

**Four facts genuinely live nowhere** and are opened as **R-38** for the researcher: the Penal Code as submitted in 1837, March 1931, the ratification of the Gandhi-Irwin Pact, and Patel as president of the 1931 session.

**Two retired captions contradicted the page, and the page was right in both:** Fox's India Bill was defeated in the Lords on **17 December 1783** and the ministry was dismissed on 18 December; the Joint Select Committee was chaired by **Linlithgow**, not Hoare. **The wrong date still prints on two unserved surfaces**, `polity/figures.html` and `polity/pages/page-1784.svg`, and is to be corrected or deleted.

**And one new gap, found by that report and belonging here: eight `<!--PLATE:-->` markers sit unexpanded in four source pages**, so eight intended pictures are HTML comments in the built book. `build_book.py` expands `FIG:` and `SCENE:` and has never heard of `PLATE:`. **Gap 11 is that the build does not fail on a marker it cannot expand**, and the fix is `check_markers.py`.

---

## 12. Correction: my station density numbers were keyed wrong, and the station is `p3-s6`

**The book's density, on the correct split, is 131 under 350, 183 in band, 73 over 700, 43 over 1,000, median 445, largest 7,366 words.** That is Auditor 2's count at `e544e65` and I reproduce all six exactly.

**My table said 124 / 178 / 79 / 39 with a 381 station base, and the error was mine.** I keyed each part on the first `s`-shaped id inside it. Chapter 01's headings are `p1-s*`, `p2-s*`, `p3-s*`, and **36 stations carry a legacy anchor** such as `<a id="s1-12c">`; my split found the anchor. **A station is its `h2` element's id and nothing else.**

**So the largest station is `p3-s6`, display 1.19, and `s1-12c` is an anchor inside it.** Both identities go in the chapter 01 surgery report.
