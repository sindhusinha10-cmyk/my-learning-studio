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
| Wave 0 | WU-E0 source lock; source maps for all lanes; official data map; scheme candidate audit; question paper inventory | `KC-E0` after the brief, resources and manifest are pushed | Source files and hashes verify |
| Wave 1 | Display 02 calibration while other lanes finish source maps and figure specifications | `KC-E02` | Display 02 proves source method, station grammar, prose, figures and rendered type |
| Wave 2 | Displays 01, 05, 09, 13, 17, 21 and 24 in seven module lanes | One `KC-E##` report per display | Each display passes its own six station gates |
| Wave 3 | Remaining Displays 03, 04, 06 to 08, 10 to 12, 14 to 16, 18 to 20, 22, 23, 25 and 26 in their lanes | One `KC-E##` report per display | A patched lane repairs its own display before its next display |
| Wave 4 | Scheme research throughout construction | One `KC-SCHB-##` report per ten rows | Official source and station gates pass for included rows |
| Wave 5 | Displays 27 and 28; B.1 to B.4 | One report per display or suite | Official question sources and canonical registers are deposited |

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
11. scheme rows changed, separated into included and excluded;
12. known gaps, unresolved sources and requested decisions.

A report without a pushed return commit is a progress note. It is not a milestone submission.

Kilo Code uses a content commit followed by a report commit. The appended report names the base and content commits. The chat update names the final pushed head after both commits land.

Every completion update includes a dashboard: resources deposited, draft files, station anchors, displays submitted, displays accepted, scheme rows included, scheme rows excluded with reason, and open directives by severity.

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

## 10. Milestone reporting to the Chief Architect

Auditor 2 reports only four states:

1. **BLOCKED:** a required input or gate cannot be measured.
2. **PATCH REQUIRED:** a reachable return exists and has named defects.
3. **ACCEPTED:** the bounded work unit passes every applicable gate.
4. **NOT STARTED:** no reachable return exists.

Reports state counts before interpretation. Tooling, source intake and chapter completion are reported as separate quantities.
