# Volume 4 Economy: Data First Explanation Blueprint 03

**Status:** This blueprint supersedes `CHAPTER-STORY-VISUAL-BLUEPRINT-02.md` and `TOPIC-RESEARCH-PROMPTS-01.tsv`.

**Reason for replacement:** Blueprint 02 applied one story frame across all topics. That was the wrong planning order. Economics topics do not all contain the same kind of evidence.

**Canonical station detail:** `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv`

## 1. Correct planning order

```text
TOPIC QUESTION
  -> DATA AND EVIDENCE INVENTORY
  -> DATA FORM
  -> READER CALCULATION OR COMPARISON
  -> EXPLANATION SEQUENCE
  -> GRAPH OR SVG
  -> STORY ONLY IF THE EVIDENCE HAS ACTORS AND SEQUENCE
  -> CURRENT UPDATE AND EXAM USE
```

The topic decides the treatment. A distribution is taught by building the distribution. An account is taught by reconciling the account. A legal institution is taught by mandate and process. A market is taught with price and quantity together.

## 2. Five gates before drafting

| Gate | Work | Output |
|---|---|---|
| D0 Topic question | State what the reader must be able to calculate, compare, trace or judge | One measurable learning task |
| D1 Data discovery | Find candidate official tables, legal texts, administrative records, surveys, maps or cases | Evidence inventory with metadata and sample values |
| D2 Explanation lock | Choose graph, SVG and narrative only after seeing the data form | Approved station plan |
| D3 Draft and visual build | Write around the evidence objects and reader task | Station HTML and data twin |
| D4 Audit | Recalculate, inspect source and rendered visual, test current placement | Accepted or patch required |

No topic receives a default actual data graph. No topic receives a default comic.

## 3. Data forms and the explanation they demand

| Data form | Explanation begins with | Preferred visual | Story rule |
|---|---|---|---|
| Model or constructed example | Variables, assumptions and a worked calculation | PPF, curve or decision table | Micro scenario only |
| Accounting identity | Stocks, flows and the balancing identity | Waterfall, ledger or Sankey | Process trace, not a character comic by default |
| Time series | Longest consistent series and method breaks | Indexed line, growth bars or revision chart | Event labels only |
| Distribution | Full spread before the average | Histogram, Lorenz curve, box plot or percentile bars | Household cases may illustrate points in the distribution |
| Cross section | Units on the same definition and denominator | Ranked bars or scatter | No story unless one unit is a verified case |
| Spatial data | Map, missing areas and boundary changes | Choropleth plus rank strip | Place case after the map |
| Price and quantity | Price, quantity, quality and date together | Dual panel, price band or spread waterfall | Market journey if the lot can be traced |
| Process or administrative flow | Actor, document, eligibility and transaction records | Swimlane, funnel or failure tree | Process story is appropriate |
| Legal or institutional text | Mandate, authority, duty and remedy | Mandate matrix or room process | Case only to test the text |
| Event | Pre event trend and dated decisions | Event timeline over data | Event narrative is appropriate |
| Survey method | Universe, frame, sample and denominator | Frame diagram or decision tree | Method case, not entertainment |
| Value chain | One physical unit across stages | Chain map and margin waterfall | Journey narrative is appropriate |
| Target or scenario | Baseline, target date and required path | Gap chart or scenario fan | No story until outcomes exist |
| Composite index | Components and weights before the rank | Component bars and sensitivity view | Case only for one component |

## 4. Narrative decision across 156 topics

Narrative is now a selected device, not the chapter skeleton.

| Narrative device | Topics | Meaning |
|---|---:|---|
| CASE_NARRATIVE | 55 | Use one verified case after the main evidence form is clear. |
| NO_STORY | 45 | Teach through data, model, account, comparison or method. |
| PROCESS_STORY | 18 | Follow a document, payment, good or application through real stages. |
| EVENT_NARRATIVE | 15 | Explain dated decisions against a pre event trend. |
| DECISION_LAB | 9 | Give the reader a bounded choice with numbers and constraints. |
| METHOD_CASE | 8 | Use one measurement problem to expose the method. |
| MICRO_SCENARIO | 5 | Use a tiny labelled example to make variables visible. |
| HOUSEHOLD_CASES | 1 | Use a small set of distribution points, clearly tied to survey groups. |

A comic is justified only inside process, event, value chain and some case treatments. It is not justified for a Lorenz curve construction, a debt identity, a revision triangle or a district distribution merely to make the page lively.

## 5. Six examples showing different planning logic

| Topic | Data first decision | Explanation consequence |
|---|---|---|
| E02-S5 Advance, provisional and revised estimates | The evidence is a revision triangle for one reference year | Build the vintage ladder and calculate revisions. No farmer or household comic is needed. |
| E04-S2 Lorenz curve and Gini coefficient | The evidence is cumulative population and consumption or income shares | Sort, cumulate and calculate area. The graph is the explanation. |
| E08-S1 Bank types and credit creation | The evidence is a balance sheet | Use T accounts for deposit, reserve, loan and repayment. A bank officer may label entries but cannot replace the accounts. |
| E11-S1 MSP and procurement | The evidence is cost, MSP, modal price, arrivals and procured quantity | Compare price bands and policy routes with quantity visible. |
| E17-S4 Regional and district imbalance | The evidence is spatial and comparative | Map districts and test convergence. A State average story would hide the topic. |
| E24-S6 Graph faults | The evidence is one table drawn several ways | Let the reader repair truncated axes and wrong denominators. The wrong chart is the teaching object. |

## 6. What the researcher must do now

The researcher receives one station row from the matrix. The first return is not prose and not a story script.

The return must contain:

1. at least two candidate evidence objects;
2. publisher, date, period, geography, unit and denominator;
3. frequency, release status and exact locator;
4. five sample observations for numerical evidence;
5. definition breaks and missing values;
6. the proposed reader calculation on real values;
7. one graph or SVG that the actual data form can support;
8. a downgrade plan if the preferred data do not exist;
9. current evidence tagged by stream;
10. unresolved and conflicting items marked UNVERIFIED.

Auditor 2 locks the explanation at D2. Kilo Code drafts only after D2.

## 7. Current research remains separate, but follows the topic data

Banking awareness is mainly dated policy, rate, inflation, credit and regulator data. MP current research is mainly State accounts, district, crop, project and service data. India current research enters only when the release matches the station variable and definition.

A headline is never enough. A current item must either update a series, change a rule, create a dated event or alter an outcome in the station evidence table.

## 8. Chapter and topic matrix

The tables below name the first evidence and the treatment for every topic. The TSV contains the full reader task, explanation sequence, MP rule, current route, caveat and copyable researcher prompt.

### Display 01

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E01-S1` Scarcity, choice and opportunity cost | MODEL | Fixed income, two goods, prices and production possibility coordinates | PPF and budget line with slope callouts | MICRO_SCENARIO |
| `E01-S2` Demand, supply and elasticity | MODEL + PRICE DATA | Price and quantity observations for one food item, with model demand and supply schedules | Two panel model curves beside observed price quantity points | MICRO_SCENARIO |
| `E01-S3` Market failure, public goods and externalities | MODEL + CLASSIFICATION | Private cost, external cost, rivalry and excludability attributes for selected goods | Externality wedge and two by two goods matrix | CASE_NARRATIVE |
| `E01-S4` The circular flow: households, firms, state and world | ACCOUNTING FLOW | Household, firm, government and foreign receipts, spending, savings, taxes and transfers | Circular flow Sankey with stock and flow labels | PROCESS_STORY |
| `E01-S5` Features of the Indian economy | STRUCTURAL CROSS SECTION | Sector GVA, sector employment, income per person, informality and demographic indicators | Small multiple dashboard for matched indicators | NO_STORY |
| `E01-S6` Growth against development and capability | COMPOSITE + DISTRIBUTION | Income per person with health, schooling, nutrition and multidimensional deprivation components | Income against outcomes scatter and component bars | CASE_NARRATIVE |

### Display 02

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E02-S1` GDP and GVA by production, income and expenditure | ACCOUNTING IDENTITY | Sector GVA, taxes less subsidies, income components and expenditure components | National accounts Sankey and component stacked bars | PROCESS_STORY |
| `E02-S2` NDP, NNP and per capita income | ACCOUNTING IDENTITY | GDP, consumption of fixed capital, net factor income from abroad and population | Accounting waterfall | NO_STORY |
| `E02-S3` Nominal, real, base year and deflator | TIME SERIES + METHOD | GDP at current prices, GDP at constant prices, base year and implicit deflator | Indexed nominal and real lines with base change markers | NO_STORY |
| `E02-S4` Formal, informal and unorganised measurement | SURVEY METHOD | Unincorporated enterprise data, PLFS work status and national accounts benchmark sources | Coverage frame diagram and composition bars | METHOD_CASE |
| `E02-S5` Advance, provisional and revised estimates | DATA VINTAGE | Advance, provisional and successive revised estimates for the same reference year | Vintage ladder and revision bars | NO_STORY |
| `E02-S6` GSDP and district income in Madhya Pradesh | SPATIAL ACCOUNTING | MP GSDP, sector GVA, population and official district income where released | District choropleth with rank strip | NO_STORY |

### Display 03

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E03-S1` Growth accounting and capital formation | ACCOUNTING + TIME SERIES | Savings, gross capital formation, capital stock proxies and incremental capital output ratio | Savings and investment lines with growth accounting bars | NO_STORY |
| `E03-S2` Planning Commission to NITI Aayog | INSTITUTIONAL HISTORY | Planning Commission and NITI Aayog mandates, composition, plan documents and resource transfer role | Institution timeline and mandate matrix | EVENT_NARRATIVE |
| `E03-S3` Agriculture, industry and service transition | LONG TIME SERIES | Sector GVA shares and sector employment shares over long periods | Paired stream charts for output and work | NO_STORY |
| `E03-S4` 1991 as an institutional turning point | EVENT + MACRO DATA | Foreign exchange reserves, import cover, exchange rate, fiscal position and dated reform measures | Event timeline over reserve and exchange rate charts | EVENT_NARRATIVE |
| `E03-S5` Regional imbalance and job poor growth | SPATIAL + LABOUR DATA | State income per person, output growth, employment growth and employment elasticity | State map and growth against jobs scatter | NO_STORY |
| `E03-S6` Viksit Bharat 2047 and Viksit Madhya Pradesh | TARGET SCENARIO | 2047 stated goals, baseline income, sector, social and State indicators | Target gap dashboard and scenario fan | NO_STORY |

### Display 04

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E04-S1` Poverty lines, poverty gap and multidimensional poverty | DISTRIBUTION | Household consumption distribution, poverty line, poverty gap and MPI deprivation indicators | Consumption distribution and MPI component bars | HOUSEHOLD_CASES |
| `E04-S2` Lorenz curve and Gini coefficient | DISTRIBUTION MODEL | Cumulative population shares and cumulative income or consumption shares | Phase by phase Lorenz builder | NO_STORY |
| `E04-S3` Labour force, unemployment and underemployment | SURVEY CLASSIFICATION | PLFS labour force, workforce, unemployment, usual status and current weekly status | Status decision tree and denominator bars | MICRO_SCENARIO |
| `E04-S4` Women work, migration and informal livelihoods | DISTRIBUTION + FLOW | Women LFPR, work status, earnings, time use and migration streams | Group bars and origin destination flow map | CASE_NARRATIVE |
| `E04-S5` Demography, health, education and nutrition | SOCIAL CROSS SECTION | Fertility, mortality, immunisation, schooling, learning and nutrition indicators | Small multiples with indicator definitions | NO_STORY |
| `E04-S6` Madhya Pradesh human development disparities | SPATIAL SOCIAL DATA | MP district MPI, health, education, nutrition and work indicators | District maps with indicator rank strips | NO_STORY |

### Display 05

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E05-S1` Budget anatomy and constitutional route | CONSTITUTIONAL PROCESS | Budget documents, Demands for Grants, Appropriation and Finance Bill stages | Swimlane process and document map | PROCESS_STORY |
| `E05-S2` Direct tax, indirect tax and tax buoyancy | FISCAL TIME SERIES | Direct tax, indirect tax, total receipts and nominal GDP | Indexed lines and annual growth scatter | NO_STORY |
| `E05-S3` GST design, Council and State compensation history | PROCESS + FISCAL DATA | GST rates, input tax credit, Council decisions, collections and compensation transfers | GST chain flow and compensation timeline | PROCESS_STORY |
| `E05-S4` Public expenditure, subsidy and capital outlay | FISCAL ACCOUNTING | Revenue expenditure, capital outlay, loans and major subsidies by function | Stacked bars and rupee out account | NO_STORY |
| `E05-S5` Fiscal policy, multiplier and crowding out or in | MODEL + EVENT DATA | Government spending changes, private investment, interest rates and output in selected episodes | Mechanism chain and event window charts | DECISION_LAB |
| `E05-S6` Reading the Union and Madhya Pradesh Budgets together | COMPARATIVE ACCOUNTS | Union and MP receipts, spending, deficits and functions at BE, RE and Actual stages | Paired Sankeys and ratio bars | PROCESS_STORY |

### Display 06

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E06-S1` Revenue, fiscal and primary deficits | FISCAL ACCOUNTING | Revenue receipts, capital receipts, expenditure and interest payments | Deficit waterfall | NO_STORY |
| `E06-S2` Public debt dynamics and interest burden | DYNAMIC ACCOUNTING | Debt ratio, primary balance, nominal growth and effective interest rate | Debt dynamics phase chart | NO_STORY |
| `E06-S3` FRBM, escape clauses and debt paths | LEGAL TARGETS + OUTCOMES | FRBM targets, escape clauses, actual deficits and debt paths | Target corridor chart and legal timeline | EVENT_NARRATIVE |
| `E06-S4` Finance Commission, grants and centrally sponsored schemes | TRANSFER ACCOUNTING | Finance Commission criteria, tax devolution, grants and CSS releases | Criteria bars and Centre to State Sankey | PROCESS_STORY |
| `E06-S5` State debt, guarantees and off budget borrowing | CONTINGENT RISK LEDGER | State debt, guarantees, public enterprise and SPV borrowing, and repayment support | Debt and contingent liability stacked account | CASE_NARRATIVE |
| `E06-S6` Madhya Pradesh fiscal discipline and development space | STATE COMPARISON | MP own revenue, interest, committed spending, capital outlay, debt and State comparators | Fiscal space waterfall and State scatter | NO_STORY |

### Display 07

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E07-S1` Money functions and monetary aggregates | FINANCIAL CLASSIFICATION | Currency, deposits, reserve money and M1, M2 and M3 components | Nested monetary aggregate diagram | MICRO_SCENARIO |
| `E07-S2` RBI mandate and Monetary Policy Committee room | INSTITUTIONAL PROCESS | MPC resolutions, votes, minutes, inflation, growth projections and policy rate | MPC room over inflation and policy rate chart | EVENT_NARRATIVE |
| `E07-S3` Policy instruments and transmission | CAUSAL TIME SERIES | Repo rate, liquidity, deposit and lending rates, bond yields and credit growth | Transmission chain with lag charts | EVENT_NARRATIVE |
| `E07-S4` CPI, WPI, core inflation and deflator | INDEX METHOD | CPI and WPI baskets, item weights, core components and GDP deflator | Basket composition and contribution bars | NO_STORY |
| `E07-S5` Phillips curve, expectations and supply shocks | MODEL + REGIME DATA | Inflation, unemployment or labour slack, expectations and supply shock markers | Regime coloured scatter beside shifting model curves | EVENT_NARRATIVE |
| `E07-S6` Cash, digital payments and the informal economy | PAYMENT ADMINISTRATIVE DATA | Currency with public, UPI and other payment counts and values, cash to GDP | Indexed payment lines and payment journey | PROCESS_STORY |

### Display 08

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E08-S1` Bank types and the credit creation chain | BALANCE SHEET ACCOUNTING | Bank deposits, reserves, loans, capital and bank group balance sheets | Bank balance sheet cutaway | PROCESS_STORY |
| `E08-S2` NPA recognition, resolution and insolvency | CREDIT RISK + CASE DATA | GNPA, NNPA, provisions, write offs, restructured assets and IBC case outcomes | NPA route and bank group time lines | CASE_NARRATIVE |
| `E08-S3` Cooperative, small finance and payment institutions | INSTITUTIONAL COMPARISON | Licence conditions, permitted deposits and loans, balance size and branch reach by institution type | Institution mandate matrix and reach map | NO_STORY |
| `E08-S4` Capital market, insurance and pension regulators | MARKET + REGULATOR DATA | Equity and debt issuance, market turnover, insurance and pension assets, and regulator mandates | Capital market plumbing board | PROCESS_STORY |
| `E08-S5` Financial inclusion, DBT and digital public infrastructure | INCLUSION FUNNEL | Accounts, active use, balances, DBT payment success, agents and digital transactions | Inclusion funnel and beneficiary payment route | CASE_NARRATIVE |
| `E08-S6` Madhya Pradesh credit access, SHGs and district banking | SPATIAL FINANCE | MP district deposits, credit, credit deposit ratio, branches, BC points and SHG linkage | District finance map and SHG funnel | CASE_NARRATIVE |

### Display 09

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E09-S1` Land reforms, tenancy and records | LEGAL HISTORY + LAND DATA | Land reform statutes, tenancy rules, land record fields and digitisation status | Parcel record anatomy and reform timeline | CASE_NARRATIVE |
| `E09-S2` Holdings, cropping pattern and productivity | SPATIAL PRODUCTION DATA | Holding size distribution, crop area, production and yield | Crop and holding maps with size bars | NO_STORY |
| `E09-S3` Soil, seed and fertiliser systems | INPUT SYSTEM | Soil nutrient status, seed replacement, fertiliser sales and nutrient based subsidy | Soil profile and input chain | PROCESS_STORY |
| `E09-S4` Irrigation, groundwater and micro irrigation | WATER BALANCE | Irrigated area by source, groundwater extraction stage and micro irrigation coverage | Aquifer cross section and water account | DECISION_LAB |
| `E09-S5` Climate risk and resilient agriculture | CLIMATE RISK DATA | Rainfall and temperature anomalies, crop stage sensitivity, loss reports and adaptation practices | Seasonal risk board | EVENT_NARRATIVE |
| `E09-S6` Farmer income and distress as separate measurements | HOUSEHOLD SURVEY MEASUREMENT | Crop income, livestock income, wages, costs, household debt and distress indicators | Household income waterfall | CASE_NARRATIVE |

### Display 10

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E10-S1` Agricultural credit and cooperative finance | CREDIT PROCESS DATA | Ground level agricultural credit, KCC accounts, cooperative tiers and interest subvention | Credit route and source composition bars | PROCESS_STORY |
| `E10-S2` Research, extension and last mile advice | KNOWLEDGE DIFFUSION | Varietal releases, demonstrations, extension contacts and adoption rates | Innovation funnel | CASE_NARRATIVE |
| `E10-S3` FPOs, SHGs and producer collectives | COLLECTIVE ENTERPRISE DATA | FPO membership, equity, turnover, services and SHG bank linkage | Producer collective value map | CASE_NARRATIVE |
| `E10-S4` Mechanisation and custom hiring | TECHNOLOGY COST MODEL | Machine prices, custom hiring charges, wages, fuel, repair and hours used | Cost curves and seasonal capacity chart | DECISION_LAB |
| `E10-S5` Digital agriculture, remote sensing and startups | DIGITAL DATA PIPELINE | Satellite crop layers, ground observations, advisories, land records and farmer registries | Remote sensing layers board | CASE_NARRATIVE |
| `E10-S6` Crop insurance and risk pooling | INSURANCE RISK POOL | Enrollment, sum insured, premiums, claims, claim ratio and settlement time | Insurance claim route and risk pool chart | EVENT_NARRATIVE |

### Display 11

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E11-S1` MSP, procurement and price deficiency choices | PRICE POLICY DATA | CACP costs, MSP, mandi modal prices, arrivals and procurement quantities | Price band chart and policy decision matrix | PROCESS_STORY |
| `E11-S2` APMC, private markets and eNAM | MARKET PROCESS DATA | Mandi arrivals, fees, licences, eNAM lots and traded quantity | Mandi room and market flow | CASE_NARRATIVE |
| `E11-S3` Storage, warehousing and negotiable receipts | STORAGE + FINANCE | Warehouse capacity, utilisation, storage cost, quality loss and negotiable receipts | Warehouse cutaway and seasonal price line | DECISION_LAB |
| `E11-S4` Processing, grading and value addition | VALUE CHAIN ACCOUNTING | Farmgate, wholesale, processing and retail prices with conversion and loss rates | Value chain waterfall | NO_STORY |
| `E11-S5` Agri exports, quality and logistics | TRADE + QUALITY DATA | Agri export quantity, value, unit price, destination and quality rejection records | Trade bars and port quality route | CASE_NARRATIVE |
| `E11-S6` Madhya Pradesh mandis and One District One Product links | SPATIAL MARKET DATA | MP mandi arrivals and prices, crop catchments and ODOP product locations | Market network map | NO_STORY |

### Display 12

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E12-S1` Food security law and entitlement design | LEGAL ENTITLEMENT | NFSA eligible population, grain quantity, issue price and household categories | Entitlement account board | MICRO_SCENARIO |
| `E12-S2` Procurement, buffer stock and FCI operations | STOCK FLOW ACCOUNTING | Procurement, central pool stocks, offtake, buffer norms and FCI economic cost | Inventory Sankey and monthly stock chart | PROCESS_STORY |
| `E12-S3` PDS leakage, portability and State delivery | DELIVERY FUNNEL | Allocation, lifting, fair price shop offtake, authentication and portability transactions | Ration journey and delivery funnel | CASE_NARRATIVE |
| `E12-S4` Nutrition, ICDS and school meals as economic policy | NUTRITION SERVICE DATA | ICDS and school meal coverage, menu cost, attendance and child anthropometry | Service to outcome funnel | CASE_NARRATIVE |
| `E12-S5` Horticulture, livestock, dairy and fisheries | SECTOR PRODUCTION DATA | Horticulture area and production, livestock numbers, milk, egg, meat and fish output | Allied sector small multiples and value chains | NO_STORY |
| `E12-S6` Rural nonfarm work and public employment | LABOUR + PROGRAMME DATA | Rural nonfarm employment, MGNREGA demand, work provided, wages and assets | Seasonal demand lines and work route | CASE_NARRATIVE |

### Display 13

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E13-S1` Industrial policy before and after liberalisation | POLICY HISTORY + OUTPUT DATA | Industrial policy instruments, licensing changes and manufacturing output or GVA shares | Policy timeline over sector trend | EVENT_NARRATIVE |
| `E13-S2` Manufacturing, Make in India and production incentives | PROGRAMME PERFORMANCE DATA | PLI outlay, disbursement, production, exports and employment by sector | Sector funnel and performance bars | CASE_NARRATIVE |
| `E13-S3` MSME finance, delayed payment and formalisation | ENTERPRISE CASH FLOW | MSME credit, receivables, delayed payment cases and Udyam registrations | MSME cash cycle and credit source bars | CASE_NARRATIVE |
| `E13-S4` Startups, standards and quality infrastructure | INNOVATION SYSTEM | Startup recognition, patents, testing laboratories, certification and standards adoption | Innovation and quality funnel | CASE_NARRATIVE |
| `E13-S5` Labour productivity, codes and factory work | PRODUCTIVITY + LABOUR DATA | ASI output, value added, workers, wages, capital and labour code provisions | Factory cutaway and productivity bars | CASE_NARRATIVE |
| `E13-S6` Madhya Pradesh industry and traditional production | SPATIAL INDUSTRY DATA | MP industrial areas, enterprise registrations, factory output and craft clusters | Industrial cluster map | CASE_NARRATIVE |

### Display 14

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E14-S1` Roads, railways, ports and airports as one network | NETWORK CAPACITY DATA | Road, rail, port and airport length, capacity, traffic and freight modal shares | Multimodal network map and capacity bars | PROCESS_STORY |
| `E14-S2` Power generation, distribution and energy transition | ENERGY BALANCE | Installed capacity, generation by source, demand, losses, tariffs and DISCOM finances | Power system Sankey and generation mix stack | CASE_NARRATIVE |
| `E14-S3` Logistics, warehousing and PM Gati Shakti method | LOGISTICS PROCESS DATA | Consignment distance, time, handling points, warehouse capacity and freight cost components | Layered route map and journey timeline | PROCESS_STORY |
| `E14-S4` PPP and other investment models | PROJECT FINANCE | PPP contract type, capital cost, traffic or availability payments and risk allocation | Project cash flow and risk matrix | CASE_NARRATIVE |
| `E14-S5` Urban housing, water and municipal assets | URBAN ASSET DATA | Housing stock and shortage, water supplied, sewerage, municipal revenue and asset condition | City service cutaway and asset account | CASE_NARRATIVE |
| `E14-S6` Madhya Pradesh corridors and district access | SPATIAL ACCESS DATA | MP corridors, project status, district population, markets and travel distance proxies | Corridor access map | NO_STORY |

### Display 15

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E15-S1` Service sector composition and productivity | SECTOR ACCOUNTING | Services GVA and employment by subsector | Paired composition bars | NO_STORY |
| `E15-S2` IT, business services and global capability centres | GLOBAL SERVICE CHAIN | IT and business service exports, revenue, employees and global capability centre locations | Global service chain and city map | CASE_NARRATIVE |
| `E15-S3` Digital platforms, gig work and worker protection | PLATFORM LABOUR DATA | Worker count estimates, hours, gross earnings, platform fees, expenses and social security cover | Platform income waterfall | CASE_NARRATIVE |
| `E15-S4` Tourism, hospitality and foreign exchange | TOURISM FLOW DATA | Domestic and foreign visits, foreign exchange earnings, length of stay and seasonality | Seasonal chart and visitor journey | EVENT_NARRATIVE |
| `E15-S5` Health, education and creative services | SOCIAL SERVICE CAPACITY | Health and education workforce, facilities, public and private spending, use and outcomes | Service funnels and capacity bars | NO_STORY |
| `E15-S6` Madhya Pradesh tourism circuits and service towns | SPATIAL TOURISM DATA | MP site footfall, circuit distance, accommodation, seasonality and local service employment | Tourism circuit map | CASE_NARRATIVE |

### Display 16

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E16-S1` Trade value, composition and direction | TRADE DECOMPOSITION | Merchandise exports and imports by commodity, partner, quantity and unit value | Trade treemap and indexed lines | NO_STORY |
| `E16-S2` Balance of payments and current account | EXTERNAL ACCOUNTING | Trade balance, services, remittances, investment income, capital and financial flows | Balance of payments ledger | PROCESS_STORY |
| `E16-S3` Exchange rate, reserves and external debt | EXTERNAL RISK DASHBOARD | Nominal and real effective exchange rates, reserves, import cover and external debt by maturity and creditor | External vulnerability dashboard | EVENT_NARRATIVE |
| `E16-S4` FDI, portfolio flows and global value chains | INVESTMENT FLOW DATA | FDI equity by sector and route, portfolio flows and imported input shares | Investment Sankey and value chain network | CASE_NARRATIVE |
| `E16-S5` Export promotion, import substitution and trade agreements | TRADE POLICY COMPARISON | Tariffs, FTA preferences, utilisation, partner trade and rules of origin | Policy matrix and partner trade charts | EVENT_NARRATIVE |
| `E16-S6` IMF, World Bank, ADB and WTO in Indian policy | INSTITUTIONAL MANDATE + CASE | IMF, World Bank, ADB and WTO instruments, Indian borrowing, commitments and disputes | Mandate matrix and case timeline | CASE_NARRATIVE |

### Display 17

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E17-S1` GSDP and per capita income method | STATE ACCOUNTING METHOD | MP GSDP at current and constant prices, sector GVA and population | State accounting waterfall | NO_STORY |
| `E17-S2` Sector shares and structural change | STATE STRUCTURAL TIME SERIES | MP sector GVA shares and sector employment shares | Paired stream charts | NO_STORY |
| `E17-S3` Growth phases and data revisions | STATE DATA VINTAGE | Successive MP GSDP releases, base revisions and growth phases | Growth line with vintage bands | EVENT_NARRATIVE |
| `E17-S4` Regional and district imbalance | DISTRICT SPATIAL DATA | MP district income or proxy output, population and sector indicators | District map and convergence scatter | NO_STORY |
| `E17-S5` Aatmanirbhar Madhya Pradesh and Viksit Madhya Pradesh | STATE TARGET SCENARIO | Mission targets, baseline indicators, project milestones and outcome series | Target gap dashboard | NO_STORY |
| `E17-S6` State against India: where the average misleads | BENCHMARK COMPARISON | MP and India income, sector, work and social indicators on matched definitions | Diverging benchmark bars | NO_STORY |

### Display 18

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E18-S1` Major crops, cropping pattern and holdings | MP SPATIAL PRODUCTION | MP crop area, production, yield and holding distribution by district or region | Crop region map and yield bars | NO_STORY |
| `E18-S2` Irrigation sources and groundwater pressure | MP WATER BALANCE | Irrigation by source, groundwater stage, wells and micro irrigation by block or district | Irrigation source map and aquifer account | DECISION_LAB |
| `E18-S3` Price policy, procurement and mandi access | MP PRICE + MARKET DATA | MSP, MP procurement, mandi arrivals, modal prices and market distance | Mandi network and price band chart | CASE_NARRATIVE |
| `E18-S4` Storage, processing and value addition | MP VALUE CHAIN | Storage capacity, processing units, crop flows and farm to retail prices | State value chain waterfall | NO_STORY |
| `E18-S5` Horticulture, livestock, dairy and fisheries | MP ALLIED PRODUCTION | Horticulture, livestock census, milk, meat, egg and fish production | Allied sector district small multiples | NO_STORY |
| `E18-S6` Food security and public distribution in the State | MP DELIVERY FUNNEL | MP NFSA allocation, offtake, fair price shops, portability and grievance data | Delivery funnel and ration route | CASE_NARRATIVE |

### Display 19

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E19-S1` Industrial structure and growth centres | MP SPATIAL INDUSTRY | Industrial areas, enterprise counts, factory employment and district output proxies | Cluster map and district bars | NO_STORY |
| `E19-S2` MSMEs, credit and market access | MP ENTERPRISE FINANCE | SLBC credit, Udyam units, delayed payments and market linkage records | Credit funnel and district finance bars | CASE_NARRATIVE |
| `E19-S3` Traditional industries and artisan value chains | CRAFT VALUE CHAIN | Raw material, artisan labour, design, certification, trader margin and final price | Artisan product journey waterfall | CASE_NARRATIVE |
| `E19-S4` One District One Product as a district system | DISTRICT PROGRAMME DATA | ODOP product selection, units, support, sales, exports and employment where reported | District product map and scorecard | CASE_NARRATIVE |
| `E19-S5` Logistics, industrial land and investment promotion | INVESTMENT FUNNEL | Investment proposals, land allotted, construction, operation, production and jobs | Investment funnel and corridor map | NO_STORY |
| `E19-S6` Tourism, trade and service employment | MP SERVICES DATA | Tourism footfall, trade establishments, service GVA and employment | Service town map and seasonal bars | CASE_NARRATIVE |

### Display 20

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E20-S1` Forest economy and minor forest produce | RESOURCE LEDGER | Forest area and cover, minor forest produce quantities, collection prices and collector income | Forest value chain and resource account | CASE_NARRATIVE |
| `E20-S2` River basins, irrigation and drinking water claims | BASIN WATER ACCOUNT | River flows, reservoir storage, irrigation demand, drinking water allocation and groundwater use | Basin map and allocation Sankey | DECISION_LAB |
| `E20-S3` Minerals, mining revenue and local cost | MINING REVENUE + COST LEDGER | Mineral production, royalty, employment, land disturbed and local public costs | Mine to district ledger | CASE_NARRATIVE |
| `E20-S4` Land, energy and carbon transition | LAND ENERGY TRANSITION | Land use, energy generation mix, renewable capacity and emission proxies | Land and energy scenario stacks | NO_STORY |
| `E20-S5` Common property, rights and benefit sharing | RIGHTS + BENEFIT PROCESS | Forest rights claims, titles, community rights, benefit sharing and resource revenues | Rights process and benefit matrix | CASE_NARRATIVE |
| `E20-S6` Climate adaptation in district planning | DISTRICT CLIMATE RISK | Hazard exposure, crop and water sensitivity, social vulnerability and adaptation assets | District risk matrix and map | DECISION_LAB |

### Display 21

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E21-S1` Demography and dependency | DEMOGRAPHIC COHORT DATA | Age and sex population, fertility, mortality, migration and dependency ratios | Population pyramid and dependency lines | NO_STORY |
| `E21-S2` Public health infrastructure and outcomes | HEALTH SYSTEM DATA | Facilities, health workers, service use, expenditure and health outcomes by district | Health access funnel and district map | CASE_NARRATIVE |
| `E21-S3` School education, learning and higher education | EDUCATION COHORT DATA | Enrolment, retention, transition, learning assessments and higher education participation | Education funnel and learning bars | CASE_NARRATIVE |
| `E21-S4` Skill formation and employer demand | SKILL MATCHING DATA | Training enrolment, completion, certification, placement, wages and employer vacancies | Skill pipeline and mismatch matrix | CASE_NARRATIVE |
| `E21-S5` Employment and human resource productivity | LABOUR PRODUCTIVITY DATA | MP LFPR, employment status, sector output, earnings and hours | Employment and earnings small multiples | NO_STORY |
| `E21-S6` Women, tribal communities and regional capability gaps | EQUITY CROSS SECTION | Health, education, work and asset indicators by sex, tribe, caste and district | Gap charts and district equity maps | CASE_NARRATIVE |

### Display 22

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E22-S1` Rural transformation and migration | MIGRATION FLOW DATA | Census and survey migration streams, duration, reason, wages and remittance proxies | Migration flow map | CASE_NARRATIVE |
| `E22-S2` Urbanisation, municipal services and informal work | URBAN SERVICE ACCOUNT | Town population, municipal revenue, water, waste, housing and informal employment | Town service ledger and map | CASE_NARRATIVE |
| `E22-S3` Tribal farming systems and land rights | TRIBAL LIVELIHOOD SYSTEM | Land holdings, forest rights, crop patterns, common resources and seasonal income sources | Seasonal livelihood board | CASE_NARRATIVE |
| `E22-S4` Forest produce, haat bazaar and handicrafts | LOCAL MARKET VALUE CHAIN | Haat arrivals, prices, transport cost, craft inputs, trader margins and final sale prices | Haat scene and price waterfall | CASE_NARRATIVE |
| `E22-S5` Financial and social inclusion in remote regions | REMOTE INCLUSION DATA | Banking points, account use, DBT failures, connectivity, pensions and distance to services | Access distance map and inclusion funnel | CASE_NARRATIVE |
| `E22-S6` Balanced regional development choices | REGIONAL DECISION DATA | District income proxies, infrastructure, social outcomes and public investment | Regional decision matrix and map | DECISION_LAB |

### Display 23

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E23-S1` State Budget anatomy | STATE BUDGET ACCOUNTING | MP receipts, expenditure, fiscal indicators and Budget stages | State Budget waterfall and document map | PROCESS_STORY |
| `E23-S2` Own tax, non tax revenue and Union transfers | STATE REVENUE SERIES | SGST, excise, stamps, transport, mining and other own revenue with Union transfers | Revenue stack and growth scatter | NO_STORY |
| `E23-S3` Expenditure quality and committed liabilities | EXPENDITURE QUALITY DATA | Salaries, pensions, interest, subsidies, maintenance, capital outlay and service outputs | Expenditure quality waterfall | NO_STORY |
| `E23-S4` Debt, guarantees and fiscal discipline | STATE DEBT RISK | MP debt, guarantees, interest, fiscal deficit and FRBM path | Debt path and guarantee ledger | CASE_NARRATIVE |
| `E23-S5` Procurement, asset creation and maintenance | ASSET LIFECYCLE DATA | Tender value, completion time and cost, asset register, use and maintenance spending | Asset lifecycle and variance chart | CASE_NARRATIVE |
| `E23-S6` Intellectual property, GI products and knowledge income | GI VALUE CHAIN | GI registrations, authorised users, producer groups, product prices and sales channels | GI product journey and margin waterfall | CASE_NARRATIVE |

### Display 24

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E24-S1` Data collection and administrative records | DATA SYSTEM METHOD | Census frames, administrative registers, survey schedules and update cycles | Data pipeline and frame diagram | METHOD_CASE |
| `E24-S2` Sampling, error and non response | SAMPLING METHOD | Population frame, strata, clusters, sample size, weights and non response records | Sampling storyboard and estimate interval | METHOD_CASE |
| `E24-S3` Mean, median, mode and dispersion | DISTRIBUTION STATISTICS | One small wage, income or marks dataset with raw observations | Histogram and box plot builder | NO_STORY |
| `E24-S4` Descriptive and inferential analysis | INFERENCE METHOD | Repeated sample estimates, population value, standard error and confidence intervals | Sampling distribution simulation | NO_STORY |
| `E24-S5` Basic probability and risk | PROBABILITY MODEL | Crop loss states, insurance events, expected values and simple risk tables | Probability tree and payout table | DECISION_LAB |
| `E24-S6` Tables, charts, graph faults and district dashboards | GRAPH AUDIT | Official district table presented as bar, line, map and deliberately faulty charts | Before and after chart clinic | METHOD_CASE |

### Display 25

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E25-S1` Scheme anatomy: objective, beneficiary and legal basis | SCHEME LEGAL ANATOMY | Guideline objective, eligibility, benefit, authority, finance and grievance provisions | Scheme anatomy cutaway | CASE_NARRATIVE |
| `E25-S2` Targeting, exclusion and grievance | TARGETING ERROR DATA | Eligible population, applicant list, approvals, exclusions and grievance outcomes | Targeting funnel and error matrix | CASE_NARRATIVE |
| `E25-S3` Central, centrally sponsored and State finance | SCHEME FINANCE FLOW | Sharing pattern, Budget allocation, releases, State match and utilisation certificates | Finance Sankey | PROCESS_STORY |
| `E25-S4` DBT, local delivery and convergence | DELIVERY TRANSACTION DATA | DBT attempts, success and failure codes, local delivery points and convergence records | Beneficiary journey and failure tree | CASE_NARRATIVE |
| `E25-S5` Output, outcome, evaluation and sunset | EVALUATION DESIGN | Outputs, outcomes, baselines, comparison groups, evaluation reports and sunset clauses | Results chain and evaluation design matrix | METHOD_CASE |
| `E25-S6` Case laboratories from the B.1 canonical ledger | CANONICAL CASE LEDGER | Selected B.1 schemes with all identity, finance, delivery and outcome fields complete | Case laboratory cards | CASE_NARRATIVE |

### Display 26

| Topic | Data form | First evidence to find | Primary visual | Narrative |
|---|---|---|---|---|
| `E26-S1` Union Budget and Economic Survey laboratory | UNION DOCUMENT LAB | Union Budget and Economic Survey headline claims, annex tables and methodology notes | Annotated document and paired charts | METHOD_CASE |
| `E26-S2` Madhya Pradesh Budget and Economic Survey laboratory | MP DOCUMENT LAB | MP Budget and Economic Survey claims, tables, district data and fiscal annexes | Annotated State document and dashboard | METHOD_CASE |
| `E26-S3` RBI policy, inflation and credit watch | HIGH FREQUENCY BANKING DATA | RBI rates and liquidity, CPI, credit, deposits and payment releases by date | Banking current dashboard | EVENT_NARRATIVE |
| `E26-S4` Trade, industry and employment data watch | HIGH FREQUENCY REAL DATA | Trade, IIP, core sector, PLFS releases and revision history | Release calendar small multiples | METHOD_CASE |
| `E26-S5` Important structural changes from 2020 to 2024 | STRUCTURAL EVENT TIMELINE | Dated policy and shock events from 2020 to 2024 with pre event indicator trends | Timeline over indicator panels | EVENT_NARRATIVE |
| `E26-S6` Detailed current economy from 2024 to the frozen exam date | CURRENT EVIDENCE SYNTHESIS | Dated official releases from 2024 to freeze date tagged by stream and chapter home | Current evidence board | NO_STORY |

## 9. Acceptance rule

A station plan passes only when the explanation follows the evidence actually found.

It fails when the same character story is pasted onto unlike topics, when a model curve is dressed as data, when a map has no denominator, when a process has no transaction record, or when current material does not update the station variable.

Blueprint 03 is a planning system. It is not evidence that data have been found or chapters have been drafted.
