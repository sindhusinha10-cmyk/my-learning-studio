# Gap analysis 03, the omnibus: chapters, books, OCR, current affairs, cross links, State case

**Planner, 31 October 2026. Measured on the implementor branch `arena/fee670f7-mp` at `53d576e`, read by `git archive`, never merged.**
**The question asked: are we missing anything, are all the books in the book, is the OCR done, is the current affairs there from 2020, and is every topic related to the other subjects it belongs to.**

## 0. The answer in plain words, numbers first

Six dimensions were measured. **Three pass, three fail, and one of the failures is the one the publisher asked about first.**

| Dimension | Measured | Verdict |
|---|---|---|
| **Chapters built** | **32 served pages, 26 of 28 display chapters.** Display **27** (the prelims bank) and **28** (the mains lab) are not built | **two products missing, both planned** |
| **The books mapped to the book** | **30 unique volumes, 40 PDFs, 7 duplicate groups**, and **no per volume content gap analysis anywhere in the repository** | **FAIL: only a shelf measurement exists, not a coverage map** |
| **OCR of the image only volumes** | **859 pages in 3 volumes have no text and were never OCR'd**, and **2 .docx volumes, 3,763 words, were never opened** | **FAIL: those volumes are paperweights today** |
| **Current affairs 2020 to 2026** | **627 year mentions**, but **20 of 47 checked events are absent**, and **2021 has 21 mentions against 2026's 129** | **FAIL: present, thin, and not systematic** |
| **Cross links to other subjects** | **0 of 32 pages carry a cross reference block.** GS paper tags: **1 hit. Geography: 0. Economy: 2 pages. Ethics: 7** | **FAIL: the requirement is unimplemented** |
| **The State's own case** | **568 Madhya Pradesh mentions on 28 of 32 pages**, and every chapter group carries at least one | **PASS at chapter level** |

**One line:** the book is not missing chapters, it is missing a **map of what the books contain**, it is missing **three unread volumes**, and it is missing **the connective tissue**, current affairs and cross subject links, that the publisher asked for.

---

## 1. The shelf, and what has actually been read

`polity/resource/SHELF.md` is a real measurement: pages, size, characters a page, text layer, role and verdict for **30 unique volumes**. That satisfies the standing rule that every volume is read with a per volume shelf row.

**But four things are wrong or absent, and they are checkable.**

| Finding | Evidence |
|---|---|
| **The shelf says forty six files. The disk has forty.** Forty PDFs in **seven duplicate groups** gives thirty unique volumes, plus **2 .docx** that the shelf table does not contain | `find polity/resource -name '*.pdf'` = 40, sha256 grouping = 30 unique, `Polity Notes.docx` and `Polity short Notes.docx` measured by no row |
| **Two .docx volumes have never been opened.** They are not PDFs so the PDF measurement passed them by. They are short, 3,763 words, but the rule is every volume, not every PDF | extracted `word/document.xml`: 1,387 and 2,376 words |
| **Three volumes have no text layer and no OCR output exists in the repository.** Basu, 248 pages, Basu, 513 pages, and Vision Governance 2021, 98 pages: **859 pages unread**, and Basu is an authority the book cites | `SHELF.md` rows `doctrine-ocr` and `contemporary-ocr`; no OCR text file anywhere under `polity/research/` |
| **The research pack holds 1 file.** `polity/research/sources/register.json` is the whole of it | `ls polity/research/sources` |

**Why this is not housekeeping.** Basu is one of the four authorities that a block may cite. **A volume cannot be cited if it cannot be read, and 761 pages of Basu are currently unreadable.** Anything the book asserts about Basu is therefore either from the 248 page copy's reputation or from another volume. That is a sourcing failure waiting to be reported by an examiner.

---

## 2. The ruling on "putting all the explanations of all the books"

**No, and it must not be done, and here is the reasoning rather than a preference.**

1. **The shelf has thirty volumes and six authorities.** Six authorities, Laxmikanth, Basu, J.N. Pandey, S.G. Subramanian, the Constitution and the law reports, agree with each other most of the time and disagree in known places. Reproducing all of them would reproduce every disagreement, at 881 MB, in a book whose standing rule is **no repetition**.
2. **The finders may not be cited at all.** Twenty four volumes are finders. The standing rule forbids a coaching name, a channel or a topper's notes appearing in the book. Their facts still have to land, but through an authority.
3. **"All the explanation" is not the test an examiner applies.** The test is: **is every examinable fact in the authorities present somewhere in the book, and is it explained on the page.** That is a coverage question, answerable with a table, not a copying question.

**So the ruling is: coverage, not transcription.** The instrument is **a coverage map, `polity/research/COVERAGE-MAP-01.md`**, one row per volume and chapter pair, with a state of `carried`, `not applicable`, or `missing`, and for `missing` the sentence that is owed. **The map is the proof that the book covers the shelf; the shelf is not proof that the book covers the syllabus.**

**What the map must produce, at minimum:** the **four authority disagreements worth teaching** (Basu against Laxmikanth on at least one doctrine, J.N. Pandey against Subramanian on at least one case reading, the two Laxmikanth editions where the 8th edition numbered a page differently), and **the list of facts the book does not carry that at least two volumes carry**. A fact carried by one finder only is not owed.

---

## 3. Current affairs, measured

**Total window, 2020 to 2026, across 32 pages: 627 mentions.**

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mentions | **73** | **21** | **28** | **112** | **175** | **89** | **129** |

**The shape is wrong.** 2021, the year of the Covid emergency orders, the DDC judgment and the beginning of the tribunal vacancies crisis, carries **21 mentions in the whole book**. 2026, a year still in progress, carries **129**, largely from the pending case calendar in chapters 16, 17 and 19. **A prelims candidate is more likely to be asked about a 2021 amendment than about a 2026 listing date.**

**Forty seven events were checked by name. Twenty are absent.** Some are absent correctly; the table says which.

### 3.1 The twenty absent, and which are owed

| Event | Owed? | Where it belongs |
|---|---|---|
| **Digital Personal Data Protection Act, 2023** | **yes**, it is the newest fundamental rights statute and appears in no page | `08a` or `08b`, station on privacy, and `25` for the Board |
| **Sub classification of Scheduled Castes, 2024** | **yes**, the seven judge bench reading of Article 341 | `08b` equality station |
| **Assam delimitation, 2023** | **yes**, the first delimitation since 1976 and the only one under a 2020 Commission | `24` and `26` |
| **UAPA and PMLA upholding, 2024 to 2025** | **yes**, and the book carries zero mentions of either Act | `08c` and `25` |
| **Special Intensive Revision of electoral rolls, 2025 to 2026** | **yes**, 13 mentions only on `01c`, which is the wrong chapter | `26` |
| **Same sex marriage judgment, 2023** | **yes**, one mention on `08b` with no explanation | `08b` |
| **One Nation One Election and the Kovind report, 2024 to 2025** | **yes**, 3 mentions and **the report is never named** | `26`, and `21` for the local body term |
| **Women's reservation, the 106th Amendment, 2023** | **yes**, 3 mentions on one page, **and the book never prints 106th** | `26` and `13` |
| **Viksit Bharat 2047 and the 2047 question in mains** | **yes**, zero mentions, and it is the framing of the current mains paper | `27-administration` and chapter 28 |
| **AI, deepfake and the 2024 to 2026 advisories** | **yes** as regulation, in `25`; **no** as a general essay | `25` |
| **G20 and India's presidency, 2023** | no for polity, the book is not a current affairs digest, **but one line in `20`** on federalism in external policy is owed | `20` |
| **Covid and the 2020 to 2021 emergency orders** | **yes**, 5 mentions total, and the *Anuradha Bhasin* and *Puttaswamy* line on internet shutdown is missing | `18` |
| **Ladli Behna and the MP welfare scheme litigation** | **yes**, zero mentions, and it is the State's own flagship scheme | `09` or `21` |
| **Ken Betwa link, the 2021 and 2025 stages** | **yes**, zero mentions, and it is the State's own inter state water case | `20` |
| **MP Global Investors Summit 2025 and the State budget line** | no, it is economics, **but the State case class expects one such fact per chapter** | `27` |
| **2024 Lok Sabha result and the 18th Lok Sabha** | **yes**, one mention in the whole book | `13`, `26` |
| **Bihar 2025 and the turnout question** | **yes**, 27 hits but all of them historic "Bihar" in chapter 01 | `26` |
| **CBI general consent withdrawals, 2018 to 2025** | **yes**, 6 mentions on `24` only | `19` and `24` |
| **Ukraine, foreign policy and Article 51** | no for this book | none |
| **Places of Worship Act and the 2024 to 2025 litigation** | **yes**, 2 mentions with no explanation | `08c` |

**Sixteen owed, four not owed. The owed sixteen are the R9 list and they are not a wish: each needs a source opened for it, and each lands in a named station.**

### 3.2 The rule this exposes

**Current affairs is not a chapter, it is a property of every content station.** A page that explains Article 356 without the 2024 to 2025 Governor cases is a page that teaches a dead section. So the fix is not an appendix: it is **one dated paragraph per content station, capped at 120 words, carrying the newest fact that changes how the article reads**, and a register that proves it.

---

## 4. Cross subject links, measured

| Marker | Hits | Pages |
|---|---:|---:|
| GS paper tag, `GS-I` to `GS-IV` | **1** | 1 |
| History cross reference | 39 | **3** of 32, and 37 of the 39 are in chapter 01 |
| Geography cross reference | **0** | 0 |
| Economy cross reference | 11 | **2** of 32 |
| Ethics and probity cross reference | 17 | 7 of 32 |
| A cross reference block of any kind | **0** | **0 of 32** |

**What the publisher asked for does not exist.** Federalism is taught in `19` with no line to the 1956 States Reorganisation debate in chapter 01, to the Ken Betwa geography, or to the fiscal deficit arithmetic the same argument needs. Fundamental rights are taught in `08a` to `08c` with no line to the DPSP in `09`, where the same case law is decided. **A candidate reading the book page by page sees twenty eight islands.**

**The rule to adopt.** Each display chapter carries **one block of three to five links**, each link naming **the chapter and station it goes to**, **the other subject it serves**, and **the sentence that explains why the connection exists**. The block is not a "see also" list; a link without a reason sentence is not a link and does not pass the gate.

---

## 5. The State's own case, measured

**568 mentions of Madhya Pradesh, Bhopal or MP across 28 of 32 pages.** The four pages without: `01a`, `01b`, `03a`, `03b`. Each of them belongs to a chapter group whose other page carries the State, chapter 01 in `01c` with 59 mentions, chapter 03 in `03c`. **So the standing rule passes at chapter level and fails if applied to every page.**

**The ruling:** the State case is a **chapter** duty, not a page duty, and **a chapter may discharge it from any of its pages**. What does not pass is a chapter whose State case is a passing mention. **Chapter 01's 59 mentions include the Company's Bhopal and Sagar treaties; `22`'s 31 include Jhabua and the Fifth Schedule; but `26` mentions Madhya Pradesh once.** `26` is the weakest State case in the book and is on the R9 list.

---

## 6. Chapters and products, measured

| | Now | Target |
|---|---:|---:|
| Served pages | 32 | 34 with display 27 and 28 |
| Display chapters | **26 of 28** | 28 |
| Stations | 387 | 387 plus 14 in the two new chapters |
| Keys verified | **6 keyed items** | every keyed item with four options |
| Facts marked `to verify` | **117** | 0 at press, each dated until then |
| Figures below the render floor | 71 | 0 after R8 |
| Figures with a declared context | **8 of 234** | 234 |
| Scene images | 7 | 7, and no new ones until the publisher rules |

**So "all chapters" is fourteen stations away**, four in display 28 (R5) and nine in display 27 (R7), plus the twelve facsimile models. **Everything else that is missing is not a chapter. It is the six dimensions above.**

---

## 7. What completion now means, and in what order

**Seven rounds remain. R3 is open. The three new rounds are inserted before R8, because R8 rewrites plates and there is no point rewriting a plate that must then be changed again for a link block or a dated paragraph.**

| Round | Carries | Depends on |
|---|---|---|
| **R3** | the instruments and the truth gates, open now | nothing |
| **R4** | the handwritten facsimile proof | R3 |
| **R11** | **the shelf deep read:** OCR, the coverage map, the four disagreements | tooling outside this sandbox |
| **R9** | **current affairs:** the register, the sixteen owed events, the dated paragraph per content station | R11 for two of the sixteen |
| **R5** | display 28's method half, four stations | R4, and R9's dated paragraphs for the mains framing |
| **R6** | display 28's banks and twelve models | R5 |
| **R7** | display 27, the prelims bank | R9, because the bank's recency window is a current affairs question |
| **R10** | **cross links:** the link block per chapter and its gate | R9, so a link does not point at a paragraph that will move |
| **R8** | backfill, plates, scenes, the 71 rewrites, chapter 01's surgery, **the image deletion commit last** | all of the above |

**Not added, and why:** no new image generation before the publisher rules, no scene for any station without a sourced fact, no chapter that restates another chapter in order to link to it, and no appendix of current affairs, because the standing rule is that a fact lives where it is explained.

---

## 8. The four risks, stated so nobody is surprised

1. **The OCR cannot be run here.** `pdftotext`, `pdfinfo`, `tesseract`, `pdftoppm`, `pymupdf` and `pypdf` are all absent from this sandbox, so **859 pages must be OCR'd on a machine that has the tooling**, and the output committed as text under `polity/research/sources/ocr/`. Until then Basu stays uncitable and the coverage map has a hole in its most authoritative row.
2. **A current affairs fact is the easiest kind to get wrong.** Sixteen owed events, each with a date, a bench or a section number, and **every one needs a source opened for it**. Where the source is not opened, the paragraph says `to verify` with the date, and that is a pass, not a failure.
3. **R9 changes word counts.** A dated paragraph per content station at 120 words across 183 content stations is about **22,000 words, a quarter of the book again**. The band rule and the 650 word split rule bind, so **R9 is allowed to split stations**, and the report must print how many it split.
4. **The .docx pair and the 46 against 40 discrepancy are small, and they are exactly the kind of thing that makes a publisher distrust a measurement.** Fix the row, open the files, correct the count, in the same commit as the first coverage map page.

---

## 9. What was not checked, said plainly

- **The two not built chapters were not assessed for content**, because they do not exist yet. Their blueprint is `BLUEPRINT-CH27-28-TAIL.md`.
- **Chapter 28's Hindi models were not read**, because the page is not built. The Devanagari coverage of Kalam is 94 of 128 codepoints and the one Hindi page is still owed.
- **The law reports and the Constitution are outside `polity/resource/`** and were measured only through the source register, which holds **one file**.
- **The examination volumes under `polity/resource/vision/` and `mains365-2025` were counted, not read.** The two mains365 extracts are 36 KB, which is not a volume.

---

## 10. The full shelf read, done, not sampled

**Section 1 above reported a shelf that had only been sampled. This section replaces it with a full read, run on 31 October 2026, and it changes the numbers.**

### 10.1 What was run

| | |
|---|---:|
| Unique volumes opened | **30** |
| Files, after 7 duplicate groups | **40 PDFs, 30 unique** |
| Pages read | **10,382** |
| Pages with no text at all | **1,131** |
| Volumes with readable text | **25** |
| Volumes blind | **5** |
| Wall clock for the whole shelf | **23 seconds** |

**The tool is `polity/audit/shelf_coverage.py`, committed, so the read is reproducible rather than quoted.** It opens every PDF with `pymupdf`, counts the pages with under 40 characters, and keeps the text.

**The 5 blind volumes:** Basu 248 pages, Basu 513 pages, Vision Governance 2021 98 pages, and the two handwritten volumes, `7. Polity complete Hand Written.pdf` 96 pages and `M.Laxmikant Polity Notes By Raj holkar.pdf` 64 pages, which are 15 and 21 characters a page and will never OCR usefully.

**So 859 pages of readable material have never been read, and 761 of them are Basu, one of the four authorities the book cites.** That is the single worst finding in this audit.

### 10.2 The coverage check, by fact class

**Every volume was searched for six classes of fact an examiner tests, and every served page was searched for the same string.** A fact is counted absent when no page carries it, and, for names, when no distinctive token of it appears anywhere.

| Class | Distinct on the shelf | In two or more volumes | Absent from the book |
|---|---:|---:|---:|
| Articles of the Constitution | 439 | 394 | **67** |
| Amendment numbers, 1 to 110 | 105 | 91 | **1** |
| Schedules | 12 | 12 | **0** |
| Named cases | 919 | 340 | **86** |
| Acts and Codes | 1,862 | 853 | **108** |
| Named bodies | 1,993 | 722 | **112** |

**Four of the six classes are in good shape and two are not.** The Schedules are complete, 104 of 105 amendment numbers are carried, and the single missing amendment is **the 106th, the women's reservation amendment**, which is the same hole the current affairs check found independently. **Articles, cases, Acts and bodies are where the book is thin.**

### 10.3 The register, 374 rows

**`polity/research/MISSING-FACTS-REGISTER-01.md`, generated, one row per fact, each with a first status so that no row reaches a human being blank.**

| Status | Rows |
|---|---:|
| owed: named body | 112 |
| owed: named Act or Code | 93 |
| owed: check the substance, then print the number | 67 |
| artefact: extraction fragment, check by hand | 61 |
| owed: named case | 27 |
| covered by the amendment number | 12 |
| owed | 1 |

**Spot checks by hand, to prove the register is not noise:** Article **335** and Article **351** are genuinely absent, and so are the **Santhanam Committee**, the **FRBM Act**, the **Official Secrets Act**, the **National Green Tribunal**, the **sub classification of Scheduled Castes** and **106th**. **Minerva Mills and Kihoto Hollohan are present**, and the first pass wrongly flagged them, which is why the case rule is written to accept one full side of a citation.

### 10.4 The limits, stated before anyone relies on this

1. **A number absent is not a fact absent.** The substance of Article 335 may sit in a page that never prints "335". **So 67 is a to do list, not 67 holes.** Each row is closed one of four ways: `printed`, `substance carried and the number added`, `artefact`, or `not owed` with the reason.
2. **Matching is lexical.** A case cited as "Kesavananda" is not matched against "Kesavananda Bharati v State of Kerala". The register errs towards absent, so a human read is mandatory and cheap.
3. **The 5 blind volumes are outside the check entirely**, so a fact that only Basu carries cannot appear in this register. **Basu's 761 pages are the known hole in the known hole.**
4. **Foreign cases are not owed.** Marbury against Madison appears once and is context, not syllabus.

### 10.5 The OCR, running

**`polity/audit/ocr_shelf.py` renders each page at 150 dpi and reads it with RapidOCR, one JSON line per page, and it resumes where it stops.** It is running over the three readable blind volumes in this order: Basu 248, Vision Governance 2021, Basu 513. Measured rate **7.6 seconds a page**, so **248 pages take about 31 minutes and the full 859 take about 1 hour 49 minutes**.

**Two rules already ruled and repeated because OCR invites cheating:**

- **OCR text locates a passage, it never becomes the citation.** The citation is the printed page of the volume.
- **A sentence whose only reading is OCR carries `to verify` until a human eye reads that page.**

### 10.6 What this changes in the plan

**R11 is no longer "build the map". It is "close the register".** The read is done, the extraction is committed, the register exists. What remains is the triage of 374 rows, the OCR corpus, and the coverage map that assigns every closed row to a station. **The acceptance for R11 is now: no row left `untriaged` and every row closed into one of the four states.**
