# SKU-CH08: Display 08: Banking, Markets and Financial Inclusion

**Unit class:** `CHAPTER`

**GSD phase:** Phase 2 D1; Phase 3 D2; Phase 4 or 5 D3 and D4

**Owner lane:** L2

**Dependencies:** SKU-CTRL-01; SKU-SRC-01; SKU-EXAM-01; SKU-RES-01; SKU-DATA-01; SKU-MATH-01; SKU-FACT-01; SKU-CURR-01; SKU-CH02

**Parallel safe with:** SKU-CH01; SKU-CH05; SKU-CH09; SKU-CH13; SKU-CH17; SKU-CH21; SKU-CH24

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Deliver Display 08, Banking, Markets and Financial Inclusion, as one independently testable SpecKit unit covering D1 evidence, D2 design lock, D3 source and asset build, and D4 audit. The unit does not authorise D3 before the source lock and the Display 02 calibration sequence in the controlling prompts.


## 2. Scope and IDs

| Station | Subtopics | Data form | First evidence to find | Reader task | Seed master visual | Failure mode |
|---|---|---|---|---|---|---|
| `E08-S1` Bank types and the credit creation chain | `E08-S1.1` Commercial and specialised bank types<br>`E08-S1.2` Deposit and reserve entries<br>`E08-S1.3` Loan creation and repayment<br>`E08-S1.4` Capital liquidity and credit constraints | BALANCE SHEET ACCOUNTING | Bank deposits, reserves, loans, capital and bank group balance sheets | Build T accounts for a deposit, loan and repayment | Bank balance sheet cutaway | Loans create deposits, but liquidity, capital and credit demand constrain banks |
| `E08-S2` NPA recognition, resolution and insolvency | `E08-S2.1` SMA and NPA recognition norms<br>`E08-S2.2` Provisioning restructuring and write offs<br>`E08-S2.3` IBC and recovery channels<br>`E08-S2.4` Bank group asset quality trends | CREDIT RISK + CASE DATA | GNPA, NNPA, provisions, write offs, restructured assets and IBC case outcomes | Trace one stressed loan through recognition and resolution routes | NPA route and bank group time lines | Write off, recovery and upgrade change NPA ratios in different ways |
| `E08-S3` Cooperative, small finance and payment institutions | `E08-S3.1` Cooperative bank structure and regulation<br>`E08-S3.2` Small finance bank mandate<br>`E08-S3.3` Payments bank restrictions<br>`E08-S3.4` Local reach and governance risks | INSTITUTIONAL COMPARISON | Licence conditions, permitted deposits and loans, balance size and branch reach by institution type | Compare what each institution may do and whom it serves | Institution mandate matrix and reach map | Institution labels do not reveal asset quality or governance |
| `E08-S4` Capital market, insurance and pension regulators | `E08-S4.1` Primary and secondary capital markets<br>`E08-S4.2` SEBI disclosure and investor protection<br>`E08-S4.3` Insurance risk pooling and IRDAI<br>`E08-S4.4` Pension accumulation and PFRDA | MARKET + REGULATOR DATA | Equity and debt issuance, market turnover, insurance and pension assets, and regulator mandates | Classify each instrument by issuer, investor risk and regulator | Capital market plumbing board | A stock index is not a measure of the whole economy |
| `E08-S5` Financial inclusion, DBT and digital public infrastructure | `E08-S5.1` Account access and active use<br>`E08-S5.2` DBT payment architecture<br>`E08-S5.3` Aadhaar bank and mobile rails<br>`E08-S5.4` Consumer protection and exclusion errors | INCLUSION FUNNEL | Accounts, active use, balances, DBT payment success, agents and digital transactions | Separate access, ownership, activity, benefit receipt and welfare outcome | Inclusion funnel and beneficiary payment route | Account counts do not equal unique financially included adults |
| `E08-S6` Madhya Pradesh credit access, SHGs and district banking | `E08-S6.1` District deposits and credit<br>`E08-S6.2` Credit deposit ratio limits<br>`E08-S6.3` SHG bank linkage<br>`E08-S6.4` Branches BCs and last mile access | SPATIAL FINANCE | MP district deposits, credit, credit deposit ratio, branches, BC points and SHG linkage | Map formal credit access and compare deposits raised with credit used | District finance map and SHG funnel | Place of sanction and place of credit utilisation can differ |

Chapter plan: `economy/blueprints/chapters/08-banking-markets-inclusion-COVERAGE-PLAN.md`
Chapter source after D2 and sequencing approval: `economy/book/src/08-banking-markets-inclusion.html`
Research request: `RR-24`
Product stories: `US-CH08`, `US-E08-S1`, `US-E08-S2`, `US-E08-S3`, `US-E08-S4`, `US-E08-S5`, `US-E08-S6`


## 3. Inputs

- `economy/blueprints/chapters/08-banking-markets-inclusion-COVERAGE-PLAN.md`
- `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv`
- `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv`
- `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`
- `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`

Scoped canonical ledgers: station, mathematics, fact coverage and claims, current coverage and evidence, number, question coverage and questions, Mains, visual density, representation, assets, Omni queue and terminology.


## 4. Outputs

- `economy/research/research-result/RR-24-ch08-d1-research.md`
- `economy/book/src/08-banking-markets-inclusion.html`
- scoped canonical ledger rows
- scoped built assets

The D1 result is an evidence return. It is not chapter copy. Reader files are generated later by SKU-BUILD-01.


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-CH08-01` | Kilo researcher | As Kilo, I can return RR-24 evidence for all 24 Display 08 subtopics with book searches and official evidence homes. D1 decides the teachable evidence before prose or visual form. | RR-24 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows. |
| `KUS-CH08-02` | Kilo designer | As Kilo, I can lock Display 08 explanations, formulae, facts, current duties, questions and representations from D1 evidence. D2 removes design invention from the build stage. | 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned. |
| `KUS-CH08-03` | UPSC and MPPSC candidate | As a candidate, I can study Display 08 as six complete stations with structured components and verified data. The chapter teaches through evidence, calculation and representation rather than long undifferentiated prose. | Source exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built. |
| `KUS-CH08-04` | UPSC and MPPSC candidate | As a candidate, I can use Display 08 current, Prelims and Mains bridges without confusing official and model material. Chapter study converts directly into examination practice. | Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit. |
| `KUS-CH08-05` | Kilo implementor | As Kilo, I can prove Display 08 through a scoped strict check, rework every failure and retest from the first criterion. The return is auditable as one display rather than a bulk claim. | Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded. |


## 6. Implementation tasks

1. Execute RR-24 and validate the result with research_result_check.
2. Search every deposited book chapter named in the 24 subtopic rows.
3. Create scoped number, fact, term and current candidate rows from opened sources.
4. Research exact formulae or no formula reasons for six stations.
5. Lock D2 representation differences and scene overrides for 24 subtopics.
6. Lock 36 asset specifications and Omni eligibility.
7. Close six current duties and four track question searches.
8. Build six station packets only when D3 is authorised.
9. Build master, hand and component assets and static twins.
10. Run station and display scoped checks.
11. Rework failures and retest from the first criterion.
12. Append one display return report.


## 7. Acceptance criteria

- `KUS-CH08-01`: RR-24 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows.
- `KUS-CH08-02`: 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned.
- `KUS-CH08-03`: Source exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built.
- `KUS-CH08-04`: Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit.
- `KUS-CH08-05`: Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded.
- Prelims model target total for this display: 36. Tier B plans: 6. Tier A plans: 4.
- Every sentence is 45 words or fewer, every station is 650 words or fewer, forbidden dash count is zero and register remains below 3.0 per 1000 at D3.
- SVG text renders at 11 px or larger at the controlled width. Raster typography remains zero.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-CH08 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-CH08 --mode design`.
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

1. Remove the e08-s1 anchor.
2. Lock one Display 08 representation without a distinct difference.
3. Place two visible data values under one number ID.
4. Expire one linked current row and retain a live current model.
5. Label one model question as PYQ_OFFICIAL.
6. Mark a product story DEV_DONE before its scoped rows close.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 opens sources and recalculates samples at E08-S1, E08-S3 and E08-S6 and inspects desktop, phone and print renders.
2. Reopen one book or official source at the cited page for each sampled station.
3. Recalculate one formula or data comparison per station.
4. Inspect the master plate, one component and the hand redraw at desktop, phone and print sizes.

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
| Unit | `SKU-CH08` |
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
