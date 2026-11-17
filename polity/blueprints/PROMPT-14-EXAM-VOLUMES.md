# The exam volumes: build order, exact stations, and the handwritten page

**For.** the implementor on `arena/fee670f7-mp`, reading at **`e624b49`**.
**Asked for by.** the second auditor, through the publisher.
**Written by.** the planner, `arena/edcf8c4f-mp`.
**Basis.** `GAP-ANALYSIS-2026-10-30.md`, `blueprints/chapters/24-*.md`, `25-*.md`, `26-*.md`, `27-prelims-question-bank.md`, `28-mains-answer-lab.md`, `28-handwritten-rule.md`.

---

## 0. The order, and why it is this order

| Step | What | Why it is here |
|---:|---|---|
| **1** | The chapter renumbering sweep, `PROMPT-13-NUMBERING-OFFSET.md` | 20 pages print a number one too high. New chapters cannot take 24, 25, 26 while old ones print 24 |
| **2** | Plate 1, `s2-2`, per `HANDOVER-CH02-PLATE1-01.md` | it is already specified and it pays for itself in the ledger |
| **3** | Three missing content chapters: 24, 25, 26 | elections is not optional in a polity book |
| **4** | Chapter 27, the prelims bank | it links to chapters that will then exist |
| **5** | Chapter 28, the mains lab with the handwritten facsimiles | published last by the publisher's instruction |

**Do not run two steps at once.** Each ends with a checker run and a report. A round that lands a chapter and a facsimile template together is a round where neither gets checked.

---

> **Correction, 30 October: chapters 24, 25 and 26 are not written from scratch.** Drafts exist in `polity/` (1,785, 1,805 and 1,643 words, 6 and 6 and 5 sections, three figures each) with their research attached and no dashes. The work is conversion to the house station pattern and the blueprint anchors, then an audit. `rounds/R2-three-drafts.md` is the current instruction for that step; this file's section 1 stands as the station and research specification.

## 1. Step 3: the three missing chapters

**Files, exactly these names.** `25-regulatory-quasi-judicial.html`, `26-elections-rpa.html`, `27-administration-governance.html`. The file numbers stay as they are; the **display numbers are 24, 25 and 26** after step 1, which is why step 1 comes first.

**Stations, exactly these ids, none added and none merged.**

| Page | Display | Stations |
|---|---:|---|
| `25-regulatory-quasi-judicial.html` | **24** | `s24-0` the map, `s24-1` tribunals under Articles 323A and 323B, `s24-2` each regulator in one row, `s24-3` the independence problem, `s24-4` where a regulator's order is appealed, `s24-5` Madhya Pradesh's regulators and tribunals |
| `26-elections-rpa.html` | **25** | `s25-0` the map, `s25-1` the RPA 1950 and 1951, `s25-2` disqualification, `s25-3` the reforms ladder, `s25-4` the election machinery, `s25-5` Madhya Pradesh elections in fact |
| `27-administration-governance.html` | **26** | `s26-0` the frame, `s26-1` the All India Services, `s26-2` the reform commissions, `s26-3` the civil service framework, `s26-4` e-governance and delivery, `s26-5` the state's administration |

**Every page carries the house station pattern**: the answer in twenty seconds, the body, the arithmetic or the comparison, the trap pair, the exam relevance, the State's own case, the sources. Use `polity/blueprints/STATION-PATTERN.md` and do not invent a variant.

**Research.** Chapter 24 and 26 are fed by parts already answered. **Chapter 25 (elections) has no part of its own**: build it only from claims that exist in the pack and mark every gap "to verify" with the date. **Do not write a claim the pack does not hold.** If more than a third of the stations would be "to verify", stop and report that instead, because a chapter that is a third holes is not a chapter.

**Figures.** These three pages get **one figure each, no more**, and each must **retire at least one allowance line** or add none. Ceiling: `figure_allow.tsv` ends at **95 or lower**.

---

## 2. Step 4: chapter 27, the prelims bank

**Files.** `28a-prelims-how-and-method.html`, `28b-prelims-upsc.html`, `28c-prelims-mppsc.html`, `28d-prelims-mocks.html`, `28e-prelims-ledger.html`. **Display number 27.**

**Stations, exactly these ids:** `28a-0` how to use the bank, `28a-1` method, `28b-0` UPSC track, `28b-1` how a solution is written, `28c-0` MPPSC track, `28c-1` the other State commissions, `28d-0` two timed mocks, `28e-0` the ledger, `28e-1` the disputed keys.

### 2.1 The item, and the six fields it must carry

Every item is one row in `polity/work/exam/question-ledger.csv` **and** one card on the page. Ids: **`P-U-YYYY-NNN`** for UPSC, **`P-M-YYYY-NNN`** for MPPSC, **`P-S-<state>-YYYY-NNN`** for another commission.

| Field | Rule |
|---|---|
| the stem | verbatim from the paper, in the paper's own words, Hindi retained where the paper is Hindi |
| the four options | **all four**, verbatim, labelled (a) to (d) |
| the official key | the commission's own key, with the URL and the date read |
| the reasoned key | the book's own answer, printed **only where it differs** from the official key |
| the solution | four lines: the answer in one, the reason in two, the trap in one |
| the home | the station that teaches it, as a resolving link |

**An item that lacks the paper, the year, the question number or an opened official key is not printed.** It goes in the ledger with `status: to verify` and does not appear on the page. That rule is the whole difference between a question bank and a compilation.

### 2.2 What the shelf can and cannot supply, so that nobody wastes a round

- The pack's **70** PYQ blocks **all** say "the exact paper and question number are to verify". **None may be printed as an item.** They become the `to verify` ledger rows.
- `00-MPPSC-PYQ-REGISTER.md` has **189** questions from 1990 to 2025 with **183** compiled keys and **6** with none. **Zero** rows carry all four options, **47** carry one, **141** carry none. **A row without its options may not become an item.** The register is a lead list, and the page says so.
- **One known wrong key must be printed as a wrong key**: 2020, "in which year was the last election of the Indian Legislature under the Government of India Act 1919 held", compiled key 1945. The last election under the 1919 Act was **1934**; the 1945 election was under the 1935 Act. Print both, labelled, in `28e-1`.
- **If the official papers have not arrived**, build `28a` in full, build `28b-1` and `28e-1`'s method and dispute rules, put the ledger on the page with its counts and its `to verify` column, and **build no item cards**. Then report the item count as **0** and say why. **A bank of invented items is the worst possible outcome of this round.**

### 2.3 The mocks

`28d-0` carries two timed mocks **only if** at least 20 verified items exist per service. Otherwise it carries the structure, the timer, the negative marking arithmetic from the current notifications, and a line saying it is filled when the ledger passes 20.

---

## 3. Step 5: chapter 28, the mains lab, and the handwritten page

**Files.** `29a-mains-method.html`, `29b-mains-upsc-bank.html`, `29c-mains-models.html`, `29d-mains-mppsc.html`, `29e-mains-ledger.html`. **Display number 28.**
**Stations:** `29a-0` reading the question, `29a-1` the architecture, `29a-2` word and time budgets, `29a-3` how to read a model page, `29b-0` the UPSC bank, `29c-0` the models, **`29c-1` the model page itself**, `29d-0` the MPPSC bank and Hindi models, `29e-0` the ledger and the last 90 days.

**`polity/04-mains-answer.html`, 13 stations and 2,717 words, is migrated, not deleted.** The mapping is in the blueprint, station by station. The old file becomes a redirect stub in the house style. **Nothing in it is lost**, and the migrated text is checked in by a table of old id to new id in the report.

### 3.1 The handwriting face, which is one decision and must be made first

The rule is that the page **looks scanned and behaves like a document**: real characters in a handwriting typeface, never an image of writing. The repository today has **no font file and no `@font-face` anywhere**, so:

1. **Preferred.** Add `polity/assets/fonts/` with one open-licence handwriting face (SIL Open Font Licence, for example Patrick Hand, Caveat or Kalam), its `OFL.txt`, and one `@font-face` rule in the page's inline style. Subset it if the tooling allows. **Record the font name, its licence and its file size in the report**, and never a font whose licence forbids embedding.
2. **Fallback, if no font can be bundled.** A declared stack: `font-family: "Bradley Hand", "Segoe Print", "Comic Sans MS", "Chalkboard SE", cursive;` with a comment on the page saying the face varies by device. **This is allowed and it is visibly weaker; say which of the two you did.**
3. **Never** render the page as an image, a canvas, a PDF or an SVG of glyph outlines. The text must be selectable, searchable and readable by a screen reader.

### 3.2 The page itself, to the millimetre

A **facsimile block**, one per model, built as **HTML with an inline SVG for the paper furniture**, not as an SVG plate. Geometry, at a **980 wide** canvas or a full column, A4 portrait ratio:

- **background**: cream paper, `#fbf8f1`; **ruled lines** every 26 px, 1 px, `#d9e2ea`; a **red margin line** at 64 px from the left, 1 px, `#e0a0a0`.
- **the spine**: the question answered, on one line at the top, with **year, service, paper and marks**. A reader never looks away to know what is being answered.
- **the answer**: handwriting face at **16 to 19 px**, line height **26 px** so the ruled lines show through the gaps, colour near ink blue `#1c2b4a`, first line indented.
- **corrections**: **two or three struck words** with a single line through them, **one bracketed insertion**, and **one arrow into the margin** carrying a note. The struck word is the vague one and the replacement is the exact one: struck "many", inserted "eleven of the twenty five".
- **the diagram**: **one hand-drawn SVG inside the body**, at the point where the argument turns, in blue or black pen, wobbly lines, uneven arrowheads, labels in the handwriting face, no icons and no generated image. **One diagram in a 10 mark answer, two in a 15 mark answer.**
- **the corner**: word count and the minutes the answer should take, written small, so a reader calibrates.
- **the page number**: bottom corner, in the handwriting face.

### 3.3 The seven marks, and the station that teaches them

`29a-3` names these seven, in this order, and **every model page must let a reader find all seven by eye in under a minute**: the directive word underlined with its demand decoded in the margin; the opening in the first line; the diagram where the argument turns; the examples boxed with a year on each; the counter view named before it is answered; the conclusion that returns to the directive word; the word count and time in the corner.

### 3.4 How many models, and which

- **UPSC:** `29c-0` carries **50 to 70** full answers at 150 and 250 words. **If the official mains papers have not arrived, build 12** from questions the book itself poses at the end of chapters, each marked "practice question, not a previous year question" on the spine. **Never label an invented question as a PYQ.**
- **MPPSC:** `29d-0` carries the state's questions on the same grid, with **Hindi models for at least half** the priority set, in Devanagari in the same facsimile.
- **Both banks** carry, per question: the verbatim question with year, paper and marks; a **three to five line demand decode**; and a **skeleton** with the part word counts that sum to the budget.

### 3.5 The word budget arithmetic must be tested, not asserted

Every skeleton prints its parts and its total. **The parts must sum to the total, and to the mark band**: 10 marks is 200 words and 15 marks is 250 in this book, both with one diagram. Write the test into the page build: any skeleton whose parts do not sum is a failure, not a rounding.

---

## 4. The checkers, and the two new ones to write

| Check | What it must pass |
|---|---|
| `tools/check_units.py` | no arrow or decision shape on a non-flow figure, no text under 11 px at 980 wide, `title` and `desc` on every SVG |
| `tools/check_numbering.py` | headings, labels, contents and the **blueprint** number agree, after step 1 |
| **`tools/check_exam_items.py`** (new) | every printed item has an id matching `P-[UMS]-YYYY-NNN` or `M-[UMS]-YYYY-NNN`, a year, a paper, a question number, four options, an official key with a URL and a read date, and a home link that resolves. **An item missing any field fails the build**, and so does an item whose ledger row says `to verify` while the page prints it |
| **`tools/check_facsimile.py`** (new) | every model page has: the spine with year, service, paper and marks; at least one SVG diagram; two or three struck words; the corner word count and minutes; a word total inside the band; and **no `<img>`, no `<canvas>`, no `<object>`, no embedded PDF** |

---

## 5. The mechanical no fact lost test

For every file built or migrated, the report carries:

1. **The old id to new id table** for `04-mains-answer.html`'s 13 stations, and a diff of the words carried across.
2. **The station count per file**, and it must equal the count in the blueprint: 27 has **9**, 28 has **9**, and the three content chapters have **6, 6 and 6**.
3. **The item counts**: printed, `to verify`, disputed keys, and items per home chapter.
4. **The model counts**: facsimile pages built, diagrams inside them, and the word total of each against its band.
5. **Every numeral that was in the old file and is not in the new one**, named, with the reason.
6. **The ledger**, before and after: `figure_allow.tsv` lines, and it must be **95 or fewer**.

## 6. What must not happen, in one list

- No invented question, no invented year, no invented key. **An item without an opened official source is a `to verify` row and not a card.**
- No item printed from a register row that lacks its options. **141 of the MPPSC register's 189 rows are in that state.**
- No facsimile built as an image, a canvas or a PDF, and no model page without a diagram.
- No model page labelled a previous year question unless the paper says so.
- No chapter renumbered twice, and no station id invented for a chapter that already has a blueprint.
- No figure that adds an allowance line. **The cap is 95 and it may only shrink.**
- No em dash and no en dash, in any file, including the facsimile's marginal notes and the ledger's comments.
- No chapter 27 or 28 page indexed in `read.html` before the page exists.

## 7. The report, in eight lines

1. Step number, files created or edited, commit.
2. Station counts against the blueprint counts.
3. Items: printed, `to verify`, disputed, per service and per year range.
4. Models: count, diagrams, word totals against their bands.
5. The two new checkers' output and exit codes.
6. `check_units.py` and `check_numbering.py` output, and `figure_allow.tsv` before and after.
7. The old to new id table for the migrated mains method page.
8. Dash count per file, and the font decision with its licence.
