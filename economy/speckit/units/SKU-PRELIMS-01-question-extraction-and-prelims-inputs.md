# SKU-PRELIMS-01: Question Extraction and Prelims Inputs

**Unit class:** `QUESTIONS`

**GSD phase:** Phase 2 to Phase 6

**Owner lane:** EXAM question lane

**Dependencies:** SKU-EXAM-01; SKU-RES-01; SKU-FACT-01

**Parallel safe with:** SKU-MAINS-01; SKU-CURR-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Build the question evidence layer. Display generation is a separate unit. Architecture 06 Amendment 03 assigns PYQ_OFFICIAL question creation to this unit, after SKU-EXAM-01 has locked the official paper and key deposits. A PYQ_OFFICIAL row may be created only when its source paper path resolves to a counted official examination inventory row and its question and key locators are recorded. The absence of PYQ_OFFICIAL rows is therefore not a SKU-EXAM-01 failure; an unprovenanced PYQ_OFFICIAL row is a failure of this unit.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Coverage rows | 624 |
| Prelims model target | 936 |
| Tracks | UPSC and MPPSC, Prelims and Mains searches |


## 3. Inputs

- `economy/research/QUESTION-LEDGER-01.tsv`
- `economy/research/QUESTION-COVERAGE-LEDGER-01.tsv`
- `economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv`

Research requests: `RR-09`, `RR-10`, `RR-11`, `RR-12`.


## 4. Outputs

- `economy/research/QUESTION-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-PRELIMS-01-01` | Candidate | As a candidate, I can tell an official PYQ from a model item by ID, class, paper and key provenance. Practice material cannot misrepresent its origin. | PYQ_OFFICIAL rows resolve deposited papers and key locators; register only rows are not published; model IDs contain MOD. |
| `KUS-PRELIMS-01-02` | Candidate | As a candidate, I can practise one controlled Prelims model target set across UPSC and MPPSC tracks. Coverage is measurable by subtopic. | 936 authored Prelims model or current model rows map to question coverage targets with options, key and solution state. |
| `KUS-PRELIMS-01-03` | Candidate | As a candidate, I can see a searched zero result where no official PYQ exists for a subtopic. Absence is recorded rather than filled by invention. | All 624 subtopics complete four track searches with official paper state and searched zero results where applicable. |
| `KUS-PRELIMS-01-04` | Candidate | As a candidate, I can trust that a current model expires with its current evidence. Stale current does not remain a live test item. | CURRENT_MODEL rows resolve current IDs and fail after the linked review date. |


## 6. Implementation tasks

1. Confirm the SKU-EXAM-01 official source lock for the scoped track, stage and year.
2. Search only counted official papers.
3. Record zero results.
4. Extract PYQs and create PYQ_OFFICIAL rows only with paper and key locators.
5. Author model items.
6. Link current evidence.
7. Write keys and solutions.
8. Reconcile coverage totals.


## 7. Acceptance criteria

- `KUS-PRELIMS-01-01`: PYQ_OFFICIAL rows resolve deposited papers and key locators; register only rows are not published; model IDs contain MOD.
- `KUS-PRELIMS-01-02`: 936 authored Prelims model or current model rows map to question coverage targets with options, key and solution state.
- `KUS-PRELIMS-01-03`: All 624 subtopics complete four track searches with official paper state and searched zero results where applicable.
- `KUS-PRELIMS-01-04`: CURRENT_MODEL rows resolve current IDs and fail after the linked review date.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-PRELIMS-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: Question coverage is researched, official extraction is provenanced and 936 Prelims model inputs are authored.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-PRELIMS-01 --mode design`.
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

1. Label a model as PYQ_OFFICIAL.
2. Author a model from an UNVERIFIED fact claim.
3. Leave one subtopic search as designed after official papers are deposited.
4. Retain a live current model after its current row expires.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 reopens paper and key pages for a sample of each question class and track.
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
| Unit | `SKU-PRELIMS-01` |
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
