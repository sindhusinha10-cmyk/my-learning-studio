# SKU-RES-01: Cross Cutting Research Ingestion

**Unit class:** `RESEARCH`

**GSD phase:** Phase 1 to Phase 2

**Owner lane:** RES research lane with INT integration

**Dependencies:** SKU-CTRL-01

**Parallel safe with:** SKU-SRC-01; SKU-EXAM-01; SKU-DATA-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Convert cross cutting research returns into canonical ledger rows. Research files are inputs. They are not book copy.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Requests | RR-01 to RR-16 |
| Outputs | Canonical current, data, mathematics, fact, question, visual and source ledgers |
| Excluded | Direct chapter prose |


## 3. Inputs

- `economy/research/RESEARCH-REGISTER-01.tsv`
- `economy/research/requests`
- `economy/research/research-result`

Research requests: `RR-01`, `RR-02`, `RR-03`, `RR-04`, `RR-05`, `RR-06`, `RR-07`, `RR-08`, `RR-09`, `RR-10`, `RR-11`, `RR-12`, `RR-13`, `RR-14`, `RR-15`, `RR-16`.


## 4. Outputs

- `economy/research/research-result`
- `economy/research/RESEARCH-REGISTER-01.tsv`
- canonical research ledgers named in each result


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-RES-01-01` | Research integrator | As an integrator, I can split a combined return into numbered results without losing a request identity. Every claim retains a request and station home. | RR-01 to RR-16 validate individually; combined headings split to exact expected filenames; unmapped rows remain conflicts. |
| `KUS-RES-01-02` | Current researcher | As a current researcher, I can separate banking awareness, Madhya Pradesh, structural India and post 2024 current streams. Current material enters the correct station and review cycle. | RR-01 to RR-06 rows map to current, scheme, number or fact ledgers with official locators and gaps preserved. |
| `KUS-RES-01-03` | Method researcher | As a method researcher, I can ingest book, examination, mathematics, myth, image and representation foundations. Chapter units receive controlled inputs rather than general advice. | RR-07 to RR-16 are ingested or remain exact blockers; no result is marked completed while its canonical ledger rows are absent. |
| `KUS-RES-01-04` | Auditor | As an auditor, I can see received, deduplicated, conflicted and ingested claims as separate states. A returned file is not confused with accepted evidence. | Register result and ingestion counts reconcile; duplicate claims name a surviving canonical row; conflicts name the settling source required. |


## 6. Implementation tasks

1. Validate each result.
2. Split combined files.
3. Map evidence rows to stations and subtopics.
4. Deduplicate claims.
5. Preserve conflicts.
6. Update canonical ledgers through INT.
7. Report gaps by RR.


## 7. Acceptance criteria

- `KUS-RES-01-01`: RR-01 to RR-16 validate individually; combined headings split to exact expected filenames; unmapped rows remain conflicts.
- `KUS-RES-01-02`: RR-01 to RR-06 rows map to current, scheme, number or fact ledgers with official locators and gaps preserved.
- `KUS-RES-01-03`: RR-07 to RR-16 are ingested or remain exact blockers; no result is marked completed while its canonical ledger rows are absent.
- `KUS-RES-01-04`: Register result and ingestion counts reconcile; duplicate claims name a surviving canonical row; conflicts name the settling source required.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-RES-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: RR-01 to RR-16 are completed ingestions or exact source blockers with conflicts preserved.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-RES-01 --mode design`.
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

1. Return a combined file with one evidence row lacking a station or whole book home.
2. Place a Madhya Pradesh current claim in the banking stream.
3. Mark RR-13 completed while formula_text remains blank for its scoped stations.
4. Delete a conflicting claim instead of preserving it as a conflict.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 samples one claim from each completed RR against its opened source.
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
| Unit | `SKU-RES-01` |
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
