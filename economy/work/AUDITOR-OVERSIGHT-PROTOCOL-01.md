# Volume 4 Economy: Auditor Oversight Protocol 01

**Volume:** Volume 4, Indian and Madhya Pradesh Economy

**Branch:** `arena/861081c9-mp`

**Branch link:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

**Architecture authority:** `economy/blueprints/ARCHITECTURE-MAP-01.html`

**Architecture commit:** `3d3a8d32e5dfa1c7892028bad6790fa9c012b244`

**Implementor:** Kilo Code, designated Implementor 2

**Reviewer:** Auditor 2

**Status at issue:** Source intake blocked. No Kilo chapter draft is accepted.

## 1. Purpose

This protocol converts the approved architecture into a controlled production sequence.

Kilo Code implements. Auditor 2 reviews pushed work units, issues patch directives and reports accepted milestones. Neither role certifies unfinished work from a local message or an unreachable commit.

## 2. Canonical control files

| Control file | Function | Owner |
|---|---|---|
| `economy/blueprints/ARCHITECTURE-MAP-01.html` | Frozen syllabus and station architecture | Auditor 2, unless the Chief Architect orders an amendment |
| `economy/work/STATION-COVERAGE-LEDGER-01.tsv` | The 156 station acceptance ledger | Auditor 2 controls acceptance fields |
| `economy/research/RESOURCE-MANIFEST-01.tsv` | Bibliographic and OCR lock for the 14 textbooks | Kilo Code populates deposit fields; Auditor 2 verifies |
| `economy/research/SCHEMES-LEDGER-01.tsv` | Canonical 58 column schemes source | Kilo Code researches rows; Auditor 2 verifies |
| `economy/work/PROGRESS-REPORT.md` | Work unit reports and auditor verdicts | Kilo Code appends reports; Auditor 2 appends verdicts |
| `economy/work/audit_economy.py` | Mechanical audit harness | Auditor 2 |
| `economy/prompts/KILO-MASTER-PROMPT-01.md` | Parallel execution and per item reporting instruction for Kilo Code | Auditor 2 issues; Kilo Code follows |
| `economy/blueprints/DATA-FIRST-EXPLANATION-BLUEPRINT-03.md` | Data form, evidence discovery, explanation lock and narrative decision system | Auditor 2 |
| `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv` | Specific evidence hunt, reader task, explanation sequence and visual candidate for each of the 156 stations | Researcher returns D1 evidence; Auditor 2 locks D2; Kilo Code drafts after D2 |
| `economy/research/CURRENT-AFFAIRS-LEDGER-01.tsv` | Separate India, banking awareness, MP, data and schemes current queues | Researcher and Kilo Code populate dated evidence; Auditor 2 verifies |
| `economy/blueprints/WHOLE-BOOK-ARCHITECTURE-04.md` | Whole book hierarchy, module dependencies, book use method and visual families | Auditor 2 |
| `economy/blueprints/chapters/*-COVERAGE-PLAN.md` | Twenty six chapter plans, each with six topics and 24 subtopics | Auditor 2 issues; Kilo Code follows after D2 |
| `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv` | 624 provisional subtopics and visual components | Auditor 2 controls status |
| `economy/research/BOOK-TOC-COVERAGE-LEDGER-01.tsv` | Internal chapter map for every deposited economics book | Kilo Code extracts; Auditor 2 verifies |
| `economy/blueprints/EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md` | Current, PYQ, model question, Prelims, handwritten Mains and visual density system | Auditor 2 |
| `economy/research/CURRENT-COVERAGE-MATRIX-01.tsv` | One current duty for each of the 156 stations | Researcher and Kilo Code close rows; Auditor 2 verifies |
| `economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv` | Accepted dated current facts with source and review date | Researcher and Kilo Code populate; Auditor 2 verifies |
| `economy/research/QUESTION-COVERAGE-LEDGER-01.tsv` | PYQ search duty, Prelims model floor and Mains role for 624 subtopics | Researcher and Kilo Code populate search results; Auditor 2 controls status |
| `economy/research/QUESTION-LEDGER-01.tsv` | Provenance controlled row for every actual question | Kilo Code extracts and authors; Auditor 2 verifies class and source |
| `economy/research/MAINS-ANSWER-LEDGER-01.tsv` | 104 Tier A handwritten and 156 Tier B blueprint production slots | Kilo Code produces; Auditor 2 verifies ink, transcript, diagram and rubric |
| `economy/research/VISUAL-DENSITY-LEDGER-01.tsv` | Master visual, scene, raster, data twin, hand redraw and built surface proof by station | Kilo Code records built counts; Auditor 2 verifies on the reader surface |

The architecture map remains the syllabus source. The station ledger is generated from it and must continue to match all 156 station titles.

## 3. Same branch collision rule

Kilo Code and Auditor 2 work on one branch. The following discipline is compulsory.

1. Fetch `arena/861081c9-mp` before starting and again before pushing.
2. Record the parent commit in every work unit report.
3. Rebase on the fetched branch head when it has moved.
4. Never force push.
5. Keep one work unit in one or a small number of commits.
6. Do not rewrite another role section in `PROGRESS-REPORT.md`.
7. Stop and report a conflict when the same file has moved under active work.

### File ownership

| Path | Kilo Code | Auditor 2 |
|---|---|---|
| `economy/book/src/` | Authors chapter drafts | Reviews only, through patch directives |
| `economy/resource/` | Deposits source files | Verifies reachability and hashes |
| Research TSV content fields | Researches and fills | Verifies and may mark audit status |
| Station ledger draft fields | Updates draft status and evidence locator | Controls auditor status and patch ID |
| `economy/blueprints/` | No edit without a Chief Architect amendment | Maintains architecture |
| `economy/work/AUDITOR-*` | No edit | Owns |
| `economy/work/PROGRESS-REPORT.md` | Appends a dated work unit report | Appends a dated verdict |

## 4. Parallel work waves and reporting units

Kilo Code works in parallel lanes but lands one auditable work item at a time. The full lane instruction is `economy/prompts/KILO-MASTER-PROMPT-01.md`.

| Wave | Parallel work | Landing and report unit | Gate |
|---|---|---|---|
| Wave 0 | WU-E0 source lock; source maps for all lanes; official data map; scheme candidate audit; official syllabus, notification, question paper and key inventory | `KC-E0` after the brief, resources, examination sources and manifests are pushed | Source files, examination files and hashes verify |
| Wave 1 | Display 02 calibration while other lanes finish source maps and figure specifications | `KC-E02` | Display 02 proves source method, station grammar, prose, figures and rendered type |
| Wave 2 | Displays 01, 05, 09, 13, 17, 21 and 24 in seven module lanes | One `KC-E##` report per display | Each display passes station, current, question, Mains planning and visual density gates |
| Wave 3 | Remaining Displays 03, 04, 06 to 08, 10 to 12, 14 to 16, 18 to 20, 22, 23, 25 and 26 in their lanes | One `KC-E##` report per display | A patched lane repairs its own display before its next display |
| Wave 4 | Scheme research, PYQ extraction and Prelims model blueprinting throughout construction | One report per ten scheme rows or one completed examination extraction batch | Official source, station and provenance gates pass |
| Wave 5 | Display 27; Display 28 Tier B; Tier A handwritten production; B.1 to B.4 | One report per display, answer batch or suite | Official question sources, canonical registers, ink, transcript, diagram and examiner gates pass |

Only the integration owner lands parallel lane output to the branch. A lane owns one active display file at a time. Shared ledgers and the progress report are updated during landing, not concurrently by several lanes.

Auditor review is asynchronous. An unaffected lane continues while another display is under review. A lane with a BLOCKER or MAJOR directive repairs that display before starting its next display.

## 5. Kilo Code work unit report contract

Kilo Code appends one section to `economy/work/PROGRESS-REPORT.md` for every completed work item. One teaching display is one work item. One ten row scheme batch is one work item. Kilo Code also sends the same structured completion update in chat immediately after the push.

Each report must state:

1. work unit ID and date;
2. base commit, content commit and report commit; the chat update also names the final pushed head;
3. every authored source file changed;
4. station IDs completed or changed;
5. sources opened, with title, edition or release and locator;
6. data vintage for every numerical table;
7. commands run, with unpiped exit codes;
8. station word counts and longest sentence counts;
9. register rate per 1000 words;
10. SVG font floor result and human proof status by figure slug;
11. source surface and built surface figure and raster counts by station;
12. scheme rows changed, separated into included and excluded;
13. current evidence IDs added, verified, superseded or expired, with next review dates;
14. official PYQ searches completed and question rows added by class, service and stage;
15. Prelims model blueprints, Tier B Mains blueprints and Tier A slots locked or produced;
16. known gaps, unresolved sources and requested decisions.

A report without a pushed return commit is a progress note. It is not a milestone submission.

Kilo Code uses a content commit followed by a report commit. The appended report names the base and content commits. The chat update names the final pushed head after both commits land.

Every completion update includes a production dashboard. It states resources deposited, draft files, station anchors, displays submitted, displays accepted, scheme rows and open directives by severity.

The dashboard also states verified current rows, questions by provenance class, Prelims model blueprints, Tier B blueprints, Tier A handwritten answers completed and visual rows proofed.

Kilo Code sends an immediate blocker update when a lane cannot proceed. Kilo Code also sends a session close update when work remains local at the end of a session. Bulk reporting after several displays is a protocol breach.

## 6. Auditor review gates

### Gate A: Reachability

The return commit must be fetched from `arena/861081c9-mp`. Every claimed file must exist in that tree.

### Gate B: Station coverage

Each drafted display must contain anchors in the form `id="e02-s1"`. Station order and titles must match `STATION-COVERAGE-LEDGER-01.tsv`.

A station may be split only by a recorded architecture amendment. A missing station cannot be closed by a summary paragraph in another station.

### Gate C: Source truth

Every numerical claim needs a period, geography, unit, release status and source locator. Advance, provisional, revised and final estimates remain separate.

Textbook explanation may support a concept. It does not settle current data, scheme status or committee implementation.

Every station must resolve to its row in `TOPIC-DATA-EXPLANATION-MATRIX-01.tsv`. D1 proves what evidence exists. D2 locks the explanation and visual from that evidence. A station without D1 and D2 remains open, however polished a draft may appear.

Chapter closure also requires its 24 rows in `SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv`. Each subtopic needs an evidence object, official or book locator and one visible component in the station master visual. After deposit, every book chapter must enter `BOOK-TOC-COVERAGE-LEDGER-01.tsv` and be mapped or marked absent for the relevant subtopics.

Current research remains tagged before chapter placement as India structural, India current, banking awareness, Madhya Pradesh economy, data watch or schemes watch. Banking awareness and MP economy evidence are never merged into an undated general current paragraph.

Every drafted station also closes its row in `CURRENT-COVERAGE-MATRIX-01.tsv`. A current claim is accepted only through a verified row in `CURRENT-EVIDENCE-LEDGER-01.tsv` with an official locator and next review date.

Every drafted display records official PYQ searches for its 24 subtopics and closes 36 Prelims model blueprints, six Tier B Mains blueprints and four Tier A question, data and diagram plans. A teaching display without those rows is a partial return.

### Gate D: Prose discipline

1. Station length: 650 words or less.
2. Sentence length: 45 words or less.
3. Forbidden dash codepoints: zero.
4. Register rate: below 3.0 per 1000 words.
5. Technical terms are glossed at first use in the station.
6. Lists with repeated attributes move into tables, tiles or data plates.

### Gate E: Figures and rendered type

1. SVG labels must render at 11.00 px or more at the 739 px desktop reference width.
2. Raw SVG font declarations below 11 units fail.
3. Phone proof requires a stacked or split rendition when the desktop plate would shrink.
4. Raster images carry zero typography in pixels.
5. Every number inside an SVG also occurs in the HTML data twin.
6. Every figure requires human proof by slug at desktop, print and phone sizes.
7. A master SVG story board may contain four to six vector or text free raster panels. Panel labels, arrows, numerals and conclusions remain vector material.
8. Narrative follows the matrix decision. A comic or storyboard is permitted only where process, event, value chain or a verified case supplies actors and sequence.
9. Every actual data chart carries a raw data twin, official locator, period, geography, unit and release status.
10. A model curve is visually and verbally separated from measured data.

### Gate F: Schemes schema

1. The header remains exactly 58 columns.
2. Row IDs remain SCH-001 to SCH-100.
3. The quota remains 55 Centre, 35 Madhya Pradesh and 10 Joint unless the deposited brief orders otherwise.
4. Excluded rows require a reason.
5. Included rows require official identity, design, finance, delivery, current status and primary sources.
6. Every included row resolves to at least one station in the 156 station ledger.
7. Zero included rows is a valid intake state. It is not B.1 completion.

### Gate G: Current and question provenance

1. Current windows remain separate: structural 2020 to 2024 and detailed current 2024 to freeze.
2. Each station current row resolves to a stream, official release watch, station home and examination use.
3. A `PYQ_OFFICIAL` row requires an opened official paper with year, paper, locator and opened date.
4. A Prelims PYQ requires all options and an official key locator or the explicit `NO_OFFICIAL_KEY_PUBLISHED` record.
5. `PYQ_REGISTER_ONLY` rows remain unpublished search leads.
6. `MODEL` and `CURRENT_MODEL` rows carry MOD in the ID, a visible model label and a recorded basis.
7. Every question resolves to one primary station and at least one valid subtopic.
8. Searched with none found remains distinct from not searched.

### Gate H: Mains handwritten answers

1. Tier B gives one answer blueprint per station and is never counted as handwriting.
2. Tier A gives four handwritten slots per display, including one Hindi slot per display.
3. A completed Tier A answer requires `GENUINE_INK_VERIFIED` in the question record.
4. A completed Tier A answer requires PASS states for diagram, transcript and examiner review.
5. A 15 mark pattern answer requires two pen visual devices at argument turns.
6. The typed transcript reproduces every word, numeral and diagram label.
7. The examiner detail gives demand coverage, sources, rubric marks, common errors and improvements.
8. A handwriting font mockup cannot close a Tier A slot.

### Gate I: Visual density on the built surface

1. Each station requires one master explanatory plate, four visible subtopic components, one data twin and one hand redraw version.
2. Scene requirements follow `VISUAL-DENSITY-LEDGER-01.tsv` and D2 evidence.
3. A served image count comes from the built reader surface. Asset files, source tokens and galleries do not count.
4. Every raster or scene asset needs station, fact carried, source or creation record, licence, caption, alt text and zero typography proof.
5. A proofed visual row records integer built figure and raster counts with human proof PASS.
6. Generic repeated carriers without station facts fail even when script counters find them.

## 7. Mechanical commands

Kilo Code runs these commands from the repository root for every return:

```text
python3 economy/work/audit_economy.py --allow-incomplete
git diff --check
git status --short
```

At a milestone claimed as complete, Kilo Code also runs:

```text
python3 economy/work/audit_economy.py
```

Auditor 2 reruns the harness at the exact return commit. A screenshot or pasted summary does not replace the rerun.

## 8. Patch directive format

Auditor 2 issues directives in this form:

| Field | Entry |
|---|---|
| ID | ECO-P01 and upward |
| Severity | BLOCKER, MAJOR or MINOR |
| File and station | Exact path and station ID |
| Evidence | Count, line, source conflict or rendered defect |
| Required change | One bounded correction |
| Acceptance test | Command, count or human proof that closes it |

Kilo Code replies by patch ID. A directive closes only when Auditor 2 reruns its acceptance test at a later pushed commit.

## 9. Current patch directives

### ECO-P01: Deposit the claimed source commit

**Severity:** BLOCKER

**Evidence:** Commit `a1c71ed` is not reachable from any fetched branch head. GitHub commit lookup returns no commit for that prefix. The branch contains no `economy/resource/` tree.

**Required change:** Push the full commit containing the assignment brief and the 14 resource files to `arena/861081c9-mp`, or supply the correct full commit hash and branch.

**Acceptance test:** `git ls-tree -r` at the pushed head lists the brief and 14 resource files under `economy/resource/`.

### ECO-P02: Complete the resource manifest before drafting

**Severity:** BLOCKER

**Evidence:** `RESOURCE-MANIFEST-01.tsv` contains 14 intake rows and zero deposited rows.

**Required change:** Populate file path, SHA-256, title, author, publisher, edition, year, page count, OCR state, chapter map status, permitted use and source class for every textbook.

**Acceptance test:** The audit harness reports 14 deposited rows and every recorded SHA-256 matches its file.

### ECO-P03: Start fast parallel work with Display 02 calibration

**Severity:** MAJOR

**Evidence:** Zero of 26 Economy chapter files and zero of 156 station anchors exist.

**Required change:** During WU-E0, prepare source maps in all seven module lanes. After WU-E0 is submitted, build `economy/book/src/02-national-income.html`, stations E02-S1 to E02-S6, as the global calibration return. After Display 02 passes, launch Displays 01, 05, 09, 13, 17, 21 and 24 in parallel lanes. Land and report every display separately.

**Acceptance test:** All six Display 02 anchors resolve, every station is within length and sentence ceilings, figures pass the rendered floor, and the harness reports no Display 02 defect. Later closure requires one pushed completion update per display and no bulk reporting.

### ECO-P04: Keep scheme slots excluded until source and teaching gates pass

**Severity:** BLOCKER

**Evidence:** The schemes ledger has the correct 58 columns and 100 slots, with zero included rows.

**Required change:** Do not mark a scheme included from a textbook list alone. Open the official guideline or release and link the row to an existing teaching station.

**Acceptance test:** Every included row passes the harness required field and station resolution checks.

### ECO-P05: Plan every station from its own data form before drafting

**Severity:** BLOCKER at display submission

**Evidence:** Blueprint 02 wrongly applied a shared story frame to unlike topics. It has been withdrawn. Blueprint 03 and the data explanation matrix now give each of the 156 stations a specific data form, first evidence hunt, reader task and visual candidate.

**Required change:** Work from the chapter coverage plan. Complete D1 for all 24 subtopics and D2 for all six stations before drafting. Extract and map every deposited economics book table of contents. Change the visual or downgrade from graph to legal, process, model or case treatment when the preferred evidence does not exist.

**Acceptance test:** The completion report gives 24 subtopic evidence rows, book chapter coverage results, metadata, D2 choices and downgrade decisions. No drafted graph, event, case or district claim lacks a D1 object.

### ECO-P06: Keep banking awareness and Madhya Pradesh current research separate

**Severity:** MAJOR

**Evidence:** Displays 07 and 08 need continuous financial regulation and data watch, while Displays 17 to 23 need State and district currency. A general current section would hide both duties.

**Required change:** Maintain separate dated rows and tags in `CURRENT-AFFAIRS-LEDGER-01.tsv`. Generate a Banking Awareness Current Brief and an MP Economy Current Brief as revision outputs from the same verified ledger.

**Acceptance test:** Every current claim in Displays 07, 08, 17 to 23 and 26 resolves to its stream, home station, source date and official locator.

### ECO-P07: Deposit and inventory the official examination source set

**Severity:** BLOCKER for Displays 27 and 28, MAJOR at chapter closure

**Evidence:** The question ledger contains schemas and coverage duties, with zero actual question rows. No official UPSC or MPPSC examination paper set has been deposited on the branch.

**Required change:** During WU-E0, deposit or precisely inventory the current UPSC and MPPSC syllabi, notifications, Prelims papers, Mains papers and official keys where published. Record commission, year, paper, language, file path, hash, page count, key status and extraction state.

**Acceptance test:** Auditor 2 can open every claimed paper from the pushed tree or recorded official locator, and the inventory separates deposited, located online and missing years.

### ECO-P08: Close current coverage station by station

**Severity:** BLOCKER at display submission

**Evidence:** Architecture 05 designs 156 current station duties. `CURRENT-EVIDENCE-LEDGER-01.tsv` contains zero verified rows.

**Required change:** For each submitted display, close six station duties through verified current rows or dated no material change findings. Update the station data twin and visual before generating any Display 26 brief.

**Acceptance test:** The harness and station links show every current claim resolving to stream, window, station, subtopic, official locator and next review date.

### ECO-P09: Prevent PYQ mislabelling and close the authored question floors

**Severity:** BLOCKER at examination submission

**Evidence:** Polity Display 27 at the audit baseline contains 30 authored items and zero official source items. Economy now has 624 search duties and 936 Prelims model targets, with zero actual question rows.

**Required change:** Extract official questions only from deposited papers. Label all authored items as model questions. For each display, complete 36 Prelims model blueprints, six Tier B Mains blueprints and four Tier A question, data and diagram plans.

**Acceptance test:** Question counts by `PYQ_OFFICIAL`, `PYQ_REGISTER_ONLY`, `MODEL` and `CURRENT_MODEL` reconcile across the ledger, chapter bridges and generated Display 27 with zero class leakage.

### ECO-P10: Produce genuine handwritten Mains answers and proof image load on the built surface

**Severity:** BLOCKER at Display 28 submission and MAJOR at teaching display submission

**Evidence:** Polity serves only 7 of 76 raster image files and presents 12 font facsimile Mains answers with one four label SVG each. Economy designs 104 Tier A slots and 156 visual density rows, with zero completed Tier A answers and zero proofed visual rows.

**Required change:** Produce Tier A answers with a genuine ink layer, pen diagrams at argument turns, complete typed transcripts and examiner detail. Proof every teaching station master visual and served image on the built reader surface.

**Acceptance test:** Each completed Tier A row carries `GENUINE_INK_VERIFIED` and PASS diagram, transcript and examiner states. Each accepted station visual row carries built counts, data twin, hand redraw and human PASS proof.

### ECO-P11: Close representation, mathematics and fact systems before chapter acceptance

**Severity:** BLOCKER at display submission

**Evidence:** Architecture 06 issues 624 representation rows, 156 mathematics rows and 156 fact coverage rows. Researched mathematics rows total 0, researched fact rows total 0 and actual fact claims total 0.

**Required change:** For every submitted display, confirm 24 representation components from the evidence forms found at D1. Research six mathematics rows and six fact coverage rows. Enter page claims in `FACT-CHECK-LEDGER-01.tsv` before assigning a reader facing verdict or myth treatment.

**Acceptance test:** The harness validates all 624, 156 and 156 row sets. Display counts show 24 built components, six researched mathematics decisions and six fact decisions, with every formula or myth treatment traceable to an opened source.

### ECO-P12: Use numbered research and preserve unmapped uncertainty

**Severity:** BLOCKER for D1 closure

**Evidence:** `RESEARCH-REGISTER-01.tsv` issues 42 requests. Results received total 0 and completed ingestions total 0.

**Required change:** Return research under the matching RR base name in `economy/research/research-result/`, or in a combined file with level two RR headings. Map each row to display, station and subtopic IDs. Preserve conflicts, doubts and GAPS.

**Acceptance test:** The harness resolves RR-01 to RR-42 to request and expected result names. A received row fails when its expected result file is absent unless the combined file route is recorded.

### ECO-P13: Register every SVG and image before generation

**Severity:** BLOCKER at visual submission

**Evidence:** The asset ledger contains 936 requests and the Omni decision queue contains 141 rows. Built assets total 0 and released Omni prompts total 0.

**Required change:** Resolve every visual through an asset ID showing chapter, station, subtopic, page anchor, representation, creation route, aspect ratio, facts, source or licence and typography rule. Release Omni prompts only after D1 facts and D2 route locks.

**Acceptance test:** Built counts reconcile by asset ID on the reader surface. Raster outputs show zero readable or pseudo typography, and every asset has alt text and human proof.

### ECO-P14: Deliver by user story with repeated acceptance and regression

**Severity:** BLOCKER at work item acceptance

**Evidence:** The story ledger contains 26 chapter stories and 156 station stories. Auditor accepted stories total 0.

**Required change:** Kilo starts from failing acceptance and negative tests, implements, runs unit tests, repeats acceptance from the first criterion, runs regression, render, performance, accessibility and creative review, then pushes a `DEV_DONE` report. Auditor 2 reruns on the pushed code.

**Acceptance test:** `python3 -m unittest discover -s economy/work/tests -v` and the audit harness exits are reported without masking. A failed criterion returns the story to analysis and implementation; only Auditor 2 records `ACCEPTED`.

### ECO-P15: Carry every served number in the Economy number ledger

**Severity:** BLOCKER at display, current, question and generated apparatus submission

**Evidence:** Auditor 1 Round 47 at planner commit `b5b0f2f3515cf30535daa2c9401d42e52ca48f9a` found the period, geography, unit, denominator and release status rule in prose but no one row per number carrier. `ECONOMY-NUMBER-LEDGER-01.tsv` now contains the frozen 43 field schema and zero values.

**Required change:** Before drafting a numerical sentence, table, chart, formula example, current card or question solution, create the number rows from the opened source table. Tag served values with `data-number-id` or `data-number-ids`. Use the current official series vintage or mark linked and superseded values with a comparability note.

**Acceptance test:** `audit_economy.py` validates the number schema and verified row fields. `number_census.py` reports zero findings on the submitted HTML. A verified rate, ratio, share or index without a denominator, a computed value without formula and input IDs, mixed input geography without a comparison basis, an expired verified row, a table whose values exceed its declared IDs, or a descendant hidden under an exemption fails.

### ECO-P16 to ECO-P21: Claimed deposit and Chapter 01 correction

These directives were issued in `AUDITOR2-VERIFICATION-RESOURCES-CH01-01.md` at commit `545cd12fd257cc471fc2f212a8a648e29e5b7d89`. They require a reachable Kilo return, reconciliation of 18 claimed volumes against the 14 row manifest, corrected ledger paths, the canonical `01-economic-reasoning.html` filename, compliance with source and Display 02 sequencing, and complete unmasked command logs.

**Acceptance test:** The branch tree and manifest at the named Kilo return commit prove every deposited file by path and hash. An unpushed local claim remains `NOT VERIFIED`.

### ECO-P22: Execute through individual SpecKit units

**Severity:** BLOCKER at work item acceptance

**Evidence:** Auditor 1 found all 182 product stories bound to one allow incomplete command that exits zero on an empty book. Amendment 02 issues 44 units, 199 Kilo unit stories and `speckit_unit_check.py`.

**Required change:** Kilo works and reports by `SKU` unit. Every story uses its scoped strict implementation command, a negative fixture that must exit non zero, and a test, rework and retest loop from the first failed criterion.

**Acceptance test:** Design mode validates the catalogue. The submitted unit implementation mode exits zero. A story rebound to allow incomplete alone is a structural failure.

### ECO-P23: Close exact mathematics, fact, current and term carriers by scoped slice

**Severity:** BLOCKER at D2 and display submission

**Evidence:** The starting mathematics ledger named formula families, fact verdicts lacked pages, current rows lacked series fields and no term carrier existed.

**Required change:** For each display, populate exact `formula_text`, `symbol_table` and `unit_of_result` or a reasoned no formula state. Give every verdict a source page or table. Give current rows series and release fields. Link load bearing terms and Hindi equivalents in the term ledger.

**Acceptance test:** Seeded missing formula, page, series and Hindi proof rows fail. The scoped chapter unit remains red until its six station slices close.

### ECO-P24: Treat representation assignments as seed only until D2

**Severity:** BLOCKER at visual build

**Evidence:** Auditor 1 measured one identical representation triple across all four subtopics at 145 stations.

**Required change:** At D2, state a distinct difference for every subtopic component. A scene requirement assigned to an account carrier requires a specific override reason. Change the seed carrier when D1 evidence supports a better representation.

**Acceptance test:** A locked station has four distinct differences. A built component without a D2 lock fails. Auditor 2 proofs the rendered component against the stated difference.

### ECO-P25: Deposit the amended official vintage pack

**Severity:** BLOCKER for Display 02 D1 acceptance and current series teaching

**Evidence:** The first vintage freeze omitted WPI and PPI, used a planning date for IIP, did not separate the earlier CPI base and allowed a national accounts linked series state before the expected back series exists.

**Required change:** Deposit and hash governing National Accounts, ACNAS, CPI, IIP and WPI or PPI material in `OFFICIAL-SOURCE-INVENTORY-01.tsv`. Mark an undepositable item precisely. Use `BACK_SERIES_PENDING_DECEMBER_2026` where no official national accounts link exists.

**Acceptance test:** Verified official inventory rows resolve to deposited files and hashes. A current row using a discontinued series without historical labelling fails source audit.

### ECO-P26: Record generated output provenance

**Severity:** BLOCKER at generated apparatus and reader submission

**Evidence:** No carrier previously recorded which ledger state and builder produced a generated page.

**Required change:** Record every Display 27, Display 28, register and reader output in `BUILD-PROVENANCE-LEDGER-01.tsv` with source commit, command, input hashes, output hash, story IDs and unit IDs.

**Acceptance test:** Regeneration from the recorded source state reproduces the output hash. A reader file with no provenance row is removed or regenerated.

### ECO-P27: Obtain independent Architecture acceptance

**Severity:** BLOCKER for calling Architecture 06 accepted

**Evidence:** Auditor 2 authored Architecture 06. Auditor 1 measured the system and returned a patch verdict but did not issue final independent acceptance. Kilo implements against the architecture.

**Required change:** The Chief Architect issues the acceptance instrument and names a countersigning reviewer with no authorship of Architecture 06. The reviewer reruns the Amendment 02 seeded battery.

**Acceptance test:** A written verdict names the exact commit, seeded results and reviewer. Until then the correct state is control patch issued for independent rerun.

## 10. Milestone reporting to the Chief Architect

Auditor 2 reports only four states:

1. **BLOCKED:** a required input or gate cannot be measured.
2. **PATCH REQUIRED:** a reachable return exists and has named defects.
3. **ACCEPTED:** the bounded work unit passes every applicable gate.
4. **NOT STARTED:** no reachable return exists.

Reports state counts before interpretation. Tooling, source intake and chapter completion are reported as separate quantities.
