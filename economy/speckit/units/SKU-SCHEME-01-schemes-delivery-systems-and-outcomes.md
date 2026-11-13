# SKU-SCHEME-01: Schemes, Delivery Systems and Outcomes

**Unit class:** `SCHEMES`

**GSD phase:** Phase 2 to Phase 6

**Owner lane:** SCHEME schemes lane

**Dependencies:** SKU-SRC-01; SKU-RES-01; SKU-CURR-01

**Parallel safe with:** SKU-DATA-01; SKU-FACT-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Populate the 58 field scheme carrier in auditable batches. Empty slots remain excluded.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Slots | 100 |
| Quota | Centre 55, Madhya Pradesh 35, Joint 10 |
| Batch size | 10 researched rows |


## 3. Inputs

- `economy/research/SCHEMES-LEDGER-01.tsv`
- `economy/research/CURRENT-AFFAIRS-LEDGER-01.tsv`
- `economy/research/requests/RR-06-schemes-status-outcomes.md`

Research requests: `RR-06`.


## 4. Outputs

- `economy/research/SCHEMES-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-SCHEME-01-01` | Candidate | As a candidate, I can identify a scheme by legal or administrative basis, ministry, beneficiary, benefit and current status. Scheme study is more than a launch list. | Included rows complete the required identity and design fields from official sources and carry status as on a dated source. |
| `KUS-SCHEME-01-02` | MPPSC candidate | As an MPPSC candidate, I can see Madhya Pradesh coverage and district delivery where official evidence exists. State application is evidence based. | MP and Joint rows state State coverage and district coverage or an explicit evidence gap. |
| `KUS-SCHEME-01-03` | Candidate | As a candidate, I can connect a scheme to a teaching station, Prelims angle and Mains application. Schemes are integrated into the book. | Every included row resolves teaching stations and supplies Prelims, Mains and MP angles grounded in scheme fields. |
| `KUS-SCHEME-01-04` | Auditor | As an auditor, I can distinguish included, excluded and superseded schemes. The register does not teach extinct design as current. | Predecessor, successor, status date, data vintage and verification state are recorded for included rows. |


## 6. Implementation tasks

1. Select candidates from official sources.
2. Complete identity and legal fields.
3. Complete design and delivery fields.
4. Verify status and outcomes.
5. Add MP coverage.
6. Link teaching stations.
7. Review in ten row batches.


## 7. Acceptance criteria

- `KUS-SCHEME-01-01`: Included rows complete the required identity and design fields from official sources and carry status as on a dated source.
- `KUS-SCHEME-01-02`: MP and Joint rows state State coverage and district coverage or an explicit evidence gap.
- `KUS-SCHEME-01-03`: Every included row resolves teaching stations and supplies Prelims, Mains and MP angles grounded in scheme fields.
- `KUS-SCHEME-01-04`: Predecessor, successor, status date, data vintage and verification state are recorded for included rows.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-SCHEME-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: The controlled scheme set has included verified rows across Centre, Madhya Pradesh and Joint quotas and can generate B.1.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-SCHEME-01 --mode design`.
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

1. Include a row with a name and launch year only.
2. Copy national coverage into the MP district field.
3. Link a scheme to a station that does not resolve.
4. Teach a superseded benefit without successor or status date.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 opens ministry and State sources for each ten row batch.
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
| Unit | `SKU-SCHEME-01` |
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
