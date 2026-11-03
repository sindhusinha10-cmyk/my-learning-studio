# SKU-BUILD-01: Reader Build, Search, Print, Accessibility and Performance

**Unit class:** `BUILD`

**GSD phase:** Phase 8

**Owner lane:** BUILD reader lane

**Dependencies:** SKU-GEN27-01; SKU-GEN28-01; SKU-BACK-01; SKU-VIS-01; SKU-TERM-01

**Parallel safe with:** SKU-FREEZE-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Turn authored chapter sources and ledgers into the actual generated book.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Chapters | 26 |
| Generated displays | 27 and 28 |
| Registers | B.1 to B.4 |


## 3. Inputs

- `economy/book/src`
- `economy/book/BOOK-BUILD-CONTRACT-01.md`
- `economy/research/BUILD-PROVENANCE-LEDGER-01.tsv`

Research requests: `RR-16`.


## 4. Outputs

- `economy/book/reader`
- `economy/research/BUILD-PROVENANCE-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-BUILD-01-01` | Candidate | As a candidate, I can read the complete book with script disabled and navigate by module, display and station. Core study does not depend on application behaviour. | Reader index and 26 chapters render semantic content without script; all anchors resolve. |
| `KUS-BUILD-01-02` | Candidate | As a candidate, I can search stations, terms, formulae, schemes, current IDs and question IDs. Revision can start from any known atom. | Search index resolves controlled IDs and Hindi terms to station homes. |
| `KUS-BUILD-01-03` | Candidate | As a candidate, I can print tables, equations, figure keys and transcripts without interactive controls. Print remains a complete study surface. | Print views expose static twins and no fact is hidden only in a panel. |
| `KUS-BUILD-01-04` | Auditor | As an auditor, I can measure performance and regenerate outputs from a clean tree. The book is maintainable. | Build report and provenance reconcile output bytes, hashes and source commit; no reader file is hand edited. |


## 6. Implementation tasks

1. Freeze source contracts.
2. Build reader index.
3. Generate chapters and apparatus.
4. Generate search.
5. Generate print.
6. Run link and accessibility checks.
7. Measure performance.
8. Record provenance.


## 7. Acceptance criteria

- `KUS-BUILD-01-01`: Reader index and 26 chapters render semantic content without script; all anchors resolve.
- `KUS-BUILD-01-02`: Search index resolves controlled IDs and Hindi terms to station homes.
- `KUS-BUILD-01-03`: Print views expose static twins and no fact is hidden only in a panel.
- `KUS-BUILD-01-04`: Build report and provenance reconcile output bytes, hashes and source commit; no reader file is hand edited.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-BUILD-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: The generated reader is complete, searchable, printable, accessible and reproducible under stated performance budgets.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-BUILD-01 --mode design`.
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

1. Hide one station answer behind script only content.
2. Omit Hindi term text from the index.
3. Remove a table twin from print output.
4. Change a reader file without a source or builder change.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 performs browser proof at desktop and phone widths, keyboard traversal and print inspection.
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
| Unit | `SKU-BUILD-01` |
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
