# SKU-DATA-01: Number, Data Vintage and Data Twins

**Unit class:** `DATA`

**GSD phase:** Phase 2 to Phase 3

**Owner lane:** DATA data lane

**Dependencies:** SKU-SRC-01; SKU-RES-01

**Parallel safe with:** SKU-MATH-01; SKU-FACT-01; SKU-CURR-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Build the arithmetic spine from opened official tables. Chapter units consume scoped rows from this unit.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Values | One row per served point |
| Series | GDP, CPI, IIP, WPI, PPI and station specific official series |
| Outputs | Verified rows and data twins |


## 3. Inputs

- `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv`
- `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv`
- `economy/blueprints/NUMBER-AND-DATA-VALUE-SYSTEM-01.md`

Research requests: `RR-05`.


## 4. Outputs

- `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv`
- HTML data twins generated during chapter units


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-DATA-01-01` | Data researcher | As a data researcher, I can create one verified row for each served value before a chart or sentence is drafted. No value enters from memory. | Every scoped value has period, geography, unit, denominator where required, base, series, release, source page and calculation state. |
| `KUS-DATA-01-02` | Calculation reviewer | As a calculation reviewer, I can recompute every computed row from resolvable input IDs. Arithmetic is reproducible. | Computed rows resolve inputs, preserve geography or state an explicit comparison basis, and reproduce the printed value under the rounding rule. |
| `KUS-DATA-01-03` | Series reviewer | As a series reviewer, I can prevent superseded and unlinked series from being taught as current. Historical material remains available without contaminating current charts. | GDP, CPI, IIP and WPI or PPI rows use the amended freeze, release dates and break states; pending national accounts back series is not called linked. |
| `KUS-DATA-01-04` | Candidate | As a candidate, I can inspect the table twin behind every chart or plotted point. A graph does not become the only carrier of its data. | Every plotted or tabulated point has a row and data twin locator; one ID does not cover more visible values than it declares. |


## 6. Implementation tasks

1. Open source tables.
2. Extract metadata before values.
3. Write one row per point.
4. Resolve calculations.
5. Check period, geography, denominator and vintage.
6. Generate table twins.
7. Run census and expiry checks.


## 7. Acceptance criteria

- `KUS-DATA-01-01`: Every scoped value has period, geography, unit, denominator where required, base, series, release, source page and calculation state.
- `KUS-DATA-01-02`: Computed rows resolve inputs, preserve geography or state an explicit comparison basis, and reproduce the printed value under the rounding rule.
- `KUS-DATA-01-03`: GDP, CPI, IIP and WPI or PPI rows use the amended freeze, release dates and break states; pending national accounts back series is not called linked.
- `KUS-DATA-01-04`: Every plotted or tabulated point has a row and data twin locator; one ID does not cover more visible values than it declares.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-DATA-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: The verified number spine is populated by scoped chapter batches with no expired, geographically invalid or superseded current values.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-DATA-01 --mode design`.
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

1. Serve one percentage without a denominator label.
2. Divide an India numerator by a Madhya Pradesh denominator without a comparison note.
3. Label a pre December 2026 national accounts splice as an official linked back series.
4. Place eight values under one number ID in a table.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 reopens source tables and recalculates a sample from every module and every computed class.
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
| Unit | `SKU-DATA-01` |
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
