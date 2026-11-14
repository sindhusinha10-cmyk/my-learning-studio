# CH02 Representation Review: Prose to Data Conversion for All 46 Stations

Companion files: `polity/work/02/30-representation-map.csv` (the authoritative station by station map) and `polity/work/02/31-clarity-inventory.csv` (every flagged paragraph and sentence with file and line). Baseline scores and evidence are in `polity/audit/CH02-ROUND-01.md`.

## 1. MEASURE

The representation disease, measured on the corrected paragraph rule:

| File | Stations | Prose words | Paragraphs | Para over 45 | Para over 90 | SVG | Tables | Words per visual (prose basis) |
|---|---|---|---|---|---|---|---|---|
| 02-making-of-constitution | 19 | 5,488 | 71 | 63 | 27 | 10 | 0 | 549 |
| 03a-the-assembly | 9 | 2,334 | 36 | 25 | 8 | 8 | 0 | 292 |
| 03b-the-charges | 11 | 4,093 | 70 | 45 | 10 | 6 | 1 | 585 |
| 03c-the-legacy | 7 | 2,153 | 52 | 23 | 2 | 1 | 4 | 431 |
| Total | 46 | 14,068 | 229 | 156 | 47 | 25 | 5 | 469 |

Three structural facts follow from the station table in the CSV map.

First, the chapter most in need of conversion is the first file. In `02-making-of-constitution.html` almost every station is written as three to five paragraphs and almost every paragraph exceeds the ceiling (63 of 71). Stations s2-1, s2-3, s2-4, s2-12 to s2-17 carry no figure and no table at all, so lists of dates, officers, committee names and state members have nowhere to live except inside sentences.

Second, 03a is the best visualised file (one visual per 292 prose words) and still stores its most asked list, the fifteen women members, as a single inventory sentence at s3a-3. Visual frequency alone does not cure inventory prose. The panel type has to match the data shape.

Third, 03c proves the cure works inside this very chapter. Its four tables (ten prelims items, two current affairs windows, source ledger) hold dense facts in scannable form and its paragraph profile is the healthiest of the four files (23 of 52 over the ceiling, only 2 over 90 words). The conversion programme below generalises what 03c and s3b-7 already do well.

## 2. EVIDENCE: THE PANEL GRAMMAR AND THE STATION MAP

### 2.1 The eight permitted panel types, with the Chapter 02 test for each

| Panel | Use it when the prose is hiding | Chapter 02 test question |
|---|---|---|
| Flow | A sequence where each step enables the next | Could the steps be reordered without breaking the fact? If no, it is a Flow. |
| Fork | Two alternatives, two functions or two readings of one fact | Does the paragraph contain "against", "instead" or "the other half"? |
| Matrix | Items that share the same set of attributes | Can every row answer the same three column questions? |
| Ladder | Ascending time or ascending authority | Is the order the argument? |
| Ruler | Parts of a whole with meaningful proportions | Do the numbers sum to a total the student must see? |
| Ledger | Costs and gains that must be weighed to a balance | Does the station end in a verdict that both columns feed? |
| Section Cut | Internal machinery with named working parts | Would a cutaway of the room or the organogram teach it faster? |
| Tile | Parallel dossiers of people, clauses or dates | Is each item independent, with the same three facts each? |

No ninth type is used anywhere in this review. Map result across 46 stations: Matrix 10, Tile 9, Ladder 8, Ledger 5, Ruler 4, Flow 4, Fork 4, Section Cut 2. Priority: 17 stations at P0 (convert in the first implementor round), 17 at P1, 12 at P2 (already sound or closing stations).

### 2.2 Conversion rules that bind every panel

1. No fact may be lost. A converted paragraph is replaced by the panel plus a residue of argumentative prose. The implementor checks the old paragraph against the panel cell by cell before deleting the paragraph. Where a sentence is pure argument (verdicts in s3b-1 to s3b-6, the corollary in s3a-7), it stays as prose and only its evidence moves into the panel.
2. Every panel carries the same furniture as the existing figures: a title line, a "WHAT THIS SHOWS" strip of two sentences at most, and a numbered figcaption. Figure numbering stays sequential within each file.
3. Panel text obeys the writing standard: no cell over 18 words, no sentence over 45 words anywhere, zero em dash and en dash codepoints, dates written in full (29 August 1947, never a two digit year).
4. Jargon that first appears inside a panel still needs its bracketed gloss in the nearest prose line or in the figcaption.
5. SVG text must pass `tools/check_polity.py` overflow and collision checks at A4 print size, following the class and size conventions already used in the four files.
6. Where a P0 panel also lands absent probes, the map lists them in the probes_served column. Landing the panel without landing its probes counts as an incomplete conversion.

### 2.3 File 02: Making of the Constitution (19 stations, 10 at P0)

| Station | Prose words | Para over 45 | Panel | Priority | Conversion in one line |
|---|---|---|---|---|---|
| s2-0 Three dates and one question | 351 | 4 of 4 | Ladder | P1 | Four rung date Ladder (instrument, text, original, law) above the existing five stage figure. |
| s2-1 The demand | 323 | 3 of 3 | Ladder | P0 | Twelve rung demand Ladder 1895 to 1946. This single panel closes twelve absent C1 probes. |
| s2-2 The design: 389 seats | 334 | 4 of 4 | Ruler | P0 | Add the communal sub Ruler 210, 78, 4 inside the existing seat figure family. |
| s2-3 The election of 1946 | 252 | 3 of 3 | Ruler | P1 | Result Ruler 208, 73, 15 with the absent 73 hatched, plus a Fork for the League two decisions. |
| s2-4 The first sitting | 240 | 3 of 3 | Tile | P0 | Six officer Tiles including Frank Anthony, plus 207 and 9 stat Tiles. |
| s2-5 Objectives Resolution | 346 | 4 of 4 | Matrix | P0 | Clause destination Matrix into Preamble lines and Part III homes, with the two missing clauses restored as rows. |
| s2-6 1947: the room changed | 394 | 5 of 5 | Ruler | P1 | Attrition annotation on the existing partition Ruler: minus provinces, minus League, plus states. |
| s2-7 The committees | 363 | 4 of 4 | Matrix | P0 | Eight committees Matrix with mandates, plus the Drafting seven Tile row with both replacement arrows. |
| s2-8 The draft and comment | 289 | 3 of 3 | Flow | P1 | Insert the October 1948 second draft node into the existing production Flow. |
| s2-9 Three readings | 275 | 3 of 3 | Ladder | P0 | Stat Tile strip under the readings Ladder: 165, 114, 141, 7,635, 2,473, about 64 lakh rupees. |
| s2-10 The other Parliament | 268 | 3 of 3 | Fork | P0 | Dual function Fork naming Prasad and Mavalankar over their two houses. |
| s2-11 24 and 26 January 1950 | 196 | 3 of 3 | Flow | P0 | Last sitting Tile strip: 284 signatures, first President, anthem, national song. |
| s2-12 What a constitution was for | 303 | 3 of 3 | Fork | P2 | Mechanism against manifesto Fork with the 1976 stem. |
| s2-13 The Hindi text | 161 | 2 of 2 | Tile | P0 | Originals Tile set: two calligraphers, two illuminators, sheet size, page count, helium home. |
| s2-14 Who did what | 277 | 3 of 3 | Tile | P1 | Nine dossier Tiles replacing two inventory paragraphs. |
| s2-15 The exam lens | 245 | 3 of 3 | Matrix | P2 | Four question forms Matrix with trap pairs. |
| s2-16 Madhya Pradesh | 333 | 4 of 5 | Matrix | P0 | Delegation Matrix with interventions and unit strength. Carries the Bhopal correction (E3). |
| s2-17 Current affairs | 243 | 3 of 3 | Ladder | P2 | Timeline Ladder 2015 to 2025. |
| s2-18 The card | 295 | 2 of 9 | Tile | P2 | Six stat Tiles plus verdict sentences. |

### 2.4 File 03a: The Assembly (9 stations, 4 at P0)

| Station | Prose words | Para over 45 | Panel | Priority | Conversion in one line |
|---|---|---|---|---|---|
| s3a-0 The map | 248 | 4 of 4 | Ladder | P2 | Add flag and anthem rungs to the spine Ladder. |
| s3a-1 The mandate | 336 | 4 of 4 | Ruler | P1 | Annotate the 296 segment with 210, 78, 4 so 03a is the single arithmetic evidence home. |
| s3a-2 Who voted | 296 | 3 of 4 | Flow | P1 | Keep two filter Flow, add electorate Ruler (30 million, 41 million, 173 million). |
| s3a-3 Who sat in the room | 277 | 3 of 3 | Tile | P0 | Fifteen women Tile grid with seat and intervention each, replacing the line 284 inventory sentence. |
| s3a-4 The committees | 198 | 2 of 3 | Section Cut | P0 | Open the Advisory Committee to show all four sub committees (adds Bardoloi and Thakkar). |
| s3a-5 Eleven sessions | 237 | 3 of 3 | Ladder | P0 | Rebuild spine separating adoption from signature (corrects E5). |
| s3a-6 How a clause was made | 261 | 2 of 3 | Section Cut | P0 | Drafting room cutaway with Rau, the seven, Mukherjee and Iengar at their desks. |
| s3a-7 Who was not in the room | 262 | 3 of 3 | Fork | P2 | Keep counterfactual Fork, trim prose to the corollary. |
| s3a-8 The card | 219 | 0 of 8 | Tile | P2 | Six number Tiles. The only station in 02 and 03a already within ceiling: proof the card format works. |

### 2.5 File 03b: The Charges (11 stations, 2 at P0)

This file holds both the model and the worst breach. The model is s3b-7, where eleven defeated amendments live in a real table with date, provision, mover, demand and fate, supported by three figures. The worst breach is s3b-2, which argues three of those same defeats again in prose walls, including the 219 word paragraph at line 225 and the 98 word sentence at line 241. The conversion principle for the whole file is therefore: evidence into panels, verdicts stay in prose.

| Station | Prose words | Para over 45 | Panel | Priority | Conversion in one line |
|---|---|---|---|---|---|
| s3b-0 Six charges board | 154 | 2 of 2 | Matrix | P2 | Already a model Matrix. Keep as exemplar. |
| s3b-1 Not elected | 457 | 6 of 7 | Ledger | P1 | Franchise debits against Article 326 credits, verdict line below. |
| s3b-2 One party | 592 | 5 of 7 | Matrix | P0 | Summary evidence Matrix for due process, language and God. Split the 98 word sentence before anything else. |
| s3b-3 Lawyers document | 362 | 4 of 5 | Ledger | P1 | Pleader form against social content, balanced to the station verdict. |
| s3b-4 Fast and copied | 306 | 4 of 6 | Matrix | P0 | Borrowed features Matrix (source, feature, Indian modification, article). The copied half is currently answered by assertion only. |
| s3b-5 The League absent | 312 | 3 of 5 | Fork | P1 | Legitimacy lost against text gained, merging into the cuts both ways verdict. |
| s3b-6 No social revolution | 392 | 5 of 7 | Ledger | P1 | Deferred items Ledger with later repair years. Lands Article 44 and the Part III against Part IV frame. |
| s3b-7 Defeated amendments | 195 | 2 of 5 | Matrix | P2 | Exemplar. No conversion. Cite as the standard. |
| s3b-8 Social revolution tested | 549 | 6 of 7 | Tile | P1 | Four clause Tiles (promise, who pays, exam sentence) replacing the repeated article paragraphs. |
| s3b-9 What it got wrong | 245 | 4 of 5 | Tile | P1 | Four failure Tiles each with repair instrument and year. |
| s3b-10 The verdict | 529 | 4 of 13 | Ledger | P2 | Authorship against purpose Ledger with the paired Austin balance line. |

### 2.6 File 03c: The Legacy (7 stations, 1 at P0)

| Station | Prose words | Para over 45 | Panel | Priority | Conversion in one line |
|---|---|---|---|---|---|
| s3c-0 What it became | 369 | 6 of 6 | Ladder | P1 | Add the pending Article 44 rung to the completions Ladder. |
| s3c-1 The Mains answer | 414 | 4 of 8 | Flow | P1 | Answer Flow with marks on each step, model text after it. |
| s3c-2 Ten exam items | 191 | 1 of 7 | Matrix | P1 | Add rows for Article 343, amendment counts, Mavalankar and the communal split. |
| s3c-3 Madhya Pradesh | 449 | 5 of 10 | Tile | P0 | Three Tile groups: people, state formation, institutions today. Replaces the MP1 name string. |
| s3c-4 Current affairs | 306 | 3 of 6 | Matrix | P2 | Standardise both windows to one Matrix grammar. |
| s3c-5 The memory hall | 173 | 2 of 3 | Ladder | P1 | Three short Ladders (dates, numbers, sentences). Kills the 72 word sentence at line 393. |
| s3c-6 The ledger | 251 | 2 of 11 | Ledger | P2 | Exemplar Ledger. Add the fact register as a source row after remediation. |

### 2.7 Three worked conversion examples (so the standard is unambiguous)

Example A, inventory sentence to Tile (s3a-3). Before: one sentence naming fifteen women. After: a Tile grid of fifteen cards in reading order, each card carrying name (bold line), province or seat (second line), one recorded intervention (third line, twelve words at most). The prose that remains is two sentences: why nine on the first day became fifteen over the life of the House, and what the record cannot show about occupations. No name is lost and every name gains two examinable facts.

Example B, date wall to Ladder (s3a-6, line 670, 178 words, nine dates). After: the Section Cut carries the machinery and a date rail under it carries 13 December 1946, 22 January 1947, 29 August 1947, February 1948, 15 November 1948, 17 October 1949, 26 November 1949, 24 January 1950, 26 January 1950. The remaining prose states the one analytical point of the paragraph: two thirds of the sitting days went on clause by clause argument, so the haste charge is about the calendar and not the work.

Example C, verdict prose protected (s3b-1). The three answers to charge one are argument, not data, and stay in prose. Only the numbers move: the Ledger debit column carries one adult in six, indirect election, 93 nominated seats; the credit column carries Article 326 and the rise from about 41 million to about 173 million electors. The existing verdict paragraph then follows the Ledger unchanged in substance, with its sentences split to ceiling.

## 3. DELTA

This review is issued with Round 01, so its opening position is the Round 01 baseline: 156 paragraphs over 45 words, 47 over 90 words, 12 inventory sentences, 25 SVG figures and 5 tables across 46 stations.

Expected movement if the 17 P0 and 17 P1 conversions are executed to specification:

| Measure | Now | After P0 only (estimate) | After P0 and P1 (estimate) |
|---|---|---|---|
| Paragraphs over 45 words | 156 | About 95 | Below 60 |
| Paragraphs over 90 words | 47 | About 15 | 0 |
| Inventory sentences | 12 | 4 | 0 |
| Figures plus tables | 30 | About 47 | About 60 |
| Fact probes Absent | 44 | Below 10 | 0 |
| Fact probes Worked | 96 | About 145 | 173 or more |

Estimates are computed from the CSV map: each P0 station conversion removes on average three to four over ceiling paragraphs and lands the probes in its probes_served column. Round 02 will replace every estimate with a re-run of `clarity_scan.py` and `missed_facts.py` on the patched files. A conversion that reduces paragraph counts while dropping a probed fact will be scored as a regression, not as progress, under the no fact may be lost rule.
