# Whole Book Blueprint 01: missing Chapters 27 and 28

## 1. Missing chapter finding

At implementor `aa3dbda`, display Chapters 01 to 26 exist as production source pages. The missing products are:

- **Chapter 27 · Prelims Question Bank: UPSC, MPPSC and the State Commissions**
- **Chapter 28 · Mains Answer Lab: UPSC and MPPSC, All Mains Questions**

They are last by instruction, not optional. Content chapters should link into them. Full question sets should not remain scattered inside content chapters once these products exist.

The planner blueprint file names use legacy numeric prefixes:

- Chapter 27 files are `28a` to `28e`.
- Chapter 28 files are `29a` to `29e`.

The planner should confirm that these file names remain, because changing them after prompts and links are written would create avoidable churn.

## 2. Shared evidence rule

The official paper is the evidence. For every question or model claimed as previous year material, the ledger must identify:

- commission;
- examination;
- paper;
- year;
- question number when printed;
- source document;
- page or locator;
- language version;
- whether an official key exists.

Unofficial compilations may help locate a paper but must not be cited on a served page or treated as the key authority.

## 3. Shared question ledger

Create one production ledger, proposed path:

`polity/work/exam/question-ledger.csv`

One row per item. Minimum fields:

| Field | Purpose |
|---|---|
| `item_id` | Stable ID such as `P-U-2024-001` or `M-M-2023-014` |
| `exam_family` | Prelims or Mains |
| `commission` | UPSC, MPPSC or named State commission |
| `exam_name` | Official examination name |
| `paper` | Paper and subject |
| `year` | Examination year |
| `question_no` | Printed number if any |
| `language` | English, Hindi or bilingual status |
| `question_text` | Verbatim text after transcription check |
| `options_json` | Prelims options |
| `marks` | Mains marks or Prelims mark value |
| `official_key` | Key value or blank |
| `key_status` | Official, disputed, revised, missing or not applicable |
| `source_file` | Official source identity |
| `source_locator` | Page or location |
| `source_hash` | Hash of registered source text or file |
| `chapter_no` | Display chapter home |
| `station_id` | Content station home |
| `topic_tags` | Controlled topic vocabulary |
| `solution_status` | Not written, draft, audited |
| `model_status` | For Mains models |
| `verified_by` | Reviewer identity or role |
| `verified_on` | Date |
| `notes` | Ambiguity and transcription notes |

The served HTML should be generated from this ledger or from structured records derived from it. Hand typing the same question in several HTML files invites drift.

## 4. Chapter 27 blueprint

### 4.1 Promise

Every in scope previous year Prelims polity question is officially sourced, keyed, explained, tagged and linked to the content station that teaches it.

### 4.2 Standing scope default

Planner decision WB-D08 defers the final scope to the publisher but sets a standing default so R7 is not blocked:

- **UPSC Prelims: 2016 to 2025**, the last ten papers in the default.
- **MPPSC Prelims: 2018 to 2025**, the last eight papers in the default.
- **Other State commissions:** include only where all options and an official key are opened; give each commission one column.
- A paper that cannot be opened is a ledger row, never an item card.
- Deleted, revised and disputed questions keep their key status visible.
- Hindi is preserved where the official paper is Hindi or the meaning differs.
- CSAT polity adjacent treatment remains outside this default unless the publisher amends it.

The publisher may raise the year range by amendment. Raising the range expands the ledger; it does not change the item architecture.

### 4.3 File and station architecture

#### `28a-prelims-how-and-method.html`

| Station | Content |
|---|---|
| `28a-0` How to use this bank | IDs, tracks, filters by reading route, key honesty |
| `28a-1` Method | Elimination, statement logic, negative marking arithmetic and time budget |
| `28a-2` The solution form | Four line solution and distractor autopsy |
| `28a-3` Practice protocol | Chapter test, mixed test, error log and spaced return |

#### `28b-prelims-upsc.html`

Organise by display content chapter, with a year index at the top.

For each content chapter:

- coverage tile: years and item count;
- item ledger in year order;
- repeated traps;
- links back to stations;
- a short chapter test entry point.

#### `28c-prelims-mppsc.html`

Use the same chapter grid as UPSC.

Additional requirements:

- preserve Hindi where the official paper is Hindi or meaning differs;
- identify translation ambiguity;
- include MP specific polity and State facts under their content homes;
- never print an item from a register row lacking all options.

#### `28d-prelims-mocks.html`

| Object | Content |
|---|---|
| UPSC pattern mock | Built only from ledger items or clearly marked new practice items |
| MPPSC pattern mock | Built to the current official pattern named in the source |
| Mixed revision sets | Weak chapter and trap based sets |
| Answer key station | Withheld until the end of each timed set |

Previous year items and newly written practice items must never be mixed without labels.

#### `28e-prelims-ledger.html`

- papers covered;
- years covered;
- item count by commission, chapter and year;
- disputed key register;
- missing official key register;
- transcription corrections;
- other State commission coverage table.

### 4.4 Item card

Every Prelims item displays:

1. item ID, commission, year and paper;
2. question text;
3. all options;
4. official key or explicit key status;
5. answer in one line;
6. reason in two lines;
7. why the strongest wrong option tempts;
8. content chapter and station link;
9. source locator in the ledger view;
10. last verified date when the item or key is disputed.

The answer should be behind an expandable row for practice, but present in the page for no script and print use.

### 4.5 Build pipeline

1. Acquire official paper and key.
2. Register source and hash.
3. Transcribe or extract text.
4. Human check against the paper image or PDF.
5. Enter ledger row.
6. Assign chapter, station and topic tags.
7. Write solution from the content station and controlling source.
8. Run `check_exam_items.py`.
9. Generate served pages.
10. Audit a sample back to the official paper.

### 4.6 Gold proof before scale

Build first:

- method station `28a-1`;
- twenty UPSC items across at least five content chapters;
- ten MPPSC items, including Hindi handling if available;
- two disputed or missing key examples if genuinely present;
- ledger summary for only the proof set.

The planner and auditor approve the item form before bulk ingestion.

### 4.7 Acceptance

- Zero items without source identity.
- Zero items without all printed options.
- Zero silent unofficial keys.
- Every item links to a live content station.
- Rebuilt pages can be regenerated from the ledger without hand edits.
- The ledger count and served item count agree.

## 5. Chapter 28 blueprint

### 5.1 Promise

Teach a candidate to produce a complete Mains answer on paper: decode, plan, write, draw, conclude and finish within the marks, words and minutes available.

### 5.2 Standing scope rule

Planner decision WB-D10 defers the previous year range to the publisher. The model count is already ruled:

- **Now:** 12 facsimile models, each answering a question posed by the book at the end of a served chapter.
- Every model spine carries the exact label **"practice question, not a previous year question"**.
- **Later:** a 50 to 70 model set only after R-36 lands with years, papers and marks.
- Hindi models form at least half of the priority set.
- Hindi uses the settled Kalam route in WB-D12; no silent machine translation is accepted.
- The R4 proof sheet precedes any model scale.

### 5.3 File and station architecture

#### `29a-mains-method.html`

| Station | Content |
|---|---|
| `29a-0` Reading the question | Directive words, hidden sub demands and scope limits |
| `29a-1` Architecture of an answer | Opening, body machines, diagram slot, counter view and conclusion |
| `29a-2` Word and time budgets | Marks to words to minutes for each service and question type |
| `29a-3` How to read a model page | Seven marks to inspect on the facsimile |
| `29a-4` Error clinic | Generic opening, list without analysis, diagram as decoration, unfinished conclusion |

#### `29b-mains-upsc-bank.html`

Organise by chapter cluster and year.

Every question receives:

- verbatim text;
- marks and paper;
- demand decode in three to five parts;
- skeleton;
- diagram choice;
- content station links;
- model status.

#### `29c-mains-models.html`

Immediate authorised set under WB-D10: 12 full practice answers at the applicable word budgets. The 50 to 70 set is a later expansion only after R-36 lands.

Each model includes:

- question header;
- demand decode strip;
- handwritten facsimile page;
- typed accessible twin;
- word and time count;
- one hand drawable diagram when the question supports it;
- examiner note: what earns, what risks, what to imitate and what not to copy blindly.

#### `29d-mains-mppsc.html`

- MPPSC question bank on the same grid.
- Hindi models for at least half the priority set, subject to planner confirmation.
- Madhya Pradesh polity, local governance, tribal administration and State institution clusters.
- Hindi constitutional terminology table linked to the English station terms.

#### `29e-mains-ledger.html`

- question and model counts;
- repeat themes counted from the ledger;
- chapters with no model;
- quotations and fact bank with sources;
- last 90 days revision protocol;
- practice log template.

### 5.4 Facsimile rule

The facsimile is the object a candidate produces, not a decorative scan.

Planner decision WB-D12 folds in the settled font and page method. The page uses cream `#fbf8f1`, rules every 26 px, a 64 px margin and ink `#1c2b4a`. Handwriting sits at 16 to 19 px on 26 px leading. The face is Kalam Regular 2.001 under OFL 1.1, in two script subsets. The build uses the `{{A}}` asset prefix, and `check_fonts.py` guards face URLs. The answer remains selectable and screen readable text. A 10 mark answer carries one diagram. A 15 mark answer carries two. No arrow is typed as a character, because Kalam has no rightwards arrow glyph.

It must include:

- ruled answer sheet structure;
- margin;
- handwriting presentation through the planner approved HTML and CSS method;
- a diagram drawn in the body where the argument turns;
- visible planning restraint: underlining and boxing used sparingly;
- word count and completion state;
- typed twin for accessibility and search.

Do not build the facsimile as a raster image, canvas or SVG glyph outline. Nothing beyond the R4 proof sheet is authorised until that proof passes its five planner questions.

### 5.5 Model answer rubric

| Criterion | Question |
|---|---|
| Demand | Does it answer every sub demand? |
| Opening | Does the first line enter the issue? |
| Structure | Can the examiner see the argument path? |
| Evidence | Are articles, cases, data and examples accurate and economical? |
| Analysis | Does it explain causation, tension and limits? |
| Diagram | Does the diagram replace words or merely decorate? |
| Balance | Is a material counter view handled? |
| Conclusion | Does it answer the directive word? |
| Budget | Does it fit words, pages and minutes? |
| Reuse | Can the reader extract a skeleton for another question? |

### 5.6 Gold proof before scale

Build first:

- `29a-2` budgets;
- one 150 word facsimile;
- one 250 word facsimile if applicable to the pattern;
- ten UPSC skeletons;
- five MPPSC skeletons;
- one Hindi model or terminology proof;
- ledger summary for the proof set.

The planner and auditor approve the R4 page form before the 12 model set is commissioned. No 50 to 70 set is commissioned before R-36.

### 5.7 Acceptance

- Every previous year label traces to an official paper.
- Every model fits its stated word and time budget.
- Every diagram is hand drawable within the answer time.
- Hindi models are reviewed for constitutional terminology, not machine translated silently.
- The typed twin and facsimile carry the same answer.
- Practice prompts are labelled and never counted as previous year questions.

## 6. Migration from content chapters

When Chapters 27 and 28 open:

1. Inventory embedded quizzes, exam halls, model answers and drill stations in Chapters 01 to 26.
2. Move full previous year items to the ledger with source verification.
3. Replace the old station material with a short retrieval prompt and link.
4. Keep trap pairs and five minute self checks inside content chapters.
5. Do not delete an item until its ledger row and new home exist.

## 7. Missing stations inside built chapters

The planner chapter files already list proposed station additions and extensions. Before creating a new station, the prompt must state:

- existing station that cannot carry the material;
- research blocks with no home;
- proposed station ID extending the current prefix;
- effect on visible numbering;
- figure or table carrier;
- words moved from neighbouring stations.

Priority examples from the planner material include citizenship amendments and overseas statuses, territory reorganisation depth, Parliament rooms, Supreme Court case layers, State Finance Commission treatment and explicit MP coverage in Chapter 22. Current implementor state must be remeasured because several planner proposals may already have landed under different station forms.

## 8. Product completion definition

The book is structurally complete only when:

- Chapters 01 to 26 pass the chapter acceptance gate;
- Chapter 27 ledger and served item counts agree;
- Chapter 28 method, bank and approved model set exist;
- every content station has a Prelims retrieval route or a recorded reason it does not;
- priority stations have a Mains skeleton route;
- navigation contains no stale planned chapter;
- the whole book can be rebuilt from source and ledgers on a clean tree.
