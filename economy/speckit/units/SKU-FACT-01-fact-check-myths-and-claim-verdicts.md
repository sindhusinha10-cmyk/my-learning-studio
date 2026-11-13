# SKU-FACT-01: Fact Check, Myths and Claim Verdicts

**Unit class:** `FACT`

**GSD phase:** Phase 2 to Phase 3

**Owner lane:** FACT fact lane

**Dependencies:** SKU-RES-01; SKU-DATA-01

**Parallel safe with:** SKU-MATH-01; SKU-CURR-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Create the claim level evidence layer. Coverage candidates are not verdicts.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Stations | 156 coverage rows |
| Claims | One row per settled or rejected load bearing claim |
| Outputs | Verdicts, corrections, fact cards and myth decisions |


## 3. Inputs

- `economy/research/FACT-CHECK-LEDGER-01.tsv`
- `economy/research/FACT-MYTH-COVERAGE-01.tsv`
- `economy/blueprints/FACT-CHECK-AND-MYTH-SYSTEM-01.md`

Research requests: `RR-14`.


## 4. Outputs

- `economy/research/FACT-CHECK-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-FACT-01-01` | Fact researcher | As a fact researcher, I can give every load bearing claim a verdict that can be reopened at a page or table. A locator to a large document is not treated as proof. | Every verdict row has evidence, source title, locator, source page or table, opened date and correct statement. |
| `KUS-FACT-01-02` | Candidate | As a candidate, I can see why a plausible myth fails and what correct statement replaces it. Traps become learning points. | Reader facing myth rows contain documented trap text, reason for plausibility, verdict, correction and examination use. |
| `KUS-FACT-01-03` | Calculation reviewer | As a calculation reviewer, I can reject a comparison whose definition or denominator changed. Numerical prose does not outrun arithmetic. | Calculation records reconcile with number IDs and wrong denominator verdicts name the correction. |
| `KUS-FACT-01-04` | Question designer | As a question designer, I can use only settled claims in answer keys and model solutions. Question production inherits evidence. | Question and current links resolve; UNVERIFIED claims do not enter settled copy or keys. |


## 6. Implementation tasks

1. Extract claims.
2. Classify claim type.
3. Open settling source.
4. Record page or table.
5. Recalculate numerical claims.
6. Assign verdict and correction.
7. Link questions and current rows.


## 7. Acceptance criteria

- `KUS-FACT-01-01`: Every verdict row has evidence, source title, locator, source page or table, opened date and correct statement.
- `KUS-FACT-01-02`: Reader facing myth rows contain documented trap text, reason for plausibility, verdict, correction and examination use.
- `KUS-FACT-01-03`: Calculation records reconcile with number IDs and wrong denominator verdicts name the correction.
- `KUS-FACT-01-04`: Question and current links resolve; UNVERIFIED claims do not enter settled copy or keys.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-FACT-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: All 156 stations have researched fact treatment and claim rows for load bearing assertions.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-FACT-01 --mode design`.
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

1. Give a verdict with a 700 page source and no page.
2. Invent a myth from a chapter failure mode without evidence.
3. Change a denominator while preserving the original percentage.
4. Publish a model solution based on an UNVERIFIED claim.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 reopens a stratified sample of verdicts at the exact page or table.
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
| Unit | `SKU-FACT-01` |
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
