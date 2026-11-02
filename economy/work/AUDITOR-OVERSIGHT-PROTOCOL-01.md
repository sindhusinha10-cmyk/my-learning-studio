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

## 4. Work unit sequence

| Work unit | Required output | Acceptance owner |
|---|---|---|
| WU-E0 Source lock | Assignment brief, official syllabus record and 14 resource files with manifest rows | Auditor 2 |
| WU-E1 Reference display | Display 02 only, stations E02-S1 to E02-S6 | Auditor 2 |
| WU-E2 Money and Budget references | Displays 05 and 07 after Display 02 passes | Auditor 2 |
| WU-E3 Field references | Displays 11 and 18 after the money and Budget grammar passes | Auditor 2 |
| WU-E4 National modules | Modules 1 to 4 in display order | Auditor 2 by display |
| WU-E5 Madhya Pradesh modules | Modules 5 and 6 in display order | Auditor 2 by display |
| WU-E6 Evidence and schemes | Module 7 and verified scheme batches | Auditor 2 by register batch |
| WU-E7 Examination apparatus | Displays 27 and 28 from deposited official papers | Auditor 2 |
| WU-E8 Generated back matter | B.1 to B.4 with clean and drifted parity fixtures | Auditor 2 |

Mass drafting across several displays is not accepted before WU-E1 passes. The first display proves source method, station length, figure grammar, register and rendered type.

## 5. Kilo Code work unit report contract

Kilo Code appends one section to `economy/work/PROGRESS-REPORT.md` for every work unit.

Each report must state:

1. work unit ID and date;
2. parent commit and return commit;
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

## 6. Auditor review gates

### Gate A: Reachability

The return commit must be fetched from `arena/861081c9-mp`. Every claimed file must exist in that tree.

### Gate B: Station coverage

Each drafted display must contain anchors in the form `id="e02-s1"`. Station order and titles must match `STATION-COVERAGE-LEDGER-01.tsv`.

A station may be split only by a recorded architecture amendment. A missing station cannot be closed by a summary paragraph in another station.

### Gate C: Source truth

Every numerical claim needs a period, geography, unit, release status and source locator. Advance, provisional, revised and final estimates remain separate.

Textbook explanation may support a concept. It does not settle current data, scheme status or committee implementation.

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

### ECO-P03: Build Display 02 as the first reference work unit

**Severity:** MAJOR

**Evidence:** Zero of 26 Economy chapter files and zero of 156 station anchors exist.

**Required change:** After WU-E0 passes, build only `economy/book/src/02-national-income.html`, stations E02-S1 to E02-S6.

**Acceptance test:** All six anchors resolve, every station is within length and sentence ceilings, figures pass the rendered floor, and the harness reports no Display 02 defect.

### ECO-P04: Keep scheme slots excluded until source and teaching gates pass

**Severity:** BLOCKER

**Evidence:** The schemes ledger has the correct 58 columns and 100 slots, with zero included rows.

**Required change:** Do not mark a scheme included from a textbook list alone. Open the official guideline or release and link the row to an existing teaching station.

**Acceptance test:** Every included row passes the harness required field and station resolution checks.

## 10. Milestone reporting to the Chief Architect

Auditor 2 reports only four states:

1. **BLOCKED:** a required input or gate cannot be measured.
2. **PATCH REQUIRED:** a reachable return exists and has named defects.
3. **ACCEPTED:** the bounded work unit passes every applicable gate.
4. **NOT STARTED:** no reachable return exists.

Reports state counts before interpretation. Tooling, source intake and chapter completion are reported as separate quantities.
