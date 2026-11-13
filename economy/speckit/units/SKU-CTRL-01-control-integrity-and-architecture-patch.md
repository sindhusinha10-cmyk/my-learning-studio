# SKU-CTRL-01: Control Integrity and Architecture Patch

**Unit class:** `CONTROL`

**GSD phase:** Phase 0

**Owner lane:** Auditor 2 control lane; Kilo regression lane

**Dependencies:** None

**Parallel safe with:** SKU-SRC-01; SKU-EXAM-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Close the mechanical carrier defects found in the independent Architecture 06 review before Kilo starts a content unit. This unit changes controls and schemas only. It does not create evidence or chapter copy.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Stations | All 156 control rows |
| Stories | 182 product stories and all Kilo unit stories |
| Production output | None |


## 3. Inputs

- `economy/work/AUDITOR2-RESPONSE-AUDITOR1-ARCH06-PATCH-01.md`
- `economy/blueprints/FINAL-ARCHITECTURE-06.md`
- `economy/work/audit_economy.py`
- `economy/work/number_census.py`


## 4. Outputs

- `economy/work/speckit_unit_check.py`
- `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`
- `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`
- `economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv`
- `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv`
- `economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv`
- `economy/research/BUILD-PROVENANCE-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-CTRL-01-01` | Auditor | As an auditor, I can refuse a computed value whose inputs mix geographies without an explicit comparison basis. A State and national value cannot be divided silently. | A seeded India and Madhya Pradesh ratio without comparison group and note fails; the clean control ledger passes schema checks. |
| `KUS-CTRL-01-02` | Auditor | As an auditor, I can refuse a table that hides several values under one number ID and can limit an exemption to direct text. One ledger row cannot cover an unbounded subtree. | One ID covering four data values fails; descendant text under an exempt paragraph fails when unregistered; direct exempt pattern text passes. |
| `KUS-CTRL-01-03` | Kilo implementor | As Kilo, I can use complete carriers for formulae, fact pages, series vintage, terms, Hindi and build provenance. Implementation does not need to invent fields during chapter production. | Mathematics exposes formula_text, symbol_table and unit_of_result; facts expose source page; current rows expose series and release fields; four new canonical ledgers validate. |
| `KUS-CTRL-01-04` | Auditor | As an auditor, I can run a scoped strict implementation check for each of the 182 product stories. No story can be called passing solely because incomplete production is allowed. | All 182 product story commands name speckit_unit_check.py in implementation mode and every negative test requires a non zero fixture exit. |


## 6. Implementation tasks

1. Patch the number ledger geography rule.
2. Patch census coverage and exemption scope.
3. Add expiry arithmetic.
4. Extend mathematics, fact and current schemas.
5. Create term, source, examination and build provenance carriers.
6. Create the unit checker and unit ledgers.
7. Rebind all product story test commands.


## 7. Acceptance criteria

- `KUS-CTRL-01-01`: A seeded India and Madhya Pradesh ratio without comparison group and note fails; the clean control ledger passes schema checks.
- `KUS-CTRL-01-02`: One ID covering four data values fails; descendant text under an exempt paragraph fails when unregistered; direct exempt pattern text passes.
- `KUS-CTRL-01-03`: Mathematics exposes formula_text, symbol_table and unit_of_result; facts expose source page; current rows expose series and release fields; four new canonical ledgers validate.
- `KUS-CTRL-01-04`: All 182 product story commands name speckit_unit_check.py in implementation mode and every negative test requires a non zero fixture exit.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-CTRL-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: Design check passes for all units; control implementation check exits zero; independent seeded rerun remains an Auditor 1 or Chief Architect acceptance duty.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-CTRL-01 --mode design`.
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

1. Seed a computed ratio with India and Madhya Pradesh inputs and no comparison basis.
2. Seed one ID on a four value table and an exempt paragraph containing a descendant percentage.
3. Mark one mathematics row researched without formula_text and one fact verdict without a page.
4. Restore one story command to the allow incomplete command alone.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 1 reruns the seeded defect battery at the pushed control commit.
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
| Unit | `SKU-CTRL-01` |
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
