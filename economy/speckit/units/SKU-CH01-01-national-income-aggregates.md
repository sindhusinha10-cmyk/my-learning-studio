# SKU-CH01: Display 01: National Income Aggregates

**Unit class:** `CHAPTER`

**GSD phase:** Phase 2 D1; Phase 3 D2; Phase 4 or 5 D3 and D4

**Owner lane:** L1

**Dependencies:** SKU-CTRL-01; SKU-SRC-01; SKU-EXAM-01; SKU-RES-01; SKU-DATA-01; SKU-MATH-01; SKU-FACT-01; SKU-CURR-01

**Parallel safe with:** SKU-CH02; SKU-CH05; SKU-CH09; SKU-CH13; SKU-CH17; SKU-CH21; SKU-CH24

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Architecture 06 Amendment 03 moves the former Display 02 national income scope into this unit. Conceptual drafting may use [DATA: FY24-25 PENDING], but no value is accepted until the official National Accounts and Madhya Pradesh source packs are deposited under economy/reference/official/ and opened at exact table locators.

Deliver Display 01 as one independently testable SpecKit unit covering D1 evidence, D2 design lock, D3 source and asset build, and D4 audit. The unit does not authorise an accepted data claim before the scoped source lock is opened and recorded.


## 2. Scope and IDs

| Station | Subtopics | Data form | First evidence to find | Reader task | Seed master visual | Failure mode |
|---|---|---|---|---|---|---|
| `E01-S1` GDP and GVA by production, income and expenditure | `E01-S1.1` Production approach and value added<br>`E01-S1.2` Income approach components<br>`E01-S1.3` Expenditure approach components<br>`E01-S1.4` Taxes subsidies discrepancy and reconciliation | ACCOUNTING IDENTITY | Sector GVA, taxes less subsidies, income components and expenditure components | Reconcile production, income and expenditure totals and locate discrepancy | National accounts Sankey and component stacked bars | The three approaches are reconciled accounts, not three independent economies |
| `E01-S2` NDP, NNP and per capita income | `E01-S2.1` Depreciation and GDP to NDP<br>`E01-S2.2` Net factor income and NNP<br>`E01-S2.3` Market price and factor cost<br>`E01-S2.4` Population and per capita income | ACCOUNTING IDENTITY | GDP, consumption of fixed capital, net factor income from abroad and population | Build GDP to NDP, NNP and income per person step by step | Accounting waterfall | Income per person hides distribution and household size |
| `E01-S3` Nominal, real, base year and deflator | `E01-S3.1` Nominal values and current prices<br>`E01-S3.2` Real values and constant prices<br>`E01-S3.3` Base year and index construction<br>`E01-S3.4` Implicit deflator against CPI | TIME SERIES + METHOD | GDP at current prices, GDP at constant prices, base year and implicit deflator | Derive real growth and the deflator from nominal values | Indexed nominal and real lines with base change markers | GDP deflator and consumer inflation measure different baskets |
| `E01-S4` Formal, informal and unorganised measurement | `E01-S4.1` Formal and informal sector boundaries<br>`E01-S4.2` Unorganised enterprise estimation<br>`E01-S4.3` Household and own account production<br>`E01-S4.4` Benchmark extrapolation and survey frames | SURVEY METHOD | Unincorporated enterprise data, PLFS work status and national accounts benchmark sources | Compare enterprise coverage, job status and production estimation frames | Coverage frame diagram and composition bars | Informal sector, informal job and unorganised enterprise are not synonyms |
| `E01-S5` Advance, provisional and revised estimates | `E01-S5.1` Advance estimate method<br>`E01-S5.2` Provisional estimate update<br>`E01-S5.3` Revision sources and calendar<br>`E01-S5.4` Revision triangle and user caution | DATA VINTAGE | Advance, provisional and successive revised estimates for the same reference year | Build a revision triangle and calculate each revision | Vintage ladder and revision bars | Do not splice estimates from different vintages into one growth claim |
| `E01-S6` GSDP and district income in Madhya Pradesh | `E01-S6.1` MP GSDP compilation<br>`E01-S6.2` Sector and district allocation<br>`E01-S6.3` District per capita income<br>`E01-S6.4` Revision and boundary limitations | SPATIAL ACCOUNTING | MP GSDP, sector GVA, population and official district income where released | Calculate district income per person and compare sector composition | District choropleth with rank strip | District income may be modelled and district boundaries may change |

Controlling blueprint: `economy/blueprints/BLUEPRINT-V04-D01-NATIONAL-INCOME.md`
Amendment crosswalk: `economy/speckit/ARCHITECTURE-06-AMENDMENT-03-CROSSWALK-01.tsv`
Chapter source after D2 and sequencing approval: `economy/book/src/01-national-income-aggregates.html`
Research request: `RR-17`
Product stories: `US-CH01`, `US-E01-S1`, `US-E01-S2`, `US-E01-S3`, `US-E01-S4`, `US-E01-S5`, `US-E01-S6`


## 3. Inputs

- `economy/blueprints/BLUEPRINT-V04-D01-NATIONAL-INCOME.md`
- `economy/speckit/ARCHITECTURE-06-AMENDMENT-03-CROSSWALK-01.tsv`
- `economy/reference/official/README.md`
- `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv`
- `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv`
- `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`
- `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`

Scoped canonical ledgers: station, mathematics, fact coverage and claims, current coverage and evidence, number, question coverage and questions, Mains, visual density, representation, assets, Omni queue and terminology.


## 4. Outputs

- `economy/research/research-result/RR-17-ch01-d1-research.md`
- `economy/book/src/01-national-income-aggregates.html`
- scoped canonical ledger rows
- scoped built assets

The D1 result is an evidence return. It is not chapter copy. Reader files are generated later by SKU-BUILD-01.


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-CH01-01` | Kilo researcher | As Kilo, I can return RR-17 evidence for all 24 Display 01 subtopics with book searches and official evidence homes. D1 decides the teachable evidence before prose or visual form. | RR-17 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows. |
| `KUS-CH01-02` | Kilo designer | As Kilo, I can lock Display 01 explanations, formulae, facts, current duties, questions and representations from D1 evidence. D2 removes design invention from the build stage. | 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned. |
| `KUS-CH01-03` | UPSC and MPPSC candidate | As a candidate, I can study Display 01 as six complete stations with structured components and verified data. The chapter teaches through evidence, calculation and representation rather than long undifferentiated prose. | Canonical source economy/book/src/01-national-income-aggregates.html exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built. |
| `KUS-CH01-04` | UPSC and MPPSC candidate | As a candidate, I can use Display 01 current, Prelims and Mains bridges without confusing official and model material. Chapter study converts directly into examination practice. | Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit. |
| `KUS-CH01-05` | Kilo implementor | As Kilo, I can prove Display 01 through a scoped strict check, rework every failure and retest from the first criterion. The return is auditable as one display rather than a bulk claim. | Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded. |


## 6. Implementation tasks

1. Execute RR-17 and validate the result with research_result_check.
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

- `KUS-CH01-01`: RR-17 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows.
- `KUS-CH01-02`: 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned.
- `KUS-CH01-03`: Canonical source economy/book/src/01-national-income-aggregates.html exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built.
- `KUS-CH01-04`: Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit.
- `KUS-CH01-05`: Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded.
- Prelims model target total for this display: 36. Tier B plans: 6. Tier A plans: 4.
- Every sentence is 45 words or fewer, every station is 650 words or fewer, forbidden dash count is zero and register remains below 3.0 per 1000 at D3.
- SVG text renders at 11 px or larger at the controlled width. Raster typography remains zero.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-CH01 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-CH01 --mode design`.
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

1. Remove the e01-s1 anchor.
2. Build the display under a noncanonical filename while the canonical 01-national-income-aggregates.html file is absent.
3. Present 2011-12 as the current National Accounts base, or omit the 2022-23 current base and 2011-12 legacy bridge.
4. Cite NSO, MoSPI or the Madhya Pradesh Directorate without a release, table, page or paragraph locator.
5. Lock one Display 01 representation without a distinct difference.
6. Place two visible data values under one number ID.
7. Expire one linked current row and retain a live current model.
8. Label one model question as PYQ_OFFICIAL.
9. Mark a product story DEV_DONE before its scoped rows close.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 opens sources and recalculates samples at E01-S1, E01-S3 and E01-S6 and inspects desktop, phone and print renders.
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
| Unit | `SKU-CH01` |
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
