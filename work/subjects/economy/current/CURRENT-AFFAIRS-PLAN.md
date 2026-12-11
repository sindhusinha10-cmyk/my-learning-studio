# Economy Current Affairs Master Plan (`work/subjects/economy/current/`)

**Prepared by:** aniket
**Last Updated (UTC):** 2026-12-11T13:00:00Z
**Branch:** `arena/deepai-master-factory`
**Scope:** Full 2024-2026 Current Affairs coverage mapped 1-to-1 to all 24 canonical Economy TOC topics (`T-01` to `T-24`) across **Indian Economy**, **World & External Economy**, and **Madhya Pradesh Economy**.

## 1. Folder Architecture & Pipeline Compatibility

All current-affairs Markdown files live under `work/subjects/economy/current/`. Each planned topic file follows a strict pipeline-ready format so it can be indexed directly into Step 1/Step 2 without causing `promoted_body_headings` or missing locators:

- **File Naming:** `<ca_id>_<scope>_<slug>.md` (e.g., `ca_01_india_national_income_gdp.md`), with optional companion `pages.json` and `step0_meta.json` (`source_type: "current_affairs_research"`, exact `source_sha256`, `source_urls`, `generated_at`) when promoted into `books/` for Step 1 ingestion.
- **Formatting Rules (`AGENTS.md`):**
  - Clear `#` (Level 1), `##` (Level 2), and `###` (Level 3) headings matching canonical TOC titles.
  - Inline `<!-- page: N -->` markers (`4` to `6` pages, `900` to `1,500` words per file).
  - Zero `U+2013` (en-dash) and zero `U+2014` (em-dash) characters.
  - Every factual figure tied to an official/authoritative source URL and publication date (MOSPI, RBI, Union/MP Budget, Economic Survey, PIB, NITI Aayog, CEA, IBM, IMF, World Bank, WTO, UNCTAD).

## 2. Mandatory 6-Layer Depth Standard per `.md` File

Every planned `.md` file must cover six structured layers:
1. **Core Concept & Scientific/Economic Mechanism:** Exact formulas, accounting methodologies, or underlying science/technology (e.g., GDP 2022-23 base-year rebasing, CPI/WPI methodology, green hydrogen electrolysis, BESS & pumped hydro physics, SMRs, biofortified/climate-resilient crop genetics, CBAM carbon accounting).
2. **Verified Data Table (2024-2026):** Structured comparative figures (YoY trends, sectoral shares, national vs. state benchmarks).
3. **Current Affairs Timeline & Policy Updates (2024-2026):** Union/State Budgets, Bills/Acts, RBI MPC cycles, Supreme Court/NGT rulings, and international summits.
4. **India - World - Madhya Pradesh Linkages:** Connecting global macro shifts to Union policy and Madhya Pradesh's state-level impact.
5. **Exam Analytical Dimensions (Mains & Prelims):** Strengths, structural bottlenecks, fiscal/ecological trade-offs, and way forward.
6. **Verified Official Sources:** Full list of authoritative URLs with organization and date.

## 3. Complete TOC-Mapped Current Affairs File Blueprint (25 Files)

### Part A: Indian Economy Foundations, Demography & Labour (`T-01` to `T-07`)

| File ID & Filename | TOC Topic | Key Current Affairs (2024-2026), Facts & Scientific/Technical Depth |
| --- | --- | --- |
| `ca_01_india_national_income_gdp.md` | `T-01` National Income Accounting | MOSPI new GDP base year (2022-23 series), Q1 FY27 real GDP (`7.8%`) & GVA (`8.2%`), GFCF investment cycle (`34.3%` of GDP), deflator vs. CPI divergence, KLEMS productivity & informal-sector estimation methodology. |
| `ca_02_india_poverty_inequality_hdi.md` | `T-02` Poverty, Inequality and Human Development | NITI Aayog Multidimensional Poverty Index (MPI) methodology (Alkire-Foster), HCES 2022-23/2023-24 consumption expenditure shifts, UNDP HDI 2024-2026 rankings, Gini coefficient & wealth inequality debates. |
| `ca_03_india_planning_sustainability_netzero.md` | `T-03` Planning, Development Strategy and Sustainability | Viksit Bharat 2047 roadmap, NITI Aayog Frontier Tech & State Support Mission, India's Carbon Credit Trading Scheme (CCTS), Green Credit Programme, COP29/COP30 climate finance, circular economy & Life Cycle Assessment (LCA). |
| `ca_04_india_macro_current_affairs_compendium.md` | `T-04` Current Economic Affairs | Union Budget 2025-26 & 2026-27 marquee initiatives, Economic Survey 2024-25 & 2025-26 deregulation/AI/energy themes, flagship economic reforms tracker. |
| `ca_05_india_population_demography.md` | `T-05` Population and Demography | Digital Census preparation, Sample Registration System (SRS) TFR below replacement (`~2.0`), ageing southern states vs. youthful Hindi belt (including MP), dependency ratio & demographic dividend window. |
| `ca_06_india_labour_employment_ai.md` | `T-06` Labour Force, Employment and Unemployment | PLFS 2024-25/2025-26 LFPR, WPR, and female labour participation trends; Employment Linked Incentive (ELI) Schemes; PM Internship Scheme; AI/automation impact on services & manufacturing jobs. |
| `ca_07_india_wages_labour_codes_social_security.md` | `T-07` Wages, Labour Legislation and Social Security | Implementation status of the 4 Labour Codes (Wages, Industrial Relations, Social Security, OSH), e-Shram portal integration, gig and platform worker social security frameworks, NPS Vatsalya & Unified Pension Scheme (UPS). |

### Part B: Indian Agriculture & Rural Economy (`T-08` to `T-11`)

| File ID & Filename | TOC Topic | Key Current Affairs (2024-2026), Facts & Scientific/Technical Depth |
| --- | --- | --- |
| `ca_08_india_land_reforms_agristack.md` | `T-08` Land Reforms and Agricultural Structure | Digital Agriculture Mission (AgriStack, Farmer ID, Krishi Decision Support System), SVAMITVA drone land titling & GIS mapping science, ULPIN (Bhu-Aadhaar), Agriculture Census 2025-26 & small/marginal holding fragmentation (`86.2%`). |
| `ca_09_india_cropping_irrigation_climate_agri.md` | `T-09` Cropping Patterns, Irrigation and the Green Revolution | Record 2024-25 foodgrain (`357.73 MT`), wheat (`117.94 MT`), and rice (`150.18 MT`); ICAR 109+ climate-resilient & biofortified seed varieties (molecular breeding/CRISPR science); National Mission on Natural Farming; PMKSY micro-irrigation & CGWB 2025 groundwater science (`60.63%` extraction). |
| `ca_10_india_farm_credit_msp_marketing.md` | `T-10` Farm Credit, Prices and Marketing | KMS 2025-26 & 2026-27 MSP and RMS 2026-27/2027-28 Wheat MSP (`Rs. 2,585` / `Rs. 2,610`); CACP A2+FL vs. C2 cost methodology; KCC & Modified Interest Subvention; e-NAM, 10,000 FPOs, e-NWR warehouse receipt financing. |
| `ca_11_india_food_security_allied_sectors.md` | `T-11` Food Security, Animal Husbandry and Fisheries | PMGKAY extension & NFSA digitization (ONORC), rice fortification (micronutrient science: iron, folic acid, B12), White Revolution 2.0 & NDDB genetic/methane-reduction initiatives, PMMSY & Blue Economy aquaculture. |

### Part C: Industry, Minerals, Energy & Infrastructure (`T-12` to `T-14`)

| File ID & Filename | TOC Topic | Key Current Affairs (2024-2026), Facts & Scientific/Technical Depth |
| --- | --- | --- |
| `ca_12_india_industry_pli_semiconductors.md` | `T-12` Industrial Policy, Public Sector and Liberalisation | PLI scheme outcomes across 14 sectors, India Semiconductor Mission (fab & OSAT silicon lithography/packaging basics), National Manufacturing Mission, PM MITRA Textile Parks, defence indigenization & CPSE monetization. |
| `ca_13_india_msme_critical_minerals_energy.md` | `T-13` Small Industry, Minerals and Energy | National Critical Mineral Mission & Ninth Tranche auctions (Nov 2026: lithium, vanadium, gallium, REE), MMDR Amendment Bill 2026, 520+ GW installed power capacity (non-fossil >50%), National Green Hydrogen Mission (electrolyzer science), Nuclear Energy Mission (Small Modular Reactors / Bharat Small Reactors), BESS & Pumped Storage. |
| `ca_14_india_transport_ports_dpi_urban.md` | `T-14` Transport, Ports, Digital and Urban Infrastructure | PM Gati Shakti GIS Master Plan, Vadhavan Mega Port & Sagarmala, 100% railway electrification & Kavach ATP safety physics, Digital Public Infrastructure (DPI: UPI, ONDC, DigiLocker, Account Aggregator, Bhashini), IndiaAI Mission (GPU compute clusters), Urban Challenge Fund & Metro/RRTS expansion. |

### Part D: Money, Banking, Capital Markets & Public Finance (`T-15` to `T-19`)

| File ID & Filename | TOC Topic | Key Current Affairs (2024-2026), Facts & Scientific/Technical Depth |
| --- | --- | --- |
| `ca_15_india_money_inflation_rbi_mpc.md` | `T-15` Money, Inflation and Monetary Policy | RBI MPC repo rate trajectory (2024-2026), flexible inflation targeting (`4% +/- 2%`), CPI base-year & weight revision (food weight reduction), core vs. headline inflation, liquidity management (VRR/VRRR, SDF, CRR). |
| `ca_16_india_banking_npa_financial_inclusion.md` | `T-16` Banking, Bad Loans and Financial Inclusion | Multi-year low Scheduled Commercial Bank GNPA/NNPA ratios, Basel III & ECL (Expected Credit Loss) provisioning framework, IBC 2016 recovery reforms & NARCL, NBFC scale-based regulation, PMJDY 10+ years & ULI (Unified Lending Interface). |
| `ca_17_india_capital_markets_insurance_payments.md` | `T-17` Capital Markets, Insurance and Digital Payments | SEBI T+0 settlement & F&O retail-protection reforms, retail demat/SIP surge, IRDAI Bima Trinity (Bima Sugam, Bima Vistaar, Bima Vahak) & 100% FDI in insurance, UPI global expansion, CBDC (e-Rupee) wholesale/retail pilots & cryptographic ledger basics. |
| `ca_18_india_budget_deficits_public_debt.md` | `T-18` Government Budget, Deficits and Public Debt | Union Budget 2025-26 & 2026-27 fiscal consolidation glide path (shift toward Debt-to-GDP anchor post-FY26), capital expenditure multiplier vs. revenue deficit, sovereign bond inclusion in global indices (JP Morgan/Bloomberg), state fiscal health. |
| `ca_19_india_taxation_fiscal_federalism.md` | `T-19` Taxation and Fiscal Federalism | 16th Finance Commission (Arvind Panagariya) terms, horizontal/vertical devolution formula & 2026-2031 award period, GST rate rationalization & compensation cess transition, Income Tax Act 2025/2026 simplification, direct-to-indirect tax buoyancy. |

### Part E: World & External Economy (`T-20` to `T-21` + Global Compendium)

| File ID & Filename | TOC Topic | Key Current Affairs (2024-2026), Facts & Scientific/Technical Depth |
| --- | --- | --- |
| `ca_20_world_bop_trade_exchange_rate.md` | `T-20` Balance of Payments, Trade and the Exchange Rate | India's merchandise vs. services export surplus (GCCs & IT), forex reserves & import cover, Rupee internationalization (SRVA/Vostro accounts), FTAs (India-EFTA TEPA $100B commitment, UK/EU/Oman talks), global tariff wars (US reciprocal tariffs), EU CBAM carbon-border economics, Red Sea maritime chokepoints & IMEC corridor. |
| `ca_21_world_fdi_multilateral_geoeconomics.md` | `T-21` Foreign Investment, Aid and International Institutions | Global FDI shifts (China+1, friend-shoring, PLI-led inflows), BRICS+ expansion & cross-border payment rails, IMF World Economic Outlook 2025-2026 & quota governance, World Bank Evolution Roadmap, WTO MC13/MC14 (public stockholding Peace Clause, fisheries subsidies, e-commerce moratorium), global sovereign debt & climate finance. |

### Part F: Madhya Pradesh Economy & State Budget (`T-22` to `T-24` + Cross-Cutting)

| File ID & Filename | TOC Topic | Key Current Affairs (2024-2026), Facts & Scientific/Technical Depth |
| --- | --- | --- |
| `ca_22_mp_agriculture_irrigation_current.md` | `T-22` Agriculture and Irrigation in MP | Consolidated 2024-2026 MP farm current affairs linking the 5 deepened `t-22` books: MP Economic Survey 2025-26 (`43.09%` primary GSDP), Ken-Betwa & PKC-ERCP river-linking hydrology, RMS 2026-27 Rs. 2,600 wheat price, NDDB-MPCDF Sanchi, Fisheries Conclave 2026, PESA MFP. |
| `ca_23_mp_industry_minerals_energy_current.md` | `T-23` Industry, Minerals and Energy in MP | Consolidated 2024-2026 MP industrial current affairs linking the 5 deepened `t-23` books: GIS-2025 Bhopal (Rs. 30 lakh cr, 18 policies), PM MITRA Park Dhar, MP MSME Policy 2025, Ninth Tranche Critical Minerals (Nov 2026), Omkareshwar Floating Solar Phase 1+2 (478 MW) & 800 MW BESS, Satpura-2 1,000 MW PSP, RDSS smart meters. |
| `ca_24_mp_infra_social_state_budget.md` | `T-24` Infrastructure, Social Indicators and the State Budget | **Priority New Deep Chapter:** MP Economic Survey 2025-26 & MP Budget 2025-26/2026-27 (GSDP Rs. 16.69 lakh cr, real growth `8.04%`, per-capita income Rs. 1,69,050, revenue surplus Rs. 2,618 cr, fiscal deficit `4.6%`, debt-to-GSDP `31.3%`), Bhopal & Indore Metro Rail, Delhi-Mumbai Expressway & Narmada Pragati Path, 80 Amrit Bharat stations, zero primary dropout, Ayushman health, Ladli Behna & Viksit MP 2047. |
| `ca_25_global_science_tech_economy_frontier.md` | Cross-Cutting (`T-03`, `T-13`, `T-14`, `T-20`) | Scientific & economic deep-dive on emerging economic disruptors: AI & sovereign compute economics, Green Hydrogen & LCOH physics, Battery Storage (LFP/sodium-ion/BESS) & critical mineral supply chains, Carbon Markets (Article 6 & CBAM), and Space/Biotech (BioE3 Policy) commercialization. |

## 4. Prioritized Execution Waves

- **Wave 1 (High-Impact Immediate Priority - 6 Files):** `ca_24_mp_infra_social_state_budget.md` (closes remaining MP `T-24` gap), `ca_01_india_national_income_gdp.md`, `ca_18_india_budget_deficits_public_debt.md`, `ca_19_india_taxation_fiscal_federalism.md`, `ca_20_world_bop_trade_exchange_rate.md`, `ca_21_world_fdi_multilateral_geoeconomics.md`.
- **Wave 2 (Indian Macro, Finance, Agri & Industry - 10 Files):** `ca_02` to `ca_04`, `ca_08` to `ca_11`, `ca_12` to `ca_14`.
- **Wave 3 (Demography, Labour, Money/Banking/Markets, MP Synthesis & Frontier Sci-Tech - 9 Files):** `ca_05` to `ca_07`, `ca_15` to `ca_17`, `ca_22`, `ca_23`, `ca_25`.
