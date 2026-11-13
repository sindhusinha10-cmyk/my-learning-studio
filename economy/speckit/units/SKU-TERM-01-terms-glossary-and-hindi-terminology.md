# SKU-TERM-01: Terms, Glossary and Hindi Terminology

**Unit class:** `LANGUAGE`

**GSD phase:** Phase 2 to Phase 3

**Owner lane:** LANG language lane

**Dependencies:** SKU-RES-01; SKU-MATH-01

**Parallel safe with:** SKU-FACT-01; SKU-MAINS-01

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Create the term level carrier promised by the station packet and Hindi architecture.


## 2. Scope and IDs

| Scope element | Exact boundary |
|---|---|
| Stations | 156 |
| Languages | English and Hindi Devanagari |
| Outputs | Definitions, false friends, symbols and search keys |


## 3. Inputs

- `economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv`
- `economy/blueprints/TERM-GLOSSARY-AND-HINDI-SYSTEM-01.md`

Research requests: `RR-13`.


## 4. Outputs

- `economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv`


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-TERM-01-01` | Candidate | As a candidate, I can find a precise English definition and the point at which a similar term becomes a false friend. Jargon is glossed at first use. | Load bearing terms have station and subtopic homes, definitions, source pages and false friend notes where relevant. |
| `KUS-TERM-01-02` | Hindi medium candidate | As a Hindi medium candidate, I can use the verified Devanagari term and definition. Hindi study does not depend on transliteration guesses. | Verified Hindi rows carry Devanagari, definition and proof PASS; non applicable symbols carry a reason. |
| `KUS-TERM-01-03` | Candidate | As a candidate, I can connect a term to its symbol, formula or number row. Definitions, calculations and data remain one system. | Formula and number links resolve; abbreviations expand at first use. |
| `KUS-TERM-01-04` | Search user | As a search user, I can find a concept by English term, Devanagari, abbreviation or symbol. The glossary supports revision. | Search keys are unique enough to resolve to station homes without duplicate term IDs. |


## 6. Implementation tasks

1. Extract candidate terms at D1.
2. Verify English definitions.
3. Verify Hindi equivalents.
4. Record false friends.
5. Link formulae and numbers.
6. Proof Devanagari.
7. Prepare search keys.


## 7. Acceptance criteria

- `KUS-TERM-01-01`: Load bearing terms have station and subtopic homes, definitions, source pages and false friend notes where relevant.
- `KUS-TERM-01-02`: Verified Hindi rows carry Devanagari, definition and proof PASS; non applicable symbols carry a reason.
- `KUS-TERM-01-03`: Formula and number links resolve; abbreviations expand at first use.
- `KUS-TERM-01-04`: Search keys are unique enough to resolve to station homes without duplicate term IDs.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-TERM-01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.
- Exit gate: Every station has verified terminology coverage, with Hindi proof or a reasoned non applicable decision for symbols.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-TERM-01 --mode design`.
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

1. Define a term from an unopened summary with no page.
2. Mark a Hindi term verified with proof status not run.
3. Use the same abbreviation for two different concepts at one station.
4. Create two verified rows with one term_id.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. A Hindi reviewer proofs a sample from every module and Auditor 2 checks source pages.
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
| Unit | `SKU-TERM-01` |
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
