# SKU-GEN28-01: Display 28 Mains Analytical Lab Generation

**Unit class:** `GENERATED`

**GSD phase:** Phase 8

**Owner lane:** BUILD generation lane

**Dependencies:** SKU-MAINS-01; SKU-PRELIMS-01

**Parallel safe with:** SKU-GEN27-01; SKU-BACK-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Generate the final Mains apparatus after chapter and answer evidence closes.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Tier B | 156 |
| Tier A | 104 |
| Outputs | Reader Mains files and provenance |


## 3. Inputs

- `economy/research/MAINS-ANSWER-LEDGER-01.tsv`
- `economy/research/QUESTION-LEDGER-01.tsv`
- `economy/book/BOOK-BUILD-CONTRACT-01.md`


## 4. Outputs

- `economy/book/reader/mains`
- `economy/research/BUILD-PROVENANCE-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-GEN28-01-01` | Mains candidate | As a Mains candidate, I can move from method to Tier B blueprint to genuine ink Tier A answer. The Answer Lab teaches production, not only content. | Generated views reconcile 156 Tier B and 104 Tier A slots with question provenance. |
| `KUS-GEN28-01-02` | Hindi medium candidate | As a Hindi medium candidate, I can open Hindi answers and terms as searchable text. Hindi material is not trapped in an image. | Transcript and term text are present for every Hindi Tier A output. |
| `KUS-GEN28-01-03` | Auditor | As an auditor, I can trace every answer page to ink, diagram, transcript and examiner states. The facsimile claim is testable. | Output provenance and slot states reconcile; font based production cannot enter completed views. |


## 6. Implementation tasks

1. Freeze Mains extract.
2. Generate method and banks.
3. Generate Tier A pages.
4. Check transcripts and diagrams.
5. Record provenance.


## 7. Acceptance criteria

- `KUS-GEN28-01-01`: Generated views reconcile 156 Tier B and 104 Tier A slots with question provenance.
- `KUS-GEN28-01-02`: Transcript and term text are present for every Hindi Tier A output.
- `KUS-GEN28-01-03`: Output provenance and slot states reconcile; font based production cannot enter completed views.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-GEN28-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: Display 28 generates with complete Tier B, Tier A, Hindi, transcript and examiner views.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-GEN28-01 --mode design`.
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

1. Count a planned Tier A slot as a completed answer.
2. Serve one Hindi answer as image only.
3. Generate from a slot whose examiner field is not PASS.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 inspects generated answer pages against original production states and transcripts.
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
| Unit | `SKU-GEN28-01` |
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
