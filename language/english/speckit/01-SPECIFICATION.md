# English Book Specification

## 1. Product outcome

Build one complete English book containing P00, Chapters 01 to 05, stations G01 to G15, a thirty question original diagnostic and a reader index. The finished book must be source verified, examination classified from official deposits, visually intelligible and print ready.

## 2. Primary users

| User | Need | Success evidence |
|---|---|---|
| MPPSC candidate with weak grammar foundations | Recognize sentence jobs and apply rules in administrative English | P00 plus bounded practice in every station |
| Hindi medium candidate | Move from literal translation to sentence structure and meaning transfer | Contrast, gloss support and audited G15 method |
| Revision candidate | Find a rule, trap and application without reading a full grammar book | Station mechanism tables, index and question register links |
| Auditor | Trace every claim to source or official evidence | Source register, station source map, official inventory and verdict ledger |
| Print reader | Read the whole book without software interaction | Static HTML, text twins, grayscale safe SVG and A4 PDF proof |

## 3. Functional scope

| Unit | Reader outcome | Teaching gear |
|---|---|---|
| P00 | Find subject, finite verb, object, qualifier and setting; separate form from job | Recognition |
| G01 | Locate an event by speech time, reference time and aspect, then audit sequence and conditional time relations. | Recognition then transformation |
| G02 | Find the finite verb, bracket inserted material and join the verb to the true subject head; test collectives by unit or member meaning. | Recognition |
| G03 | Identify the object that can move, let be carry tense and modality, keep the past participle, then restore the active sentence to check meaning. | Transformation |
| G04 | Change person, tense and time or place words from the new speech situation, then check the reported sentence back against the original. | Transformation |
| G05 | Name the relation before choosing a preposition, then treat a phrasal verb as one meaning unit and test fixed partnerships separately. | Discrimination |
| G06 | Decide reference, sound and countability before choosing an article or determiner, then point every modifier to the noun phrase it controls. | Recognition and discrimination |
| G07 | Scan finite verb, subject head, connectors, parallel form, reference and word partnership in order, then defend one correction. | Discrimination |
| G08 | Change sentence form while preserving actor, action, time, polarity, condition and core meaning; state any change in emphasis. | Transformation |
| G09 | Name the logical relation between clauses, choose the connector by weight and meaning, and keep joined limbs in matching grammatical shape. | Recognition then transformation |
| G10 | Fix the sense used in the sentence, then separate near and opposite words by intensity, register, partnership and opposite type. | Discrimination in context |
| G11 | Break a definition into its required parts, select one word that satisfies every part, and test that word in a fresh sentence. | Discrimination in context |
| G12 | Read an idiom as one fixed unit, separate literal image from plain meaning and register, and rewrite the meaning in plain administrative prose. | Discrimination in context |
| G13 | Separate easily confused words by sound, spelling, sentence job, meaning and partner words before choosing one. | Discrimination |
| G14 | Map each paragraph job, answer only from passage evidence, then compress the passage through a visible compression ledger. | Bounded worked example discipline |
| G15 | Preserve actor, action, time, condition, modality, negation and official register between English and Hindi. | Bounded worked example discipline |
| Diagnostic | Attempt thirty original questions and return to the repairing station | Transfer |

## 4. Story system

The machine readable source of scope is `USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv`. It carries 29 stories:

| Story range | Scope | Owner |
|---|---|---|
| EUS-001 | Programme baseline and ledger control | Auditor 2 |
| EUS-002 to EUS-004 | Book opening and Lane A source routes | Cline A |
| EUS-005 | Lane B source routes and bilingual gap | Cline B |
| EUS-006 | Coverage crosswalk | Cline A with Lane B evidence |
| EUS-007 | Official MPPSC lock | Cline B |
| EUS-008 | Source and official gate verdicts | Auditor 2 |
| EUS-009 | Sentence strip and visual proof | Auditor 2 |
| EUS-010 to EUS-019 | P00 and G01 to G09 | Cline A |
| EUS-020 to EUS-025 | G10 to G15 | Cline B |
| EUS-026 to EUS-028 | Diagnostic, question register, index and shell | Cline B |
| EUS-029 | Final forensic audit | Auditor 2 |

Every story has a persona, reader outcome, benefit, at least three acceptance criteria, a negative test, a test command, dependencies, developer status and auditor status. `speckit_ledger_check.py` enforces the structure. The criteria, not a chat message, decide whether a story may be submitted.

## 5. Source specification

### 5.1 Book opening

For `ENG-SRC-01` to `ENG-SRC-04`, the register must prove:

- deposited path, SHA-256, byte count and PDF page count;
- title, author or editor, publisher, edition and year where printed;
- whether a text layer exists;
- OCR state and confidence limits where scanning is used;
- PDF page to printed page offset;
- contents or bookmark route;
- opening, middle and closing pages actually read.

### 5.2 Station map

For P00 and G01 to G15, the station source map must prove:

- primary source identifier and exact locator;
- chapter, section or page range actually opened;
- rule or task families verified;
- second check where available;
- question form route where applicable;
- exclusions and source conflicts;
- `OPENED`, `PARTIAL` or `GAP` status without inflation.

### 5.3 Official inventory

The official inventory must identify each deposited MPPSC notification, syllabus, paper, key or bilingual source by issuer, date, path, hash, pages and exact station relevance. A station claim is not upgraded from serving guide to syllabus core on indirect evidence.

## 6. Production specification

Each station follows the constitution. The production sequence inside a station is:

1. short sentence or passage;
2. visible job, relation, structure or context test;
3. smallest reliable rule;
4. one change contrast;
5. mechanism or discrimination table;
6. exception boundary;
7. trap;
8. administrative transfer;
9. application;
10. reasoned key;
11. source note;
12. visual text twin where a visual is used.

The served examples and questions are original. A standard administrative example is preferred because it transfers to notices, office orders, reports and official correspondence.

## 7. Assessment specification

The final diagnostic has thirty original questions. Its blueprint records station, skill, misconception and key route. The question register covers station applications and diagnostic questions. Every row distinguishes original work, deposited official material and source form study. No row may hide a copied commercial stem.

## 8. Non functional requirements

| Requirement | Standard |
|---|---|
| Readability | Plain English, glossed terms, sentences at most 45 words |
| Station size | At most 650 words |
| Typography | No em dash or en dash; SVG labels at least 11 px at served width |
| Accessibility | Text twins, semantic headings and tables, no colour only meaning |
| Phone | Single column reading at 390 px; complex visuals split instead of shrunk |
| Print | A4 proof, grayscale safe, no clipped visual or orphaned heading |
| Performance | Static pages with local assets; no remote teaching dependency |
| Traceability | Story ID, source row, official row, question row and commit are linked |
| Regression | English checker, checker selftest, ledger checker and ledger selftest all pass |

## 9. Out of scope

- Copying or reproducing Aman notes.
- Bulk vocabulary lists without context.
- Coaching brand pages, YouTube method pages or shortcut sheets.
- Interactive grammar exercises or script dependent answers.
- Raster diagrams with lettering.
- Official question claims before official deposit.
- Hindi passage production before G15 evidence closure.
- Kilo implementation of English.

## 10. Acceptance

A chapter is complete only when its stories are `DEV_DONE`, its source and official claims survive reopening, all tests pass, human proof is recorded and Auditor 2 issues station verdicts. The book is complete only after the index, diagnostic, question register, print rendition and final acceptance ledger pass.

**Specification verdict:** **SPECIFIED FOR PLAN MODE AND WAVE 1 SOURCE IMPLEMENTATION. PRODUCTION STORIES REMAIN GATED BY SOURCE AND OFFICIAL EVIDENCE.**
