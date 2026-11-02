# Volume 4 Economy: Whole Book Architecture and Chapter Coverage System 04

**Branch:** `arena/861081c9-mp`

**Purpose:** This is the governing hierarchy for Volume 4. It separates whole book architecture, chapter coverage, topic data planning and subtopic explanation.

## 1. Book inventory finding

No economics book is reachable for review on the audited branch.

| Search | Result |
|---|---:|
| Remote branch heads checked | 8 |
| Commits scanned for `economy/resource/` | 668 |
| Economics resource files found | 0 |
| PDFs on the current branch | 40 |
| Economics PDFs among them | 0 |
| Resource manifest rows deposited | 0 of 14 |

The 40 PDFs are Polity resources. Therefore this architecture does not claim a chapter mapping from Ramesh Singh, Sanjiv Verma or any other economics book. Book specific mapping starts only after the files are deposited and hashed.

## 2. Governing hierarchy

| Layer | Canonical artefact | Count | Decision made there |
|---|---|---:|---|
| L0 Source corpus | `RESOURCE-MANIFEST-01.tsv` and `BOOK-TOC-COVERAGE-LEDGER-01.tsv` | 14 expected books | Which books exist, their editions and their internal chapters |
| L1 Book architecture | `ARCHITECTURE-MAP-01.html` | 7 modules, 26 chapters, 156 topics | What the finished volume must cover |
| L2 Topic data planning | `TOPIC-DATA-EXPLANATION-MATRIX-01.tsv` | 156 | What evidence and reader task drive each topic |
| L3 Subtopic blueprint | `SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv` | 624 provisional subtopics | Which atoms must be found in books and official evidence |
| L4 Chapter coverage | `economy/blueprints/chapters/` | 26 plans | How one chapter closes its six topics and 24 subtopics |
| L5 Current and data registers | Architecture 05, `CURRENT-COVERAGE-MATRIX-01.tsv` and `CURRENT-EVIDENCE-LEDGER-01.tsv` | 156 station duties and dated evidence rows | Which current evidence may enter which station |
| L6 Production | `economy/book/src/` after D2 and `VISUAL-DENSITY-LEDGER-01.tsv` | 26 teaching files and 156 visual rows | How approved evidence becomes HTML, SVG and served images |
| L7 Examination and revision | Architecture 05, question ledgers, Mains answer ledger, Displays 27 and 28 plus B.1 to B.4 | 624 coverage rows, 936 Prelims model targets and 260 Mains slots | How learning becomes PYQs, model questions, handwritten Mains answers and revision use |

## 2A. Module logic and dependencies

| Module | Displays | Central system | Main evidence forms | Must be ready before |
|---|---:|---|---|---|
| M1 Foundations and Measurement | 01 to 04 | Choice, national accounting, growth and human outcomes | Models, accounts, distributions, surveys | MP macro and statistics use Display 02 and 04 methods |
| M2 State, Money and Finance | 05 to 08 | Budget, debt, central banking and finance | Fiscal accounts, policy time series, balance sheets | MP public finance and banking current |
| M3 Farm, Food and Rural Transformation | 09 to 12 | Land and water to inputs, markets, food and livelihoods | Spatial production, prices, stock flows, programme funnels | MP agriculture and food |
| M4 Production, Infrastructure and the World | 13 to 16 | Firms, networks, services and external payments | Enterprise data, network capacity, service flows, trade accounts | MP industry, corridors and services |
| M5 MP Structure and Sectors | 17 to 20 | State accounts, farm, industry and natural resources | State accounts, district spatial data, sector balances | MP people and public finance decisions |
| M6 MP People, Places and Public Finance | 21 to 23 | Capability, place based livelihoods and State fiscal capacity | Cohort, service, migration and State Budget data | District policy synthesis |
| M7 Evidence, Schemes and Current Economy | 24 to 26 | Statistical method, scheme anatomy and dated updating | Method audits, scheme registers, release calendars | Examination and generated revision outputs |

## 3. How all deposited economics books will be used

Every deposited book passes the same five steps. No book is copied as chapter prose.

1. **Bibliographic lock:** file hash, title, author, edition, year, pages and OCR state.
2. **Table of contents extraction:** one ledger row for every internal book chapter and major heading group.
3. **Subtopic mapping:** map each book chapter to our display, station and subtopic IDs using the 624 search terms.
4. **Coverage grading:** mark primary explanation, secondary cross check, data table source, MP source, question source or absent.
5. **Conflict settlement:** textbook statements support concepts. Official sources settle current data, law, scheme status and Budget values.

A book may be strong for concepts and weak for MP data. Another may be useful for structure but dated for values. The ledger records that distinction instead of treating all books as equal authority.

## 4. Chapter coverage index

| Display | Chapter | Coverage plan | Subtopics |
|---:|---|---|---:|
| 01 | Economic Reasoning | `economy/blueprints/chapters/01-economic-reasoning-COVERAGE-PLAN.md` | 24 |
| 02 | National Income and the Statistical State | `economy/blueprints/chapters/02-national-income-COVERAGE-PLAN.md` | 24 |
| 03 | Growth, Planning and Structural Change | `economy/blueprints/chapters/03-growth-planning-structural-change-COVERAGE-PLAN.md` | 24 |
| 04 | Poverty, Work and Human Development | `economy/blueprints/chapters/04-poverty-work-human-development-COVERAGE-PLAN.md` | 24 |
| 05 | Budget, Tax and Public Expenditure | `economy/blueprints/chapters/05-budget-tax-expenditure-COVERAGE-PLAN.md` | 24 |
| 06 | Deficits, Debt and Fiscal Federalism | `economy/blueprints/chapters/06-deficits-debt-fiscal-federalism-COVERAGE-PLAN.md` | 24 |
| 07 | Money, Inflation and the RBI | `economy/blueprints/chapters/07-money-inflation-rbi-COVERAGE-PLAN.md` | 24 |
| 08 | Banking, Markets and Financial Inclusion | `economy/blueprints/chapters/08-banking-markets-inclusion-COVERAGE-PLAN.md` | 24 |
| 09 | Land, Agriculture and Climate | `economy/blueprints/chapters/09-land-agriculture-climate-COVERAGE-PLAN.md` | 24 |
| 10 | Farm Inputs, Institutions and Innovation | `economy/blueprints/chapters/10-agri-inputs-institutions-innovation-COVERAGE-PLAN.md` | 24 |
| 11 | Agricultural Markets and Value Chains | `economy/blueprints/chapters/11-agri-markets-value-chains-COVERAGE-PLAN.md` | 24 |
| 12 | Food Security and Allied Livelihoods | `economy/blueprints/chapters/12-food-security-allied-livelihoods-COVERAGE-PLAN.md` | 24 |
| 13 | Industry, MSMEs and Jobs | `economy/blueprints/chapters/13-industry-msme-jobs-COVERAGE-PLAN.md` | 24 |
| 14 | Infrastructure, Energy and Logistics | `economy/blueprints/chapters/14-infrastructure-energy-logistics-COVERAGE-PLAN.md` | 24 |
| 15 | Services, Digital Work and Tourism | `economy/blueprints/chapters/15-services-digital-tourism-COVERAGE-PLAN.md` | 24 |
| 16 | External Sector and the Global Order | `economy/blueprints/chapters/16-external-sector-global-order-COVERAGE-PLAN.md` | 24 |
| 17 | Madhya Pradesh Macro Profile | `economy/blueprints/chapters/17-mp-macro-profile-COVERAGE-PLAN.md` | 24 |
| 18 | Madhya Pradesh Agriculture, Water and Food | `economy/blueprints/chapters/18-mp-agriculture-water-food-COVERAGE-PLAN.md` | 24 |
| 19 | Madhya Pradesh Industry, MSMEs and Investment | `economy/blueprints/chapters/19-mp-industry-msme-investment-COVERAGE-PLAN.md` | 24 |
| 20 | Madhya Pradesh Natural Resources | `economy/blueprints/chapters/20-mp-natural-resources-COVERAGE-PLAN.md` | 24 |
| 21 | Madhya Pradesh Human Development and Skills | `economy/blueprints/chapters/21-mp-human-development-skills-COVERAGE-PLAN.md` | 24 |
| 22 | Madhya Pradesh Rural, Urban and Tribal Economies | `economy/blueprints/chapters/22-mp-rural-urban-tribal-economies-COVERAGE-PLAN.md` | 24 |
| 23 | Madhya Pradesh Public Finance and Administration | `economy/blueprints/chapters/23-mp-public-finance-administration-COVERAGE-PLAN.md` | 24 |
| 24 | Statistics and Evidence | `economy/blueprints/chapters/24-statistics-evidence-COVERAGE-PLAN.md` | 24 |
| 25 | Schemes and Delivery Systems | `economy/blueprints/chapters/25-schemes-delivery-systems-COVERAGE-PLAN.md` | 24 |
| 26 | Budgets, Surveys and the Current Economy | `economy/blueprints/chapters/26-budgets-surveys-current-economy-COVERAGE-PLAN.md` | 24 |

## 5. Chapter plan anatomy

Every chapter plan contains a six topic data spine, 24 subtopics, the evidence that must establish each subtopic, a visual component for each subtopic, MP and current rules, and an acceptance checklist.

A chapter cannot close by station headings alone. It closes only when all 24 subtopics have an evidence object or approved downgrade, all six reader tasks have been recalculated, and every deposited book has been searched for coverage or a recorded gap.

Architecture 05 adds the examination and current closure for every chapter: six current coverage rows, official PYQ searches across four service and stage tracks, 36 Prelims model blueprints, six Tier B Mains blueprints and four Tier A handwritten slots with question, data and diagram plans.

## 6. SVG, chart and infographic families

| Family | Use when | Volume 4 examples |
|---|---|---|
| Accounting waterfall | A total changes through additions and deductions | GDP to NNP; deficits; fiscal space |
| Sankey flow | Money, goods or energy move between sectors | Circular flow; GST; transfers; power |
| T account and balance sheet | Assets and liabilities must balance | Bank credit creation; monetary aggregates |
| Indexed time line | Series need common scale comparison | Nominal and real GDP; repo and lending rates |
| Growth bars with break markers | Rates change across regimes or methods | Sector growth; tax buoyancy; IIP |
| Revision triangle | Estimates for one period change by release | GDP and GSDP vintages |
| Contribution stack | Components add to a total change | Inflation; expenditure; trade |
| Histogram and box plot | Spread matters more than the mean | Poverty; wages; farm income |
| Lorenz builder | Cumulative shares define inequality | Gini construction |
| Scatter and bubble chart | Two measures may move together or diverge | Growth and jobs; income and outcomes |
| Choropleth plus rank strip | Districts or States carry the fact | MP income; crops; credit; services |
| Network map | Nodes and corridors matter | Logistics; mandis; tourism circuits |
| Route or journey map | A good, benefit or consignment travels | Grain; exports; DBT; tourism |
| Value chain waterfall | Price or value changes by stage | Farm to retail; ODOP; GI products |
| Process swimlane | Several offices act in sequence | Budget; GST Council; procurement |
| Room cutaway | A decision happens in an identifiable institution | MPC; Budget room; bank; mandi; ration shop |
| Decision tree | Classification decides inclusion or status | Labour status; targeting; market failure |
| Delivery funnel | Eligible people or funds shrink through stages | Schemes; inclusion; education; health |
| Stock and flow inventory | A stock rises and falls through inflows and outflows | Food stocks; public debt; water storage |
| Curve laboratory | A model relation must be separated from data | Demand; Phillips; Laffer; PPF |
| Observed scatter over model | Data test a theory | Price observations; inflation and slack |
| Event timeline over series | Decisions occur inside a trend | 1991; FRBM; MPC; current releases |
| Before and after slope | Same unit and measure change after an event | Reform; project; scheme redesign |
| Heatmap matrix | Many districts, crops, sectors or risks need pattern scanning | Climate risk; district indicators; skills |
| Target gap fan | A future target needs a required path | Viksit goals; debt paths; State missions |
| Dashboard with denominators | Several unlike indicators need guarded reading | MP macro; banking current; external risk |
| Layered geospatial stack | Satellite, ground and administrative layers combine | Remote sensing; crop estimation; corridors |
| Comic storyboard | A real process or event has actors and sequence | Loan; claim; harvest; benefit delivery |
| Text free photographic evidence plate | Place, asset or work conditions are themselves evidence | Infrastructure; haat; factory; tourism site |
| Hand redraw mini diagram | A Mains answer needs a fast pen version | One per major station after the master visual passes |

## 7. Visual selection law

The chart follows the data form. A map needs a denominator and rank strip. A model curve needs assumptions. A data chart needs raw values and vintage. A process SVG needs actor, document and control points. A photograph proves place or condition, not a number.

Raster images carry zero typography. SVG text carries panel numbers, terms, dates, values and conclusions. Phone views restack panels instead of shrinking words below the 11 px rendered floor.

Visual acceptance is measured on the built reader surface through `VISUAL-DENSITY-LEDGER-01.tsv`. Every station requires one master explanatory plate, four visible subtopic components, one data twin and one hand redraw version. An unused asset or source token is not a served image.

## 8. Current research architecture

India structural, India current, banking awareness, MP economy, data watch and schemes watch stay in separate ledger streams. A current item enters a chapter only when it updates the same variable, rule, stock, flow or outcome already specified for a subtopic.

Banking awareness and MP economy remain separate generated revision briefs. They are views of verified ledger rows, not separately authored news summaries.

The structural window runs from 2020 to 2024. The detailed current window runs from 2024 to the freeze date. Each station has one row in `CURRENT-COVERAGE-MATRIX-01.tsv`, and each accepted update requires a row in `CURRENT-EVIDENCE-LEDGER-01.tsv`.

## 9. Examination architecture

`EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md` governs previous year questions, model questions, Display 27 and Display 28.

Only a deposited and opened official paper can create a `PYQ_OFFICIAL` row. Model and current model questions remain visibly labelled. The authored bank floor is 936 Prelims model targets. The Mains floor is 156 Tier B blueprints, 104 Tier A handwritten answers and 624 subtopic value additions.

A Tier A handwritten answer requires a genuine ink layer, hand drawn visual devices, a complete typed transcript and a separate examiner detail layer. A handwriting font alone remains a mockup.

## 10. Production sequence

1. Deposit and map all economics books, official examination papers, syllabi and notifications.
2. Extract and classify official questions while D1 data discovery proceeds by module.
3. Lock D2 explanation, visual density, current route and examination bridge station by station.
4. Close the 24 subtopic, question, current and visual rows for that chapter.
5. Draft, audit and report one chapter at a time.
6. Generate Display 27, the Mains Answer Lab and back matter only from verified registers.
7. Produce Tier A handwritten answers after their questions, scripts, data and pen diagrams pass audit.

At present, economics books deposited equal zero, official question rows equal zero, verified current rows equal zero, D1 returns equal zero, D2 locks equal zero and chapter drafts equal zero. The architecture is ready for source lock, not a completion claim.
