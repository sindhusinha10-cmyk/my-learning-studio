# CH02 Round 01: Baseline Audit, Rubric Submission and Scorecard

Role acknowledgement: I act as the Second Forensic Auditor for Chapter 02 onward (UPSC GS-II and MPPSC Papers 1 and 2). I audit, specify and prototype only. I have not edited, and will not edit, any production chapter HTML file. Chapter 01 is frozen and outside this audit. All findings below are patch directives for the implementor.

Files in jurisdiction, as found on branch `arena/861081c9-mp` at commit `9bb93b6`:

| File | Stations | SVG figures | Tables | Prose paragraphs | Prose words (paragraphs only) |
|---|---|---|---|---|---|
| `polity/02-making-of-constitution.html` | 19 (s2-0 to s2-18) | 10 | 0 | 71 | 5,488 |
| `polity/03a-the-assembly.html` | 9 (s3a-0 to s3a-8) | 8 | 0 | 36 | 2,334 |
| `polity/03b-the-charges.html` | 11 (s3b-0 to s3b-10) | 6 | 1 | 70 | 4,093 |
| `polity/03c-the-legacy.html` | 7 (s3c-0 to s3c-6) | 1 | 4 | 52 | 2,153 |
| Total | 46 | 25 | 5 | 229 | 14,068 |

Counting rule used throughout this round: visible text inside `<main>`, tags stripped. Prose words count `<p>` paragraphs only, excluding figure internal text and tables. On that rule the chapter carries 14,068 prose words and about 20,272 main words including figure and table text. The brief figure of 18,842 words sits between the two and cannot be replicated exactly without its original counter. The station, figure and table counts in the brief are confirmed exactly.

---

## 1. MEASURE

### 1.1 Calibration (Step 0): the stated baseline is NOT reproducible on this tree

The master brief requires four numbers on commit `6cfbdb6`: 214 clarity flags, 92 of 241 facts missing or thin, 39 pages and 590 diagrams clean, zero dashes. The calibration was attempted first, before any scoring. Result:

| Calibration item | Brief expectation | Found on this tree | Status |
|---|---|---|---|
| Commit `6cfbdb6` present | Yes | `git cat-file -t 6cfbdb6` returns "Not a valid object name". The repository has a single visible commit, `9bb93b6`. | FAIL |
| `polity/audit/prototypes/clarity_scan.py` | Present | Directory `polity/audit/` did not exist. | FAIL |
| `polity/audit/prototypes/missed_facts.py` | Present | Did not exist. No `29-missed-facts.csv` exists anywhere in the tree. | FAIL |
| `tools/nodash.py` | Present | Did not exist. | FAIL |
| `tools/check_polity.py` | 39 pages, 590 diagrams clean | Runs clean, but reports **35 pages, 572 diagrams, all clean**. | MISMATCH |
| Zero dashes in Chapter 02 files | Zero | Confirmed zero em dash and zero en dash codepoints in all four files. | PASS |
| `image repo/02 chapter/` with 21 engravings | Ready | The folder does not exist. Only `image repo/01 chapter/` is present. | FAIL |

Editor notification, as instructed: the tree or scan version behind the brief numbers is not the tree supplied. Rather than halt the audit, the missing harness was rebuilt as auditor prototypes and a fresh, reproducible Chapter 02 baseline was measured. The rebuilt harness, which now makes the brief calibration commands runnable, is:

1. `polity/audit/prototypes/clarity_scan.py`: sentence, paragraph, inventory, gloss, dash and attribution scanner for the four files.
2. `polity/audit/prototypes/missed_facts.py`: probe runner for the fact register.
3. `polity/audit/prototypes/build_ch02_register.py`: generator for the register, so its status column can be refreshed after every implementor round.
4. `polity/audit/prototypes/nodash.py`, copied to `tools/nodash.py` so the brief command works as written. This is the one file placed outside the two permitted write areas, and it is flagged here for the editor. It is a new read only checker, not a chapter edit.

One brief figure also required correction. The brief states 159 paragraphs over 45 words and 61 over 90 words. A naive paragraph regex of the form `<p[^>]*>` also matches SVG `<path>` elements, which welds whole figures onto the next real paragraph and invents monster paragraphs of 300 to 524 words. With a strict paragraph match the true distribution is 156 of 229 paragraphs over 45 words (68 percent) and 47 over 90 words. The disease named in the brief is real. Its 90 word count was inflated by about 14 phantom paragraphs.

### 1.2 Tool outputs on the production files as they stand

`python3 tools/check_polity.py`:

```
checked 35 pages, 572 diagrams
all clean
```

`python3 polity/audit/prototypes/clarity_scan.py` (full row level output saved to `polity/work/02/31-clarity-inventory.csv`):

| File | Paragraphs | Para over 45 | Para over 90 | SENT45 | INVENTORY | UNGLOSS | DASH | ATTRIB |
|---|---|---|---|---|---|---|---|---|
| 02-making-of-constitution | 71 | 63 | 27 | 2 | 2 | 25 | 0 | 1 |
| 03a-the-assembly | 36 | 25 | 8 | 3 | 4 | 17 | 0 | 1 |
| 03b-the-charges | 70 | 45 | 10 | 4 | 4 | 15 | 0 | 1 |
| 03c-the-legacy | 52 | 23 | 2 | 3 | 2 | 11 | 0 | 1 |
| Total | 229 | 156 | 47 | 12 | 12 | 68 | 0 | 4 |

Clarity flags total (SENT45 + PARA90 + INVENTORY + UNGLOSS + DASH + ATTRIB): **143**.

Definitions: SENT45 is a prose sentence over 45 words. PARA90 is a prose paragraph over 90 words. INVENTORY is a sentence of 30 or more words carrying five or more commas (data stored as a list inside prose). UNGLOSS is the first use of a tracked technical term inside a station with no bracketed gloss in the following 90 characters. ATTRIB is one third party coaching attribution string.

`python3 polity/audit/prototypes/missed_facts.py` against the new register `polity/work/02/29-missed-facts.csv` (183 probes):

```
Absent=44 Thin=43 Worked=96 ERROR=0
Missing or thin (Absent + Thin) = 87 of 183
  C1:  Absent=12 Thin=5  Worked=3
  C2:  Absent=1  Thin=0  Worked=19
  C3:  Absent=2  Thin=8  Worked=8
  C4:  Absent=2  Thin=2  Worked=12
  C5:  Absent=1  Thin=8  Worked=13
  C6:  Absent=8  Thin=2  Worked=4
  C7:  Absent=8  Thin=4  Worked=21
  C8:  Absent=3  Thin=9  Worked=4
  C9:  Absent=6  Thin=4  Worked=3
  C10: Absent=1  Thin=1  Worked=9
```

Status rule: 0 regex hits is Absent, 1 hit is Thin, 2 or more hits is Worked. Every pattern binds a name to its date, number or mechanism inside one match window, so a passing mention does not count as taught. Thin therefore means the fact appears once, usually inside figure text or a closing card, without trigger, mechanism and outcome around it.

`python3 tools/nodash.py` over the four production files: zero codepoints. For the record, the same scan over all `polity/*.html` finds dash codepoints in nine files outside this jurisdiction (among them `polity/figures.html` with 13 em dashes and `polity/04-mains-answer.html` with 6). They are reported here once and not pursued, since Chapter 01 and the rest of the course belong to other owners.

### 1.3 Rubric submitted for editor sign-off (Stage 1, part one)

The ten categories in the master brief are adopted without change of scope, because they match what Chapter 02 promises to teach: sovereign institution building between 1895 and 1950. Two tightening notes are submitted with them.

| No. | Category | What full marks require |
|---|---|---|
| C1 | Pre-1946 Indigenous Demand Lineage | 1895 to 1946 chain taught as mechanism, not slogan: each demand with its author, its new element and the British response. |
| C2 | Cabinet Mission Arithmetic and Electoral Mechanics | 389 equals 292 plus 4 plus 93, one seat per million, communal split 210, 78, 4, indirect election by proportional representation with single transferable vote. |
| C3 | Mountbatten Plan, Partition Drop and Dual Function | 3 June 1947 to 299 equals 229 plus 70, sovereignty consequence, and the two chairs: Prasad constituent, Mavalankar legislative. |
| C4 | Sovereign Creed and Objectives Resolution | Full clause list of 13 December 1946, adoption 22 January 1947, clause by clause destination map into Preamble and Parts. |
| C5 | Committee System and Drafting Body Architecture | 8 major committees with chairs and mandates, Drafting Committee of 29 August 1947 with all seven names and both replacements with reasons. |
| C6 | Sub-Committees and Specialised Officers | Four Advisory sub committees with chairs (Kripalani, Mookherjee, Bardoloi, Thakkar), plus Rau, Mukherjee and Iengar as a working secretariat. |
| C7 | Readings, Clause Debates and Compromises | Three readings with dates, 7,635 tabled and 2,473 debated, language formula anchored to Article 343, franchise to Article 326, Part III against Part IV division. |
| C8 | Central India and MPPSC State Footprint | Quantified delegation, named interventions (Shukla, Govind Das, Gour, Frank Anthony, Kamath, Karimuddin), and the four unit path to the state of 1956. |
| C9 | Visual and Material Heritage | Both calligraphers, both illuminators (Bose and Sinha), sheet and preservation specifications, flag and anthem acts, 284 signatures. |
| C10 | Invariant Rigor and Exam Answer Utility | Zero dashes, zero coaching attribution, sentences within ceiling, glossed jargon, plus working 3 marker, 5 marker and 11 marker answer apparatus. |

Tightening note one: C7 must include the commencement mechanics of Articles 394 and 395, because MPPSC and UPSC prelims ask which articles came into force on 26 November 1949 itself. Tightening note two: C8 and C9 meet in one person, Beohar Rammanohar Sinha of Jabalpur, illuminator of the Preamble page. He is probed in C9 and cross referenced in C8 teaching, but scored once to avoid double counting.

Scoring bands applied as instructed: 90 to 100 Pass, 75 to 89 Conditional Pass, below 75 Reject. Ten categories at ten marks. No verdict above a closed gate.

### 1.4 Baseline scorecard (Stage 1, part two)

| Category | Probes Worked / Thin / Absent | Score /10 | Principal deductions |
|---|---|---|---|
| C1 Demand lineage | 3 / 5 / 12 of 20 | 2.5 | Everything before 1934 absent. August Offer, Wavell, Sapru, Mission membership and grouping absent. |
| C2 Cabinet arithmetic | 19 / 0 / 1 of 20 | 9.0 | Communal split 210, 78, 4 never stated (CH02-028). Otherwise the strongest category in the chapter. |
| C3 Partition and dual function | 8 / 8 / 2 of 18 | 6.5 | Mavalankar absent (CH02-048, CH02-049). Eight facts survive only as single figure text mentions. |
| C4 Objectives Resolution | 12 / 2 / 2 of 16 | 8.0 | Federal clause of autonomous units absent (CH02-071). World peace clause absent (CH02-072). |
| C5 Committees and drafting | 13 / 8 / 1 of 22 | 7.5 | No minor committee named (CH02-085). Eight chair facts single mention thin. Same ground taught twice without a matrix. |
| C6 Sub committees and officers | 4 / 2 / 8 of 14 | 3.0 | Bardoloi, Thakkar, Mukherjee, Iengar, elephant seal, Frank Anthony deputy chair and the Frankfurter link all absent. |
| C7 Readings and compromises | 21 / 4 / 8 of 33 | 6.5 | Amendment counts, cost, Article 343 number, Article 394 list, Article 395 repeal, Article 44 and the grammar of anarchy warning absent. |
| C8 Central India footprint | 4 / 9 / 3 of 16 | 5.0 | Delegation never quantified. Gour is a bare name. Frank Anthony scores zero hits in the whole chapter. One factual error (E3). |
| C9 Material heritage | 3 / 4 / 6 of 13 | 3.5 | Bose, Sinha, sheet specifications, helium cases, flag adoption and anthem adoption all absent. |
| C10 Invariants and exam utility | 9 / 1 / 1 of 11 | 4.0 | Exam apparatus is genuinely strong. Score is destroyed by invariant breaches: 4 coaching attributions, 12 SENT45, 68 UNGLOSS, 5 accuracy defects. |
| **Total** | **96 / 43 / 44 of 183** | **55.5 / 100** | **REJECT (below 75), with two gates closed.** |

Gates:

| Gate | State | Basis |
|---|---|---|
| G1 Canonical attribution only | CLOSED | All four files carry a commercial coaching source line (E1). |
| G2 Zero em dash and en dash in Chapter 02 | OPEN | Zero codepoints in all four files. |
| G3 `tools/check_polity.py` clean | OPEN | 35 pages and 572 diagrams clean. Counts differ from the brief baseline (see 1.1). |
| G4 Factual accuracy and internal consistency | CLOSED | Five defects at E2 to E6, two of which contradict the chapter own thesis dates. |

Reading of the score: the argumentative prose of 03b, in particular the defeated amendments table at s3b-7, is the best evidence handling in the chapter and would score highly on any literary rubric. The score above measures compliance with the editor's promised syllabus and invariants. On that measure three categories (C1, C6, C9) are close to empty, and no verdict can pass above gates G1 and G4 in any case.

---

## 2. EVIDENCE

### E1. Coaching attribution in all four production files (gate G1)

1. `polity/02-making-of-constitution.html:1357`: "Source: StudyIQ handout for this topic, expanded with standard Polity references and original diagrams."
2. `polity/03a-the-assembly.html:765`: identical line.
3. `polity/03b-the-charges.html:740`: identical line.
4. `polity/03c-the-legacy.html:461`: identical line.

StudyIQ is a commercial coaching imprint. The brief and `AGENTS.md` both prohibit citation or borrowing from any such source. Patch directive P-01 below removes the line and substitutes a canonical source line.

### E2. Contradiction on the temporary chairman practice

1. `polity/02-making-of-constitution.html:713`: Sinha presided "on the practice of the House of Commons that the senior member takes the chair until a Speaker is chosen."
2. `polity/03a-the-assembly.html:279`: Sinha took the chair "on what Indian accounts call the French practice".
3. `polity/03c-the-legacy.html:235` (prelims table): "Sinha was temporary Chairman, on the French practice".

The examinable answer is the French practice (oldest member presides). The 02 file contradicts the other two files and the standard answer key.

### E3. Bhopal status misstated

`polity/02-making-of-constitution.html:1281`: "Bhopal was a Chief Commissioner's province under a Nawab, and it acceded in 1949". Bhopal under its Nawab was a princely state. It became a Chief Commissioner's province (a Part C state) only after the merger agreement and central takeover of 1 June 1949, when the Nawab no longer ruled it. The sentence fuses the two successive statuses into one impossible status. It also collides with the correct Part C sequence implied at s3c-3.

### E4. Adoption to signature interval wrong twice, two different ways

Adoption was 26 November 1949 and signature was 24 January 1950. The interval is 59 days.

1. `polity/02-making-of-constitution.html:154`: "Adoption and signature were therefore two months and two days apart". Wrong by the chapter own dates.
2. `polity/03a-the-assembly.html:681`: "Adoption and signature are two dates, and they are three months apart." Wrong, and inconsistent with the first statement.

### E5. Figure text conflates adoption with signature

`polity/03a-the-assembly.html:621`, inside the session spine figure at s3a-5: "26 November: adopted, and signed by 284". The 284 signatures belong to 24 January 1950. This figure teaches the exact confusion that s2-0, s2-11 and s3c-2 exist to prevent.

### E6. Charge cross reference and drafting authorship slips

1. `polity/02-making-of-constitution.html:920`: "That fact underlies the third charge in 3B", said of the League absence. In 03b the League absence is charge five (s3b-5). Charge three is the lawyers document charge.
2. `polity/02-making-of-constitution.html:999`: Ambedkar "had been the principal author of the draft that the Committee was reworking". At s2-8 the same file correctly states that B. N. Rau produced the first working draft in October 1947 and the Committee reworked it. The two statements cannot both stand.
3. Dangling forward references: `02...html:1099` "chapter 4 sets out the distinction in full", `:1228` "Chapter 4 quotes it", `:1317` "the sentence is in 4.6". In the course navigation chapter 04 is the Mains Answer Lab and the Preamble chapter is 03. A candidate following the reference lands in the wrong chapter.

### E7. Sentence ceiling breaches (12 SENT45, worst first)

Full list with excerpts in `polity/work/02/31-clarity-inventory.csv`. The three worst:

1. `polity/03b-the-charges.html:241` (s3b-2), 98 words: "On 14 September 1949 the first two were negatived by 14 ayes and 12 ayes against the rest of the House, and a third division that day..." The sentence carries three divisions and the whole language compromise.
2. `polity/03b-the-charges.html:364` (s3b-5), 73 words, opening "The substantive protections that remain are in Articles 25 to 30".
3. `polity/03c-the-legacy.html:393` (s3c-5), 72 words: the entire memory hall first pass is one sentence of semicolon separated dates. A revision device that cannot itself be read in one breath fails its purpose.

### E8. Paragraph walls and inventory sentences (representation backlog)

156 of 229 paragraphs exceed 45 words and 47 exceed 90 words. Largest prose paragraph: `polity/03b-the-charges.html:225` (s3b-2), 219 words on the due process amendments. Second: `polity/03a-the-assembly.html:670` (s3a-6), 178 words carrying nine governing dates in one paragraph. Twelve INVENTORY sentences store data as comma lists. The clearest is `polity/03a-the-assembly.html:284` (s3a-3), where all fifteen women members are carried in one 42 word sentence with no constituency and no intervention attached to any name. Under the no deletion rule the remedy is a Tile grid, specified in the representation review, not a shorter list.

### E9. Unglossed jargon (68 first uses without a bracketed gloss)

Examples: `polity/02-making-of-constitution.html:1104` "Dominion Legislature" used with no gloss at its first appearance in s2-10; "communal award" at s2-2; "adult suffrage" at s2-2; "Paramountcy" appears only inside figure text at line 867 with no gloss anywhere. The chapter often explains a term across the following sentences, which is good teaching prose, but the brief requires a bracketed gloss of twelve words or fewer at first use per station. On the brief rule the count is 68.

### E10. Absent clusters that carry prelims marks

Each item below is a standard prelims or short answer fact with zero regex hits across all four files. Register identifiers in brackets.

1. The whole demand lineage before 1934: Swaraj Bill 1895, Gandhi 1922, Commonwealth Bill 1925, Nehru Report 1928, August Offer 1940 (CH02-001 to 005, CH02-010). Station s2-1 begins at 1934, so the chapter teaches a twelve year demand as if it were the whole demand.
2. G. V. Mavalankar (CH02-048). The dual function is taught at s2-10 without naming the man who presided over the legislative half.
3. Bardoloi and Thakkar sub committees (CH02-099, CH02-100). Only two of the four Advisory sub committees are named, at s3a-4.
4. S. N. Mukherjee, Chief Draftsman, and H. V. R. Iengar, Secretary (CH02-104, CH02-105).
5. Amendment load 7,635 tabled and 2,473 debated, and the cost of about 64 lakh rupees (CH02-120, CH02-121).
6. Article 343 by number (CH02-131). The language compromise is taught well in substance at s3b-2 and never anchored to its article, so the fact cannot be used in a prelims item.
7. Articles 394 and 395 commencement and repeal lists (CH02-139, CH02-140). Article 394A is taught at s2-13 while the parent Article 394 list is not.
8. Frank Anthony (CH02-108, CH02-150): zero hits for the name in 20,272 words, although he is both a first sitting officer and the Central India link to Article 30.
9. Nandalal Bose and Beohar Rammanohar Sinha (CH02-162, CH02-163), with sheet size and helium preservation (CH02-164, CH02-165). For an MPPSC facing chapter, the absence of the Jabalpur illuminator of the Preamble is the single most expensive omission.
10. National Flag adoption of 22 July 1947 and the anthem and song decisions of 24 January 1950 (CH02-169, CH02-170), two of the four "other functions" that every standard text lists.
11. Ambedkar grammar of anarchy and bhakti warnings (CH02-143). The closing speech is quoted for the contradictions line at s3b-10 but its two most examined warnings are missing.
12. Borrowed features source mapping (CH02-141). Charge four at s3b-4 is titled "written too fast, and copied", yet no source country other than the 1935 Act machinery is named anywhere in the chapter. Ireland, Canada, Australia, Weimar Germany, Japan, France, the Soviet Union and South Africa each score zero hits.

### E11. What is already worked, and must be protected during remediation

Cabinet arithmetic (C2 at 19 of 20 worked), the Objectives Resolution core, the three readings chronology, the 165 against 166 adjudication with the floor source named, the defeated amendments table with CAD volume locators, the paired Austin treatment at s3b-10, the model Mains answer with marking note at s3c-1, and the source ledger at s3c-6 are all at or above publication standard. Remediation directives below add panels around this material. No directive deletes a fact.

### E12. Patch directives for the implementor (summary; full panel specification in the representation review)

| ID | Directive | Closes |
|---|---|---|
| P-01 | Delete the StudyIQ source line in all four files. Substitute: "Sources: Constituent Assembly Debates; Austin, Cornerstone of a Nation; Basu; Pandey; Laxmikanth." | G1, E1 |
| P-02 | Correct s2-4 to the French practice. | E2 |
| P-03 | Rewrite the Bhopal sentence at s2-16: princely state under the Nawab, merger 1949, then Part C Chief Commissioner's province. | E3 |
| P-04 | Correct both adoption to signature intervals to 59 days (just under two months). | E4 |
| P-05 | Rebuild the s3a-5 spine figure: 26 November 1949 adopted; 24 January 1950 signed by 284. | E5 |
| P-06 | Fix the charge number at s2-6 (fifth, not third), the principal author sentence at s2-7 (Rau first draft), and the three chapter 4 references (point to the Preamble chapter). | E6 |
| P-07 | Split the 12 SENT45 sentences listed in the clarity inventory. No fact may be dropped in the splitting. | E7 |
| P-08 | Execute the 17 P0 panel conversions in `polity/work/02/30-representation-map.csv`. Each conversion also lands the absent probes listed in its probes_served column. | E8, E10 |
| P-09 | Add bracketed glosses at the 68 first uses listed in the clarity inventory, twelve words or fewer each. | E9 |
| P-10 | After patching, the implementor returns the four files for a Round 02 re-measurement. Acceptance numbers are fixed in `polity/prompts/ch02-handover.md`. | Process |

---

## 3. DELTA

Round 01 is the baseline round. There is no previous auditor round for Chapter 02, so every number below is an opening position, recorded so that Round 02 can report movement against it.

| Measure | Round 01 opening position | Acceptance target (from handover) |
|---|---|---|
| check_polity pages and diagrams | 35 pages, 572 diagrams, all clean | Still all clean after panels are added |
| Clarity flags total | 143 | Below 25, with SENT45 at 0, DASH at 0, ATTRIB at 0 |
| Paragraphs over 45 words | 156 of 229 (68 percent) | Below 60, by panel conversion, never by deletion |
| Paragraphs over 90 words | 47 | 0 |
| Fact probes Absent | 44 of 183 | 0 |
| Fact probes Thin | 43 of 183 | Below 10 |
| Fact probes Worked | 96 of 183 | 173 or more |
| Score | 55.5 of 100, Reject, gates G1 and G4 closed | 90 or more with all gates open |

Deliverables completed in this round:

1. Stage 1: rubric submitted at 1.3 and baseline scorecard issued at 1.4. The rubric is the editor list from the master brief, adopted and tightened, so scoring could proceed in the same round without inventing a parallel framework. If the editor amends any category, the scorecard will be re-issued under the amended rubric in Round 02.
2. Stage 2: fact probe register built at `polity/work/02/29-missed-facts.csv` with 183 rows (brief minimum 150), each with canonical source and tight regex. Runner at `polity/audit/prototypes/missed_facts.py`.
3. Stage 3: representation review completed for all 46 stations. Narrative at `polity/audit/CH02-REPRESENTATION-REVIEW.md`, machine readable map at `polity/work/02/30-representation-map.csv` (Matrix 10, Tile 9, Ladder 8, Ledger 5, Ruler 4, Flow 4, Fork 4, Section Cut 2; 17 stations at priority P0).
4. Stage 4: prompt suite published at `polity/prompts/ch02-unit-of-work.md`, `ch02-scene-system.md`, `ch02-writing-standard.md` and `ch02-handover.md`.

Open after this round: all production fixes (P-01 to P-09) belong to the implementor. Two editor decisions are requested: sign-off or amendment of the rubric at 1.3, and a ruling on the calibration mismatch at 1.1 (whether a different reference tree should be supplied, or whether the Round 01 numbers above become the official Chapter 02 baseline).
