# SKU-MATH-01: Mathematics, Derivations and Practical Calculation

**Unit class:** `MATHEMATICS`

**GSD phase:** Phase 2 to Phase 3

**Owner lane:** MATH mathematics lane

**Dependencies:** SKU-RES-01; SKU-DATA-01

**Parallel safe with:** SKU-FACT-01; SKU-TERM-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Turn formula duties into exact, calculable and teachable mathematics records.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Stations | 156 |
| Classes | Accounting, ratio, index, balance, growth, statistical and model classes |
| Outputs | Exact formulae, symbols, result units, examples and hand routes |


## 3. Inputs

- `economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv`
- `economy/blueprints/MATHEMATICS-AND-DERIVATION-SYSTEM-01.md`
- `economy/research/requests/RR-13-mathematics-equations-derivations.md`

Research requests: `RR-13`.


## 4. Outputs

- `economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-MATH-01-01` | Candidate | As a candidate, I can read the exact formula, every symbol and the unit of the result before a derivation begins. A formula family label cannot masquerade as a formula. | Every researched derivation row has formula_text, symbol_table and unit_of_result; no formula rows state a NO_FORMULA reason. |
| `KUS-MATH-01-02` | Candidate | As a candidate, I can work one complete example and independently reproduce the result. Formula knowledge becomes usable skill. | Each station example preserves units and period, links number IDs where real data is used, and passes independent recalculation. |
| `KUS-MATH-01-03` | Candidate | As a candidate, I can see one practical use and one common error for each formula. Examination and field interpretation are explicit. | Practical use follows verified evidence and the named error is corrected in the station treatment. |
| `KUS-MATH-01-04` | Mains candidate | As a Mains candidate, I can reproduce the hand version under time. The formula is answer ready. | Hand route contains formula line, symbol labels, substitution route and interpretation and links to the station hand asset. |


## 6. Implementation tasks

1. Verify the starting class.
2. Write exact formula text.
3. Define symbols.
4. State result unit.
5. Work and recalculate examples.
6. Add practical use and common error.
7. Link number rows and visual twins.


## 7. Acceptance criteria

- `KUS-MATH-01-01`: Every researched derivation row has formula_text, symbol_table and unit_of_result; no formula rows state a NO_FORMULA reason.
- `KUS-MATH-01-02`: Each station example preserves units and period, links number IDs where real data is used, and passes independent recalculation.
- `KUS-MATH-01-03`: Practical use follows verified evidence and the named error is corrected in the station treatment.
- `KUS-MATH-01-04`: Hand route contains formula line, symbol labels, substitution route and interpretation and links to the station hand asset.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-MATH-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: All 156 stations have researched exact mathematics treatment or a reasoned no formula decision.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-MATH-01 --mode design`.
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

1. Mark a row researched with only a formula family description.
2. Change one denominator in a fixture without changing the stated result.
3. Use an illustrative model result as Indian market evidence.
4. Provide a formula with symbols that differ from the teaching block.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 recalculates one example from each mathematics class and checks Hindi symbol terminology links.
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
| Unit | `SKU-MATH-01` |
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
