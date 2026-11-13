# SKU-VIS-01: Representation, SVG, Scenes and Image Assets

**Unit class:** `VISUAL`

**GSD phase:** Phase 3 to Phase 7

**Owner lane:** VIS visual lane

**Dependencies:** SKU-DATA-01; SKU-FACT-01

**Parallel safe with:** SKU-MATH-01; SKU-MAINS-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Convert seed representation assignments into evidence specific visual designs and built components.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Representations | 624 |
| Assets | 156 master, 156 hand and 624 components |
| Omni decisions | 141 queue rows |


## 3. Inputs

- `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`
- `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`
- `economy/assets/OMNI-IMAGE-PROMPT-QUEUE-01.tsv`
- `economy/blueprints/REPRESENTATION-SYSTEM-01.md`

Research requests: `RR-15`, `RR-16`.


## 4. Outputs

- `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`
- `economy/assets/served`
- chapter embedded SVG components


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-VIS-01-01` | Candidate | As a candidate, I can see a different explanatory component for each subtopic rather than one station stamp repeated four times. Visual form follows the evidence form. | Every D2 locked row states a distinct subtopic difference; four locked rows at a station do not repeat one difference. |
| `KUS-VIS-01-02` | Candidate | As a candidate, I can read a scene where place and actors matter, with facts carried in HTML or SVG text. A physical process is not flattened into an account icon. | Scene requested rows use a scene carrier or record a scene override reason; raster text remains zero. |
| `KUS-VIS-01-03` | Candidate | As a candidate, I can use an accessible table or static key for every plate, chart and image. No fact exists only in pixels, hover or colour. | Built assets have alt text or static twins, declared aspect, source or licence state and phone proof. |
| `KUS-VIS-01-04` | Mains candidate | As a Mains candidate, I can redraw each station visual by hand within a short route. Book visuals become answer tools. | Every station hand asset carries eight labels or fewer and a feasible pen route linked to the master facts. |


## 6. Implementation tasks

1. Treat current rows as seed choices.
2. Confirm or replace at D2.
3. State distinct differences.
4. Resolve scene overrides.
5. Build SVG and native HTML first.
6. Release Omni only after D2.
7. Proof alt text, phone and print.


## 7. Acceptance criteria

- `KUS-VIS-01-01`: Every D2 locked row states a distinct subtopic difference; four locked rows at a station do not repeat one difference.
- `KUS-VIS-01-02`: Scene requested rows use a scene carrier or record a scene override reason; raster text remains zero.
- `KUS-VIS-01-03`: Built assets have alt text or static twins, declared aspect, source or licence state and phone proof.
- `KUS-VIS-01-04`: Every station hand asset carries eight labels or fewer and a feasible pen route linked to the master facts.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-VIS-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: All 624 representations and 936 asset requests are built or retired through D2 with human proof.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-VIS-01 --mode design`.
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

1. Lock four subtopics with one identical difference sentence.
2. Assign ACCOUNT_FLOW to a scene station without an override reason.
3. Serve a raster containing the only copy of a date or value.
4. Create a hand route with labels that do not appear in the master visual facts.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 inspects desktop, phone and print renders for one station from every module and every scene override class.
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
| Unit | `SKU-VIS-01` |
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
