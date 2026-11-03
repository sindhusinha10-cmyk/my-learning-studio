# SKU-CH02: Display 02: Price Indices and Macro Stability

**Unit class:** `CHAPTER`

**GSD phase:** Phase 2 D1; Phase 3 D2; Phase 4 or 5 D3 and D4

**Owner lane:** L1

**Dependencies:** SKU-CTRL-01; SKU-SRC-01; SKU-EXAM-01; SKU-RES-01; SKU-DATA-01; SKU-MATH-01; SKU-FACT-01; SKU-CURR-01

**Parallel safe with:** SKU-CH01; SKU-CH05; SKU-CH09; SKU-CH13; SKU-CH17; SKU-CH21; SKU-CH24

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Architecture 06 Amendment 03 creates this unit as the price and volume measurement display. Its six stations cover CPI, WPI and PPI, IIP, inflation decomposition, flexible inflation targeting and transmission. Conceptual drafting may use [DATA: FY24-25 PENDING], but no value is accepted until the CPI, WPI, PPI, IIP and RBI policy packs are deposited under economy/reference/official/ and opened at exact release, table, page or legal locators. Current bases are CPI 2024 = 100 and IIP, WPI and PPI 2022-23; older bases appear only inside a dated legacy bridge.

Deliver Display 02, Price Indices and Macro Stability, as one independently testable SpecKit unit covering D1 evidence, D2 design lock, D3 source and asset build, and D4 audit. The unit does not authorise D3 before the source lock and the Display 02 calibration sequence in the controlling prompts.


## 2. Scope and IDs

| Station | Subtopics | Data form | First evidence to find | Reader task | Seed master visual | Failure mode |
|---|---|---|---|---|---|---|
| `E02-S1` Consumer Price Index basket and measurement | `E02-S1.1` CPI population and consumption basket<br>`E02-S1.2` Item specification and price collection<br>`E02-S1.3` Weights, base 2024 and linking<br>`E02-S1.4` Headline inflation and household heterogeneity | INDEX METHOD | NSO CPI item basket, consumption weights, price quotations, index levels and base 2024 method tables | Calculate a weighted CPI and translate index movement into year on year and month on month inflation | CPI basket construction SVG with item weights and price relatives | An index level is not a rupee price level, and the average basket is not every household experience |
| `E02-S2` Wholesale Price Index, Producer Price Index and pipeline pressure | `E02-S2.1` Wholesale transaction prices and WPI scope<br>`E02-S2.2` Producer output prices and PPI scope<br>`E02-S2.3` Pipeline transmission from inputs to retail<br>`E02-S2.4` WPI PPI CPI and deflator comparison | INDEX METHOD | DPIIT WPI and PPI commodity or service scope, weights, price quotations and base 2022-23 method tables | Compare wholesale and producer pressure with retail pass through and locate where the transmission chain breaks | Pipeline pressure SVG from farm and mine through factory, wholesale trade and retail sale | WPI does not cover services, PPI is not a retail index and pipeline pressure need not pass through fully |
| `E02-S3` Index of Industrial Production and industrial volume | `E02-S3.1` Production relatives and the volume concept<br>`E02-S3.2` Mining manufacturing and electricity sectors<br>`E02-S3.3` Use based classification<br>`E02-S3.4` Base 2022-23 revisions and base effects | INDEX METHOD | NSO IIP production quantities, item weights, sector and use based indices, quick estimates and revision tables on base 2022-23 | Calculate a weighted production relative and decompose IIP growth into sector contributions | IIP volume construction SVG with production relatives, weights and sector contribution bars | IIP is a production volume index, not sales value, employment, capacity use or whole economy output |
| `E02-S4` Headline, food, fuel and core inflation | `E02-S4.1` Headline decomposition and contribution<br>`E02-S4.2` Food and fuel volatility<br>`E02-S4.3` Core definitions and persistence<br>`E02-S4.4` Breadth diffusion and second round effects | TIME SERIES + METHOD | NSO CPI component indices, weights, inflation rates, contribution tables and item distribution evidence; RBI analysis where official | Decompose headline inflation into component contributions and judge persistence against a one off shock | Inflation contribution waterfall with a breadth heat strip | Core inflation is an analytical exclusion, not the household cost of living; falling inflation does not mean falling prices |
| `E02-S5` Flexible inflation targeting and the Monetary Policy Committee | `E02-S5.1` Legal target and tolerance band<br>`E02-S5.2` MPC composition vote and resolution<br>`E02-S5.3` Forecasts accountability and failure test<br>`E02-S5.4` Flexible horizon and supply shocks | LEGAL TARGETS + OUTCOMES | RBI Act provisions, Government target notifications, MPC resolutions, minutes, votes, forecasts and accountability reports | Apply the target band and failure test to a dated CPI path and read an MPC resolution and vote | Inflation target band timeline with an MPC decision room plate | The tolerance band is not a new target, and one monthly breach is not by itself the statutory failure test |
| `E02-S6` Monetary and fiscal transmission | `E02-S6.1` Interest rate and credit channels<br>`E02-S6.2` Exchange rate asset price and expectations channels<br>`E02-S6.3` Fiscal spending tax transfer and debt channels<br>`E02-S6.4` Policy coordination and a Madhya Pradesh supply shock case | MODEL + EVENT DATA | RBI policy rates, money and bond market rates, bank lending and deposit rates, credit, exchange rate, Budget and State fiscal data for one dated episode | Trace one monetary and one fiscal impulse through dated channels, lags and break points to output and prices | Transmission chain SVG with channel valves, lag markers and break points | A repo change does not set every loan rate, and fiscal expansion has no fixed effect independent of financing and supply capacity |

Controlling blueprint: `economy/blueprints/BLUEPRINT-V04-D02-PRICE-INDICES.md`
Amendment crosswalk: `economy/speckit/ARCHITECTURE-06-AMENDMENT-03-CROSSWALK-01.tsv`
Chapter source after D2 and sequencing approval: `economy/book/src/02-price-indices-and-macro-stability.html`
Research request: `RR-18`
Product stories: `US-CH02`, `US-E02-S1`, `US-E02-S2`, `US-E02-S3`, `US-E02-S4`, `US-E02-S5`, `US-E02-S6`


## 3. Inputs

- `economy/blueprints/BLUEPRINT-V04-D02-PRICE-INDICES.md`
- `economy/speckit/ARCHITECTURE-06-AMENDMENT-03-CROSSWALK-01.tsv`
- `economy/reference/official/README.md`
- `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv`
- `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv`
- `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`
- `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`

Scoped canonical ledgers: station, mathematics, fact coverage and claims, current coverage and evidence, number, question coverage and questions, Mains, visual density, representation, assets, Omni queue and terminology.


## 4. Outputs

- `economy/research/research-result/RR-18-ch02-d1-research.md`
- `economy/book/src/02-price-indices-and-macro-stability.html`
- scoped canonical ledger rows
- scoped built assets

The D1 result is an evidence return. It is not chapter copy. Reader files are generated later by SKU-BUILD-01.


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-CH02-01` | Kilo researcher | As Kilo, I can return RR-18 evidence for all 24 Display 02 subtopics with book searches and official evidence homes. D1 decides the teachable evidence before prose or visual form. | RR-18 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows. |
| `KUS-CH02-02` | Kilo designer | As Kilo, I can lock Display 02 explanations, formulae, facts, current duties, questions and representations from D1 evidence. D2 removes design invention from the build stage. | 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned. |
| `KUS-CH02-03` | UPSC and MPPSC candidate | As a candidate, I can study Display 02 as six complete stations with structured components and verified data. The chapter teaches through evidence, calculation and representation rather than long undifferentiated prose. | Canonical source economy/book/src/02-price-indices-and-macro-stability.html exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built. |
| `KUS-CH02-04` | UPSC and MPPSC candidate | As a candidate, I can use Display 02 current, Prelims and Mains bridges without confusing official and model material. Chapter study converts directly into examination practice. | Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit. |
| `KUS-CH02-05` | Kilo implementor | As Kilo, I can prove Display 02 through a scoped strict check, rework every failure and retest from the first criterion. The return is auditable as one display rather than a bulk claim. | Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded. |


## 6. Implementation tasks

1. Execute RR-18 and validate the result with research_result_check.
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

- `KUS-CH02-01`: RR-18 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows.
- `KUS-CH02-02`: 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned.
- `KUS-CH02-03`: Canonical source economy/book/src/02-price-indices-and-macro-stability.html exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built.
- `KUS-CH02-04`: Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit.
- `KUS-CH02-05`: Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded.
- Prelims model target total for this display: 36. Tier B plans: 6. Tier A plans: 4.
- Every sentence is 45 words or fewer, every station is 650 words or fewer, forbidden dash count is zero and register remains below 3.0 per 1000 at D3.
- SVG text renders at 11 px or larger at the controlled width. Raster typography remains zero.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode design`.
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

1. Remove the e02-s1 anchor.
2. Build the display under a noncanonical filename while the canonical 02-price-indices-and-macro-stability.html file is absent.
3. Present CPI 2012 or IIP, WPI or PPI 2011-12 as current, or omit the corrected current base and legacy bridge.
4. Cite NSO, DPIIT or RBI without a release, table, page, resolution or legal locator.
5. Lock one Display 02 representation without a distinct difference.
6. Place two visible data values under one number ID.
7. Expire one linked current row and retain a live current model.
8. Label one model question as PYQ_OFFICIAL.
9. Mark a product story DEV_DONE before its scoped rows close.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 opens sources and recalculates samples at E02-S1, E02-S3 and E02-S6 and inspects desktop, phone and print renders.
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
| Unit | `SKU-CH02` |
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
