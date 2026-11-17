# Work order R9, R10 and R11: coverage, current affairs, cross links

**Planner, 31 October 2026. Drawn from `polity/audit/GAP-ANALYSIS-03-OMNIBUS.md`, measured at implementor `53d576e`.**
**These three rounds sit between R4 and R8. Read with `IMPLEMENTOR-PACK.md` sections 14, 15 and 16.**

**Why they exist.** R3 to R8 built instruments, products and plates. None of them answered the publisher's three questions: **are all the books in the book, is the current affairs there to today, and is every topic joined to the subject it belongs to.** The omnibus audit answered all three in the negative for the book and positively for the instruments. These rounds close the three gaps.

---

## R11 first, because R9 depends on it

**The read is already done, on 31 October 2026, by the planner. R11 is no longer "map the shelf". It is "close the register".**

**What exists and must not be redone:** `polity/audit/shelf_coverage.py` reads all **30 unique volumes, 10,382 pages**, in **23 seconds**, and writes **`polity/audit/SHELF-COVERAGE-01.md`** and **`polity/research/MISSING-FACTS-REGISTER-01.md`**. The register holds **374 rows**. `polity/audit/ocr_shelf.py` OCRs a volume page by page and resumes.

### 11.1 Close the 374 rows

**Every row is closed into exactly one of four states, in the register, in place:**

| State | Meaning | Evidence the row needs |
|---|---|---|
| `printed` | the page carries it | page and station id |
| `substance carried, number added` | the explanation is there, the name or number was not printed | the station, and the string added |
| `artefact` | the extraction invented it | the reason, in one clause |
| `not owed` | foreign, obsolete, or below the syllabus | the reason, named |

**Acceptance:** `grep -c untriaged` returns **0**, the counts by state are printed, and **every `printed` row resolves to a station id that exists**.

**Do the 67 Articles first**, because they are mechanical and the chapter mapping is already in the tool. **Then the 27 cases, then the 93 Acts, then the 112 bodies.**

### 11.2 The OCR, running now, 859 pages

| Volume | Pages | Output |
|---|---:|---|
| `Introduction to the Constitution of India by D D Basu (z-lib.org).pdf` | 248 | `polity/research/sources/ocr/basu248.jsonl` |
| `Polity  Governance 2021 in English (Vision IAS)` | 98 | `polity/research/sources/ocr/vision-governance-2021.jsonl` |
| `Introduction To The Constitution Of India (Dr. Durga Das Basu).pdf` | 513 | `polity/research/sources/ocr/basu513.jsonl` |

**Measured 7.6 seconds a page at 150 dpi: 859 pages is about 1 hour 49 minutes, and a killed run resumes.** The two handwritten volumes are excluded, 15 and 21 characters a page, and the report says so rather than spending 160 minutes on them.

**Acceptance:** the three files are committed under `polity/research/sources/ocr/`, the report quotes the first and last page of each with the page number, and **ten proper nouns are read off one random page: more than three wrong makes the corpus unusable and the report says so.**

**Two rules on OCR, and they are not negotiable:** the citation is **the printed page of the volume, never the OCR string**; and a sentence whose only reading is OCR carries **`to verify`** until a human eye reads that page.

### 11.3 Re-run the same read over the OCR text

**When the OCR lands, re-run `shelf_coverage.py` with the OCR text added to the shelf count.** The register will grow, and **the growth is the measurement of what Basu was hiding.** Print the before and after row count in the report. A register that does not move would mean the OCR failed.

### 11.4 The coverage map, now a by product

**`polity/research/COVERAGE-MAP-01.md`:** a 28 row chapter table naming the two authorities that own each chapter, a 30 row volume table naming the chapters each volume fed, and **the four authority disagreements worth teaching**, each with two printed page citations. **Acceptance:** the map's arithmetic closes: rows, closed, deferred, by rule.

## R9: current affairs 2020 to 2026

### 9.1 The register, before a single paragraph is written

**File: `polity/research/CA-REGISTER-01.md`.** One row per event. Nine fields, all required:

| Field | Rule |
|---|---|
| `date` | day, month, year; a range where the event is a range |
| `event` | one sentence, no adjectives |
| `kind` | `judgment`, `statute`, `amendment`, `rule`, `commission`, `election`, `state`, `institution` |
| `chapter` | the display chapter that must carry it |
| `station` | the station id, or `new` with the proposed id |
| `source` | the opened source, with page or paragraph |
| `status` | `printed`, `owed`, `to verify`, `out of scope` |
| `words` | the words the paragraph will take, capped at **120** |
| `why it changes the reading` | one sentence; **a row without this field is not a current affairs row** |

**The coverage floor, and it is a floor not a target:** **every display chapter carries at least three dated events between 2020 and press**, of which **at least one is 2024 or later**, and **the whole book carries at least forty**. The sixteen owed events in the omnibus audit are the first sixteen rows and may not be dropped.

### 9.2 The dated paragraph, and its shape

**One paragraph per content station, at the end of the station, before the pattern drill.** Its shape is fixed:

1. **the date**, printed,
2. **what happened**, one sentence,
3. **which article, section or bench**, named,
4. **how it changes the reading of the station**, one sentence,
5. **the link to the 1950 question**, one clause.

**Sixty words is the normal length. One hundred and twenty is the cap. A station that has no newest fact does not get a paragraph, and the register records why.**

### 9.3 The gate

**New tool: `tools/check_dated.py`.** It reads the 32 source pages and the register, and it fails on:

- a content station with **no dated event** where the register says one is owed;
- a dated event in a page with **no register row**;
- a register row marked `printed` with **no matching string in the named station**;
- a paragraph **over 120 words**;
- a date **later than the press date**, and a date with **no year printed**;
- a row **without a source**.

**Acceptance:** the gate is green, and **the register's own arithmetic is printed: rows by year, by chapter, by status.** The report prints the **thin years** and what was done about 2021 and 2022, which stand at 21 and 28 mentions today.

### 9.4 The eight thin pages, named

The pages that carry fewer than three post 2020 facts and where the register must place them first: **`02`, `03a`, `06`, `07`, `10`, `20`, `23`, `26`**. `20` and `26` are the thinnest and both have an owed event already listed: **Ken Betwa for `20`, the 18th Lok Sabha and the 106th Amendment for `26`**.

### 9.5 What R9 may not do

- **May not create a current affairs chapter or appendix.** The standing rule is that a fact lives where it is explained.
- **May not print a fact from a newspaper summary alone** where the fact is a judgment: the judgment, the order or the gazette is the source.
- **May not exceed 120 words per station**, and may not use a dated paragraph to smuggle back prose that R8 is cutting.

---

## R10: cross links, three to five per chapter

### 10.1 The block

**One block per display chapter, placed after the last content station and before the question material, with the heading `What this chapter connects to`.** Each link is **four things**: the **chapter and station** it goes to, the **subject** it serves, a **reason sentence** of 25 to 40 words, and **whether the link runs one way or both**.

**The subjects, named exactly as the papers name them:** `GS-I history`, `GS-I geography`, `GS-II polity`, `GS-III economy`, `GS-III environment`, `GS-IV ethics`.

### 10.2 The floor

- **at least three links per chapter, at most five**;
- **at least one link out of the polity paper** for every chapter, because the publisher's complaint was islands;
- **at least one link to the State's own case**, for the chapters that carry one;
- **a link to chapter 27 and a link to chapter 28** from every content chapter, because the tail is where the material is used.

**Fifty two to eighty links in total. Each carries a reason sentence. A bare "see also" fails the gate.**

### 10.3 The gate

**New tool: `tools/check_links.py`.** It fails on:

- a block with fewer than three or more than five links;
- a link whose target **does not exist** as a page plus station id;
- a link with **no subject tag**, or a tag outside the six;
- a reason sentence **under 25 or over 40 words**;
- a link that **points at the same chapter**;
- a chapter with **no link out of GS-II**.

**Acceptance:** green on all 30 content chapters, and the report prints the **link matrix**: which chapters link to which, and the **three pairs that link most**, because those are the pairs an examiner sets together.

### 10.4 What R10 may not do

- **May not restate the other chapter.** A link explains the connection; it does not teach the other station again. **Two sentences of other chapter content is the ceiling.**
- **May not link to a station that R9 is about to move.** R10 lands after R9 for this reason. If a link target moved, the link moves in the same commit.

---

## The signs that these three rounds are done

1. **The shelf closes arithmetically:** 40 PDFs, 30 unique, 2 .docx opened, 859 pages OCR'd or named as deferred with a reason.
2. **The coverage map exists**, with a missing list, and every row is closed or carries a named round.
3. **The register carries at least forty dated events**, no row without a source, and the gate is green.
4. **Every content station's dated paragraph is 120 words or under**, and the eight thin pages are no longer thin.
5. **Every content chapter carries three to five links**, each with a reason sentence, and the gate is green.
6. **Nothing in these rounds moved a picture, added an allowance line, or wrote a research block that the implementor sourced itself.**

**One round, one commit, one report. Three rounds, three commits, three reports.**
