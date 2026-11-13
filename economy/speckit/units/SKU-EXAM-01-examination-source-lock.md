# SKU-EXAM-01: Examination Source Lock

**Unit class:** `EXAMINATION`

**GSD phase:** Phase 1

**Owner lane:** EXAM examination lane

**Dependencies:** SKU-CTRL-01

**Parallel safe with:** SKU-SRC-01; SKU-RES-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Lock the official examination evidence before question extraction. Search leads and coaching reproductions never become PYQ authority. Architecture 06 Amendment 03 limits this unit to the source lock: deposited official syllabi, notifications, papers and keys, with file existence, official locator, opened date and SHA 256 proved for every counted row. This unit does not create, count or require PYQ_OFFICIAL question rows. Question extraction and every later PYQ_OFFICIAL label belong to SKU-PRELIMS-01.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Tracks | UPSC and MPPSC |
| Stages | Prelims and Mains |
| Documents | Syllabus, notification, paper and key |
| Minimum lock | For each track, one counted official syllabus and one counted official notification; for each track and stage, one counted official paper; for each Prelims track, one counted official key |
| Year set | The production year set is fixed from opened official notifications. Every absent document in that set is reported by track, year, stage and document type. The checker names every missing minimum lock category exactly. |
| Deposit root | New official deposits use `economy/reference/official/examinations/`. Files already registered under `economy/resource/exam/` remain at their hashed paths until a recorded migration preserves the same SHA 256. |


## 3. Inputs

- `economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv`
- `economy/reference/official/README.md`
- `economy/research/requests/RR-08-syllabus-notification-pattern-lock.md`

Research requests: `RR-08`, `RR-09`, `RR-10`, `RR-11`, `RR-12`.


## 4. Outputs

- `economy/reference/official/examinations` for new official deposits
- existing hashed deposits already registered under `economy/resource/exam`
- `economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-EXAM-01-01` | Examination researcher | As an examination researcher, I can identify the governing UPSC and MPPSC syllabus and notification for each production year. Chapter scope follows official demand rather than coaching summaries. | Syllabus and notification rows carry authority, year, locator, deposited path, hash, opened date and pattern status. |
| `KUS-EXAM-01-02` | Question extractor | As a question extractor, I can distinguish deposited official Prelims papers and keys from missing years. No item can be labelled PYQ_OFFICIAL without an opened paper. | Each in scope Prelims year is deposited with key status or listed as an exact missing file blocker. |
| `KUS-EXAM-01-03` | Mains designer | As a Mains designer, I can inventory official Mains papers by service, year, paper and marks pattern. Tier A and Tier B work follows real demand. | Each in scope Mains paper is deposited and hashed or named missing; paper and marks pattern are machine readable. |
| `KUS-EXAM-01-04` | Auditor | As an auditor, I can verify every counted source lock row at its deposited path and see every missing minimum category by name. Source lock evidence is complete before extraction begins. | Every counted row has an official authority, official locator, existing deposited file, matching SHA 256 and opened date. Coaching rows count zero. Missing track, stage and document categories are named exactly. Later question provenance is enforced by SKU-PRELIMS-01. |


## 6. Implementation tasks

1. Define the year range from official notifications.
2. Deposit syllabus and notification files.
3. Deposit Prelims papers and keys.
4. Deposit Mains papers.
5. Hash every file.
6. Reconcile provisional and final keys.
7. Record exact missing documents.


## 7. Acceptance criteria

- `KUS-EXAM-01-01`: Syllabus and notification rows carry authority, year, locator, deposited path, hash, opened date and pattern status.
- `KUS-EXAM-01-02`: Each in scope Prelims year is deposited with key status or listed as an exact missing file blocker.
- `KUS-EXAM-01-03`: Each in scope Mains paper is deposited and hashed or named missing; paper and marks pattern are machine readable.
- `KUS-EXAM-01-04`: Every counted row has an official authority, official locator, existing deposited file, matching SHA 256 and opened date. Coaching rows count zero. Missing track, stage and document categories are named exactly. Later question provenance is enforced by SKU-PRELIMS-01.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-EXAM-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: Official examination files are deposited and hashed, or the absent service, year, stage and document type list is exact.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-EXAM-01 --mode design`.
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

1. Use a coaching summary as the only syllabus locator.
2. Label a remembered item PYQ_OFFICIAL without a deposited paper.
3. Use a typed model paper as an official Mains source.
4. Present a coaching compendium, solved paper book or PYQ notes file as an official paper, syllabus or key.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 opens one syllabus, one Prelims paper and key, and one Mains paper from each service where deposited.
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
| Unit | `SKU-EXAM-01` |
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
