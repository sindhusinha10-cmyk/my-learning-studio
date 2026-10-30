# Prompt for Auditor 2: the current affairs plan, the State section, the plates and the handwritten answers

**STATUS: this file is the instruction. Its product files are `STATUS: proposed` by the auditor.**
**Planner, 31 October 2026. Start from planner commit `68613cd`, branch `arena/edcf8c4f-mp`. Work on your own branch `arena/861081c9-mp`. Never merge the planner branch; read it by `git show <sha>:<path>`.**

## 0. What you are being asked for, in one paragraph

**A complete, sourced, chapter by chapter plan for the polity current affairs of 2020 to press, a Madhya Pradesh section inside it, a plate and image plan for the same material, and a plan for handwritten mains answers on current affairs questions from any public service commission.** You produce **plans and a register**, not chapters. The implementor will build from them in R9, R10 and R12. **Your value is coverage and evidence, not prose.**

## 1. Read these first, all by `git show 68613cd:<path>`

| # | File | Why |
|---:|---|---|
| 1 | `polity/blueprints/LIVE-INDEX.md` | the fourteen documents that instruct |
| 2 | `polity/audit/GAP-ANALYSIS-03-OMNIBUS.md` | **section 3 is your starting grid**: 47 events checked, 20 absent, 16 owed |
| 3 | `polity/blueprints/R9-R11-WORK-ORDER.md` | R9 is the round your plan feeds; its register fields are yours |
| 4 | `polity/blueprints/SELF-CONTAINMENT-STANDARD-01.md` | a reader with the page and nothing else |
| 5 | `polity/blueprints/IMAGE-AND-SVG-POLICY-01.md` | **what may be drawn, and by whom** |
| 6 | `polity/blueprints/PLATE-CONTEXT-STANDARD-01.md` | the ten things a plate carries |
| 7 | `polity/blueprints/FONT-DECISION-01.md` (in `polity/research/`) | the handwriting face for the facsimile pages |
| 8 | `polity/research/MISSING-FACTS-REGISTER-01.md` | the 374 rows; some are current affairs and belong in your plan |

## 2. The four phases, in this order

### Phase 1, the year ledger, 2020 to press

**Before a single chapter is touched, build the spine: what happened, year by year.**

- **One row per event**, in `CA-REGISTER-01.tsv`, which is already seeded with 40 rows.
- **Target: 12 to 20 events a year for 2020 to 2023, and 25 to 40 a year for 2024, 2025 and 2026**, because the examination is set near the press date. **That is 140 to 200 rows in total.**
- **Every year's top ten are marked `anchor`**, and the anchors are the ones the Appendix A timeline plate draws.
- **For 2024 onward, the detail is finer**: date to the month, the bench or the section, and the immediate consequence.

### Phase 2, chapter by chapter, all 29

**`CA-CHAPTER-GRID.md` is the working file.** For every display chapter, from 01 to 14 plus the tail, you fill four things:

1. **the hooks**, three or more events that chapter must carry, each with a register id;
2. **the station** each hook lands in, by `h2` id, or `new` with a proposed id;
3. **the words** the paragraph takes, capped at 120;
4. **the one line** on how it changes the reading of that station, and **the 1950 link**.

**A chapter with fewer than three hooks fails the grid**, and the failure is written in the grid, not hidden. **Chapters 01, 02, 03a, 03b, 03c and 04 are history and structure; their hooks are anniversaries, new scholarship and the Constituent Assembly papers, not news.** Say so in the grid rather than forcing a news item into 1857.

### Phase 3, the Madhya Pradesh section

**`CA-MP-SECTION-PLAN.md`.** The State's own case, 2020 to press, in five groups: **the Constitution and the State**, **the schemes**, **the courts and the commissions**, **the elections**, and **the geography that is law** (inter state water, scheduled areas, forests).

- **Twenty rows minimum**, each dated, each with the source to open.
- **A State row is not allowed to be a national row with "in Madhya Pradesh" appended.** If the State did not do anything distinct, the row says `national only` and is not used.
- **Every row names the chapter and station it lands in**, the same as Phase 2.

### Phase 4, the plates and the handwritten answers

**`CA-PLATES-AND-IMAGES-PLAN.md`** and **`CA-FACSIMILE-PLAN.md`**, both described in their own files, and both are plans: you draw nothing and you write no answer.

## 3. The register, and it is the deliverable that matters

**`CA-REGISTER-01.tsv`, tab separated, thirteen columns, and no row may leave one blank:**

```
id  date  event  kind  chapter  station  state  anchor  source  status  words  why_it_changes  cutoff
```

| Column | Rule |
|---|---|
| `id` | `CA-0001` upward, never reused |
| `date` | `YYYY-MM-DD`, or `YYYY-MM` where the day is not the point, or `YYYY` for an annual event |
| `event` | one sentence, no adjectives, no "historic", no "landmark" |
| `kind` | `judgment`, `statute`, `amendment`, `rule`, `notification`, `commission`, `election`, `scheme`, `institution`, `report` |
| `chapter` | the display chapter, `01` to `28`, or `APPX` for the ledger only |
| `station` | the `h2` id, or `new:<proposed>` |
| `state` | `national`, `mp`, or `both` |
| `anchor` | `yes` for the year's top ten, else blank |
| `source` | **the judgment name and citation, or the gazette, or the report, with the page or paragraph to be opened**, or `to open:` and what to open |
| `status` | `owed`, `printed`, `to verify`, `out of scope` |
| `words` | the paragraph's budget, 60 normal, 120 at most |
| `why_it_changes` | **one sentence on how the reading of the station changes**; a row without this is deleted, not fixed |
| `cutoff` | the press date, or `31 March 2027, default` |

**A row is `printed` only when the implementor's page carries it.** Before that, `owed`. **You are not allowed to mark your own row printed.**

## 4. The evidence rules, and they decide whether the plan is usable

1. **A judgment is cited by its name and its court and its year**, and the paragraph that holds the ratio is named. **A newspaper summary is a locator, not a source.**
2. **A statute is cited by its number and year**, for example Act 22 of 2023, and the section.
3. **An amendment is cited by its number**, and the Articles it touched, which the article ledger already carries.
4. **A scheme is cited by the government order or the budget line**, not by a press release.
5. **Anything you cannot open is written `to verify` with the date you tried**, and it stays in the register, because a hole you can see is worth more than a hole somebody fills from memory.
6. **No Wikipedia, no coaching material, no YouTube, ever.** If a fact exists only there, it is a `to verify` row and it is not used.

## 5. What you may not do

- **You may not edit a chapter file, ever.** You are an auditor, and the publisher's rule binds you too.
- **You may not write the dated paragraphs.** You specify them; R9 writes them.
- **You may not draw a plate or make an image.** You propose plates in words, with the facts they carry.
- **You may not invent a date, a bench strength, a section number or a scheme amount.** A wrong number in a current affairs register is worse than an empty row.
- **You may not add a chapter.** The ledger is **Appendix A**, and the chapter count stays 29.

## 6. The acceptance, and it is seven numbers

1. **140 to 200 register rows**, no blank column, **zero rows without `why_it_changes`**.
2. **All 29 chapters gridded**, and **every chapter with three hooks or an explicit written reason why not**.
3. **20 or more Madhya Pradesh rows**, each with a distinct State action.
4. **At least 40 `anchor` rows**, ten a year for the four most recent years.
5. **The plate plan names 10 to 14 plates**, each with its station, its facts and its key words, **and every one is a vector plate with no raster**.
6. **The facsimile plan names 10 to 12 handwritten answers**, each with its exam and year or the words "practice question, not a previous year question", its marks and word budget, and its one diagram.
7. **Every row's source is either openable today or written `to verify` with the date.**

## 7. The report, eight lines

1. rows written, by year and by chapter;
2. chapters gridded, and the chapters that failed the three hook floor with the reason;
3. State rows, and the five groups;
4. anchors per year;
5. plates proposed, and the station each serves;
6. facsimile answers proposed, and the exam of each;
7. the ten events you could not open, listed, each with what you tried;
8. **what you would cut if the publisher said the chapter 04 and 28 build must not slip.**

## 8. The one thing to keep in mind

**The book already carries 627 year mentions from 2020 to 2026 and the 2021 year has 21.** The gap is not that current affairs is missing. **The gap is that it is thin where it is hardest, and uneven where it is thinnest.** Your job is to make the coverage a straight line, and to prove it with rows.
