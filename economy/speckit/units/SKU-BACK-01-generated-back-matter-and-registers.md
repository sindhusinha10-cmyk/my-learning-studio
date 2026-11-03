# SKU-BACK-01: Generated Back Matter and Registers

**Unit class:** `GENERATED`

**GSD phase:** Phase 8

**Owner lane:** BUILD generation lane

**Dependencies:** SKU-SCHEME-01; SKU-DATA-01; SKU-CURR-01; SKU-PRELIMS-01; SKU-MAINS-01

**Parallel safe with:** SKU-GEN27-01; SKU-GEN28-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Generate revision apparatus from schemes, numbers, current evidence, terms and questions.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| B.1 | Schemes |
| B.2 | Data and graphs |
| B.3 | Current and revision |
| B.4 | Questions and answers |


## 3. Inputs

- `economy/research/SCHEMES-LEDGER-01.tsv`
- `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv`
- `economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv`
- `economy/research/QUESTION-LEDGER-01.tsv`
- `economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv`


## 4. Outputs

- `economy/book/reader/registers`
- `economy/research/BUILD-PROVENANCE-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-BACK-01-01` | Candidate | As a candidate, I can revise schemes, data, current items, terms and questions from generated registers. Back matter is a study system, not a dump. | B.1 to B.4 counts reconcile to canonical ledgers and link back to stations. |
| `KUS-BACK-01-02` | Auditor | As an auditor, I can prove which ledger hashes produced each register. Generated pages are reproducible. | Each output has a provenance row with input and output hashes. |
| `KUS-BACK-01-03` | Maintainer | As a maintainer, I can refresh registers after a current or number update without editing reader files. Corrections occur at source. | A ledger change followed by regeneration changes only affected outputs and provenance. |


## 6. Implementation tasks

1. Freeze extracts.
2. Generate B.1.
3. Generate B.2.
4. Generate B.3.
5. Generate B.4.
6. Check station links.
7. Record provenance.


## 7. Acceptance criteria

- `KUS-BACK-01-01`: B.1 to B.4 counts reconcile to canonical ledgers and link back to stations.
- `KUS-BACK-01-02`: Each output has a provenance row with input and output hashes.
- `KUS-BACK-01-03`: A ledger change followed by regeneration changes only affected outputs and provenance.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-BACK-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: B.1 to B.4 generate from canonical registers with provenance.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-BACK-01 --mode design`.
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

1. Add a hand typed scheme to B.1.
2. Publish a register without input hashes.
3. Patch one generated register directly.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 reconciles register counts to ledger extracts and follows station links.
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
| Unit | `SKU-BACK-01` |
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
