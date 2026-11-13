# SKU-SRC-01: Books, Briefs and Official Source Lock

**Unit class:** `SOURCE`

**GSD phase:** Phase 1

**Owner lane:** SRC source lane

**Dependencies:** SKU-CTRL-01

**Parallel safe with:** SKU-EXAM-01; SKU-RES-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Create the reachable, hashed and bibliographically verified source base. A local file that is not pushed does not count as a deposit.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Books and briefs | Manifest rows ER-01 to ER-14 unless amended |
| Official sources | GDP, CPI, IIP, WPI and PPI priority pack |
| Output state | Deposit, OCR class, table of contents and chapter mapping |


## 3. Inputs

- `economy/research/RESOURCE-MANIFEST-01.tsv`
- `economy/research/BOOK-TOC-COVERAGE-LEDGER-01.tsv`
- `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv`
- `economy/research/research-result/RR-07-books-ocr-toc-mapping.md`

Research requests: `RR-07`.


## 4. Outputs

- `economy/resource`
- `economy/research/RESOURCE-MANIFEST-01.tsv`
- `economy/research/BOOK-TOC-COVERAGE-LEDGER-01.tsv`
- `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-SRC-01-01` | Kilo source operator | As Kilo, I can deposit every Economics book and brief under a stable path and prove its hash. Auditors can reopen the exact file used for D1. | Every manifest row is DEPOSITED; file exists; SHA-256 matches; page count and file bytes are recorded. Additional books beyond 14 require a prior manifest amendment. |
| `KUS-SRC-01-02` | Researcher | As a researcher, I can tell whether a deposited book is text native, mixed, image based or unreadable before extraction. OCR is used only where evidence requires it. | Every PDF has sampled text classification, OCR sample pages where needed and an OCR proof result for mixed or image based files. |
| `KUS-SRC-01-03` | Chapter designer | As a chapter designer, I can map every internal book chapter to displays, stations and subtopics. Book coverage becomes a D1 input rather than a title list. | Complete tables of contents are extracted and every relevant internal chapter has one or more station mappings or an explicit no use reason. |
| `KUS-SRC-01-04` | Data researcher | As a data researcher, I can use deposited official releases for GDP, CPI, IIP and WPI or PPI. Display 02 and Display 07 do not teach discontinued series. | Official source inventory contains verified, hashed rows for the governing GDP, CPI, IIP and WPI or PPI releases named in the amended vintage freeze. |


## 6. Implementation tasks

1. Fetch and record the base commit.
2. Inventory local and branch files.
3. Deposit files under stable names.
4. Hash and classify every PDF.
5. Verify bibliography from opened pages.
6. Extract tables of contents.
7. Map internal chapters.
8. Deposit and verify official priority sources.


## 7. Acceptance criteria

- `KUS-SRC-01-01`: Every manifest row is DEPOSITED; file exists; SHA-256 matches; page count and file bytes are recorded. Additional books beyond 14 require a prior manifest amendment.
- `KUS-SRC-01-02`: Every PDF has sampled text classification, OCR sample pages where needed and an OCR proof result for mixed or image based files.
- `KUS-SRC-01-03`: Complete tables of contents are extracted and every relevant internal chapter has one or more station mappings or an explicit no use reason.
- `KUS-SRC-01-04`: Official source inventory contains verified, hashed rows for the governing GDP, CPI, IIP and WPI or PPI releases named in the amended vintage freeze.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-SRC-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: All manifest rows deposited and mapped, and the official priority pack is verified or exact undepositable items remain named blockers.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-SRC-01 --mode design`.
3. Run the implementation check before coding. A red result is the initial failing test.
4. Implement the smallest complete slice named in this unit.
5. Run unit tests and the scoped implementation check.
6. If any criterion fails, classify the cause as evidence, schema, code, design, asset or test defect.
7. Rework the smallest responsible layer. Do not weaken the checker in the same content return.
8. Retest from the first acceptance criterion. A later pass does not excuse an earlier failure.
9. Run `python3 -m unittest discover -s economy/work/tests -v`.
10. Run `python3 economy/work/audit_economy.py --allow-incomplete` as regression. Record the full strict result when the unit claims a phase or production milestone.
11. Push one unit return and append its report. Mark stories `DEV_DONE` only after all unit criteria pass.

## 9. Negative fixtures

1. Mark one row DEPOSITED while its file is absent or alter one byte after hashing.
2. Classify an image based sample as text native in a fixture.
3. Delete one chapter mapping for a deposited book.
4. Mark the 2011-12 WPI series as the current governing release.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 opens title and copyright pages for a sample of books and the first page and release table of each priority official source.
2. Auditor 2 reruns the scoped checker and samples primary sources at the pushed return commit.

## 11. Doubt escalation

Stop and ask before inventing a rule when any of the following occurs:

1. A deposited source conflicts with an official source on identity, period, geography, denominator, base year or release status.
2. A book, paper, key or image has unclear licence or permitted use.
3. The official syllabus or paper set is incomplete and the missing years cannot be inventoried precisely.
4. A schema change would break an existing ID, a frozen count or a generated output contract.
5. D1 evidence supports a materially different representation from the seed ledger.
6. A current claim has passed its review date, or an official series has been superseded during production.
7. A Hindi term has competing official or textbook forms.

Record the doubt in the unit return with exact file, row, source locator and options. Continue only on unaffected parallel tasks.

## 12. Return report

Append one report to `economy/work/PROGRESS-REPORT.md` with these fields:

| Field | Required entry |
|---|---|
| Unit | `SKU-SRC-01` |
| Base commit | Full hash |
| Content commit | Full hash |
| Story IDs | Unit stories and product stories changed |
| Files changed | Exact paths |
| Tests first run | Commands and exits before implementation |
| Rework cycles | Failure, cause, correction and retest result for each cycle |
| Final scoped check | Command and exit |
| Regression | Unit tests, global audit and exit codes |
| Human proof | Reader or reviewer, samples and result |
| Counts before and after | Unit scoped counts |
| Open doubts | Exact unresolved questions |
| Requested Auditor action | Accept, patch or blocker review |

Kilo Code does not change `auditor_status`. Auditor 2 reruns the unit at the pushed commit and issues `ACCEPTED` or `PATCH REQUIRED`.
