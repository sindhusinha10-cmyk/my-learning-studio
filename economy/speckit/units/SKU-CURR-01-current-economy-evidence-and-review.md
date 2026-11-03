# SKU-CURR-01: Current Economy Evidence and Review

**Unit class:** `CURRENT`

**GSD phase:** Phase 2 to Phase 9

**Owner lane:** CURR current lane

**Dependencies:** SKU-SRC-01; SKU-RES-01; SKU-DATA-01

**Parallel safe with:** SKU-FACT-01; SKU-SCHEME-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Build the dated current evidence layer that feeds stations, schemes, numbers and questions.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Duties | 156 |
| Streams | Banking, Madhya Pradesh, India structural, India current and data watch |
| Outputs | Verified current rows and review schedule |


## 3. Inputs

- `economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv`
- `economy/research/CURRENT-COVERAGE-MATRIX-01.tsv`
- `economy/research/CURRENT-AFFAIRS-LEDGER-01.tsv`

Research requests: `RR-01`, `RR-02`, `RR-03`, `RR-04`, `RR-05`.


## 4. Outputs

- `economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv`
- `economy/research/CURRENT-COVERAGE-MATRIX-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-CURR-01-01` | Candidate | As a candidate, I can separate structural change from 2020 to 2024 and detailed developments after 2024. Current affairs does not flatten unlike periods. | Every station duty names its stream and window; verified rows carry event date, source page and next review date. |
| `KUS-CURR-01-02` | Banking candidate | As a banking candidate, I can trace banking awareness to the governing release or circular. Banking current remains distinct from general current. | Banking rows name authority, release date, affected rule and station home. |
| `KUS-CURR-01-03` | MPPSC candidate | As an MPPSC candidate, I can trace Madhya Pradesh developments to State sources and districts. State current remains distinct. | MP rows name State authority, geography and district effect where evidenced. |
| `KUS-CURR-01-04` | Maintainer | As a maintainer, I can expire a current card and any current model question that depends on it. The book can be refreshed safely. | Verified rows fail after next_review_date and linked CURRENT_MODEL questions fail with them. |


## 6. Implementation tasks

1. Ingest RR-01 to RR-05.
2. Assign station homes.
3. Add series and release fields.
4. Verify source pages.
5. Link schemes, numbers and questions.
6. Set review dates.
7. Close or record no material change.


## 7. Acceptance criteria

- `KUS-CURR-01-01`: Every station duty names its stream and window; verified rows carry event date, source page and next review date.
- `KUS-CURR-01-02`: Banking rows name authority, release date, affected rule and station home.
- `KUS-CURR-01-03`: MP rows name State authority, geography and district effect where evidenced.
- `KUS-CURR-01-04`: Verified rows fail after next_review_date and linked CURRENT_MODEL questions fail with them.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-CURR-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: All 156 current duties close with verified rows or audited no material change states, and no live row is expired.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-CURR-01 --mode design`.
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

1. Close a current duty with no evidence row or review date.
2. Use a news summary as the settling banking source.
3. Infer a district effect from a State aggregate.
4. Set one current review date in the past and retain a live model question.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 samples releases from each stream and checks station homes and expiry dates.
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
| Unit | `SKU-CURR-01` |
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
