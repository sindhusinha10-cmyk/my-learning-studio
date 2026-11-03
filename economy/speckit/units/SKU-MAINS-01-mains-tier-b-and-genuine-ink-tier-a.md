# SKU-MAINS-01: Mains Tier B and Genuine Ink Tier A

**Unit class:** `MAINS`

**GSD phase:** Phase 6 to Phase 7

**Owner lane:** MAINS answer lane

**Dependencies:** SKU-EXAM-01; SKU-VIS-01; SKU-TERM-01

**Parallel safe with:** SKU-PRELIMS-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Build the Mains answer system last in reader sequence, but plan slots during chapter production.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Tier B | 156 |
| Tier A | 104 |
| Hindi Tier A | 26 |


## 3. Inputs

- `economy/research/MAINS-ANSWER-LEDGER-01.tsv`
- `economy/research/QUESTION-LEDGER-01.tsv`
- `economy/research/QUESTION-COVERAGE-LEDGER-01.tsv`

Research requests: `RR-11`, `RR-12`.


## 4. Outputs

- `economy/research/MAINS-ANSWER-LEDGER-01.tsv`
- handwritten answer assets and transcripts named by the build contract


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-MAINS-01-01` | Mains candidate | As a Mains candidate, I can use one Tier B blueprint for every station. Every station has an answer route before gold answers are scaled. | 156 Tier B slots link a question, demand limbs, diagram, data or case, MP angle and rubric. |
| `KUS-MAINS-01-02` | Mains candidate | As a Mains candidate, I can inspect four contrasting genuine ink gold answers before scale production. The ink method is proved before repetition. | Four gold answers carry genuine ink, hand diagram, transcript, examiner rubric and language proof. |
| `KUS-MAINS-01-03` | Hindi medium candidate | As a Hindi medium candidate, I can use 26 Hindi Tier A answers with verified terminology. Hindi answers are a production class, not an afterthought. | 26 Hindi Tier A slots are completed with Devanagari proof and linked term rows. |
| `KUS-MAINS-01-04` | Auditor | As an auditor, I can verify ink, diagram, transcript and examiner states separately. A typed paragraph cannot pass as a handwritten model. | 104 Tier A slots reach COMPLETED only with genuine ink mode, question link and PASS diagram, transcript and examiner fields. |


## 6. Implementation tasks

1. Complete Tier B slots.
2. Select Tier A questions.
3. Produce four gold ink answers.
4. Audit method.
5. Scale in batches.
6. Complete transcripts.
7. Apply examiner rubric.
8. Proof Hindi.


## 7. Acceptance criteria

- `KUS-MAINS-01-01`: 156 Tier B slots link a question, demand limbs, diagram, data or case, MP angle and rubric.
- `KUS-MAINS-01-02`: Four gold answers carry genuine ink, hand diagram, transcript, examiner rubric and language proof.
- `KUS-MAINS-01-03`: 26 Hindi Tier A slots are completed with Devanagari proof and linked term rows.
- `KUS-MAINS-01-04`: 104 Tier A slots reach COMPLETED only with genuine ink mode, question link and PASS diagram, transcript and examiner fields.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-MAINS-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: 156 Tier B blueprints and 104 Tier A genuine ink answers, including 26 Hindi answers, are completed.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-MAINS-01 --mode design`.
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

1. Mark a Tier B slot complete without a question ID.
2. Use a handwriting font and call it genuine ink.
3. Complete a Hindi answer with unproofed terminology.
4. Set production COMPLETED while transcript status is absent.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 inspects original ink artefacts or their controlled scans, diagrams and transcripts for every gold batch and a scale sample.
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
| Unit | `SKU-MAINS-01` |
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
