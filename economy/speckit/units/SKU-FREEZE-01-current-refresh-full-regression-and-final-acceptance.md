# SKU-FREEZE-01: Current Refresh, Full Regression and Final Acceptance

**Unit class:** `FREEZE`

**GSD phase:** Phase 9

**Owner lane:** INT integration lane with Auditor 2 rerun

**Dependencies:** SKU-BUILD-01

**Parallel safe with:** None stated

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Close production only when every scoped and global gate passes at one reachable commit.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Units | All SpecKit units |
| Global gate | Strict audit exit zero |
| Output | Frozen generated book |


## 3. Inputs

- `economy/work/PROGRESS-REPORT.md`
- `economy/work/audit_economy.py`
- `economy/work/speckit_unit_check.py`


## 4. Outputs

- `freeze report in economy/work/PROGRESS-REPORT.md`
- `final Auditor verdict under economy/work`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-FREEZE-01-01` | Maintainer | As a maintainer, I can refresh current evidence and expire dependent questions before freeze. The frozen book is current at a named date. | No verified current or number row is past review; stale current models are retired or refreshed. |
| `KUS-FREEZE-01-02` | Auditor | As an auditor, I can rerun every scoped unit and the strict global audit at one commit. Final acceptance has one evidence state. | All unit implementation checks and strict audit exit zero at the same pushed commit. |
| `KUS-FREEZE-01-03` | Candidate | As a candidate, I can see final counts and any approved gaps without confusing design with evidence. The release state is honest. | Final report separates designed, built, verified and accepted counts. |
| `KUS-FREEZE-01-04` | Chief Architect | As Chief Architect, I can identify the frozen commit and the independent acceptance instrument. Governance is closed. | Freeze commit, build provenance and independent Architecture 06 countersignature are recorded. |


## 6. Implementation tasks

1. Refresh current rows.
2. Expire stale questions.
3. Regenerate book.
4. Run all scoped checks.
5. Run strict audit.
6. Run performance and accessibility suites.
7. Issue final counts and verdict.


## 7. Acceptance criteria

- `KUS-FREEZE-01-01`: No verified current or number row is past review; stale current models are retired or refreshed.
- `KUS-FREEZE-01-02`: All unit implementation checks and strict audit exit zero at the same pushed commit.
- `KUS-FREEZE-01-03`: Final report separates designed, built, verified and accepted counts.
- `KUS-FREEZE-01-04`: Freeze commit, build provenance and independent Architecture 06 countersignature are recorded.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-FREEZE-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: Strict audit exits zero and final designed, built, verified and accepted counts are separately reported.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-FREEZE-01 --mode design`.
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

1. Freeze with one expired current row.
2. Report a green freeze from allow incomplete output.
3. Add designed and evidence backed counts in one progress number.
4. Freeze without naming the source commit.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 and the named independent reviewer sample sources, calculations, visuals, questions and ink at the freeze commit.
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
| Unit | `SKU-FREEZE-01` |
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
