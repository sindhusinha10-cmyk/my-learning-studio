# All Chapters · Indian Polity: Blueprint, Planning and Solution Design for the Architecture AI

Date: 27 October 2026. Author: Second Auditor, on the editor's instruction.
Branches: this blueprint lives on `arena/861081c9-mp` (https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp). Implementation happens on `arena/fee670f7-mp` (https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp). Companion evidence: `polity/audit/ALL-CHAPTERS-COVERAGE-PLAN.md` and `polity/audit/all-chapters-book-matrix.csv` (commit `8ce7a95`), `polity/audit/CH01-REVIEW-fee670f7.md`, and the Chapter 02 package (`CH02-ROUND-01.md`, representation map, prompt suite, borrowed features spec).

## How to use this document

This is a blueprint, not an implementor prompt. The editor will hand this file to the Architecture AI. The Architecture AI will expand each chapter blueprint in Part 3 into a comprehensive implementor prompt of 1000 or more lines per chapter, split into parts where needed, following the mandatory prompt anatomy in section 1.7. The briefing prompt for the Architecture AI is ready to copy in Part 5. Nothing in this document authorises anyone except the implementor to edit production HTML, and nothing here overrides the per-chapter auditor verdicts already issued for Chapters 01 and 02.

---

# Part 0. Decisions taken (editor, 27 October 2026) and the revised book structure

1. **The Mains Answer Lab moves to the end of the book and carries ALL Mains questions.** The present file `04-mains-answer.html` (one model answer, 13 stations) is not a chapter position any more. Its method content (question decode, architecture, layout, Hindi answer, errors, drill) migrates into the final chapter and becomes the method half of the Mains Answer Lab. The old address becomes a redirect stub in the house style of `01-historical-background.html`.
2. **Questions get two separate chapters of their own, one for Prelims and one for Mains**, placed after all content chapters. Each exam chapter carries both services: a UPSC track and an MPPSC track, never mixed inside one list.
3. **Content chapters stop carrying full question sets.** Today Chapter 01 carries forty prelims items inside its own file, Chapter 19 carries its own exam hall, and most other chapters carry small question stations. Under the new design, content chapters keep only an Examination Relevance station (what is asked, trap forms, three to five worked one-line examples) plus numbered pointers into the two exam chapters. Every full question, key, explanation and model answer lives once, in Chapter 27 (display) or Chapter 28 (display), and links back to the content station that teaches it.
4. **Final structure: 28 chapters.** 26 content chapters plus 2 exam chapters. This supersedes the earlier 29-chapter count in MASTER-PLAN and the index.
5. **File numbers are frozen. Display numbers change.** Renaming files would break links across 39 served pages. Instead, each file keeps its number, the book displays the new chapter number in the hero, breadcrumb and index, and the offset is exactly one for files 05 to 27 (display = file number minus 1). This conveniently matches the internal station numbering already inside those files (the Preamble file already numbers its stations 4.0 to 4.11, Citizenship 5.0 to 5.12, and so on to Centre-State Relations at 18.0 to 18.19). The Architecture AI must state this mapping in every implementor prompt so no one renumbers files or station ids.
6. **Index repairs are part of the design, not an afterthought.** The cards for `28-elite-document.html` and `29-mains-answer.html` point at files that do not exist, `03-preamble.html` is a dead card, and `05-preamble.html` is labelled Archive. Under the new structure: the Six Charges content is Chapter 03 (display), the Mains lab is Chapter 28 (display) at new file `29-mains-answer-lab.html`, the Prelims bank is Chapter 27 (display) at new file `28-prelims-question-bank.html`, and the Preamble is Chapter 04 (display) at file 05 with no Archive label.

## The revised book at a glance (summary; full register in Part 2)

| Block | Chapters (display) | Content |
|---|---|---|
| A. Foundations | 01 to 03 | Historical Background; Making of the Constitution; the Assembly, the Six Charges and the Legacy (with salient features and borrowed features) |
| B. The text and the citizen | 04 to 09 | Preamble; Citizenship; Union and its Territory; Fundamental Rights; DPSP and Fundamental Duties; Amendment and Basic Structure |
| C. The machinery of government | 10 to 17 | System of Government; Union Executive; Parliament; State Executive; State Legislature; Supreme Court; High Courts; Emergency |
| D. The federation in working order | 18 to 24 | Centre-State Relations; Inter-State Relations; Local Government; UTs and Scheduled and Tribal Areas; Constitutional Bodies; Non-Constitutional Bodies; Regulatory and Quasi-Judicial Bodies |
| E. Democracy and administration | 25 and 26 | Elections and RPA; Administration and Governance |
| F. The examination | 27 and 28 | **Chapter 27: Prelims Question Bank (UPSC and MPPSC). Chapter 28: Mains Answer Lab (UPSC and MPPSC), last chapter of the book, carrying every Mains question** |

---

# Part 1. Global solution design

## 1.1 Product promise and readers

One book, two examinations: UPSC Civil Services (Prelims GS-I polity slice and Mains GS-II) and MPPSC (Prelims GS-I and Mains GS-II polity and governance). The promise of every content chapter is the same shape used in the audited chapters: enter the provision through a date, an office or a case; show the machinery in a panel the reader can redraw by hand; state the trap the examiner sets; place Madhya Pradesh on the same page, not in an annexure; and close with a card that survives revision. Trigger, Mechanism, Outcome, Exam Trap is the paragraph grammar, per AGENTS.md.

## 1.2 Source architecture (what may be used, and for what)

Four layers, highest wins on conflict:
1. **Text layer (governs facts):** the Constitution of India, bare Acts, official UPSC and MPPSC question papers and answer keys, Constituent Assembly Debates, judgments as reported.
2. **Spine layer (governs wording and coverage):** M. Laxmikanth, Indian Polity, 8th edition. Already extracted chapter-wise into `polity/corpus/NN-laxmikanth.txt` with the map in `polity/resource/laxmikanth-index.md`.
3. **Doctrine layer:** D. D. Basu and J. N. Pandey. Both are currently unusable by machine (Basu is image-only; the Pandey file is Hindi constitution text in a non-Unicode font). Until OCR is commissioned, S. G. Subramanian (readable, 26 of 27 chapters) is the machine-side doctrine cross-check and Basu is read on screen for contested points.
4. **Contemporary and cross-check layer (never cited on a served page):** Vision IAS Polity and Governance 2021 parts 1 to 4 (best second voice, 27 of 27 chapters), OnlyIAS Sampoorna volumes 1 and 2, Disha Compendium, CivilsDaily Smash Mains (leads Elections), PMF IAS Magnum 2026 and Vision PT-365 2022 (current affairs, about 8 chapters each), OnlyIAS Judgements (case bank), Physics Wallah, UPSC Pathshala, AKS, IAS Network and topper notes (skim and register only), and the Ghatna Chakra Purvavlokan 2026 bank **for question discovery only**: every question taken from it must be re-sourced to the official paper before use, and the book is never named in print (Chapter 01 review, suggestion S1).

Zero-dash rule, canonical-only citation rule, 45-word sentence ceiling, gloss-on-first-use rule, no-fact-deletion rule and the no-typography-inside-raster-images rule apply to every chapter prompt without exception. The Architecture AI must restate them in every implementor prompt, not refer to them by shorthand.

Acquisition list (editor to supply; prompts must mark dependent work as blocked until supplied): updated English Constitution bare text PDF; CAD or Granville Austin; one modern-India history book for Chapter 01 support; one Madhya Pradesh and MPPSC reference book; bare Acts for RPA 1950 and 1951 and the Citizenship Act as amended.

## 1.3 Coverage system (how complete is proven, not claimed)

Every chapter prompt must build and use four instruments:
1. **Laxmikanth entity coverage.** Run the existing method (`tools/coverage.py` over `polity/corpus/`) per chapter: every Article, case, Act and body named in the source is either present in our chapter or entered in `polity/corpus/exemptions.txt` with a reason. Target: 75% or more named-thing coverage, exemptions written, none silent.
2. **Chapter fact register.** A numbered probe CSV in the style of Chapter 02 (`polity/work/02/29-missed-facts.csv`, 196 probes): one tight regular expression per examinable fact, grouped, each probe assigned a home station. Measured states: Absent 0 hits, Thin 1, Worked 2 or more. Acceptance: Absent 0, Thin under 10%, no Worked probe may regress in any tranche.
3. **Book matrix.** `polity/audit/all-chapters-book-matrix.csv` gives, for 27 topics across 18 readable book texts, signature-phrase hits. The Architecture AI uses it to assign the second voice and the case, current-affairs and question sources per chapter (Part 3 already does this assignment).
4. **Question ledger (new).** One register feeding Chapters 27 and 28: every previous-year question collected from official UPSC and MPPSC papers, with service, year, paper, chapter home, station home, and status (keyed, explained, modelled). The two exam chapters are views of this ledger, not separate hand-kept lists.

## 1.4 Universal chapter grammar (solution shape for every content chapter)

Measured problem to solve: chapters 05 to 19 and 24 already follow a rich grammar (map station, core stations, examination station, Madhya Pradesh station, two-window current affairs, closing card), while chapters at files 20 to 23 and 25 to 27 follow an older skeleton grammar (`water`, `quiz` style ids, 5 to 8 stations, no Madhya Pradesh, no current affairs, no card). The design unifies all content chapters on one grammar of twelve slots:

| Slot | Station job | Default panel (from Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile) |
|---|---|---|
| 1 | Map and promise: the whole chapter on one screen, with the four numbers that matter | Ladder or Matrix |
| 2 to 8 | Core machinery: one station per provision cluster, each opening on a date, office or case. Every station ends with a BY HAND block under the live `tools/byhand_check.py` rules | Mixed, assigned per station in Part 3 |
| 9 | The comparison or the conflict: the table or argument the Mains paper actually sets | Matrix or Fork |
| 10 | Cases ladder (where the chapter is case-driven): case, year, holding, what it changed | Ladder |
| 11 | Madhya Pradesh station: the state working of the same provision, named offices, dates and districts | Tile or Ledger |
| 12 | Current affairs in two windows (2020 to 2024, 2024 to today), each item tied to the Article it tests | Ruler |
| 13 | Examination relevance: forms of question, trap pairs, error statements, plus numbered pointers into Chapters 27 and 28 | Ledger |
| 14 | Lexicon and card: glossed terms, one-page revision card, memory pass | Tile |
| 15 | Coverage ledger: what each source gave, what is exempted, what is still missing (reader-visible, as in Chapters 01 and 19) | Ledger |

Budgets (visible words, panels and tables included): standard chapter 4,500 to 6,500 words, 11 to 16 stations, 10 to 18 figures; large chapters (display 01, 07, 12, 15, 18) 8,000 to 12,000 words. Figure standard: house `figure.fig` markup, viewBox width 980, role img, honest aria-label proofread as text (Chapter 01 review S4), numbered figcaption stating date, place and decision where a scene is used. Dense comparisons are real HTML tables, never prose inside SVG rectangles. The eight panel types and the Chapter 02 creative devices (Chain of Custody, Number Board, Trap Pairs, verdict Ledgers, person Tiles, Madhya Pradesh sienna thread, Memory Hall pen sketches, Voice of the Floor quotation rails) are available to all chapters, assigned in Part 3 where they earn their place.

## 1.5 Examination architecture (the two new chapters and their wiring)

**Chapter 27 (display), file `28-prelims-question-bank.html`: Prelims Question Bank, UPSC and MPPSC.** Two tracks (UPSC, then MPPSC), each organised by content chapter (01 to 26). Every item carries: ledger id, service, year, paper, the question as printed in the official paper, four options, the official key, a two-to-four line explanation, the trap it sets, and a link to the teaching station. Closing stations: one timed mock per service, elimination method, negative-marking arithmetic, and a revision index of most-repeated provisions. Indicative size once the ledger is harvested from official papers: UPSC polity prelims questions 2011 to 2025 (roughly 200 to 250 items) and MPPSC prelims polity questions for the years available (roughly 120 to 180 items). Counts must be verified against official archives by the Architecture AI before the implementor prompt fixes any number in print.

**Chapter 28 (display), file `29-mains-answer-lab.html`: Mains Answer Lab, UPSC and MPPSC. Last chapter. Carries every Mains question in the book.** Three parts. Part A, the method: migrate and upgrade the present `04-mains-answer.html` stations (reading the question, architecture, page layout, the 25-minute sequence, errors of statement, quotations and figures banks, Hindi answer standard with a Devanagari terminology bridge). Part B, the UPSC bank: GS-II polity and governance questions 2013 to 2025 grouped by content chapter, each with demand decode, skeleton, and marks-and-words budget; a priority set of fully written model answers at 150 and 250 words, each with one BY HAND diagram. Part C, the MPPSC bank: Mains questions by chapter with the same treatment at MPPSC word and marks patterns, Hindi-medium answer models for the priority set. Indicative size: roughly 120 to 150 UPSC questions and 80 to 120 MPPSC questions in the ledger, 50 to 70 full model answers in the first build, the rest as skeletons. Verify against official archives before fixing numbers.

**Wiring rules (both directions, checked by tool):** every exam item links to exactly one home station; every content chapter Examination Relevance station lists the item ids it feeds; no question text is duplicated between a content chapter and an exam chapter (content chapters show at most a one-line form example, marked as such); official answer keys outrank every compilation, and where a key is disputed the item says so and cites the judgment or text that settles it; question ids are stable forever once issued (`P-U-2023-014` style for Prelims UPSC, `P-M-` for MPPSC Prelims, `M-U-` and `M-M-` for Mains).

## 1.6 Production pipeline, roles and acceptance gates

Roles: **Editor** (owns decisions and sign-off). **Architecture AI** (turns Part 3 blueprints into implementor prompts of 1000 or more lines; edits no HTML). **Implementor AI on `arena/fee670f7-mp`** (builds chapter by chapter, one station per commit, reports MEASURE, EVIDENCE, DELTA). **Auditor** (this role; fact registers, representation review, scoring on the ten-category house rubric, verdicts; edits no HTML).

Per-chapter unit of work (same as the proven Chapter 02 sequence): (1) import the chapter prompt and re-baseline on the live fee head; (2) build or refresh the fact register and get its counts; (3) representation pass against the eight panel types; (4) build station by station, gold checkpoint after the first two to three stations; (5) chapter-wide layers (Madhya Pradesh thread, current affairs, lexicon, card, coverage ledger, exam pointers); (6) verification suite (`tools/check_polity.py`, chapter fact register runner, clarity scan reported under both rule versions, `tools/nodash.py` with explicit filenames, BY HAND checker including manual calls for pages outside its list, internal-link existence check once added); (7) hand to auditor with the permitted claim only: ready for audit round.

Phase order (from the coverage plan, adjusted for the exam chapters):
- Phase 0: close Chapter 02 unit on fee plus Round 02 audit; Chapter 01 fixes S1 to S10 (its internal exam hall migrates to Chapters 27 and 28 under section 1.5).
- Phase 1 (heavy and weak): display 15 Supreme Court, 12 Parliament, 20 Local Government, 22 Constitutional Bodies, 25 Elections, deepen 07 Fundamental Rights.
- Phase 2 (skeletons): display 26 Governance, 24 Regulatory, 21 UTs and Tribal Areas, 19 Inter-State, then 10 System of Government, 11 Union Executive.
- Phase 3 (built middle): display 05, 06, 08, 09, 16, 13, 14.
- Phase 4 (polish): display 04, 17, 18, 23.
- Phase 5 (examination build): the question ledger harvest from official archives can start in parallel from Phase 1 (it is data work), but Chapters 27 and 28 are **written after Phase 4**, because their explanations and model answers must quote finished content chapters. Chapter 28 is published last, by design and by the editor's decision.
- Phase 6 (book repairs): index renumbering to display numbers, OCR of Basu and Pandey, resource de-duplication, acquisition of missing sources, link gate.

Acceptance bar per chapter: fact register Absent 0, Thin under 10%; Laxmikanth named-thing coverage at or above 75% with written exemptions; zero em and en dashes; checker clean; BY HAND rules pass; every figure captioned; exam pointers resolve both ways; auditor score at or above 75 (Conditional) with no gate breached, Pass at 90.

## 1.7 Mandatory anatomy for the Architecture AI output (how each blueprint becomes a 1000 plus line prompt)

For each chapter the Architecture AI must produce one master implementor prompt (split into numbered parts if any single part would exceed a safe length; parts are sequential, each part states what it assumes the previous parts finished). Every prompt must contain, in this order: (1) mission and non-negotiable outcomes, actual build not a plan; (2) chapter identity with display number, full title, file names, station id prefix, and both branch names with links (working branch `arena/fee670f7-mp`, auditor specification branch `arena/861081c9-mp`) and the specification commit to read; (3) read-first list with exact paths (this blueprint section, corpus files, audit files, prototypes); (4) branch discipline and read-only specification import method; (5) authority order of sources with the chapter source recipe; (6) permitted and forbidden files; (7) re-baselining commands on the live tree and the baseline numbers to beat (taken from Part 3 Today lines); (8) fact register construction with probe groups named in Part 3 and acceptance thresholds; (9) station-by-station build instructions: for every station its title, teaching job, facts it must carry (register ids), panel type, figure specification, table specification, BY HAND block, word budget, and cross-links; (10) figure and scene list with caption rules; (11) Madhya Pradesh station specification; (12) current affairs two-window specification with dating discipline; (13) examination pointers specification (ids into Chapters 27 and 28; content chapters) or ledger operations (exam chapters); (14) writing standard (sentence ceiling, glossing, actor rule, one clause per table cell, literal headings); (15) accessibility, print and mobile rules; (16) no-fact-loss and conversion rules (fact list before any prose deletion, probe regression rejects the tranche); (17) commit discipline (one station per commit, message format Chapter, number and name first); (18) verification commands with exact filenames; (19) return format (MEASURE, EVIDENCE, DELTA) and the single permitted completion claim; (20) stop conditions and escalation to the editor; (21) a final self-check checklist the implementor must run before claiming ready. Minimum depth test: if the implementor would need to invent a fact list, a panel type, a figure content, a word budget or a source for any station, the prompt is not finished.


---

# Part 2. Master chapter register (28 chapters)

Display number is what the reader sees. File numbers never change. Today words are visible words including boilerplate (fee numbers for 01). Phase per section 1.6.

| Display | File(s) | Chapter title | Words today | Lax coverage | Target words | Phase |
|---|---|---|---|---|---|---|
| 01 | 01a, 01b, 01c on fee (01, 01b here) | Historical Background, 1600 to 1947 | 85,386 (fee) | 86% | Hold size, split decision pending | 0 fixes |
| 02 | 02-making-of-constitution | Making of the Constitution, 1946 to 1950 | 6,690 | 38% alone | 8,000 to 10,000 as one unit with 03 | 0 |
| 03 | 03a-the-assembly, 03b-the-charges, 03c-the-legacy | The Assembly, the Six Charges and the Legacy | 12,041 | 34% versus salient-features source | included above | 0 |
| 04 | 05-preamble | The Preamble | 6,055 | 65% | 6,000 to 7,000 | 4 |
| 05 | 06-citizenship | Citizenship | 4,534 | 39% | 5,500 to 6,500 | 3 |
| 06 | 07-union-and-territories | The Union and its Territory | 3,558 | 31% | 5,000 to 6,000 | 3 |
| 07 | 08a, 08b, 08c | Fundamental Rights | 12,080 | 37% | 13,000 to 15,000 | 1 deepen |
| 08 | 09-dpsp | Directive Principles and Fundamental Duties | 3,786 | 33% | 5,000 to 6,000 | 3 |
| 09 | 10-amendment-basic-structure | Amendment and Basic Structure | 3,409 | 33% | 5,000 to 6,500 | 3 |
| 10 | 11-system-of-government | System of Government | 4,288 | 29% | 5,500 to 6,500 | 2 |
| 11 | 12-union-executive | Union Executive | 5,445 | 32% | 6,500 to 8,000 | 2 |
| 12 | 13-union-legislature | Parliament | 4,797 | 25% | 9,000 to 11,000 | 1 |
| 13 | 14-state-executive | State Executive | 4,049 | 50% | 5,500 to 6,500 | 3 |
| 14 | 15-state-legislature | State Legislature | 5,546 | 61% | 6,000 to 7,000 | 3 |
| 15 | 16-supreme-court | Supreme Court | 5,318 | 23% | 9,000 to 11,000 | 1 |
| 16 | 17-high-courts | High Courts and Subordinate Courts | 4,959 | 43% | 6,500 to 8,000 | 3 |
| 17 | 18-emergency | Emergency Provisions | 4,951 | 72% | 5,500 to 6,500 | 4 |
| 18 | 19-centre-state-relations | Centre-State Relations | 11,578 | 60% | 11,000 to 12,000 | 4 |
| 19 | 20-inter-state-relations | Inter-State Relations | 1,336 | 46% small source | 4,500 to 5,500 | 2 |
| 20 | 21-local-government | Local Government | 1,600 | 22% | 6,500 to 8,000 | 1 |
| 21 | 22-uts-scheduled-tribal-areas | Union Territories, Scheduled and Tribal Areas | 1,539 | 18% | 5,500 to 6,500 | 2 |
| 22 | 23-constitutional-bodies | Constitutional Bodies | 1,456 | 23% | 8,000 to 10,000 | 1 |
| 23 | 24-non-constitutional-bodies | Non-Constitutional Bodies | 8,122 | 55% | 8,500 to 9,500 | 4 |
| 24 | 25-regulatory-quasi-judicial | Regulatory and Quasi-Judicial Bodies | 1,376 | 15% | 6,000 to 7,500 | 2 |
| 25 | 26-elections-rpa | Elections and the RPA | 1,320 | 21% | 6,500 to 8,000 | 1 |
| 26 | 27-administration-governance | Administration and Governance | 1,180 | 10% | 7,000 to 9,000 | 2 |
| 27 | **28-prelims-question-bank (new)** | Prelims Question Bank: UPSC and MPPSC | 0 | n/a, ledger driven | Ledger sized; print in sections per content chapter | 5 (harvest from Phase 1) |
| 28 | **29-mains-answer-lab (new), absorbs file 04** | Mains Answer Lab: UPSC and MPPSC, All Mains Questions | 2,406 of method material at file 04 | n/a, ledger driven | Ledger sized; 50 to 70 full model answers first build | 5, written last |

---

# Part 3. Blueprint for every chapter

Reading note for the Architecture AI: each blueprint is deliberately compact. Your job is expansion to station-level, fact-level instructions (section 1.7), using the sources and registers named here and verifying every number against the live tree and official sources. Where a blueprint says Keep, the existing station spine stays and the prompt is an audit-and-deepen prompt. Where it says Rebuild, the station list given here replaces the skeleton, with the no-fact-loss rule applied to whatever true content the skeleton holds.

## Chapter 01 (display) · Historical Background, 1600 to 1947 · files 01a, 01b, 01c on fee
- **Promise:** how a trading licence became a government and then a constitution, Act by Act, with the movements and Madhya Pradesh inside the story.
- **Today:** built and audited. Fee: 3 parts, 43 stations, 85,386 words, 204 figures. Second auditor score 75.5 of 100, Conditional (`CH01-REVIEW-fee670f7.md`). Fact register (fee, 241 probes): Absent 25, Thin 63, Worked 153. Conversion to panel pages is running station by station.
- **Sources:** Laxmikanth chapter 1; Subramanian; Vision 2021 parts. Shelf is thinnest here (9 of 18 books). Blocked item: one modern-India history book for acquisition.
- **Station blueprint (Keep plus fixes):** keep the three-part spine. Apply review suggestions S1 to S10 as the fix list: **migrate station 4.8 exam hall items into the new Chapters 27 and 28** and delete the coaching compilation line at source; correct the footer figure claim and widen the source line; convert the 13 thin women rows into person Tiles; restore the words Federal List and Provincial List with counts and examples inside station 3.13; close 25 absent probes (Mangal Pandey, Permanent Settlement, Dharasana, August Offer, Interim Government, Eka, Sagar and Narmada territories first); editor decision on splitting Part 3; fix the dead `03-preamble.html` sidebar link book-wide; publish clarity counts under both rule versions; probe delta required in every conversion return; align station 3.18 with the borrowed-features single home at Chapter 03 s3b-4.
- **Fact register groups:** existing fee groups A to T (before 1773, each Act, 1857, codes, movements, women, graft, Madhya Pradesh). Acceptance for this chapter: Absent 0, Thin under 15, Worked at least 226 of 241.
- **Signature figures:** keep exemplars; three lists Matrix (59, 54, 36 becoming 97, 66, 47) drawn once; graft lineage Ladder owned by station 3.20 only.
- **Madhya Pradesh:** station 4.3 (fee numbering) stays; add Sagar and Narmada 1818 row; verify Tambe row against the correction already recorded (Executive Council 1925, not a 1920 dyarchy ministry).
- **Exam feed:** this chapter historically feeds the Prelims bank more than Mains; export its fourteen distinctions station as trap pairs in Chapter 27; its one model answer moves to Chapter 28.
- **Phase:** 0 (fixes), then closed.

## Chapter 02 (display) · Making of the Constitution, 1946 to 1950 · file 02-making-of-constitution
- **Promise:** enter the room, check the record: demand, design, election, objectives, committees, readings, enactment.
- **Today:** 19 stations (s2-0 to s2-18), 6,690 words on the auditor base. Round 01 audit complete (55.5 of 100 on the old tree, two gates breached), creative masterplan and prototypes delivered, master implementor prompt delivered; rebuild running on fee.
- **Sources:** CAD, Granville Austin (acquire), Laxmikanth chapter 2, Basu on screen. **Specifications already exist and govern:** `CH02-ROUND-01.md`, `30-representation-map.csv` (46 stations across Chapters 02 and 03), `CH02-CREATIVE-MASTERPLAN.md`, prompt suite `ch02-*.md`, master prompt `ch02-implementor-master-prompt-fee670f7.md`. The Architecture AI does not redesign this chapter; its only task is to keep future prompts consistent with those files and to fold in the new exam architecture (pointers replace any in-chapter full question sets).
- **Station blueprint:** as per representation map rows for s2-0 to s2-18 (P0: s2-1, s2-2, s2-4, s2-5, s2-7, s2-9, s2-10, s2-11, s2-13, s2-16). Fifteen scene homes as specified; eight creative devices as specified.
- **Fact register:** shared with Chapter 03, 196 probes, acceptance Absent 0, Thin under 10, Worked at least 186.
- **Madhya Pradesh:** sienna thread ending with the Sinha station content as specified; s2-16 home.
- **Exam feed:** forms-of-question station s2-15 becomes pointers; one Mains model moves to Chapter 28; prelims items to Chapter 27 under official sourcing.
- **Phase:** 0. Next auditor event: Round 02 on the fee return.

## Chapter 03 (display) · The Assembly, the Six Charges and the Legacy · files 03a, 03b, 03c
- **Promise:** judge the Assembly on evidence: who was in the room, the six charges tried one by one, what the document became.
- **Today:** 03a 9 stations, 03b 11 stations, 03c 7 stations; 12,041 words. Governed by the same Chapter 02 audit package. Measured mismatch to fix: Laxmikanth chapters 3 and 4 (concept and salient features) score only 34% here because salient features as a topic has no station of its own.
- **Sources:** as Chapter 02, plus Laxmikanth chapters 3 and 4 for the features layer; `CH02-BORROWED-FEATURES-SPEC.md` for the borrowed-features set.
- **Station blueprint (Keep plus two insertions):** keep all 27 stations. Insert (a) a new opening station in 03a after the map: **Salient features on one page** (Matrix: feature, textual home, one-line proof, one-line criticism), which absorbs Laxmikanth chapter 4 and raises coverage honestly; (b) the borrowed-features set at **s3b-4** exactly as specified (master Matrix for eleven sources, eleven Passport Tiles, due process Flow, verdict Ledger, echoed once as a revision card at s3c-2). Verdict language everywhere in the book: borrowed in machinery, original in principle.
- **Signature figures:** fifteen women Tiles plus 207 dot emblem at s3a-3; committees Matrix and Drafting Tiles at s2-7 (gold checkpoint already defined); evidence Matrix at s3b-2; keep exemplar s3b-7 defeated amendments.
- **Exam feed:** the six-charges verdicts are the core of the recurring UPSC and MPPSC Mains question on the Assembly; Chapter 28 carries those questions with models built on s3b verdict language verbatim.
- **Phase:** 0 with Chapter 02.

## Chapter 04 (display) · The Preamble · file 05-preamble
- **Promise:** the identity card read correctly: text, words, law, and what the examiner does with eleven lines.
- **Today:** 12 stations (internal 4.0 to 4.11), 6,055 words, Lax coverage 65%, the healthiest small chapter. Signature-phrase demand is very high in question banks, so precision matters more than size.
- **Sources:** Laxmikanth chapter 5; cases Berubari (1960), Kesavananda (1973), LIC of India (1995), and the 2024 Preamble judgment (shared boundary with display Chapter 09 station on the 2024 judgment: decide one home, cross-link the other); OnlyIAS Judgements.
- **Station blueprint (Keep, deepen):** keep 4.0 to 4.11. Deepen 4.5 doctrine station into a dated case Ladder; 4.3 six identity words as six Tiles with one trap each (secular, socialist added 1976; integrity added 1976); 4.1 text station as a Section Cut of the four source, nature, objectives, date blocks; Article 394A Hindi text station kept and tied to the Chapter 28 Hindi standard.
- **Fact register groups:** text and history; each identity word; amendment 42nd; case law positions (part or not part, amendable or not); comparisons (American and other preambles only if sourced).
- **Madhya Pradesh:** existing 4.9 station kept; verify every state-specific claim against the book to be acquired.
- **Exam feed:** heavy Prelims feeder (identity words, amendability, date 26 November 1949 adoption of the Preamble station facts) and one recurring Mains theme (Preamble as philosophy).
- **Phase:** 4 polish.

## Chapter 05 (display) · Citizenship · file 06-citizenship
- **Promise:** who belongs, by what door, and what a card does not make you.
- **Today:** 13 stations, 4,534 words, coverage 39%. Structure is sound (Part II, five ways in, three ways out, OCI, CAA 2019, Assam, four cases).
- **Sources:** Laxmikanth chapter 7; Citizenship Act 1955 as amended (acquire bare text); CAA Rules 2024 and census and NPR developments from PMF Magnum and official sources; cases named in station 5.8 verified at source.
- **Station blueprint (Keep, update layer):** keep 5.0 to 5.12. Rebuild 5.3 as a five-door Matrix (birth segments by date are a classic trap: render as a Ruler with the three date bands); OCI station as a three-column Matrix (citizen, OCI, NRI and foreigner rights compared); Assam station updated with the Section 6A judgment (2024) as a Ladder; renunciation and deprivation data refreshed at build time with source and date chips.
- **Madhya Pradesh:** domicile station 5.10 expanded: domicile certificate regime, local-resident preference debates, distinction domicile versus citizenship made as a Trap Pair.
- **Exam feed:** Prelims heavy (Articles 5 to 11, single citizenship, OCI exclusions); Mains theme CAA and Article 14.
- **Phase:** 3.

## Chapter 06 (display) · The Union and its Territory · file 07-union-and-territories
- **Promise:** a Union that can redraw its States, and where that power stops.
- **Today:** 10 stations, 3,558 words, coverage 31%. Good spine (Article 1(3), Articles 2 and 3, cession limit, seventy years of redrawing, 2023 judgment).
- **Sources:** Laxmikanth chapters 6 and 41; reorganisation statutes list; 2023 Article 370 judgment (boundary rule: this chapter teaches the Article 3 and territory holdings; UT governance detail lives in display Chapter 21).
- **Station blueprint (Keep, complete the record):** turn 6.4 into a full Ruler 1950 to 2019 (every State and UT creation with Act and year, including 2000 and 2014 and 2019); add one Matrix station: admission versus establishment versus reorganisation versus cession (procedure, majority, consultation, example); Berubari and 100th Amendment (Bangladesh enclaves) as the cession worked pair.
- **Madhya Pradesh:** station 6.7 (made by Article 3 in 1956, reduced in 2000) expanded with the States Reorganisation Commission reasoning for Madhya Pradesh and the 2000 Act essentials.
- **Exam feed:** Prelims (Article 3 procedure traps: President recommendation, State views not binding); Mains (federalism and Article 3) shared with display Chapter 18 by pointer.
- **Phase:** 3.

## Chapter 07 (display) · Fundamental Rights · files 08a, 08b, 08c
- **Promise:** Part III as a working machine: who can be sued, what each Article does, which case moved it, and how a remedy is actually reached.
- **Today:** 3 files, 36 stations, 12,080 words, coverage 37% against the largest rights source (Laxmikanth chapter 8, 19,530 words, case-heavy). Architecture file (Articles 12, 13, 32, 226) is the model; equality-freedom and exploitation-religion files carry the case gaps.
- **Sources:** Laxmikanth chapter 8; OnlyIAS Judgements; Subramanian now, Basu and Pandey after OCR (doctrine stations on Articles 14, 19, 21 and 25 to 30 are marked doctrine-blocked until then); new criminal codes for Articles 20 to 22 interface from official text.
- **Station blueprint (Keep spine, add case Ladders per cluster):** 08a keep, plus a writs Matrix (writ, against whom, for what, Article 32 versus 226 scope). 08b: Article 14 station gains the arbitrariness-to-manifest-arbitrariness Ladder; Article 16 station gains the six-case reservation Ladder (Balaji to Indra Sawhney to Janhit Abhiyan EWS) kept current; Article 19 station becomes six freedom Tiles each with its restriction clause and one live dispute type; Article 21 station as an expansion Ruler (Gopalan to Maneka to Puttaswamy plus the rights read in, listed with case and year). 08c: essential religious practices Ladder (Shirur Mutt to Sabarimala review position), Articles 29 and 30 station with the minority-institution case line (T.M.A. Pai, P.A. Inamdar, Aligarh Muslim University 2024 position verified at build time).
- **Fact register groups:** one group per Article 12 to 35 (text, exceptions, leading case, amendment effect), writs group, martial law and Article 33 to 35 group.
- **Madhya Pradesh:** three existing stations kept (Jabalpur High Court and Article 226 practice; equality on the ground with State schemes tested against Articles 14 to 16; conversion law station stating the Madhya Pradesh Freedom of Religion Act 2021 exactly and its litigation status at build time).
- **Exam feed:** the single heaviest Prelims and Mains feeder in the book. Every case Ladder rung is a Chapter 27 item candidate; Articles 14, 19, 21 and 25 stations each feed at least one Chapter 28 model answer.
- **Phase:** 1 deepen. Gold checkpoint: 08b Article 21 station plus the writs Matrix.

## Chapter 08 (display) · Directive Principles and Fundamental Duties · file 09-dpsp
- **Promise:** promises without a court: what Part IV asks, what governments actually did, and what Part IVA adds.
- **Today:** 11 stations, 3,786 words, coverage 33%.
- **Sources:** Laxmikanth chapters 9 and 10; implementation record from official sources; Champakam to Minerva case line shared with display Chapter 09 by pointer (harmony doctrine taught once, here).
- **Station blueprint (Keep, add the record):** three families station stays as the organising Matrix (socialist, Gandhian, liberal-intellectual, with Article numbers). Add an implementation Ledger station: directive, statute or scheme that enacted it, year (Article 40 to the 73rd Amendment, Article 39A to legal aid, Article 45 history to 21A by the 86th Amendment, Article 47 prohibition State examples, Article 44 UCC with Goa and Uttarakhand 2024 position verified at build time). Fundamental Duties station gains enforceability cases and the eleventh duty trap (86th Amendment, parent or guardian).
- **Madhya Pradesh:** existing station (panchayats, forests, schools) recast onto the same Ledger shape with State statutes named.
- **Exam feed:** Prelims (Article-number matching is a standing trap format); Mains (DPSP versus FR balance, UCC).
- **Phase:** 3.

## Chapter 09 (display) · Amendment and Basic Structure · file 10-amendment-basic-structure
- **Promise:** how the Constitution changes, and the line change may not cross.
- **Today:** 11 stations, 3,409 words, coverage 33%. Spine correct (three routes, procedure, contest, doctrine, 2024 judgment).
- **Sources:** Laxmikanth chapters 11 and 12; OnlyIAS Judgements; the amendment Acts list from the official updated Constitution (acquisition item).
- **Station blueprint (Keep, add the master table):** add one station: **the amendments that matter, one Ledger** (number, year, what changed, why it is asked) covering at minimum 1, 7, 24, 25, 31, 42, 44, 52, 61, 69, 73, 74, 86, 91, 97, 100, 101, 102, 103, 104, 105, 106. Basic structure station becomes an elements Ladder: element, case that added it, year (Kesavananda list to later additions). Procedure station as a Flow with the two always-asked details (no joint sitting, President shall assent after the 24th Amendment) as Trap Pairs. Boundary with display Chapter 04 on the 2024 Preamble judgment: teach here, pointer there.
- **Madhya Pradesh:** existing station kept (ratification role of State legislatures with one worked example affecting Madhya Pradesh).
- **Exam feed:** Prelims (majority types, ratification list); Mains (basic structure as living doctrine, Nari Shakti Vandan 106th as current layer shared with display Chapters 12 and 25 by pointer).
- **Phase:** 3.

## Chapter 10 (display) · System of Government · file 11-system-of-government
- **Promise:** the first choice every constitution makes, and Indian evidence for and against it.
- **Today:** 11 stations, 4,288 words, coverage 29% (world constitutions source chapter 95 not yet used).
- **Sources:** Laxmikanth chapters 13, 14 and 95; Vision 2021 for functioning-of-Parliament evidence; boundary rule with display Chapter 18 (concepts and choice here, fiscal and legislative working relations there).
- **Station blueprint (Keep, add comparison):** two-models station as a Fork (fusion versus separation) with traffic arrows; add a world Matrix station (United Kingdom, United States, France, and three more sourced rows: executive type, legislature strength, judicial review, federal or unitary) drawn from chapter 95 and verified; federal features versus unitary features as a two-column Matrix with Article anchors (this is the station display Chapter 01 station 3.18 and Chapter 18 both point to, taught once here). Semi-presidential model added honestly as a third column where the source supports it.
- **Madhya Pradesh:** floor test station kept (Bhopal 2020 as the worked case, with Supreme Court floor-test direction).
- **Exam feed:** mostly Mains (parliamentary versus presidential debate, federal character) plus Prelims feature-matching.
- **Phase:** 2.

## Chapter 11 (display) · Union Executive · file 12-union-executive
- **Promise:** five offices, real and nominal power separated office by office.
- **Today:** 14 stations, 5,445 words, coverage 32%. Strong stations on election arithmetic, veto, ordinance clock, mercy.
- **Sources:** Laxmikanth chapters 18 to 22; ordinance data and cabinet committee lists from official sources at build time.
- **Station blueprint (Keep, complete):** electoral college station gains the value-of-vote worked arithmetic as a Number Board (with the 1971 census freeze stated and its expiry logic); powers station sorted as a Matrix by kind (executive, legislative, financial, judicial, diplomatic, military, emergency cross-pointers); add cabinet committees Tiles station (eight committees, chair, job) refreshed at build time; Prime Minister station gains appointment-convention cases and the coalition record Ruler. Attorney General detail boundary: teach here in brief, full treatment also listed in display Chapter 22 Matrix by pointer (decide one full home: Chapter 22; here a Tile plus pointer).
- **Madhya Pradesh:** electoral college station kept (Madhya Pradesh MLA vote value worked against the formula).
- **Exam feed:** Prelims heavy (impeachment quorum and majority, veto types, ordinance life arithmetic); Mains (President discretion debates, ordinance raj with D. C. Wadhwa and Krishna Kumar Singh).
- **Phase:** 2.

## Chapter 12 (display) · Parliament · file 13-union-legislature
- **Promise:** how law and money actually move through two Houses, and where a member's power really sits (committees).
- **Today:** 13 stations, 4,797 words, coverage 25% against the largest single source in the spine (Laxmikanth chapters 23 to 25, 34,707 words). Priority rebuild.
- **Sources:** Laxmikanth chapters 23 to 25; PRS-style functioning data only if officially sourced (Lok Sabha and Rajya Sabha secretariat statistics); Vision 2021 Mains framing (Deputy Speaker vacancy, private members bills, women's representation and the 106th Amendment implementation state at build time).
- **Station blueprint (Keep 13, add 4):** keep composition to privileges spine. Add: (a) **committees Matrix station** (financial three, 24 department-related standing committees, ad hoc types: composition, chair convention, report effect); (b) **legislative process Flow** station (ordinary bill both Houses with deadlock Article 108, money bill Article 110 route, financial bills I and II distinguished as Trap Pairs, constitutional amendment bill cross-pointer to display Chapter 09); (c) **devices Tiles station** (question hour types, zero hour as Indian innovation, motions family, resolution versus motion); (d) **budget in Parliament Flow** (presentation to Appropriation and Finance Acts, charged versus voted, cut motions, guillotine, vote on account). Tenth Schedule boundary: disqualification taught here, anti-defection working record also feeds display Chapter 25 by pointer.
- **Madhya Pradesh:** existing station expanded: 29 Lok Sabha and 11 Rajya Sabha seats, reservation break-up, delimitation freeze effect on Madhya Pradesh share (with display Chapter 25), one committee chair example only if officially sourced.
- **Exam feed:** top-three Prelims feeder (majorities, money bill, committees, sessions arithmetic); Mains (decline of Parliament debate, committee strengthening, anti-defection Speaker question with Keisham Meghachandra).
- **Phase:** 1. Gold checkpoint: committees Matrix plus legislative Flow.

## Chapter 13 (display) · State Executive · file 14-state-executive
- **Promise:** the Governor problem stated fairly: what the text gives, what courts have now fenced, what remains politics.
- **Today:** 11 stations, 4,049 words, coverage 50%. Already carries the 2023 to 2025 assent litigation line.
- **Sources:** Laxmikanth chapters 30 to 32; Sarkaria and Punchhi recommendations (official reports); assent cases verified at build time including any Constitution Bench outcome on timelines.
- **Station blueprint (Keep, sharpen):** Article 200 station as a four-course Flow with the proviso and the Article 201 reservation route; discretion station as two lists (constitutional discretion versus situational discretion) with the eight special responsibilities as Tiles tied to Articles 371 family and Sixth Schedule pointers; add a recommendations Ledger (Sarkaria, Punchhi, court propositions) row by row. Mirror-of-Union comparisons (pardon difference death sentence, ordinance instruction proviso) as Trap Pairs with display Chapter 11.
- **Madhya Pradesh:** Raj Bhavan station kept; add the Chancellor role for State universities as a worked Madhya Pradesh example, sourced.
- **Exam feed:** Prelims (appointment Article 155, pleasure with B. P. Singhal limits); Mains (Governor reform is a standing GS-II theme).
- **Phase:** 3.

## Chapter 14 (display) · State Legislature · file 15-state-legislature
- **Promise:** one House or two: how a State makes law and why the Council argument never dies.
- **Today:** 13 stations, 5,546 words, coverage 61%, comparatively healthy. Strong arithmetic stations (four-month machine, fourteen days money rule).
- **Sources:** Laxmikanth chapter 33; current council position of States verified at build time (creation and abolition record Article 169).
- **Station blueprint (Keep, refresh data):** Council composition as five-electorates Tile chart; Assembly versus Council power Matrix (where equal, where not) updated; add a working-of-the-House data station for one recent Madhya Pradesh session (sittings, bills, questions) from the Vidhan Sabha secretariat only. Position of States with Councils stated as a dated Ledger (created, abolished, revived).
- **Madhya Pradesh:** Assembly of 230 station expanded: 230 plus the Anglo-Indian nomination removal (104th Amendment), reserved seats break-up, why Madhya Pradesh remains unicameral with the Article 169 route stated.
- **Exam feed:** Prelims (council arithmetic, creation procedure is not an amendment under Article 368 trap); MPPSC Mains leans on the Madhya Pradesh Vidhan Sabha station.
- **Phase:** 3 (light).

## Chapter 15 (display) · Supreme Court · file 16-supreme-court
- **Promise:** one apex court: how judges arrive, what the court can hear, and the doctrines it built on the way.
- **Today:** 13 stations, 5,318 words, coverage 23% against a 33,371-word case-heavy source (Laxmikanth chapters 26 to 29, 36, 92 to 94). Priority rebuild. Present spine (strength, consultation cases, temporary judges, jurisdictions, five locks, NJAC year) is good but the case and doctrine layer is missing by the chapter's own admission pattern.
- **Sources:** Laxmikanth chapters above; OnlyIAS Judgements; Subramanian (and Basu after OCR) for doctrine; Vision 2021 (921 signature hits, second strongest source for this chapter).
- **Station blueprint (Keep 13, add 4):** add (a) **judicial review station** as its own Ladder (textual hooks Articles 13, 32, 136, 141, 142, 143, 226 boundary, scope cases); (b) **PIL station** (origin cases, epistolary jurisdiction, guidelines versus misuse debate, bonded labour to environment line); (c) **doctrines Matrix station** from source chapter 94 (severability, eclipse, waiver, prospective overruling, pith and substance and colourable legislation cross-pointers to display Chapter 18, basic structure pointer); (d) **landmark expansion-of-rights Ladder** shared boundary with display Chapter 07 (taught here as court history, applied there: one home each fact). Collegium station: three Judges cases plus NJAC as a four-rung Ladder with the memorandum of procedure current position dated. Article 142 complete justice station content inside jurisdictions with limits cases.
- **Madhya Pradesh:** existing station expanded: leading Madhya Pradesh-origin matters and the State as litigant (Narmada Bachao Andolan trajectory is the honest worked example), plus Article 131 boundary pointer to display Chapter 19.
- **Exam feed:** heaviest case feeder for Chapter 27 (Articles 124 to 147 matching traps) and Chapter 28 (judicial appointments, activism versus overreach, pendency and reforms).
- **Phase:** 1. Gold checkpoint: collegium Ladder plus doctrines Matrix.

## Chapter 16 (display) · High Courts and Subordinate Courts · file 17-high-courts
- **Promise:** the court most litigants actually reach, and the judiciary below it.
- **Today:** 15 stations, 4,959 words, coverage 43%. Richest station list among mid chapters (includes subordinate judiciary and five Parliament-invented courts).
- **Sources:** Laxmikanth chapters 34, 35, 37, 38; Vision 2021; Disha cross-check; tribunal boundary with display Chapter 24 (teach constitutional position here, catalogue there).
- **Station blueprint (Keep, complete):** writ jurisdiction station sharpened into the Article 226 versus 32 Matrix companion to display Chapter 07 (cross-linked, not duplicated); add district judiciary detail (Articles 233 to 237 Matrix: appointment, control Article 235, the two-names officer point kept); Lok Adalats, Gram Nyayalayas, family and consumer fora as Tiles with statutes and years; transfer power station updated with current collegium transfer debate sourced; e-Courts and pendency data as a dated Number Board.
- **Madhya Pradesh:** station 16.12 is a book strength: principal seat Jabalpur, benches Indore and Gwalior, the court that moved and divided (Nagpur to Jabalpur 1956, Chhattisgarh 2000) told as a Ruler. Add Madhya Pradesh State Judicial Service structure for MPPSC.
- **Exam feed:** Prelims (Articles 214 to 231 traps: salaries charged, pension source, 62 years); MPPSC Mains uses the Madhya Pradesh courts station directly.
- **Phase:** 3.

## Chapter 17 (display) · Emergency Provisions · file 18-emergency
- **Promise:** the worst-case part of the Constitution, with the repair of 1978 and the fences of Bommai stated exactly.
- **Today:** 14 stations, 4,951 words, coverage 72%, healthiest content chapter after 01.
- **Sources:** Laxmikanth chapter 17; Shah Commission and 44th Amendment record; Bommai (1994) and later Article 356 cases verified.
- **Station blueprint (Keep, polish):** three proclamations Matrix at the map station (ground, approval, majority, duration, revocation, effects) as the chapter's single revision table; Articles 358 versus 359 as a Trap Pair with the 44th Amendment shield for Articles 20 and 21; Article 356 use-history Ruler (first use Punjab 1951 to the post-Bommai decline, count stated with source and date); financial emergency station kept short and exact (never proclaimed, salary-reduction reach).
- **Madhya Pradesh:** December 1992 station kept (dismissal after Ayodhya, upheld in Bommai batch), with the State's other President Rule spells listed in one Ledger from official records.
- **Exam feed:** Prelims (approval timelines arithmetic); Mains (Article 356 federalism debate, internal emergency safeguards).
- **Phase:** 4 polish.

## Chapter 18 (display) · Centre-State Relations · file 19-centre-state-relations
- **Promise:** the quarrel mapped: who may legislate, who directs, who gets the money, and why the gap survives.
- **Today:** 20 stations, 11,578 words, coverage 60%. Strongest big chapter after 01; already carries lexicon, recall and its own exam hall stations (to be rewired under section 1.5).
- **Sources:** Laxmikanth chapter 15; Finance Commission reports (15th now, 16th when reported, dated); GST Council record; Sarkaria and Punchhi (shared with display Chapter 13 by pointer, full Ledger here).
- **Station blueprint (Keep, refresh and rewire):** lists station as the counting Matrix (entries today versus 1950 with the 42nd Amendment transfers named: education, forests, wild animals and birds, weights and measures, administration of justice); five doors into the State field (Articles 249, 250, 252, 253, residuary 248) as a Flow with one worked use each or an honest never-used label; finance stations updated with devolution numbers chips dated at build; GST station with the Council decision arithmetic (Centre one-third, States two-thirds weights, three-fourths rule) as a Number Board and the Mohit Minerals (2022) proposition. **Remove the in-chapter exam hall content into Chapters 27 and 28, leaving pointers (stations 18.17 and 18.18 become the examination relevance station in the new grammar).**
- **Madhya Pradesh:** the 7.85 to 7.35 share station is the model Madhya Pradesh finance treatment; refresh with the latest Finance Commission position and State Finance Commission pointer to display Chapter 20.
- **Exam feed:** heaviest federalism feeder both services; every Sarkaria and Punchhi Ledger row is a Mains sub-point in Chapter 28.
- **Phase:** 4 polish plus rewiring.

## Chapter 19 (display) · Inter-State Relations · file 20-inter-state-relations
- **Promise:** cooperation machinery between States: water, suits, councils and trade without internal borders.
- **Today:** skeleton. 5 stations with old ids (`water`, `jurisdiction`, `coordination`, `river`, `quiz`), 1,336 words including boilerplate, no Madhya Pradesh, no current affairs, no card. Coverage 46% of a small source misleads: the chapter is underbuilt, not half-done.
- **Sources:** Laxmikanth chapters 16 and 72; Inter-State River Water Disputes Act record and tribunal awards from official sources; zonal council and North Eastern Council official pages.
- **Station blueprint (Rebuild to 11 stations):** map; Article 262 and the 1956 Act Flow (complaint, tribunal, award, the bar on courts and its practical limits); tribunal Ledger (Krishna, Godavari, Narmada, Ravi-Beas, Cauvery, Mahadayi, Mahanadi, Vamsadhara: States, year, status dated); the 2019 amendment bill position stated honestly as not enacted if still so at build; Article 131 suits Ladder (what qualifies, what is excluded, leading examples); Article 263 Inter-State Council station (1990 order, standing committee, meeting record); zonal councils Matrix (five zones, composition, advisory character) plus North Eastern Council Tile; Articles 301 to 307 trade and commerce station; full faith and credit Article 261 Tile; Madhya Pradesh station; current affairs; lexicon and card; coverage ledger.
- **Madhya Pradesh:** Narmada Water Disputes Tribunal (1969 award 1979) as the worked case: Madhya Pradesh share figures with source chips; Chambal and Ken-Betwa link (first river-linking project moving to execution, status dated) as the cooperation counterweight; Central Zonal Council home.
- **Exam feed:** Prelims (Article 262 versus 131 trap, zonal council is statutory not constitutional trap); MPPSC value is high through Narmada.
- **Phase:** 2 (quick win: small source, full rebuild).

## Chapter 20 (display) · Local Government · file 21-local-government
- **Promise:** the third tier as the Constitution built it in 1992, and as Madhya Pradesh actually runs it.
- **Today:** skeleton. 7 stations, 1,600 words, coverage 22%. History, structure, 73rd, 74th and PESA headings exist without depth. One of the highest MPPSC-weight chapters in the book. Priority rebuild.
- **Sources:** Laxmikanth chapters 39, 40 and 73; committee line (Balwant Rai Mehta 1957, Ashok Mehta 1978, G. V. K. Rao 1985, L. M. Singhvi 1986, Thungon 1988) from the spine; Madhya Pradesh Panchayat Raj Avam Gram Swaraj Adhiniyam and municipal Acts (official, acquisition linked to the Madhya Pradesh book); PESA 1996 bare text; Disha and Vision cross-checks (local government is a Disha-strong topic).
- **Station blueprint (Rebuild to 14 stations):** map (two amendments, two Schedules, three tiers times two); evolution Ladder (ancient to Ripon 1882 to 1959 Nagaur to 1992); committees Matrix; 73rd Amendment machine stations: structure and elections (State Election Commission Article 243K), reservations (one-third women constitutional floor, Madhya Pradesh 50% by State law stated and sourced), powers (Eleventh Schedule 29 subjects as Tiles grouped), finance (State Finance Commission Article 243I, grants Article 280(3)(bb) link); 74th Amendment parallel stations (three municipality types, wards committees, Twelfth Schedule 18 subjects, metropolitan and district planning committees Articles 243ZD and 243ZE); PESA station (Gram Sabha powers list, Madhya Pradesh PESA rules position dated); audit and functionaries reality station (funds, functions, functionaries Ledger with sourced constraints); Madhya Pradesh station; current affairs; lexicon and card; coverage ledger.
- **Madhya Pradesh:** this chapter's Madhya Pradesh station is a first-class build: three-tier numbers (zilla, janpad, gram panchayats with counts dated), Indore and Bhopal municipal corporations worked example, the State's early conformity Act record, PESA districts (fully and partially scheduled blocks) named. Every count carries a source and date chip because the Madhya Pradesh book is not yet on the shelf.
- **Exam feed:** very heavy both services (243-series Article matching is a Prelims industry); MPPSC Mains local governance questions draw on the Madhya Pradesh station.
- **Phase:** 1. Gold checkpoint: 73rd machine Matrix plus PESA station.

## Chapter 21 (display) · Union Territories, Scheduled and Tribal Areas · file 22-uts-scheduled-tribal-areas
- **Promise:** the parts of India the standard State template does not fit, and the two Schedules that protect tribal self-rule differently.
- **Today:** skeleton. 5 stations, 1,539 words, coverage 18%.
- **Sources:** Laxmikanth chapters 41, 42, 77, 78; GNCTD case line (2018, 2023 services judgment, 2023 Act) verified; Jammu and Kashmir reorganisation position with the 2023 judgment boundary (territory holdings cross-pointer display Chapter 06); Fifth and Sixth Schedule texts.
- **Station blueprint (Rebuild to 12 stations):** map; UT Matrix (eight UTs: legislature or not, administrator title, High Court link); Articles 239 to 241 machine station; Delhi as the special case Flow (69th Amendment, Article 239AA fields, services dispute Ladder); Puducherry and Jammu and Kashmir legislature stations in one comparison Matrix; Lakshadweep and island UTs Tile set; Fifth Schedule station (Governor report, Tribes Advisory Council, paragraph 5 law-application power, scheduled areas criteria) as a Section Cut; Sixth Schedule station (autonomous district councils powers: law list, courts, tax) Matrix, with the four States and ten councils named and Ladakh demand as dated current layer; Fifth versus Sixth Trap Pair grand table; special provisions for States (Articles 371 to 371J) Ledger station (State, provision gist, amendment that inserted it); Madhya Pradesh station; current affairs; lexicon and card; coverage ledger.
- **Madhya Pradesh:** scheduled areas within Madhya Pradesh as the home content: districts and blocks scheduled, Tribes Advisory Council, Governor report practice, interface with PESA (display Chapter 20) and Forest Rights Act pointer. Tribal population share figure with census source chip.
- **Exam feed:** Prelims (Schedule 5 versus 6 traps, UT legislature list); MPPSC high through scheduled areas.
- **Phase:** 2.

## Chapter 22 (display) · Constitutional Bodies · file 23-constitutional-bodies
- **Promise:** twelve bodies, one independence question asked twelve ways: appointment, tenure, removal, money, reporting.
- **Today:** skeleton. 8 stations, 1,456 words, coverage 23%, while the source is twelve Laxmikanth chapters (43 to 54). Priority rebuild.
- **Sources:** Laxmikanth chapters 43 to 54; appointment Acts and judgments at build time (Election Commissioners Act 2023 and the Anoop Baranwal (2023) position is the template case); Vision and Ghatna signature demand is high (this is among the most asked Prelims clusters).
- **Station blueprint (Rebuild to 15 stations):** map as one **master Matrix** (body, Article, appointing authority and committee if any, tenure, age ceiling, removal route, salary charged or not, reports to, post-retirement bar) covering Election Commission, UPSC, State PSCs and Joint PSC, Finance Commission, GST Council (flagged as constitutional body with its own chapter boundary to display Chapter 18), NCSC, NCST, NCBC (102nd Amendment), Special Officer for Linguistic Minorities, CAG, Attorney General, Advocate General. Then one station per body cluster: ECI (powers, MCC boundary pointer to display Chapter 25, appointment law Ladder 2023); UPSC and SPSC (functions, consultation limits, independence safeguards, Madhya Pradesh PSC Tile inside the Madhya Pradesh station); Finance Commission (composition, qualifications Act, 15th and 16th position pointer); CAG (DPC Act 1971 duties, no control over issue from Consolidated Fund contrast with the British CAG as Trap Pair, audit reports route); the three National Commissions compared Matrix; AG and Advocate General Tiles (pleasure tenure contrast, right of audience, privileges Article 105 and 194 link, which finally gives Chapter 01 graft Articles a functional home). Madhya Pradesh station; current affairs; lexicon and card; coverage ledger.
- **Madhya Pradesh:** MPPSC (composition, Madhya Pradesh cases on PSC consultation if sourced), State Election Commission for local bodies distinguished from ECI as a Trap Pair, State Finance Commission noted here once and worked in display Chapter 20.
- **Exam feed:** top Prelims feeder (removal-procedure matching is the standing trap); Mains (independence of ECI and CAG debates).
- **Phase:** 1. Gold checkpoint: the master Matrix.

## Chapter 23 (display) · Non-Constitutional Bodies · file 24-non-constitutional-bodies
- **Promise:** bodies Parliament and the executive invented, sorted by the instrument that creates them.
- **Today:** recently rebuilt: 17 stations, 8,122 words, coverage 55% (59 of 104 source bodies named). Best of the late chapters. Audit round due, not a rebuild.
- **Sources:** Laxmikanth chapters 56 to 71 selection; OnlyIAS Sampoorna 2 (strongest signature source here); Vision 2021; parent statutes named per body.
- **Station blueprint (Keep, complete the catalogue):** keep classification-first triage station as the model (statutory, executive order, constitutional cross-pointer); complete named coverage from 55% to the 75% bar using the COVERAGE missing list, adding Tiles for bodies currently named once or absent, each Tile with statute and year, chair appointment, one power, one limit. Information Commissions boundary with display Chapter 24 decided once (recommendation: catalogue here, working and tribunal-reform analysis in Chapter 24; cross-link both ways). Lokpal station updated with appointment and functioning record dated.
- **Madhya Pradesh:** station 24.14 kept and completed: Madhya Pradesh SHRC, State Information Commission, Lokayukta (Madhya Pradesh is an early Lokayukta State: 1981 Act, verify and state), State Women and Child commissions, each with statute year.
- **Exam feed:** Prelims (statutory versus constitutional sorting is the trap format); Mains (Lokpal and NHRC effectiveness).
- **Phase:** 4 (audit and completion).

## Chapter 24 (display) · Regulatory and Quasi-Judicial Bodies · file 25-regulatory-quasi-judicial
- **Promise:** the fourth branch at work: who regulates markets and utilities, and what tribunals did to the courts' load.
- **Today:** skeleton. 6 stations, 1,376 words, coverage 15%; correctly holds RBI and tribunals headings but no regulator catalogue. Laxmikanth does not carry sector regulators; this chapter is Vision-led by design (348 signature hits, its strongest lead over the spine).
- **Sources:** Laxmikanth chapters 36 to 38, 62, 63; Vision 2021 parts; OnlyIAS Sampoorna 2; parent Acts (SEBI 1992, TRAI 1997, IRDAI 1999, Competition 2002, Electricity 2003, PNGRB 2006, FSSAI 2006, RERA 2016, IBC 2016 for IBBI) named from official sources; tribunal case line (L. Chandra Kumar 1997, Madras Bar Association series, Rojer Mathew 2019) verified.
- **Station blueprint (Rebuild to 13 stations):** map (regulator versus tribunal versus commission: three terms of art kept from the skeleton and sharpened); why regulators exist (1991 turn) short Ruler; **regulator Matrix** (body, Act and year, sector, appointment, one adjudicatory power, appellate route) for RBI, SEBI, IRDAI, PFRDA, TRAI with TDSAT, CCI with NCLAT route, CERC and SERCs with APTEL, PNGRB, FSSAI, IBBI, RERA authorities; RBI station expanded (board, Monetary Policy Committee 2016 composition and vote, functions sorted); independence Ledger (appointment, tenure, funding, government directions power, parliamentary oversight) applied to three worked regulators; tribunals stations: Articles 323A and 323B machine, CAT and State ATs, NCLT and NCLAT, NGT, ITAT, consumer commissions under the 2019 Act (district, State, national ladder with pecuniary bands dated), armed forces tribunal Tile; the tribunal-reform argument Ladder (1997 to 2021 Act and its litigation position at build); three criticisms station upgraded to a for-and-against Matrix; Madhya Pradesh station; current affairs; lexicon and card; coverage ledger.
- **Madhya Pradesh:** Madhya Pradesh Electricity Regulatory Commission, Madhya Pradesh RERA (the State was among the first with RERA rules: verify and date), State Consumer Commission at Bhopal, Madhya Pradesh Administrative Tribunal history (abolished and the lesson). Each sourced.
- **Exam feed:** Prelims (Act-year-regulator matching); Mains (tribunalisation and judicial independence, regulatory governance) shared with display Chapter 15 by pointer.
- **Phase:** 2.

## Chapter 25 (display) · Elections and the RPA · file 26-elections-rpa
- **Promise:** how a vote becomes a government: law, machine, money, and the reforms still argued.
- **Today:** skeleton. 6 stations, 1,320 words, coverage 21%. Priority rebuild. Shelf support is the weakest relative to weight (best book scores only 86 signature hits); the bare Representation of the People Acts are the missing acquisition.
- **Sources:** Laxmikanth chapters 79 to 86; RPA 1950 and 1951 bare text (acquire); Election Commission official material; CivilsDaily Smash (leads this chapter on signature hits) for Mains framing only; case line: ADR (2002), PUCL NOTA (2013), Lily Thomas (2013), electoral bond judgment (2024, Association for Democratic Reforms) with its directions stated exactly.
- **Station blueprint (Rebuild to 14 stations):** map (Articles 324 to 329 machine with the bar of Article 329 and the election-petition route); RPA 1950 station (rolls, delimitation link); RPA 1951 stations: conduct Flow (notification to counting), qualifications and disqualifications Matrix (sections 8 to 11 with Lily Thomas effect), corrupt practices Tiles, election expenses and accounts Ledger (limits dated); political parties station (registration section 29A, recognition and symbols order, national and State party criteria as dated Matrix); electoral reforms Ladder (committees: Tarkunde, Dinesh Goswami, Indrajit Gupta state funding, Law Commission 255, simultaneous elections committee 2024 position dated at build); voting technology and trust station (EVM and VVPAT case position 2024); inner-party and criminalisation data station (disclosure judgments line, data with source chips, no unsourced percentages); anti-defection boundary (Tenth Schedule working taught in display Chapter 12; here the election-side effects and the 52nd and 91st Amendment deltas as one station); MCC station (status trap: not statutory, enforcement record); Madhya Pradesh station; current affairs; lexicon and card; coverage ledger.
- **Madhya Pradesh:** State election machinery for Assembly elections (230 seats, phases and rolls in the last cycle, sourced), Madhya Pradesh-origin election litigation only if officially sourced, delimitation freeze and the State's seat share (shared numbers with display Chapter 12, one home here for the freeze arithmetic).
- **Exam feed:** heavy Prelims (RPA section traps, ECI powers boundary with display Chapter 22); Mains (electoral reform, simultaneous elections, criminalisation) among the most repeated GS-II themes.
- **Phase:** 1. Gold checkpoint: disqualifications Matrix plus reforms Ladder.

## Chapter 26 (display) · Administration and Governance · file 27-administration-governance
- **Promise:** the steel frame and what governance added to it: services, accountability tools, and the citizen-facing State.
- **Today:** skeleton and the weakest coverage in the book: 5 stations, 1,180 words, 10%. The spine gives only the institutional skeleton (Laxmikanth chapters 55, 74 to 76, 87, 88, 90); substance is Vision-led (254 signature hits, widest lead in the book).
- **Sources:** Laxmikanth chapters above; Vision 2021 governance parts; PMF Magnum for scheme-era facts; Second ARC report themes named from official summaries; RTI Act 2005 and amendments bare position; official language Part XVII text.
- **Station blueprint (Rebuild to 14 stations):** map; public services machine stations: Articles 308 to 314 Matrix, All-India Services (Article 312 Rajya Sabha route, three services, cadre system with Madhya Pradesh cadre Tile), Article 311 safeguards Ladder (Tulsiram Patel propositions) with the pleasure doctrine Article 310; recruitment and training station (UPSC boundary pointer, LBSNAA and State academy, Mission Karmayogi as dated current layer); administrative reforms Ladder (First ARC, Second ARC twelve reports named as Tiles, later committees); governance tools stations: RTI (machine, 2019 amendment deltas, CIC boundary with display Chapters 23 and 24), Citizens Charter and Sevottam, social audit (MGNREGA statutory audit as worked example), e-governance (NeGP to Digital India landmarks as Ruler, Madhya Pradesh public service delivery guarantee Act 2010 as the State-first worked example, sourced and dated); pressure groups and civil society Matrix (types, examples, FCRA boundary dated); rights and liabilities of government (Articles 298 to 300, government contracts Article 299 formalities trap, tort liability Kasturi Lal to Nagendra Rao line); official language stations (Articles 343 to 351 machine, Eighth Schedule 22 languages growth Ladder, 1963 Act position, classical language criteria and 2024 additions dated); NCRWC station (2000 to 2002, major recommendations Ledger, what was never enacted); Madhya Pradesh station; current affairs; lexicon and card; coverage ledger.
- **Madhya Pradesh:** State services structure, Madhya Pradesh Civil Services conduct and appeal framework in outline (sourced), the 2010 service-delivery guarantee as the State's governance export, e-district and CM Helpline (181) as dated worked examples with official sources only.
- **Exam feed:** MPPSC Mains leans hardest on this chapter after display Chapter 20; UPSC GS-II governance half draws on RTI, ARC and e-governance stations. Prelims feed is Articles 308 to 323 and language provisions.
- **Phase:** 2.

## Chapter 27 (display) · Prelims Question Bank: UPSC and MPPSC · new file 28-prelims-question-bank.html
- **Promise:** every previous-year prelims polity question, officially sourced, answered, explained, and linked to the page that teaches it. No dumps, no compilations cited.
- **Build order inside the chapter:** station 0 How to use this bank (ids, tracks, timers); station 1 Method (elimination, negative marking arithmetic for both services stated from current official notifications at build); then the UPSC track (one station per content chapter, 01 to 26 display numbers, items in year order); then the MPPSC track on the same chapter grid; then two timed mixed mocks (one per service, drawn by ledger selection, not hand-picked); closing stations: most-asked provisions Ledger, trap-forms index (statement pairs, match-the-following, how-many-correct formats), and the coverage ledger of the bank itself (papers harvested, items per year, gaps admitted).
- **Item specification (every item, no exceptions):** stable id (`P-U-YYYY-NNN` or `P-M-YYYY-NNN`); service, year, paper as printed officially; question and options verbatim from the official paper (paraphrase is a defect); official key; explanation of two to four lines in house style naming the Article, section or case; trap note; link to the home content station; ledger status. Disputed keys (including dropped questions) marked with the settling text. Hindi medium: MPPSC track items carry the Hindi text where the official paper is bilingual, set as a parallel block.
- **Data source discipline:** harvest from UPSC and MPPSC official archives only. The Ghatna Chakra volume on the shelf (530 pages, widest signature presence) may be used as a finding list to locate questions; every item must be verified against the official paper before entry, and the volume is never named in the chapter (the Chapter 01 gate lesson applied book-wide).
- **Acceptance:** ledger counts printed in the chapter (papers covered per service with years listed, items total and per chapter); zero items without official source; 100% of items link to a live station id (link gate); spot audit by the Auditor on a random 10% sample per service against official PDFs.
- **Phase:** ledger harvest may run from Phase 1 in parallel; station writing in Phase 5 after content chapters stabilise (explanations quote finished stations).

## Chapter 28 (display) · Mains Answer Lab: UPSC and MPPSC, All Mains Questions · new file 29-mains-answer-lab.html (LAST chapter)
- **Promise:** the-editor-decided home of all Mains work in the book: the method, every previous-year Mains polity question for both services organised by chapter, and model answers written the way the method teaches.
- **Part A, the method (migrated and upgraded from file 04):** stations: reading the question (directive words bank for both services: discuss, examine, critically analyse and MPPSC equivalents, each with a demand decode); architecture of the answer (opening kinds, body machines, conclusion kinds); the page (layout, handwriting economy, where the diagram goes); word and time budgets per marks (UPSC 150 and 250 words; MPPSC patterns stated from the current official syllabus and notification at build, including its shorter-answer tiers); BY HAND diagram bank for Mains (the forty-five second sketches, drawn from content chapter BY HAND blocks, indexed); figures and data bank (each figure with source and year, refreshed at build); quotations bank (canonical lines only, Ambedkar, Granville Austin, Constitution text, judgments: each with exact source); errors of statement (the book-wide trap list, grown from file 04 station 4.11); Hindi answer standard (one full Hindi model per part at minimum, Devanagari terminology bridge table for the 200 most used polity terms, drawn from the Hindi notes on the shelf for terminology only and verified); the 25-minute drill sequence upgraded into a weekly practice protocol.
- **Part B, UPSC bank:** GS-II polity and governance questions 2013 to 2025 (verify the year span against archives at build), one station per content chapter cluster following the book blocks A to E. Every question: id `M-U-YYYY-NNN`, year, marks, verbatim text, demand decode (three to five demands), skeleton (introduction line, body heads with Article and case anchors, way-forward with committee anchor), cross-links to content stations. Priority set: at least one full 250-word and one full 150-word model per content chapter (52 models minimum), each model carrying one BY HAND diagram and each audited against Part A budgets by the existing BY HAND checker rules adapted in the prompt.
- **Part C, MPPSC bank:** same grid for MPPSC Mains (State Service) polity questions with its marks and word patterns; Hindi models for at least half the priority set, because the medium reality of MPPSC requires it; Madhya Pradesh-specific questions (State polity, local governance, tribal provisions) given their own station cluster drawing on the Madhya Pradesh stations of content chapters.
- **Closing stations:** ten-year theme Ledger (which themes repeat per service, counted from the ledger, not from memory); the last-90-days revision protocol; the coverage ledger of the lab (questions harvested, modelled, skeleton-only, by service and chapter).
- **Migration rule:** the model answer on file 04 and every model answer or mains question station inside content chapters (Chapter 01 station 4.2 equivalents, Chapter 02 s2-15 and s3c-1 content, Chapter 19 station 18.18 and equivalents in later rewires) move into this chapter with their ids; content chapters retain one-line pointers. File `04-mains-answer.html` becomes a redirect stub to this chapter.
- **Acceptance:** every question verbatim from the official paper with service and year; every model within its word budget measured by tool; every question linked to content stations; zero compilation citations; Auditor samples models against the Part A method (a model that breaks the chapter's own rules fails the tranche).
- **Phase:** 5, written and published last, by the editor's decision.

---

# Part 4. What the Architecture AI must deliver (production plan for the prompts themselves)

1. **Deliverable set:** one master implementor prompt per chapter (28 prompts), stored as `polity/prompts/book-architecture/chNN-<file-slug>-master-prompt.md` on the branch the editor assigns, each 1000 or more lines when the chapter needs it, split into Part A to Part E files where required (foundation and registers; core stations; figures and panels; Madhya Pradesh, current affairs and exam wiring; verification and returns). Plus three book-level prompts: (P-1) index renumbering and link gate; (P-2) question ledger harvest (data specification, schema file `polity/work/exam/question-ledger.csv`, sourcing protocol); (P-3) resource repairs (de-duplication list, OCR specification for Basu and Pandey).
2. **Order of production:** Phase 0 alignment note for Chapters 01 to 03 (no redesign; fold exam wiring into running work); then prompts in phase order: display 15, 12, 20, 22, 25, 07, then 26, 24, 21, 19, 10, 11, then 05, 06, 08, 09, 16, 13, 14, then 04, 17, 18, 23, then 27, 28.
3. **Self-audit before delivery:** for each prompt the Architecture AI must run the section 1.7 depth test, verify every file path and station id against the live fee head at production time, verify every number it copies from this blueprint (they are dated 27 October 2026), and list every place where it had to choose between two blueprint statements, under a Decisions Needed heading for the editor instead of deciding silently.
4. **Hard constraints restated for every prompt:** zero em and en dashes anywhere including the prompt files; canonical sources only on served pages, compilation names never printed; no fact deleted for brevity; sentences at most 45 words; jargon glossed on first use per station (bracket, at most 12 words); no typography inside raster images; file numbers frozen, display numbers per Part 2; station ids never renumbered, new ids extend the existing prefix sequence; one station per commit on `arena/fee670f7-mp` only; implementation claims limited to ready for audit.

---

# Part 5. Briefing prompt for the Architecture AI (copy from here)

```
PROMPT STARTS HERE

You are the Architecture AI for Indian Polity, a 28-chapter book for UPSC (GS-II) and MPPSC.

INPUT: The editor gives you one file: ALL-CHAPTERS-BLUEPRINT-FOR-ARCHITECTURE-AI.md
(on branch arena/861081c9-mp of sindhusinha10-cmyk/mp, path polity/audit/).
Read it completely. Also read its companions on the same branch:
polity/audit/ALL-CHAPTERS-COVERAGE-PLAN.md, polity/audit/all-chapters-book-matrix.csv,
polity/audit/CH01-REVIEW-fee670f7.md, and for Chapters 02 and 03 the whole ch02 package.
Implementation will happen on branch arena/fee670f7-mp by a separate Implementor AI.
Fetch and verify against the live fee head before writing any prompt; paths, station ids
and counts in the blueprint are dated and must be re-measured, never copied blindly.

YOUR JOB: Expand each chapter blueprint (Part 3 of the blueprint) into a comprehensive
master implementor prompt of 1000 or more lines per chapter where the chapter needs it,
following the mandatory prompt anatomy in section 1.7 exactly, and the production order
in Part 4. Split a chapter prompt into sequential Part A to Part E files when needed.
Also produce the three book-level prompts P-1, P-2 and P-3 defined in Part 4.

NON-NEGOTIABLES (restate them inside every prompt you write):
1. Display chapters 01 to 28 exactly as in Part 2. File numbers frozen; display = file
   number minus 1 for files 05 to 27. New files: 28-prelims-question-bank.html
   (Chapter 27 Prelims Question Bank, UPSC and MPPSC) and 29-mains-answer-lab.html
   (Chapter 28 Mains Answer Lab, UPSC and MPPSC, LAST chapter, carrying ALL Mains
   questions). Old 04-mains-answer.html migrates into Chapter 28 and becomes a stub.
2. Content chapters carry pointers into Chapters 27 and 28 only. All full questions,
   keys, explanations and model answers live in the two exam chapters, sourced from
   official UPSC and MPPSC archives. Never name any coaching compilation on a served
   page. Never copy a key from a compilation without official verification.
3. Sources in authority order: Constitution and bare Acts and official papers, then
   Laxmikanth 8th edition (polity/corpus/), then Basu and Pandey doctrine (flag OCR
   blocks), then the contemporary layer per chapter recipe in Part 3. Mark every work
   item that depends on a missing acquisition (listed in section 1.2) as BLOCKED with
   the exact item needed, instead of letting the implementor improvise a source.
4. Every prompt: fact register with probe groups and acceptance (Absent 0, Thin under
   10 percent, no Worked regressions), station-by-station instructions with panel types
   (Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile), figure specs with
   caption rules, BY HAND blocks, word budgets from Part 2, Madhya Pradesh station,
   two-window current affairs, exam pointers, writing standard (45-word ceiling,
   glossing, literal headings), zero em and en dashes everywhere including your own
   prompt files, one station per commit, verification commands with exact filenames,
   MEASURE EVIDENCE DELTA returns, stop conditions, and the single permitted claim:
   ready for audit.
5. Depth test before you deliver each prompt: if the implementor must invent any fact
   list, panel type, figure content, budget or source, the prompt is unfinished.
   Where the blueprint is silent or two statements conflict, do not decide silently:
   write it under Decisions Needed for the editor at the top of that prompt.

OUTPUT: For each chapter, the prompt file(s) plus a one-screen summary (chapter display
number and full name, prompt parts with line counts, blocked items, decisions needed).
Do not edit any production HTML yourself. Start with the Phase 0 alignment note for
Chapters 01 to 03, then produce prompts in the Part 4 order, and stop after each phase
for the editor to approve before continuing.

PROMPT ENDS HERE
```

## Open decisions for the editor (flagged, not decided in this blueprint)

1. Chapter 01 split: one 1.2 MB Part 3 file stays, or stations 4.1 to 4.11 move out (under the new design most of that apparatus migrates to Chapters 27 and 28 anyway, which may settle the question by shrinkage).
2. Doctrine unblocking: commission OCR for Basu and Pandey, or acquire clean digital copies. Chapters 07, 09 and 15 carry doctrine-blocked stations until then.
3. Acquisition of the five missing sources in section 1.2, above all the Constitution bare text and one Madhya Pradesh reference book; every Madhya Pradesh station prompt is weaker until the second arrives.
4. Year spans for the question ledger harvest (recommended: UPSC Prelims 2011 to latest, UPSC Mains 2013 to latest in the GS pattern, MPPSC for all years officially archived) and whether MPPSC Hindi texts are set for all Prelims items or only where the official paper differs from the English.
5. Whether the Appendix pattern (figures.html and scenes.html galleries) is rebuilt after the panel conversions finish, or frozen.

Claim permitted on this blueprint: **28-chapter structure designed, every chapter blueprinted, Architecture AI briefing ready. No chapter beyond 01 to 03 is built or audited by virtue of this document.**
