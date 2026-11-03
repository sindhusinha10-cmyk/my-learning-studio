# SKU-CH17: Display 17: Madhya Pradesh Macro Profile

**Unit class:** `CHAPTER`

**GSD phase:** Phase 2 D1; Phase 3 D2; Phase 4 or 5 D3 and D4

**Owner lane:** L5

**Dependencies:** SKU-CTRL-01; SKU-SRC-01; SKU-EXAM-01; SKU-RES-01; SKU-DATA-01; SKU-MATH-01; SKU-FACT-01; SKU-CURR-01; SKU-CH02

**Parallel safe with:** SKU-CH01; SKU-CH05; SKU-CH09; SKU-CH13; SKU-CH21; SKU-CH24

**Unit ledger:** `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`

**Unit story ledger:** `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`


## 1. Purpose

Deliver Display 17, Madhya Pradesh Macro Profile, as one independently testable SpecKit unit covering D1 evidence, D2 design lock, D3 source and asset build, and D4 audit. The unit does not authorise D3 before the source lock and the Display 02 calibration sequence in the controlling prompts.


## 2. Scope and IDs

| Station | Subtopics | Data form | First evidence to find | Reader task | Seed master visual | Failure mode |
|---|---|---|---|---|---|---|
| `E17-S1` GSDP and per capita income method | `E17-S1.1` MP GSDP estimation sources<br>`E17-S1.2` Current and constant price series<br>`E17-S1.3` Per capita GSDP calculation<br>`E17-S1.4` Base revision and comparability | STATE ACCOUNTING METHOD | MP GSDP at current and constant prices, sector GVA and population | Derive growth, income per person and price effect | State accounting waterfall | State and national estimates may use different data maturity |
| `E17-S2` Sector shares and structural change | `E17-S2.1` Primary sector share change<br>`E17-S2.2` Secondary sector share change<br>`E17-S2.3` Tertiary sector share change<br>`E17-S2.4` Output and employment structural gap | STATE STRUCTURAL TIME SERIES | MP sector GVA shares and sector employment shares | Compare output transition with worker transition | Paired stream charts | Sector share change can come from relative prices at current prices |
| `E17-S3` Growth phases and data revisions | `E17-S3.1` Growth phases and turning points<br>`E17-S3.2` Release and revision calendar<br>`E17-S3.3` Base and method breaks<br>`E17-S3.4` High frequency State indicators | STATE DATA VINTAGE | Successive MP GSDP releases, base revisions and growth phases | Build a State revision ladder and mark method breaks | Growth line with vintage bands | Growth phase labels must not be read across a base break |
| `E17-S4` Regional and district imbalance | `E17-S4.1` District income estimation<br>`E17-S4.2` Regional clusters and neighbours<br>`E17-S4.3` Convergence testing<br>`E17-S4.4` Infrastructure and social correlates | DISTRICT SPATIAL DATA | MP district income or proxy output, population and sector indicators | Test whether poorer districts grow faster and map clusters | District map and convergence scatter | District income proxies are weaker than State accounts |
| `E17-S5` Aatmanirbhar Madhya Pradesh and Viksit Madhya Pradesh | `E17-S5.1` Mission goals and target indicators<br>`E17-S5.2` Department outputs and milestones<br>`E17-S5.3` Investment and welfare claims<br>`E17-S5.4` Independent outcome verification | STATE TARGET SCENARIO | Mission targets, baseline indicators, project milestones and outcome series | Separate target, sanctioned work, output and outcome | Target gap dashboard | Mission branding is not measured performance |
| `E17-S6` State against India: where the average misleads | `E17-S6.1` MP against India income levels<br>`E17-S6.2` Sector composition effects<br>`E17-S6.3` Work and social indicator gaps<br>`E17-S6.4` Distribution behind State averages | BENCHMARK COMPARISON | MP and India income, sector, work and social indicators on matched definitions | Index MP against India at 100 and identify composition effects | Diverging benchmark bars | A State average can improve while district gaps widen |

Chapter plan: `economy/blueprints/chapters/17-mp-macro-profile-COVERAGE-PLAN.md`
Chapter source after D2 and sequencing approval: `economy/book/src/17-mp-macro-profile.html`
Research request: `RR-33`
Product stories: `US-CH17`, `US-E17-S1`, `US-E17-S2`, `US-E17-S3`, `US-E17-S4`, `US-E17-S5`, `US-E17-S6`


## 3. Inputs

- `economy/blueprints/chapters/17-mp-macro-profile-COVERAGE-PLAN.md`
- `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv`
- `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv`
- `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`
- `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`

Scoped canonical ledgers: station, mathematics, fact coverage and claims, current coverage and evidence, number, question coverage and questions, Mains, visual density, representation, assets, Omni queue and terminology.


## 4. Outputs

- `economy/research/research-result/RR-33-ch17-d1-research.md`
- `economy/book/src/17-mp-macro-profile.html`
- scoped canonical ledger rows
- scoped built assets

The D1 result is an evidence return. It is not chapter copy. Reader files are generated later by SKU-BUILD-01.


## 5. Kilo user stories

| Story | Persona | Story and benefit | Acceptance criteria |
|---|---|---|---|
| `KUS-CH17-01` | Kilo researcher | As Kilo, I can return RR-33 evidence for all 24 Display 17 subtopics with book searches and official evidence homes. D1 decides the teachable evidence before prose or visual form. | RR-33 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows. |
| `KUS-CH17-02` | Kilo designer | As Kilo, I can lock Display 17 explanations, formulae, facts, current duties, questions and representations from D1 evidence. D2 removes design invention from the build stage. | 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned. |
| `KUS-CH17-03` | UPSC and MPPSC candidate | As a candidate, I can study Display 17 as six complete stations with structured components and verified data. The chapter teaches through evidence, calculation and representation rather than long undifferentiated prose. | Source exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built. |
| `KUS-CH17-04` | UPSC and MPPSC candidate | As a candidate, I can use Display 17 current, Prelims and Mains bridges without confusing official and model material. Chapter study converts directly into examination practice. | Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit. |
| `KUS-CH17-05` | Kilo implementor | As Kilo, I can prove Display 17 through a scoped strict check, rework every failure and retest from the first criterion. The return is auditable as one display rather than a bulk claim. | Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded. |


## 6. Implementation tasks

1. Execute RR-33 and validate the result with research_result_check.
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

- `KUS-CH17-01`: RR-33 result validates; 24 subtopics have D1 evidence or an approved downgrade; book coverage is no longer BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED for searched rows.
- `KUS-CH17-02`: 24 representation rows are D2 locked with distinct differences; six mathematics rows and six fact duties are decision complete; scene overrides are reasoned.
- `KUS-CH17-03`: Source exists; six anchors resolve; each station is 650 words or fewer; all served numbers pass census; 24 representations and 36 assets are built.
- `KUS-CH17-04`: Six current duties close; question coverage carries 36 Prelims model targets; 6 Tier B and 4 Tier A plans resolve to the Mains unit.
- `KUS-CH17-05`: Scoped implementation check exits zero; product stories are DEV_DONE; regression has no structural failure; human source, calculation and visual proof are recorded.
- Prelims model target total for this display: 36. Tier B plans: 6. Tier A plans: 4.
- Every sentence is 45 words or fewer, every station is 650 words or fewer, forbidden dash count is zero and register remains below 3.0 per 1000 at D3.
- SVG text renders at 11 px or larger at the controlled width. Raster typography remains zero.
- Scoped positive command exits zero: `python3 economy/work/speckit_unit_check.py --unit SKU-CH17 --mode implementation && python3 economy/work/audit_economy.py --allow-incomplete`.

## 8. Test, rework and retest loop

1. Fetch `arena/861081c9-mp` and record the base commit.
2. Run the design check: `python3 economy/work/speckit_unit_check.py --unit SKU-CH17 --mode design`.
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

1. Remove the e17-s1 anchor.
2. Lock one Display 17 representation without a distinct difference.
3. Place two visible data values under one number ID.
4. Expire one linked current row and retain a live current model.
5. Label one model question as PYQ_OFFICIAL.
6. Mark a product story DEV_DONE before its scoped rows close.

Each fixture is run in a copied temporary tree. The scoped checker must exit non zero for the stated reason, and the clean completed unit must exit zero.

## 10. Human proof

1. Auditor 2 opens sources and recalculates samples at E17-S1, E17-S3 and E17-S6 and inspects desktop, phone and print renders.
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
| Unit | `SKU-CH17` |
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
