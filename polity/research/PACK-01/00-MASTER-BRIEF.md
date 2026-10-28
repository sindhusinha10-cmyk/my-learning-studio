# PACK 01 · the research contract

**Written.** 27 October 2026, on `arena/edcf8c4f-mp`.
**Parts.** 21. Nineteen content parts and two cross cutting masters.
**Format.** fixed by `tools/ingest_research.py` on `arena/fee670f7-mp`. An answer in any other shape cannot be ingested.

---

## 0. Who does what

The division of labour changed on 28 October 2026. The other AIs in this project can read this repository. They cannot clone it and they cannot write to it. So research is no longer handed to an outside AI with a clone and a branch. It is done here, by the auditor, and committed to `arena/edcf8c4f-mp` as a file in `parts/`.

| role | who | writes what | how it reaches the repository |
|---|---|---|---|
| research | the auditor, on `arena/edcf8c4f-mp` | `polity/research/PACK-01/parts/part-NN.md` | committed directly |
| reading and audit | the second auditor | a review note, returned in chat | the user pastes it back; the auditor files it |
| implementation | the implementor, on `arena/fee670f7-mp` | the chapter HTML | one station per commit on its own branch |
| review | the user | decisions and corrections | chat |

**The consequence for the part briefs.** A part brief is no longer an order to a researcher. It is a plan of record. When the auditor answers a part, the file `parts/part-NN.md` is replaced by the answer in the same ingest format, and the plan survives inside the answer as its TOPIC TREE and its GAPS AND SOURCES. A brief that has not yet been answered keeps the plan shape.

**Parts answered:** all 23 of 23, 1,592 blocks, the 22nd added on 29 October for chapter 18 and the 23rd for the movements layer of chapter 01. Part 01 and 02 (chapter 1, 123 blocks), 03 (chapter 2, 42 blocks), 04 (chapter 3, 46 blocks), 05 (chapter 4, 45 blocks), 06 (chapters 5 and 6, 74 blocks), 07 and 08 (chapter 7, 162 blocks), 11 and 12 (chapter 12, 119 blocks), 14 (chapter 15, 74 blocks), 15 (chapter 16, 86 blocks), 16 (chapters 17 and 19, 81 blocks), 17 (chapters 20 and 21, 59 blocks) 18 (chapters 22 and 23, 85 blocks) 19 (chapters 24, 25 and 26, 105 blocks) 13 (chapters 13 and 14, 84 blocks), 10 (chapters 10 and 11, 86 blocks) 09 (chapters 8 and 9, 82 blocks), 20 (the Madhya Pradesh master, 55 blocks), 21 (the current affairs master, 54 blocks) and 22 (chapter 18, 60 blocks). Part 15 is the first part written by an external AI from `EXTERNAL-PROMPT-part-15-chapter-16.md` and then audited here: 4 blocks corrected, 4 dropped as unverifiable, 13 added to fill three stations the external answer left with no block at all. Every answered part carries the thirteen sections with no missing field and no dash, checked by `tools/ingest_research.py` on the served branch and again by `polity/research/check_pack.py` on this one. `00-MANIFEST.md` prints that check file by file.

---

## 1. The rule that governs everything

**A fact without a source is not a fact.** Every block carries a SOURCE and, where it is a fact, a DATE. The source is the document, named precisely enough that a reader can find the sentence: the Article, the section, the case with its citation, the notification with its number, the page of a book.

The coaching shelf may be used to FIND a fact. It may never be the SOURCE that is returned, and its name may never appear on a served page. This is the Chapter 01 gate lesson applied to research, so it is fixed once here rather than argued per part.

**Allowed sources, in order of authority:**
1. The Constitution of India, bare Acts, rules and notifications, the Gazette.
2. Judgments as reported, with the citation.
3. Constituent Assembly Debates.
4. Official papers: Law Commission reports, Finance Commission reports, commission reports, Election Commission and PIB material.
5. Laxmikanth, 8th edition, for wording and coverage (`polity/corpus/NN-laxmikanth.txt`).
6. Basu and Pandey for doctrine, flagged when the copy is an OCR extract.

**Forbidden as a source:** any coaching compilation, any YouTube channel, any topper's notes, any blog, Wikipedia, and any undated web summary. These may be read to locate a primary document, and nothing more.

---

## 2. What one answer looks like

Markdown, with these thirteen sections in this order. `ingest_research.py` looks for the section names and reports any that are missing, so a missing section is visible immediately.

| # | Section | What goes in it |
|---:|---|---|
| 1 | METADATA | part number, chapters covered, answer date, the sources actually used, and the count of blocks by type |
| 2 | GENESIS | the causal chain: problem, instrument, consequence, new problem. One line each |
| 3 | TOPIC TREE | every topic and subtopic the chapters must teach, as a nested list, whether or not a fact was found |
| 4 | FACT REGISTER | the numbered FACT blocks, one per fact |
| 5 | PROVISIONS | the Articles and sections quoted verbatim, with the Article number |
| 6 | JUDGMENTS | the CASE blocks: case, year, citation, holding, what changed |
| 7 | CURRENT AFFAIRS | the CURRENT blocks, each with WINDOW A or B |
| 8 | MADHYA PRADESH | the MP blocks, each with a SLOT |
| 9 | PSC DRILL | the forms of question this material supports, with one worked example of each |
| 10 | PYQ | the previous year questions found, with service, year and paper |
| 11 | DIAGRAMS | for each topic, the carrier that should hold it: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Say what the drawing must contain, not how to draw it |
| 12 | CLAIMS | every block again, or the ones needing adjudication, with what is contested and what would settle it |
| 13 | GAPS AND SOURCES | what could not be found, which acquisition would unblock it, and the list of every source used |

### The block format

Exactly this shape, because the ingester parses it:

```
### [F-001] FACT · Short title of the fact
CLAIM: one sentence, with the number in it
SOURCE: Constitution Article 243D(1) / Laxmikanth 8e p.412 / (2017) 10 SCC 1
DATE: 1992-12-24
CONFIDENCE: high
HOME: ch20 s20-5
```

The prefixes and what each requires:

| Prefix | Type | Required fields |
|---|---|---|
| `V` | VERBATIM | CLAIM, SOURCE |
| `J` | JUDGMENT | CLAIM, SOURCE |
| `F` | FACT | CLAIM, SOURCE, DATE |
| `C` | CURRENT | CLAIM, SOURCE, DATE, WINDOW, REVIEW_BY |
| `M` | MP | CLAIM, SOURCE, SLOT |
| `P` | PYQ | CLAIM, SOURCE |
| `X` | CORRECTION | CLAIM, WRONG_IN, SOURCE |

Rules the ingester enforces or warns on, so write to them and not against them:

- DATE is `YYYY`, `YYYY-MM` or `YYYY-MM-DD`. Never "recently", never "in the 1990s".
- FACT must contain a digit in the claim. A fact without a number is a sentence, not a fact.
- WINDOW is exactly `A` (2020 to 2024) or `B` (2024 to October 2026).
- **A block may be enrolled against a registered source text, and an enrolled block is checked by `check_entailment.py`, not only by `check_pack.py`.** Enrolment is seven extra fields: `SOURCE_ID` (an id in `polity/research/sources/register.json`), `LOCATOR` (the clause inside that source), `ENTAILS` (`quote`, `paraphrase` or `inference`), `SOURCE_HASH` (the first twelve characters of the sha256 of the registered text), `VERIFIED_BY`, `VERIFIED_ON`, and `REVIEW_BY` where the type is CURRENT or JUDGMENT. An unenrolled block is not called clean, it is called unchecked, and the manifest counts it as unchecked. An enrolled block fails when a verbatim quote does not match the registered text, when a number or a citation in the CLAIM is absent from the source and no `DERIVATION` line explains it, when a term the source requires is missing or a term it excludes is present, when an authored assertion pattern is absent, when an inference carries high confidence, or when the hash no longer matches because the claim or the source text changed.
- **REVIEW_BY is the expiry date of a CURRENT block, and a block without one is refused by `check_pack.py`.** Set it by how fast the fact moves: an office holder or a vacancy, 6 months; a reported figure such as a vacancy count or a pendency total, 6 months; a statute or a commenced notification, 2 years; a judgment, 2 years. An expired block is not deleted, it is rechecked and either the REVIEW_BY is moved with a fresh source or the block is marked `STATUS: superseded` with the block that replaced it named in the CLAIM. A superseded block stays in the file, because the record of what the book used to say is the only defence against reprinting it.
- SLOT is `MP-1` to `MP-8`.
- CONFIDENCE is `high`, `medium` or `low`. Use `low` rather than leaving it out.
- STATUS is `current`, `superseded` or `withdrawn`, and only CURRENT blocks need it.
- `HOME:` is not required by the ingester and is required by us: it names the display chapter and the station the fact belongs to, for example `ch12 s12-8`. Without it the implementor has to guess, and guessing is the failure this pack exists to prevent.

---

## 3. The twenty one parts

| Part | Chapters | What it fills | Expected blocks | State |
|---:|---|---|---:|
| 01 | 01 | the charter of 1600 and what a monopoly is; the presidencies and the t and more | about 60 | answered, see the file |
| 02 | 01 | Pitt's India Act 1784 and double government; the Charter Acts 1793, 18 and more | about 80 | answered, see the file |
| 03 | 02 | the demand for a constituent assembly, 1895 to 1946; the Cabinet Missi and more | about 60 | answered, see the file |
| 04 | 03 | who was in the room and who was not; the six charges, each tested agai and more | about 60 | answered, see the file |
| 05 | 04 | the text and its five jobs; the sources of every phrase and more | about 50 | answered, see the file |
| 06 | 05, 06 | Part II article by article, five ways in, three ways out; the OCI card and more | about 60 | answered, see the file |
| 07 | 07 | Article 12 and what a state is; Article 13 and the eclipse of inconsis and more | about 70 | answered, see the file |
| 08 | 07 | Articles 23 and 24 on exploitation; Articles 25 to 28 on religion and more | about 60 | answered, see the file |
| 09 | 08, 09 | the principles and their classification; the conflict with fundamental and more | about 65 | answered, see the file |
| 10 | 10, 11 | the parliamentary form and its marks; the presidential and federal alt and more | about 60 | answered, see the file |
| 11 | 12 | Articles 79 to 122 as the frame; the composition of the two Houses and more | about 55 | answered, see the file |
| 12 | 12 | a bill into an Act, with the money bill branch; the budget route from  and more | about 55 | answered, see the file |
| 13 | 13, 14 | the Governor, appointment, discretion and reservation of bills; the Ch and more | about 60 | answered, see the file |
| 14 | 15 | the Court's place; judges, the collegium and the memorandum of procedu and more | about 55 | answered, see the file |
| 15 | 16 | the High Courts, Article 214 to 231, and the twenty five courts; appoi and more | about 70 | answered, see the file |
| 16 | 17, 19 | the three proclamations and their arithmetic; the effect on rights and and more | about 55 | answered, see the file |
| 17 | 20, 21 | the 73rd and 74th Amendments in one grid each; the Eleventh and Twelft and more | about 65 | answered, see the file |
| 18 | 22, 23 | the seven constitutional bodies, appointment, tenure, removal; the sta and more | about 65 | answered, see the file |
| 19 | 24, 25, 26 | regulators and quasi judicial bodies, tribunals under 323A and 323B; t and more | about 75 | answered, see the file |
| 20 | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26 | one Madhya Pradesh thread across the book: the state's formation, its  and more | about 90 | answered, see the file |
| 21 | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26 | two windows for every chapter: 2020 to 2024, and 2024 to October 2026; and more | about 90 | answered, see the file |
| 22 | 18 | Article 246 and the three lists with their counts; Article 254 and the and more | about 62 | answered, see the file |
| 23 | 01 | the organisations from 1876 to 1934, with their founding dates; the st and more | about 61 | answered, see the file |

---

## 4. How a part is executed

1. Read the part brief and this contract.
2. Read the chapter blueprint for every chapter named, in `polity/blueprints/chapters/`. It lists the topics, the stations and the drawings, so the answer can carry a HOME for every block.
3. Work the gaps in the order given. They are ordered by what the chapter needs first.
4. Write the answer file, named exactly as the brief says.
5. Self check before returning, and state each check in the METADATA section:
   - every FACT has a digit and a DATE;
   - every block has a SOURCE that is not a coaching compilation;
   - every block has a HOME;
   - no section is empty, and an empty section says why;
   - the block count is within the range in the brief.
6. Return the file. Do not summarise it in chat as a substitute; the file is the deliverable.

### If an answer does not fit in one reply

It will happen on parts 1, 2, 14, 15 and 19, which are the heaviest. Do not compress, and do not
drop the source to make room. Finish the section you are in, then write at the foot of the answer:

```
CONTINUES IN part-NNb: the remaining N items from section 2, in this order:
1. ...
2. ...
```

Return that file. The next reply picks up at the marked item with the same ids and the same HOME
convention, so the two halves ingest without a seam. Numbering never restarts.

## 5. What the implementor does with it

On `arena/fee670f7-mp`:

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/<name>.md --chapter <id> --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/<name>.md --chapter <id> --strict
```

The first run reports missing sections, missing fields and warnings without writing anything. The second files the answer as `polity/research/<id>.md`, which is the file a chapter is written from. Then the station work begins, with each block's HOME saying where it goes.

## 6. Acceptance for a part

- The ingester reports **zero errors**. Warnings are permitted and are listed in the return.
- Every gap in the brief is either answered or written into GAPS AND SOURCES with the reason.
- Block count inside the range in the brief.
- No coaching compilation named anywhere.
- Zero em dashes and zero en dashes in the answer file. This is a house rule and it applies to research, not only to served pages.
