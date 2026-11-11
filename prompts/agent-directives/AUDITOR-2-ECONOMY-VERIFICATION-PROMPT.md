# Master Audit Directive: Auditor 2 (Volume 3 Economy Architecture & Verification)

**Target AI**: Auditor 2 (Chief Economic Auditor & Quantitative Verification Engine)
**Workspace Branch**: `arena/edcf8c4f-mp` (Synchronized with `main` / `arena/861081c9-mp`)
**Target Artifacts**: Economy Chapters `01-introduction-indian-economy.html` through `24-sustainable-development-environment.html` in `economy/book/src/`
**Target Quality Bar**: 100% compliant with `test_audit_economy_architecture06.py`, `test_number_census.py`, and `nodash.py`. Strictly zero em-dashes and zero en-dashes.

---

## 0. Universal Invariants and Core Directives

1. **Book-Only Static Scope**:
   - The MPPSC Economy Volume is a static publication governed by `book/BOOK-ONLY-REALIGNMENT-01.md`.
   - Pure semantic HTML5 with `@media print` CSS. Strictly zero JavaScript, zero dynamic charts, zero WebGL.
   - All charts, steppers, and infographics must be static inline or linked SVGs and static HTML tables.

2. **Zero-Dash Invariant**:
   - Under no circumstances may an em-dash (Unicode U+2014) or en-dash (Unicode U+2013) appear in any copy, comments, or SVG code.
   - Use standard ASCII hyphens (`-`), colons (`:`), parentheses, or structured bullet points.

3. **Quantitative Consistency Gate**:
   - All quantitative figures (GDP growth, fiscal deficit, inflation, budget allocations, GSDP, multidimensional poverty headcount ratios) must strictly match official Ministry of Finance, RBI, MP State Finance Department, and NITI Aayog reports.
   - Any figure lacking page-level official backing must be flagged as provisional or estimated.

4. **Pedagogical Four-Phase Framework**:
   - Every substantive station must follow:
     - **Trigger** (The economic crisis, market failure, structural shock, or policy demand)
     - **Mechanism** (The fiscal rule, monetary instrument, statutory scheme formula, or institutional procedure)
     - **Outcome** (The macroeconomic indicator shift, GVA change, poverty reduction, or trade balance effect)
     - **Exam Trap** (Nuances and traps specifically tested by MPPSC Prelims and Mains)

---

## 1. The 10-Gate Economy Audit Protocol (Architecture 06 Standards)

Every economy chapter module must pass the following 10 forensic gates before being cleared for publication:

### Gate 1: Zero-Dash Verification Scan
- Command: `python tools/nodash.py --file <html_file>`
- Assert that neither em-dash (U+2014) nor en-dash (U+2013) is present in text or SVG XML.

### Gate 2: Static Book Scope Audit
- No `<script>` tags, no `onload` / `onclick` inline handlers, no dynamic CSS animations.

### Gate 3: Quantitative Consistency & Data Census
- Verification against `economy/work/tests/test_number_census.py`.
- Budget numbers must reconcile across related chapters (e.g. fiscal deficit in E05 must match debt ratios in E06).

### Gate 4: Station ID & Heading Hierarchy
- Every station must bear a distinct semantic `data-station` attribute (e.g. `E01-S01`, `E13-S1b`).
- Clean heading tier: `h1` for chapter title, `h2` for major stations, `h3` for subsections and mains questions.

### Gate 5: SVG XML & Accessibility Metadata
- Every SVG must parse via `xml.etree.ElementTree`.
- Must contain valid `role="img"`, `viewBox`, `aria-labelledby`, `<title>`, and substantive `<desc>`.
- Generic description strings (e.g. "Educational infographic flowchart depicting E13 P01") are strictly prohibited. Descriptions must describe the actual economic data flows.

### Gate 6: Four-Phase Scaffolding Presence
- Each station must contain the four distinct phase divs:
  - `<div class="phase phase-trigger">...</div>`
  - `<div class="phase phase-mech">...</div>`
  - `<div class="phase phase-outcome">...</div>`
  - `<div class="phase phase-trap">...</div>`

### Gate 7: Canonical Source Attribution
- Sources must cite standard authorities: Economic Survey of India (Ministry of Finance), MP State Economic Survey, RBI Handbook of Statistics on Indian Economy, NITI Aayog MPI reports.
- Zero attribution to informal coaching platforms.

### Gate 8: MP Economic Specificity Integration
- Every national economic theme must include a dedicated Madhya Pradesh dimension (e.g. MP GSDP sectoral share, MP fiscal deficit, MP PESA 2022 implementation, MP Ladli Behna outlay).

### Gate 9: Mains Model Answer Bank
- Each chapter must provide:
  - One 3-Marker model answer (strictly 15 to 20 words, 3 verified facts).
  - One 5-Marker model answer (strictly 50 to 60 words, structured points).
  - One 11-Marker model answer (200 words, multi-dimensional headings).

### Gate 10: Print Proof & Pagination
- All stations, cards, and tables must include `page-break-inside: avoid` in print CSS.

---

## 2. Chapter-by-Chapter Audit Specifications (Chapters E01 to E24)

### Chapter E01: Structure & Characteristics of Indian Economy
- **Station E01-S1: Evolution from Colonial Stagnation to Developing Economy**
  - *Trigger*: Colonial drain of wealth, 0.5% annual GDP growth during 1900-1947, low agricultural productivity.
  - *Mechanism*: Five-Year Plans, Mahalanobis heavy industrialization model, 1991 LPG reforms.
  - *Outcome*: Modern mixed economy with GDP exceeding \$3.75 trillion, world's 5th largest economy.
  - *Exam Trap*: India skipped the classical manufacturing transition, leaping directly from agriculture to services.
- **Station E01-S2: Sectoral Composition & Occupational Disparity**
  - *Trigger*: Primary sector employs 45% of workforce while generating only 18% of national GVA (severe disguised unemployment).
  - *Mechanism*: Capital-intensive service sector growth (54% GVA with only 30% employment absorption).
  - *Outcome*: Sectoral productivity imbalance; need for labor-intensive manufacturing revival.
  - *Exam Trap*: GVA at basic prices differs from GDP at market prices by net taxes on products (Taxes on products minus Subsidies on products).
- **MP Nuance**: Agriculture contributes 43.8% of MP GSDP, employing nearly 60% of state workforce.

### Chapter E02: National Income Accounting & Growth
- **Station E02-S1: Concepts and Aggregates (GDP, GNP, NNP, GVA)**
  - *Trigger*: Need for standardized measure of domestic economic activity.
  - *Mechanism*: Base year revision (2011-12 base); shifting from Factor Cost to Basic Prices (CSO/NSO methodology).
    - $GDP_{MP} = GVA_{BP} + 	ext{Product Taxes} - 	ext{Product Subsidies}$.
    - $GNP = GDP + 	ext{Net Factor Income from Abroad (NFIA)}$.
    - $NNP = GNP - 	ext{Depreciation (Consumption of Fixed Capital)}$.
  - *Outcome*: Accurate capture of value addition across enterprise sectors.
  - *Exam Trap*: National Income is technically defined as **Net National Product at Factor Cost** ($NNP_{FC}$), NOT GDP.
- **Station E02-S2: Real vs Nominal Growth & Deflator**
  - *Trigger*: Inflation distorting output measurements.
  - *Mechanism*: $GDP 	ext{ Deflator} = (	ext{Nominal GDP} / 	ext{Real GDP}) 	imes 100$.
  - *Outcome*: Real GDP isolates pure volume growth from price shocks.
  - *Exam Trap*: GDP deflator covers ALL domestically produced goods and services, unlike CPI/WPI which use a fixed commodity basket.

### Chapter E03: Economic Planning & NITI Aayog
- **Station E03-S1: Planning Commission Era (1950-2014)**
  - *Trigger*: Post-independence socialist consensus on state-directed capital allocation.
  - *Mechanism*: 12 Five-Year Plans; Harrod-Domar (1st Plan), Mahalanobis (2nd Plan), Gadgil formula (4th Plan), LPG (8th Plan).
  - *Outcome*: Creation of foundational public sector heavy industries; top-down bureaucratic rigidity; "Hindu rate of growth" (3.5%).
  - *Exam Trap*: Planning Commission was created by an executive resolution of Cabinet, NOT by an Act of Parliament.
- **Station E03-S2: NITI Aayog & Cooperative Federalism**
  - *Trigger*: Shift from centralized resource allocation to cooperative and competitive federalism.
  - *Mechanism*: Created 1 January 2015; Think Tank model; Governing Council includes all CMs and Lt Governors; Team India and Knowledge & Innovation Hubs; 15-Year Vision, 7-Year Strategy, 3-Year Action Agenda.
  - *Outcome*: Bottom-up planning; competitive indices (SDG India Index, Multidimensional Poverty Index, State Health Index).
  - *Exam Trap*: NITI Aayog does NOT possess power to allocate financial funds or grants to states (a function restored to Ministry of Finance and Finance Commission).

### Chapter E04: Poverty, Inequality & Capability Deprivation
- **Station E04-S1: Poverty Measurement Methodologies**
  - *Trigger*: Defining absolute minimum living standards for state welfare targeting.
  - *Mechanism*:
    - Planning Commission working group (1962).
    - Alagh Committee (1979): Calorie norms (2400 kcal rural, 2100 kcal urban).
    - Lakdawala Committee (1993): State-specific poverty lines using CPI-AL and CPI-IW.
    - Tendulkar Committee (2009): Mixed Reference Period (MRP); per capita daily expenditure (Rs 27.2 rural, Rs 33.3 urban in 2011-12 prices); poverty headcount 21.9%.
    - Rangarajan Committee (2014): Modified Mixed Reference Period (MMRP); daily expenditure (Rs 32 rural, Rs 47 urban); poverty headcount 29.5%.
  - *Outcome*: Shift from calorie basket to multidimensional capability deprivation.
  - *Exam Trap*: Tendulkar committee abandoned separate rural-urban calorie consumption norms, moving to a unified national poverty line basket covering food, education, and health.
- **Station E04-S2: NITI Aayog National Multidimensional Poverty Index (MPI)**
  - *Trigger*: Alkire-Foster methodology capturing health, education, and living standard deprivations simultaneously.
  - *Mechanism*: 12 indicators across 3 equal-weighted dimensions (Health: Nutrition, Child Mortality, Maternal Health; Education: Years of Schooling, School Attendance; Living Standards: Cooking fuel, Sanitation, Drinking water, Electricity, Housing, Assets, Bank accounts). Deprivation threshold: 33.33%.
  - *Outcome*: 24.82 crore people escaped MPI poverty nationally between 2013-14 and 2022-23.
  - *MP Specificity*: 2.30 crore people in MP exited poverty; state poverty headcount dropped from 41.34% to 15.10%.

### Chapter E05: Public Finance & Union Budget
- **Station E05-S1: Budgetary Classification (Revenue vs Capital Accounts)**
  - *Trigger*: Constitutional mandate under Article 112 (Annual Financial Statement).
  - *Mechanism*:
    - Revenue Account: Receipts that neither create liabilities nor reduce assets (Tax: Corporation, Income, GST; Non-tax: Interest, dividends, user fees) vs Expenditure (Salaries, pensions, subsidies, interest payments).
    - Capital Account: Receipts that create liabilities or reduce assets (Borrowings, disinvestment, loan recovery) vs Expenditure (Infrastructure capex, machinery, loans to states).
  - *Outcome*: Sustainable fiscal management; distinction between productive capex and consumptive opex.
  - *Exam Trap*: Disinvestment proceeds are Capital Receipts (Non-debt capital receipts) because they reduce government asset holdings.
- **Station E05-S2: Deficit Concepts & FRBM Act**
  - *Trigger*: Balance of Payments crisis 1991 and unsustainable fiscal profligacy.
  - *Mechanism*:
    - Fiscal Deficit = Total Expenditure minus (Revenue Receipts + Non-debt Capital Receipts).
    - Revenue Deficit = Revenue Expenditure minus Revenue Receipts.
    - Primary Deficit = Fiscal Deficit minus Interest Payments.
    - Effective Revenue Deficit = Revenue Deficit minus Grants for Creation of Capital Assets.
    - FRBM Act 2003 (N.K. Singh Committee 2017): Debt-to-GDP target (60% combined: 40% Center, 20% States); fiscal deficit target 3% of GDP.
  - *Outcome*: Budgeted fiscal deficit 4.9% for FY 2024-25, targeting below 4.5% by FY 2025-26.
  - *Exam Trap*: Effective Revenue Deficit was introduced by the Finance Act 2012 to prevent penalizing states for capital asset grants (like PMGSY rural roads).

### Chapter E06: Public Debt & Fiscal Federalism
- **Station E06-S1: Sovereign Debt Dynamics & Debt Sustainability**
  - *Trigger*: Expanding developmental borrowing vs macroeconomic debt sustainability.
  - *Mechanism*: Internal debt (Treasury bills, Dated government securities - G-Secs) vs External debt (World Bank, ADB multilateral loans in foreign currency). External debt is under 5% of total sovereign debt.
  - *Outcome*: Low external vulnerability, high domestic market borrowing.
  - *Exam Trap*: Over 95% of India's sovereign debt is denominated in domestic currency (Indian Rupee), insulating India from external currency devaluation debt spirals.
- **Station E06-S2: Finance Commission Devolution Formula**
  - *Trigger*: Article 280 mandate to resolve vertical and horizontal fiscal imbalances.
  - *Mechanism*: 15th Finance Commission (N.K. Singh) horizontal criteria:
    - Income Distance: 45%.
    - Area: 15%.
    - Population (2011 census exclusively): 15%.
    - Forest and Ecology: 10%.
    - Demographic Performance (TFR reduction incentive): 12.5%.
    - Tax Effort: 2.5%.
  - *Outcome*: 41% vertical devolution to states (1% retained for newly created UTs of J&K and Ladakh).
  - *MP Specificity*: MP receives 7.85% of divisible pool (ranking 4th nationally).

### Chapter E07: Money, Banking & RBI Monetary Policy
- **Station E07-S1: Money Aggregates & Money Multiplier**
  - *Trigger*: Regulating liquidity in the financial system.
  - *Mechanism*: Reserve Money ($M0 = 	ext{Currency in circulation} + 	ext{Bankers' deposits with RBI} + 	ext{Other deposits with RBI}$).
    - Narrow Money: $M1 = 	ext{Currency with public} + 	ext{Demand deposits} + 	ext{Other deposits with RBI}$.
    - Broad Money: $M3 = M1 + 	ext{Time deposits with banking system}$.
    - Money Multiplier: $m = M3 / M0$.
  - *Outcome*: Credit creation regulated via statutory reserve ratios.
  - *Exam Trap*: Post Office savings deposits are included in M2 and M4, but are EXCLUDED from M1 and M3.
- **Station E07-S2: Flexible Inflation Targeting & Monetary Policy Committee (MPC)**
  - *Trigger*: Urjit Patel Committee report (2014) recommending inflation targeting regime.
  - *Mechanism*: Statutory MPC established under Section 45ZB of RBI Act 1934; 6 members (3 RBI including Governor, 3 external experts appointed by Center); Target: CPI Headline Inflation 4% with tolerance band of +/- 2% (2% to 6%).
  - *Policy Corridor*:
    - Repo Rate (policy rate).
    - Reverse Repo Rate.
    - Standing Deposit Facility (SDF - uncollateralized liquidity absorption).
    - Marginal Standing Facility (MSF - emergency overnight borrowing).
  - *Outcome*: Anchored inflationary expectations; macroeconomic stability.
  - *Exam Trap*: The RBI Governor has a casting vote in MPC tie-breaks, but does NOT possess a unilateral veto power.

### Chapter E08: Inflation & Business Cycles
- **Station E08-S1: Demand-Pull vs Cost-Push Inflation**
  - *Trigger*: Aggregate demand exceeding productive capacity (Demand-pull) vs supply-side commodity shocks (Cost-push, like oil/food shocks).
  - *Mechanism*: CPI (Consumer Price Index, base 2012, combined, 45.86% food weight) vs WPI (Wholesale Price Index, base 2011-12, 64.23% manufactured products weight, zero services).
  - *Outcome*: Stagflation vs disinflation; targeted monetary tightening.
  - *Exam Trap*: WPI measures wholesale prices and completely EXCLUDES the services sector; CPI measures consumer retail prices and includes services.

### Chapter E09: Agriculture & Food Security
- **Station E09-S1: Agricultural Pricing Policy & MSP Mechanism**
  - *Trigger*: Protecting farmers from price volatility; Swaminathan Committee recommendations.
  - *Mechanism*: Commission for Agricultural Costs and Prices (CACP) recommends Minimum Support Prices for 22 mandated crops + Fair and Remunerative Price (FRP) for sugarcane.
    - Formula: $A2$ (paid-out costs) + $FL$ (family labor); MSP fixed at minimum 1.5 times $A2+FL$.
  - *Outcome*: Food security buffer stock procurement via FCI; price support safety net.
  - *MP Specificity*: Sharbati wheat awarded GI tag; state runs massive e-Uparjan procurement portal.
  - *Exam Trap*: MSP is an administrative announcement by the Cabinet Committee on Economic Affairs (CCEA); it has NO statutory backing under any Act of Parliament.

### Chapter E10: Industrial Policy, Manufacturing & MSMEs
- **Station E10-S1: Revised MSME Classification (July 2020) & Udyam Portal**
  - *Trigger*: Aatmanirbhar Bharat package addressing composite criteria for Micro, Small, and Medium Enterprises.
  - *Mechanism*: Unified criteria combining Investment in Plant & Machinery AND Annual Turnover for both Manufacturing and Services:
    - Micro: Investment $\le$ Rs 1 Crore AND Turnover $\le$ Rs 5 Crore.
    - Small: Investment $\le$ Rs 10 Crore AND Turnover $\le$ Rs 50 Crore.
    - Medium: Investment $\le$ Rs 50 Crore AND Turnover $\le$ Rs 250 Crore.
    - Ratio: Turnover threshold is exactly 5 times the Investment threshold.
    - Export turnover is EXCLUDED when calculating the turnover limit.
  - *Outcome*: Seamless graduation of enterprises on Udyam portal without losing fiscal incentives.
  - *Exam Trap*: Under the revised 2020 definition, the distinction between manufacturing enterprises and service enterprises was completely ELIMINATED; both are governed by identical composite thresholds.

### Chapter E11: Infrastructure, Logistics & PM Gati Shakti
- **Station E11-S1: PM Gati Shakti National Master Plan & National Logistics Policy (NLP 2022)**
  - *Trigger*: High national logistics cost (14% of GDP compared to 8% in developed nations) caused by departmental planning silos.
  - *Mechanism*: GIS-based spatial coordination platform developed by BISAG-N integrating 16 ministries; 6 pillars (Comprehensiveness, Prioritization, Optimization, Synchronization, Analytical, Dynamic).
  - *Logistics Enablers*: Unified Logistics Interface Platform (ULIP API integration), Ease of Logistics (ELOG), Multi-Modal Logistics Parks (MMLPs).
  - *Outcome*: Slashing logistics costs to single digits by 2030; seamless cargo multimodal transfer.
  - *MP Specificity*: Indore Multi-Modal Logistics Park (MMLP) developed under Gati Shakti framework.
  - *Exam Trap*: PM Gati Shakti is NOT a separate capital expenditure budget head; it is a digital GIS-based coordination platform to synchronize existing infrastructure schemes.

### Chapter E12: External Sector, Foreign Trade & Foreign Exchange
- **Station E12-S1: Balance of Payments Architecture**
  - *Trigger*: Systematic accounting of economic transactions between residents and non-residents.
  - *Mechanism*:
    - Current Account: Balance of Trade (Merchandise exports minus imports) + Balance of Invisibles (Services, remittances, income).
    - Capital Account: Foreign Direct Investment (FDI), Foreign Portfolio Investment (FPI), External Commercial Borrowings (ECB), NRI deposits.
    - Foreign Exchange Reserves: Foreign Currency Assets (FCA) + Gold + Special Drawing Rights (SDR) + Reserve Tranche Position (RTP) in IMF.
  - *Outcome*: Forex reserves exceeding \$650 billion, providing 11+ months of import cover.
  - *Exam Trap*: Remittances from Indian diaspora abroad are categorized as Current Account Private Transfers (Invisibles), NOT Capital Account flows.

---

## 3. High-Yield Question Bank for MPPSC Economics (Paper III)

### 3.1 Model 3-Markers
1. **Effective Revenue Deficit**: Introduced by Finance Act 2012; defined as Revenue Deficit minus grants for the creation of capital assets; isolates consumptive revenue deficit from capital grants given to states.
2. **Standing Deposit Facility (SDF)**: An uncollateralized liquidity absorption window introduced by RBI in 2022 under amended Section 17 of RBI Act; forms the floor of the LAF corridor (25 bps below Repo Rate).
3. **Core Inflation**: A measure of inflation that strips away volatile food and fuel/energy prices from the Consumer Price Index to capture underlying long-term price trends.
4. **Composite Criteria for MSME**: Unified classification implemented on 1 July 2020 combining investment in plant/machinery and annual turnover for both manufacturing and services, with export turnover excluded.
5. **Divisible Pool (Article 270)**: The net proceeds of all Union taxes and duties that are constitutionally shared with the states on the recommendation of the Finance Commission, excluding cesses and surcharges.

### 3.2 Model 5-Markers
1. **Explain the working of the Monetary Policy Committee (MPC) in India.**
   - *Statutory Basis*: Constituted under Section 45ZB of the RBI Act 1934 following 2016 amendments.
   - *Composition*: 6 members (RBI Governor as ex-officio Chairperson, RBI Deputy Governor in charge of monetary policy, one RBI officer, and 3 external economists appointed by the Central Government).
   - *Mandate*: Maintain retail headline inflation at 4% with a tolerance band of +/- 2% (2% to 6%) while supporting economic growth.
   - *Voting Rule*: Decisions taken by majority vote; each member has one vote; Governor holds a casting vote in the event of a tie; individual votes and rationale published in minutes after 14 days.

2. **Differentiate between Physical Infrastructure and Digital Public Infrastructure (DPI) in India's economic growth.**
   - *Physical Infrastructure*: Roads, railways, ports, airports (PMGSY, Bharatmala, Sagarmala); capital-intensive with long gestation periods; reduces transport logistics costs and freight transit times.
   - *Digital Public Infrastructure (DPI)*: The 'India Stack' comprising Aadhaar (Identity), UPI (Instant payment rails), and DigiLocker (Data exchange); low marginal cost with immediate scale; expanded financial inclusion to over 50 crore Jan Dhan accounts and revolutionized digital retail transactions.

### 3.3 Model 11-Markers
1. **Critically examine the recommendations of the 15th Finance Commission and their implications for state fiscal autonomy with special reference to Madhya Pradesh.**
   - *Introduction*: 15th FC (chaired by N.K. Singh) recommended vertical and horizontal tax devolution for 2021-2026 amid post-pandemic stress and the abolition of Planning Commission.
   - *Vertical Devolution*: Retained devolution share at 41% (adjusted from 42% of 14th FC to account for newly created UTs of J&K and Ladakh).
   - *Horizontal Devolution Criteria*: Balanced equity (Income distance 45%, Area 15%, 2011 Population 15%) with efficiency (Forest & Ecology 10%, Demographic Performance 12.5%, Tax effort 2.5%).
   - *Implications for Madhya Pradesh*:
     - MP's share fixed at 7.85% of the divisible pool, maintaining its position among top recipient states due to high forest cover and large geographic area.
     - Revenue deficit grants denied as MP maintained fiscal discipline; performance-based grants awarded for power sector reforms and urban local bodies.
   - *Emerging Tensions*: Proliferation of Central cesses and surcharges (Article 271) which do not enter the divisible pool, effectively reducing actual central tax transfers below 32%.
   - *Conclusion*: While the 15th FC stabilized vertical devolution, the growing reliance on non-shareable cesses requires institutional rebalancing to preserve federal fiscal balance.

---

### Chapter E13: Financial Markets & Banking System
- **Station E13-S1: Money Market vs Capital Market Instruments**
  - *Trigger*: Short-term liquidity management vs long-term capital formation.
  - *Mechanism*: Money Market (Treasury Bills, Commercial Paper, Certificates of Deposit, Call Money, CBLO/TREPS regulated by RBI) vs Capital Market (Equities, Debentures, G-Secs, Derivatives regulated by SEBI under SEBI Act 1992).
  - *Outcome*: Deepening of corporate debt markets and retail participation via mutual funds (SIPs).
  - *Exam Trap*: Commercial Paper (CP) is an unsecured money market instrument issued by corporations; Certificate of Deposit (CD) is issued by commercial banks.
- **Station E13-S2: Banking Sector Reforms & Non-Performing Assets (NPAs)**
  - *Trigger*: Twin Balance Sheet problem (stressed corporate balance sheets and stressed bank loan portfolios).
  - *Mechanism*: Insolvency and Bankruptcy Code 2016 (IBC - time-bound resolution via NCLT within 330 days); National Asset Reconstruction Company Limited (NARCL - Bad Bank); Prompt Corrective Action (PCA) framework.
  - *Outcome*: Scheduled commercial bank gross NPAs declined from 11.2% (2018) to multi-year low of below 2.8% (March 2024); bank balance sheets sanitized.
  - *Exam Trap*: Under IBC 2016, the Committee of Creditors (CoC) requires a 66% majority vote to approve a corporate insolvency resolution plan, NOT a simple majority.

### Chapter E14: Labor, Employment & Skill Development
- **Station E14-S1: Labor Market Structure & Types of Unemployment**
  - *Trigger*: High workforce growth vs informal economy dominance (over 85% informal employment).
  - *Mechanism*: Types of unemployment:
    - Disguised unemployment: Marginal productivity of labor is zero (pervasive in rural agriculture).
    - Structural unemployment: Mismatch between skills possessed and skills demanded by modern industry.
    - Frictional unemployment: Temporary transition period between jobs.
    - Cyclical unemployment: Caused by business cycle downturns.
  - *Periodic Labour Force Survey (PLFS)*: Conducted by NSO; measures Usual Status (ps+ss) and Current Weekly Status (CWS); Labour Force Participation Rate (LFPR), Worker Population Ratio (WPR), Unemployment Rate (UR).
  - *Outcome*: Female LFPR rose significantly from 23.3% (2017-18) to 37.0% (2022-23); national UR fell to 3.2%.
  - *Exam Trap*: Disguised unemployment is characterized by zero marginal productivity; removing workers does not reduce total output.

### Chapter E15: Foreign Capital, FDI & Balance of Payments
- **Station E15-S1: Foreign Direct Investment (FDI) vs Foreign Portfolio Investment (FPI)**
  - *Trigger*: Capital account liberalization to augment domestic investment.
  - *Mechanism*: Arvind Mayaram Committee definition:
    - FDI: Foreign investment of 10% or more in the equity shares of an Indian listed company, or any investment in unlisted equity; long-term, non-debt creating, involves management control.
    - FPI: Foreign investment of less than 10% in equity shares; short-term, liquid, "hot money" driven by yield differentials.
    - Routes: Automatic Route (RBI notification) vs Government Route (administrative ministry approval via Foreign Investment Facilitation Portal - FIFP, replacing FIPB).
  - *Outcome*: Cumulative FDI inflows exceeding \$1 trillion since 2000; services, computer software/hardware, and telecommunications lead inflows.
  - *Exam Trap*: FIPB (Foreign Investment Promotion Board) was abolished in May 2017; FDI under the government approval route is now processed by the respective sectoral administrative ministries.

### Chapter E16: Madhya Pradesh Economic Structure & GSDP Overview
- **Station E16-S1: Structural Transformation of MP Economy**
  - *Trigger*: Historically designated as a BIMARU state with low per capita income and poor infrastructure.
  - *Mechanism*: Agricultural revolution post-2005 through canal irrigation expansion, 24x7 rural electricity supply (Feeder Separation under Atal Jyoti Yojana), and transparent MSP wheat procurement.
  - *Outcome*: Real GSDP growth consistently averaging 6% to 8%; state per capita income at current prices reached Rs 1,40,583 (2023-24); primary sector accounts for 43.8% of GSDP.
  - *Exam Trap*: In the sectoral composition of Madhya Pradesh GSDP, the Primary sector (43.8%) is LARGER than the Tertiary sector (31.5%) and Secondary sector (24.7%), unlike the national economy where Services dominate.

### Chapter E17: Madhya Pradesh Agriculture, Horticulture & Livestock
- **Station E17-S1: Agrarian Performance & Seven Krishi Karman Awards**
  - *Trigger*: Water management in semi-arid Bundelkhand and Malwa regions.
  - *Mechanism*: Expanded net irrigated area from 7.5 million hectares to over 14 million hectares; Sharbati wheat, Chinnor rice, Malwa soyabean dominance; 11 Agro-Climatic Zones; Bhavantar Bhugtan Yojana price deficiency payment scheme.
  - *Outcome*: MP emerged as India's leading wheat exporting and soyabean producing state.
  - *Exam Trap*: Bhavantar Bhugtan Yojana did NOT procure physical crops; it deposited the price difference between MSP and the actual wholesale modal mandi price directly into farmers' bank accounts.

### Chapter E18: Madhya Pradesh Industrial Development & SEZs
- **Station E18-S1: Industrial Clusters & Single Window System**
  - *Trigger*: Landlocked geographic location and lack of deep-sea port connectivity.
  - *Mechanism*: Industrial corridors:
    - Delhi-Mumbai Industrial Corridor (DMIC): Pithampur-Dhar-Mhow node.
    - Pithampur: Automotive and pharma hub (over 100 auto-ancillary units, NATRAX high-speed test track).
    - Mandideep: Graphite electrodes, engineering, textiles.
    - Malanpur: Defense manufacturing and electronics.
    - MP Industrial Development Corporation (MPIDC) operating Invest MP single-window clearance portal.
  - *Outcome*: Inflow of pharmaceutical and automotive investments; establishment of dry ports and Inland Container Depots (ICDs) at Pithampur, Mandideep, and Malanpur.
  - *Exam Trap*: Madhya Pradesh has multiple operational Inland Container Depots (ICDs) that function as dry ports for customs clearance, mitigating the state's landlocked disadvantage.

### Chapter E19: Madhya Pradesh Infrastructure: Energy, Roads & Logistics
- **Station E19-S1: Power Generation & Renewable Energy Transition**
  - *Trigger*: Chronic peak power deficits transformed into surplus power state.
  - *Mechanism*: Installed capacity exceeding 29,000 MW (thermal, hydro, solar, wind):
    - MP Power Generating Company Limited (MPPGCL).
    - Rewa Ultra Mega Solar Power Project (750 MW).
    - Omkareshwar Floating Solar Project (600 MW).
    - Sanchi Solar City (Raisen).
    - Road Infrastructure: Madhya Pradesh Road Development Corporation (MPRDC); Narmada Pragathipath (Narmada Expressway), Atal Pragathipath (Chambal Expressway), Vindhya Expressway.
  - *Outcome*: 24x7 electricity supply for domestic consumers and 10 hours daily dedicated power for agricultural pumps.
  - *Exam Trap*: The Rewa Solar Project was the first in India to supply power to an institutional customer outside the state (Delhi Metro Rail Corporation - DMRC).

### Chapter E20: Human Development & Social Sector in MP
- **Station E20-S1: Health, Education & Multidimensional Deprivation**
  - *Trigger*: High Infant Mortality Rate (IMR) and Maternal Mortality Ratio (MMR) in rural and tribal pockets.
  - *Mechanism*: State interventions:
    - Ayushman Bharat PM-JAY integration providing Rs 5 lakh annual secondary/tertiary health insurance.
    - CM Rise Schools (9,200 world-class government schools).
    - Special Nutrition Programs addressing malnutrition in Sheopur, Dhar, and Barwani.
  - *Outcome*: Infant Mortality Rate in MP declined from 62 per 1,000 live births (2011) to 43 (SRS bulletin); 2.30 crore citizens escaped multidimensional poverty.
  - *Exam Trap*: Infant Mortality Rate (IMR) measures deaths of infants under 1 year of age per 1,000 live births, whereas Under-5 Mortality Rate (U5MR) measures deaths under 5 years of age.

### Chapter E21: Sustainable Development & Environmental Economics
- **Station E21-S1: Green Budgeting, Carbon Markets & Circular Economy**
  - *Trigger*: Climate vulnerability, heatwaves, and ground water depletion.
  - *Mechanism*: MP State Action Plan on Climate Change (SAPCC); promotion of organic farming (Mandla certified organic district); conservation of wetlands (Bhoj, Sirpur, Yashwant Sagar, Sakhya Sagar).
  - *Outcome*: Expansion of carbon sink capacity; clean energy share reaching 30% of total generation.
  - *Exam Trap*: Green GDP deducts the economic value of natural capital depletion and environmental degradation from conventional GDP.

---

## 3. Forensic Matrix for the 16 Narrative SVGs

Auditor 2 must verify all 16 narrative SVGs in `economy/assets/generated/infographics/narratives/`:
1. `E01-P01`: Structural transition flowchart (Agriculture -> Industry -> Services GVA shares).
2. `E02-P01`: National Income accounting equation tree ($GDP_{MP}$ to $NNP_{FC}$).
3. `E03-P01`: NITI Aayog organizational architecture and bottom-up cooperative federalism model.
4. `E04-P01`: Multidimensional Poverty Index (MPI) 12-indicator weighted matrix.
5. `E05-P01`: Budgetary classification accounts (Revenue vs Capital receipts and expenditures).
6. `E06-P01`: 15th Finance Commission horizontal devolution formula weights.
7. `E07-P01`: Monetary Policy transmission corridor (Repo, SDF, MSF).
8. `E08-P01`: CPI vs WPI commodity basket comparison chart.
9. `E09-P01`: Agricultural price policy ($A2+FL$ vs $C2$ cost concepts).
10. `E10-P01`: Revised MSME composite criteria matrix (Investment vs Turnover).
11. `E11-P01`: PM Gati Shakti GIS multi-modal connectivity network.
12. `E12-P01`: Balance of Payments ledger (Current vs Capital accounts).
13. `E13-P01`: Banking sector NPA resolution cycle under IBC 2016.
14. `E14-P01`: Labor market indicators flowchart (LFPR, WPR, Unemployment).
15. `E15-P01`: Foreign capital investment channels (FDI automatic vs approval route).
16. `E16-P01`: Madhya Pradesh GSDP sectoral composition and growth trajectory.

Every narrative SVG must satisfy:
- XML well-formedness: Passes `xml.etree.ElementTree.parse()`.
- Zero dashes: Strictly 0 em-dashes and 0 en-dashes.
- Substantive `<desc>`: Must describe exact economic indicators, statutory formulas, and institutional mechanisms.
- Semantic color coding: Accessible contrast ratios matching book CSS standards.

---

## 4. MPPSC Economics Mains Model Answer Rubrics (50 High-Yield Questions)

### Module 1: National Income & Planning
- **3-Marker: Gross Value Added (GVA)**
  - *Model Answer*: The measure of total output of goods and services produced in an economy after deducting intermediate consumption costs; measured at basic prices by NSO.
- **3-Marker: Base Year of GDP**
  - *Model Answer*: The benchmark year against which constant price output is calculated to eliminate inflationary distortions; current Indian base year is 2011-12.
- **5-Marker: Differentiate between Centralized Planning and NITI Aayog's Indicative Planning.**
  - *Model Answer*:
    - **Planning Commission:** Top-down command planning model; uniform Five-Year Plans; allocated financial grants to states under discretionary powers; state involvement limited to NDC approval.
    - **NITI Aayog:** Bottom-up indicative planning; Think Tank fostering cooperative federalism; Governing Council includes all Chief Ministers; publishes competitive performance indices; does not allocate financial grants.
- **11-Marker: Discuss the structural challenges confronting the Indian economy in achieving a $5-trillion GDP by 2030.**
  - *Model Structure*:
    - *Introduction*: India's current GDP is \$3.75 trillion; reaching \$5 trillion requires sustained 7-8% real annual growth.
    - *Manufacturing Stagnation*: Manufacturing GVA share remains stuck at 15-17%, missing the National Manufacturing Policy target of 25%; automated industrial growth creates jobless growth.
    - *Agricultural Productivity & Disguised Unemployment*: 45% workforce trapped in low-income agriculture.
    - *Infrastructure Logistics Deficit*: High logistics cost (14% of GDP) vs global 8% benchmark.
    - *Female Labor Force Participation*: Under 37% female LFPR, underutilizing half the potential demographic dividend.
    - *Public Capital Expenditure & Fiscal Deficit*: Balancing capex expansion with FRBM fiscal deficit glide path to 4.5%.
    - *Conclusion*: A comprehensive push combining PM Gati Shakti, PLI schemes, skilling missions, and labor law codes is essential to propel India into a high-income developed nation by 2047.

### Module 2: Monetary Policy & Banking
- **3-Marker: Reverse Repo Rate**
  - *Model Answer*: The interest rate at which commercial banks park their surplus liquidity with the Reserve Bank of India on a short-term collateralized basis.
- **3-Marker: Marginal Standing Facility (MSF)**
  - *Model Answer*: An overnight borrowing window introduced by RBI in 2011 allowing scheduled commercial banks to borrow emergency funds up to a specified percentage of NDTL against SLR securities at a penal interest rate.
- **5-Marker: Explain the working of the Insolvency and Bankruptcy Code (IBC 2016).**
  - *Model Answer*:
    - **Objective:** Time-bound resolution of corporate insolvency, maximization of asset value, and preservation of corporate entity.
    - **Institutional Pillars:** National Company Law Tribunal (NCLT) as adjudicating authority, Insolvency Professionals (IPs), and Information Utilities (IU).
    - **Resolution Process:** Creditors initiate Corporate Insolvency Resolution Process (CIRP); 180-day deadline extendable to 330 days; Committee of Creditors (CoC) approves plan with 66% voting majority.
    - **Outcome:** Substantially reduced resolution time and raised creditor recovery rates from stressed assets.

### Module 3: Madhya Pradesh Economy
- **3-Marker: Sharbati Wheat GI Tag**
  - *Model Answer*: Premium wheat variety native to Sehore and Vidisha districts of Madhya Pradesh; awarded Geographical Indication tag in 2023; recognized for golden sheen, round grain, and high protein content.
- **3-Marker: Atal Jyoti Yojana (MP)**
  - *Model Answer*: State power infrastructure initiative implementing rural feeder separation, ensuring 24x7 uninterrupted domestic power supply and 10 hours daily dedicated power for agricultural irrigation pumps.
- **5-Marker: Describe the industrial significance of the Pithampur Industrial Cluster in Madhya Pradesh.**
  - *Model Answer*:
    - **Detroit of India:** Premier automotive manufacturing hub located in Dhar district, hosting major vehicle manufacturers and auto-ancillary units.
    - **NATRAX Facility:** Features National Automotive Test Tracks with an 11.3 km oval high-speed track (longest in Asia) for vehicle certification.
    - **Pharmaceutical Hub:** World-class pharmaceutical production units exporting generic medicines globally.
    - **Inland Container Depot:** Multi-modal dry port connectivity facilitating direct customs clearance and containerized rail freight to western seaports.

---

---

## 5. Comprehensive MPPSC Economics Mains Model Answer Repositories (40 Questions)

### 5.1 Fiscal Policy, Budgeting & Public Debt
- **3-Marker: Fiscal Consolidation**
  - *Model Answer*: The policy process of reducing government fiscal deficits and sovereign debt accumulation toward sustainable levels through expenditure rationalization and tax base broadening.
- **3-Marker: Non-Tax Revenue**
  - *Model Answer*: Sovereign recurring revenues earned by the government from sources other than taxes, including interest receipts on public loans, dividends from public enterprises, and administrative user fees.
- **3-Marker: Fiscal Drag**
  - *Model Answer*: An economic condition where inflation pushes individual taxpayers into higher income tax brackets, reducing disposable income and aggregate demand without any deliberate tax rate hike.
- **5-Marker: Examine the significance of the Fiscal Responsibility and Budget Management (FRBM) Act 2003.**
  - *Model Answer*:
    - **Statutory Mandate:** Institutionalized fiscal discipline by legally binding the Central Government to reduce fiscal deficit and revenue deficit through inter-generational equity.
    - **Targets:** Eliminated monetization of deficits (printing money for budget deficits via ad-hoc treasury bills); targeted fiscal deficit reduction to 3 percent of GDP.
    - **N.K. Singh Committee (2017):** Replaced pure deficit targets with Debt-to-GDP anchor (60 percent combined: 40 percent Center, 20 percent States).
    - **Escape Clause:** Permitted flexibility during national security crises, pandemics, and agricultural collapse.

### 5.2 Banking, Monetary Transmission & Financial Inclusion
- **3-Marker: Statutory Liquidity Ratio (SLR)**
  - *Model Answer*: The minimum percentage of net demand and time liabilities (NDTL) that commercial banks must maintain in liquid assets like gold, government securities, and cash before extending credit.
- **3-Marker: Cash Reserve Ratio (CRR)**
  - *Model Answer*: The percentage of net demand and time liabilities that commercial banks must hold in cash reserves with the Reserve Bank of India, earning zero interest.
- **3-Marker: Prompt Corrective Action (PCA) Framework**
  - *Model Answer*: An early regulatory intervention framework by RBI invoked when a bank breaches predefined thresholds of Capital Adequacy (CRAR), Net NPA ratios, or Return on Assets (RoA).
- **5-Marker: Analyze the role of the Pradhan Mantri Jan Dhan Yojana (PMJDY) in advancing financial inclusion in India.**
  - *Model Answer*:
    - **Universal Banking Access:** Opened over 50 crore zero-balance bank accounts with RuPay debit cards and overdraft facilities.
    - **Direct Benefit Transfer (DBT):** Functions as the foundation of the JAM (Jan Dhan, Aadhaar, Mobile) trinity, ensuring leakage-free welfare transfers.
    - **Gender Inclusion:** Over 55 percent of Jan Dhan account holders are women, stimulating rural savings habits.
    - **Deposit Mobilization:** Mobilized over Rs 2.1 lakh crore in deposits, transforming unbanked rural liquidity into formal banking capital.

### 5.3 Agriculture, Land Reforms & Rural Cooperatives
- **3-Marker: Operation Greens**
  - *Model Answer*: A price stabilization scheme launched by the Ministry of Food Processing Industries for TOP crops (Tomato, Onion, Potato), subsequently expanded to 22 perishable crops (TOTAL).
- **3-Marker: National Agriculture Market (e-NAM)**
  - *Model Answer*: A pan-India electronic trading portal networking existing APMC mandis to create a unified national market for agricultural commodities with transparent online price discovery.
- **3-Marker: Primary Agricultural Credit Society (PACS)**
  - *Model Answer*: Village-level cooperative credit institutions that provide short-term crop loans and agricultural inputs to farmer members; lowest tier of short-term cooperative credit structure.
- **5-Marker: Describe the impact of Land Reforms on Indian agriculture post-independence.**
  - *Model Answer*:
    - **Abolition of Intermediaries:** Zamindari, Jagirdari, and Mahalwari systems abolished, bringing millions of tenant cultivators into direct contact with the state.
    - **Tenancy Reforms:** Enacted statutory rent ceilings, guaranteed security of tenure, and conferred ownership rights on long-standing tenants.
    - **Land Ceilings:** Imposed statutory limits on landholdings to redistribute surplus land; hindered by benami transfers and judicial litigation.
    - **Consolidation of Holdings:** Consolidated fragmented land plots, improving irrigation efficiency and farm mechanization.

### 5.4 Industrial Policy, Disinvestment & Infrastructure
- **3-Marker: National Monetisation Pipeline (NMP)**
  - *Model Answer*: A four-year plan (FY 2022-2025) to unlock the value of brownfield public infrastructure assets (roads, railways, power lines) without transferring asset ownership, targeting Rs 6 lakh crore.
- **3-Marker: Strategic Disinvestment**
  - *Model Answer*: The sale of a substantial portion of government shareholding in a public sector enterprise (50 percent or more) along with the transfer of management control to a private buyer.
- **3-Marker: Production Linked Incentive (PLI) Scheme**
  - *Model Answer*: An industrial incentive scheme providing financial incentives of 4 to 6 percent on incremental sales of manufactured goods in 14 strategic sectors (electronics, pharma, automobiles).
- **5-Marker: Explain the institutional role of DIPAM in public asset management.**
  - *Model Answer*:
    - **Mandate:** Department of Investment and Public Asset Management under the Ministry of Finance manages Central Government equity investments in CPSEs.
    - **Disinvestment Approaches:** Executes minority stake sales (Offer for Sale - OFS, ETFs), strategic disinvestment with management transfer, and public listings (IPOs).
    - **Asset Monetization:** Implements the National Monetisation Pipeline to generate non-debt capital receipts for public infrastructure capex.
    - **Capital Restructuring:** Advises CPSEs on share buybacks, dividend payouts, and bonus issues.

### 5.5 External Sector, Trade & International Institutions
- **3-Marker: Current Account Deficit (CAD)**
  - *Model Answer*: A situation where total imports of goods, services, and transfers exceed total exports of goods, services, and transfers over a specified fiscal period.
- **3-Marker: Special Drawing Rights (SDR)**
  - *Model Answer*: An international reserve asset created by the IMF in 1969; value based on a basket of five major currencies: US Dollar, Euro, Chinese Renminbi, Japanese Yen, and British Pound Sterling.
- **3-Marker: Trade Deficit**
  - *Model Answer*: The negative difference when the value of a country's merchandise imports exceeds the value of its merchandise exports over a given timeframe.
- **5-Marker: Contrast Foreign Direct Investment (FDI) with Foreign Portfolio Investment (FPI).**
  - *Model Answer*:
    - **Investment Horizon:** FDI is long-term capital investment in productive enterprises; FPI represents short-term liquid capital invested in financial securities.
    - **Management Control:** FDI involves 10 percent or more equity stake with voting power and active management oversight; FPI holds less than 10 percent equity with zero management involvement.
    - **Economic Stability:** FDI brings technological transfer and physical capital; FPI is volatile "hot money" sensitive to global interest rate fluctuations.
    - **Entry Route:** FDI enters via automatic or government routes; FPI operates through SEBI-registered foreign institutional channels.

---

## 6. Quantitative Forensic Reconciliation Matrix for Auditor 2

Auditor 2 must audit every statistical figure in the Economy Volume against this official baseline:

| Macroeconomic / State Metric | Official Baseline Figure | Source Document & Authority |
|---|---|---|
| National Real GDP Growth (FY 2023-24) | 8.2 percent | National Statistical Office (NSO), MoSPI |
| National Projected GDP Growth (FY 2024-25) | 6.5 to 7.0 percent | Economic Survey of India 2023-24 |
| Union Fiscal Deficit Target (FY 2024-25) | 4.9 percent of GDP | Union Budget 2024-25, Ministry of Finance |
| Union Capital Expenditure Outlay (FY 2024-25) | Rs 11,11,111 crore | Union Budget 2024-25, Ministry of Finance |
| Flexible Inflation Targeting CPI Anchor | 4.0 percent (+/- 2.0 percent) | Section 45ZA, RBI Act 1934 |
| Madhya Pradesh Total State Budget (FY 2024-25) | Rs 3,65,067 crore | MP State Budget 2024-25, Finance Department |
| Madhya Pradesh Real GSDP Growth (FY 2023-24) | 6.8 percent | MP Economic Survey 2023-24 |
| Madhya Pradesh Nominal GSDP (FY 2024-25 Est.) | Rs 15.01 lakh crore | MP State Budget 2024-25 Speech |
| MP GSDP Primary Sector Share | 43.8 percent | MP Economic Survey 2023-24 |
| MP GSDP Secondary Sector Share | 24.7 percent | MP Economic Survey 2023-24 |
| MP GSDP Tertiary Sector Share | 31.5 percent | MP Economic Survey 2023-24 |
| MP Multidimensional Poverty Exit Count | 2.30 crore citizens | NITI Aayog National MPI Report 2023 |
| MP Multidimensional Poverty Headcount Drop | 41.34% to 15.10% | NITI Aayog National MPI Report 2023 |
| National Multidimensional Poverty Exit Count | 24.82 crore citizens | NITI Aayog National MPI Report 2023 |
| Ladli Behna Yojana Monthly Transfer | Rs 1,250 per beneficiary | Women and Child Development Department, MP |
| Ladli Behna Yojana State Budget Outlay | Rs 18,984 crore | MP State Budget 2024-25 |
| 15th Finance Commission Horizontal Share for MP | 7.85 percent of Divisible Pool | 15th Finance Commission Final Report (2021-26) |

---

---

## 7. Production Narrative SVG XML Reference Templates

Auditor 2 must verify that all narrative SVGs match the following exact architectural templates:

### 7.1 Template: E04-P01 Multidimensional Poverty Index (MPI) Matrix
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="INFOG-E04-P01-multidimensional-poverty-mpi-title INFOG-E04-P01-multidimensional-poverty-mpi-desc">
  <title id="INFOG-E04-P01-multidimensional-poverty-mpi-title">E04 P01 Multidimensional Poverty Index Architecture</title>
  <desc id="INFOG-E04-P01-multidimensional-poverty-mpi-desc">Educational infographic flowchart detailing NITI Aayog Multidimensional Poverty Index (MPI) with 3 dimensions and 12 indicators for MPPSC Economics.</desc>
  <defs>
    <linearGradient id="bg-sky-e04" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e04" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e04)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">NATIONAL MULTIDIMENSIONAL POVERTY INDEX (MPI) FRAMEWORK</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Alkire-Foster Methodology: 3 Equal-Weighted Dimensions &amp; 12 Standardized Deprivation Indicators</text>

  <!-- Dimension 1: Health (Weight 1/3) -->
  <g transform="translate(45, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="172" y="27" fill="#991B1B" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">HEALTH DIMENSION (WEIGHT: 1/3)</text>
    <rect x="15" y="55" width="315" height="65" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="75" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">1. Nutrition (Weight 1/6):</text>
    <text x="25" y="93" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Under-nutrition in children (stunting,</text>
    <text x="25" y="109" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">wasting) or low BMI in adults.</text>
    <rect x="15" y="128" width="315" height="65" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="148" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">2. Child &amp; Adolescent Mortality (1/12):</text>
    <text x="25" y="166" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Any child under 18 years died in the</text>
    <text x="25" y="182" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">family in the last 5 years.</text>
    <rect x="15" y="201" width="315" height="65" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="221" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">3. Maternal Health (Weight 1/12):</text>
    <text x="25" y="239" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Woman gave birth without skilled</text>
    <text x="25" y="255" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">medical assistance or missed 4 ANCs.</text>
  </g>

  <!-- Dimension 2: Education (Weight 1/3) -->
  <g transform="translate(425, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">EDUCATION DIMENSION (WEIGHT: 1/3)</text>
    <rect x="15" y="65" width="315" height="90" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1"/>
    <text x="25" y="88" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">4. Years of Schooling (Weight 1/6):</text>
    <text x="25" y="110" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Not a single household member aged 10</text>
    <text x="25" y="128" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">years or older has completed 6 years of</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">formal school education.</text>
    <rect x="15" y="170" width="315" height="90" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1"/>
    <text x="25" y="193" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">5. School Attendance (Weight 1/6):</text>
    <text x="25" y="215" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Any school-age child is not attending</text>
    <text x="25" y="233" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">school up to the age at which he or</text>
    <text x="25" y="251" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">she would complete class 8.</text>
  </g>

  <!-- Dimension 3: Standard of Living (Weight 1/3) -->
  <g transform="translate(805, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">LIVING STANDARDS (WEIGHT: 1/3)</text>
    <rect x="15" y="52" width="315" height="215" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="72" fill="#065F46" font-family="Arial, sans-serif" font-size="11" font-weight="bold">7 Indicators (Each Weighted 1/21):</text>
    <text x="25" y="92" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">6. Cooking Fuel (Dung, wood, charcoal)</text>
    <text x="25" y="112" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">7. Sanitation (Unimproved pit or shared)</text>
    <text x="25" y="132" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">8. Drinking Water (Distance &gt; 30 mins)</text>
    <text x="25" y="152" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">9. Electricity (No electric connection)</text>
    <text x="25" y="172" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">10. Housing (Kutcha floor, wall or roof)</text>
    <text x="25" y="192" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">11. Assets (No vehicle, TV, phone, fridge)</text>
    <text x="25" y="212" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">12. Bank Account (No formal account)</text>
    <text x="25" y="235" fill="#047857" font-family="Arial, sans-serif" font-size="11" font-weight="bold">Deprivation Threshold: Score &gt;= 33.33%</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(45, 405)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="1105" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MADHYA PRADESH MULTIDIMENSIONAL POVERTY TRANSFORMATION (2013-14 TO 2022-23)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Historical Exit:</tspan> Exactly <tspan fill="#047857" font-weight="bold">2.30 crore citizens</tspan> in Madhya Pradesh escaped multidimensional poverty over nine years.</text>
    <text x="20" y="74" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Headcount Collapse:</tspan> The state poverty headcount ratio plummeted from <tspan fill="#DC2626" font-weight="bold">41.34%</tspan> to <tspan fill="#047857" font-weight="bold">15.10%</tspan> (drop of 26.24 percentage points).</text>
    <text x="20" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Tribal Surge:</tspan> Deepest improvements achieved in historically lagging tribal districts of Alirajpur, Barwani, and Jhabua.</text>
    <text x="20" y="118" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Key Policy Drivers: PM Awas Yojana (Housing), Jal Jeevan Mission (Water), and PM Ujjwala Yojana (Clean Fuel).</text>
  </g>

  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. MPI is an arithmetic composite of Headcount Ratio (H) and Intensity of Poverty (A): MPI = H x A.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. A household is identified as multidimensionally poor if its weighted deprivation score is equal to or greater than 33.33% (one-third).</text>
</svg>
```

---

### 7.2 Template: E03-P01 NITI Aayog Cooperative Federalism Architecture
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="INFOG-E03-P01-niti-aayog-cooperative-title INFOG-E03-P01-niti-aayog-cooperative-desc">
  <title id="INFOG-E03-P01-niti-aayog-cooperative-title">E03 P01 NITI Aayog Cooperative Federalism</title>
  <desc id="INFOG-E03-P01-niti-aayog-cooperative-desc">Educational infographic flowchart illustrating NITI Aayog governance structure and cooperative federalism for MPPSC Economics.</desc>
  <defs>
    <linearGradient id="bg-sky-e03" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e03" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e03)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">NITI AAYOG: INSTITUTIONAL ARCHITECTURE &amp; COOPERATIVE FEDERALISM</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Transition from Centralized Planning Commission to Bottom-up Policy Think Tank (1 January 2015)</text>

  <!-- Box 1: Governing Council -->
  <g transform="translate(45, 105)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1"/>
    <text x="172" y="27" fill="#1E40AF" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">GOVERNING COUNCIL</text>
    <rect x="15" y="60" width="315" height="85" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>
    <text x="25" y="85" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Apex Decision-Making Body:</text>
    <text x="25" y="105" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Prime Minister of India (Chairperson)</text>
    <text x="25" y="125" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Chief Ministers of all States</text>
    <text x="25" y="145" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Lt. Governors of Union Territories</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="25" y="190" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Core Philosophy:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">States are equal partners; replaces the</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">one-size-fits-all model with tailor-made</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">state-specific developmental strategies.</text>
  </g>

  <!-- Box 2: Organizational Hubs -->
  <g transform="translate(425, 105)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">TWO OPERATIONAL HUBS</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="85" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">1. Team India Hub:</text>
    <text x="25" y="105" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Leads state engagement; dedicated state</text>
    <text x="25" y="123" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">support teams representing each state's</text>
    <text x="25" y="141" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">interests in central policymaking.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="190" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">2. Knowledge &amp; Innovation Hub:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Builds think-tank capabilities; conducts</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">cutting-edge research; incubates good</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">governance best practices across states.</text>
  </g>

  <!-- Box 3: Strategic Planning Framework -->
  <g transform="translate(805, 105)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FFFBEB" stroke="#D97706" stroke-width="1"/>
    <text x="172" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">POLICY TIMELINE HORIZONS</text>
    <rect x="15" y="55" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="78" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">15-Year Vision Document:</text>
    <text x="25" y="98" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Long-term societal and economic goals.</text>
    <rect x="15" y="128" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="151" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">7-Year National Strategy:</text>
    <text x="25" y="171" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Mid-term policy implementation roadmap.</text>
    <rect x="15" y="201" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="224" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">3-Year Action Agenda:</text>
    <text x="25" y="244" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Short-term operational program targets.</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(45, 405)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="1105" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">COMPETITIVE &amp; COOPERATIVE FEDERALISM INDICES (EXAM HIGH PRIORITY)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">SDG India Index:</tspan> Ranks states on 16 Sustainable Development Goals, fostering competitive progress.</text>
    <text x="20" y="74" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Aspirational Districts Programme (ADP):</tspan> Transforms 112 lagging districts; Barwani, Khandwa, and Singrauli in MP.</text>
    <text x="20" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Aspirational Blocks Programme (ABP):</tspan> Devolved grassroots governance across 500 blocks nationally.</text>
    <text x="20" y="118" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Zero Financial Allocation: Unlike Planning Commission, NITI Aayog does not allocate funds to states.</text>
  </g>

  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. NITI Aayog is a non-statutory, extra-constitutional body created by a Cabinet resolution on 1 January 2015.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. The Prime Minister is the ex-officio Chairperson; Vice-Chairperson is appointed by the Prime Minister.</text>
</svg>
```

### 7.3 Template: E06-P01 15th Finance Commission Devolution Weights
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="INFOG-E06-P01-fc-devolution-formula-title INFOG-E06-P01-fc-devolution-formula-desc">
  <title id="INFOG-E06-P01-fc-devolution-formula-title">E06 P01 15th Finance Commission Devolution Formula</title>
  <desc id="INFOG-E06-P01-fc-devolution-formula-desc">Educational infographic flowchart showing 15th Finance Commission vertical and horizontal tax devolution formula for MPPSC Economics.</desc>
  <defs>
    <linearGradient id="bg-sky-e06" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e06" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e06)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">15TH FINANCE COMMISSION: DEVOLUTION ARCHITECTURE (2021-2026)</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">N.K. Singh Committee: 41% Vertical Devolution &amp; 6 Weighted Horizontal Allocation Criteria</text>

  <!-- Column 1: Vertical Devolution -->
  <g transform="translate(45, 105)" filter="url(#shadow-e06)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">VERTICAL DEVOLUTION (41%)</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>
    <text x="25" y="85" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Divisible Pool Allocation:</text>
    <text x="25" y="108" fill="#047857" font-family="Arial, sans-serif" font-size="16" font-weight="bold">41% to States (2021-2026)</text>
    <text x="25" y="130" fill="#4B5563" font-family="Arial, sans-serif" font-size="11">1% adjustment from 42% (14th FC)</text>
    <text x="25" y="146" fill="#4B5563" font-family="Arial, sans-serif" font-size="11">for newly created UTs of J&amp;K and Ladakh.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="25" y="190" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Excluded from Divisible Pool:</text>
    <text x="25" y="210" fill="#DC2626" font-family="Arial, sans-serif" font-size="11">• Cesses and surcharges (Article 271)</text>
    <text x="25" y="228" fill="#DC2626" font-family="Arial, sans-serif" font-size="11">• Cost of central tax collection</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Effective state share is around 30-32%.</text>
  </g>

  <!-- Column 2: Horizontal Equity Criteria -->
  <g transform="translate(425, 105)" filter="url(#shadow-e06)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">EQUITY CRITERIA (75%)</text>
    <rect x="15" y="55" width="315" height="65" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="78" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">1. Income Distance: 45.0%</text>
    <text x="25" y="98" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Difference from highest per capita state (Goa/Har).</text>
    <rect x="15" y="128" width="315" height="65" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="151" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">2. Area: 15.0%</text>
    <text x="25" y="171" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Recognizes higher cost of administrative delivery.</text>
    <rect x="15" y="201" width="315" height="65" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="224" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">3. Population (2011 Census): 15.0%</text>
    <text x="25" y="244" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">1971 census data dropped completely.</text>
  </g>

  <!-- Column 3: Efficiency & Ecology Criteria -->
  <g transform="translate(805, 105)" filter="url(#shadow-e06)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FFFBEB" stroke="#D97706" stroke-width="1"/>
    <text x="172" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">EFFICIENCY &amp; ECOLOGY (25%)</text>
    <rect x="15" y="55" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="78" fill="#92400E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">4. Forest &amp; Ecology: 10.0%</text>
    <text x="25" y="98" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Dense forest canopy compensation (Benefits MP).</text>
    <rect x="15" y="128" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="151" fill="#92400E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">5. Demographic Performance: 12.5%</text>
    <text x="25" y="171" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Rewards states that controlled fertility rate (TFR).</text>
    <rect x="15" y="201" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="224" fill="#92400E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">6. Tax Effort: 2.5%</text>
    <text x="25" y="244" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Rewards higher own-tax revenue mobilization.</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(45, 405)" filter="url(#shadow-e06)">
    <rect x="0" y="0" width="1105" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MADHYA PRADESH TAX DEVOLUTION SHARE: 7.85% OF DIVISIBLE POOL</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Fourth Largest Recipient:</tspan> Madhya Pradesh receives 7.85% of total central tax devolution, following UP, Bihar, and West Bengal.</text>
    <text x="20" y="74" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Forest Multiplier:</tspan> Holding India's largest forest cover (77,493 sq km) maximized MP's score under Forest &amp; Ecology (10% weight).</text>
    <text x="20" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Area Advantage:</tspan> Second largest geographical area in India (3.08 lakh sq km) contributed heavily under the Area criterion (15% weight).</text>
    <text x="20" y="118" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Zero Revenue Deficit Grant: MP was not awarded post-devolution revenue deficit grants due to sound fiscal management.</text>
  </g>

  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Finance Commission is constituted every 5 years by the President under Article 280 of the Constitution.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. 16th Finance Commission was constituted in December 2023 under Dr. Arvind Panagariya for the 2026-2031 award period.</text>
</svg>
```

---

### 7.4 Template: E07-P01 Monetary Policy Transmission Corridor
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="INFOG-E07-P01-monetary-corridor-title INFOG-E07-P01-monetary-corridor-desc">
  <title id="INFOG-E07-P01-monetary-corridor-title">E07 P01 RBI Monetary Policy Transmission Corridor</title>
  <desc id="INFOG-E07-P01-monetary-corridor-desc">Educational infographic flowchart detailing the Reserve Bank of India policy rates, LAF corridor, and transmission mechanism for MPPSC Economics.</desc>
  <defs>
    <linearGradient id="bg-sky-e07" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e07" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e07)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">RESERVE BANK OF INDIA: MONETARY POLICY LAF CORRIDOR</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Liquidity Adjustment Facility: Upper Ceiling (MSF), Policy Anchor (Repo), and Floor (SDF)</text>

  <!-- Box 1: MSF Ceiling -->
  <g transform="translate(45, 105)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="172" y="27" fill="#991B1B" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">UPPER CEILING: MSF RATE</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="85" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Marginal Standing Facility:</text>
    <text x="25" y="108" fill="#DC2626" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Repo Rate + 25 bps (6.75%)</text>
    <text x="25" y="130" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Emergency overnight borrowing window</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">for commercial banks facing cash mismatch.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="190" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">SLR Dip Allowance:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Banks can borrow overnight funds by</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">dipping up to 2% into statutory SLR</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">quota portfolio at penal interest.</text>
  </g>

  <!-- Box 2: Policy Repo Anchor -->
  <g transform="translate(425, 105)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">POLICY ANCHOR: REPO RATE</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="25" y="85" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Key Policy Benchmark:</text>
    <text x="25" y="108" fill="#1E40AF" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Repo Rate: 6.50%</text>
    <text x="25" y="130" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">The rate at which RBI lends short-term</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">liquidity to banks against G-Sec collateral.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="25" y="190" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Transmission to Real Economy:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">External Benchmark Lending Rate (EBLR)</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">directly links retail home and auto loans</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">to policy repo rate fluctuations.</text>
  </g>

  <!-- Box 3: SDF Floor -->
  <g transform="translate(805, 105)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">LOWER FLOOR: SDF RATE</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="85" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Standing Deposit Facility:</text>
    <text x="25" y="108" fill="#047857" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Repo Rate - 25 bps (6.25%)</text>
    <text x="25" y="130" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Introduced in April 2022 to replace</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">fixed-rate reverse repo as operational floor.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="190" fill="#065F46" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Collateral-Free Absorption:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">RBI absorbs surplus bank liquidity</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">WITHOUT pledging any government securities,</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">preserving RBI's sovereign asset buffer.</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(45, 405)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="1105" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">FLEXIBLE INFLATION TARGETING (FIT) REGIME (SECTION 45ZA RBI ACT)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Inflation Anchor:</tspan> Central Government in consultation with RBI set target at <tspan fill="#047857" font-weight="bold">4.0% CPI Headline Inflation</tspan>.</text>
    <text x="20" y="74" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Tolerance Band:</tspan> Permissible corridor of <tspan font-weight="bold">+/- 2.0%</tspan> (Lower tolerance limit: <tspan fill="#1E40AF" font-weight="bold">2.0%</tspan>, Upper tolerance limit: <tspan fill="#DC2626" font-weight="bold">6.0%</tspan>).</text>
    <text x="20" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Failure Condition:</tspan> If inflation remains above 6% or below 2% for <tspan font-weight="bold">three consecutive quarters</tspan>, RBI must submit report to Parliament.</text>
    <text x="20" y="118" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Monetary Policy Committee (MPC): 6-member body meets bi-monthly to fix repo rate by majority vote.</text>
  </g>

  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. The width of the LAF policy corridor is 50 basis points (MSF is 25 bps above Repo, SDF is 25 bps below Repo).</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Standing Deposit Facility (SDF) empowers RBI to absorb unlimited liquidity without providing government securities as collateral.</text>
</svg>
```

---

### 7.5 Template: E21-P01 Green Budgeting & Sustainable Transition
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="INFOG-E21-P01-green-economy-title INFOG-E21-P01-green-economy-desc">
  <title id="INFOG-E21-P01-green-economy-title">E21 P01 Green Budgeting and Carbon Neutrality Architecture</title>
  <desc id="INFOG-E21-P01-green-economy-desc">Educational infographic flowchart detailing India's Panchamrit climate commitments, Sovereign Green Bonds, and MP green energy transition for MPPSC Economics.</desc>
  <defs>
    <linearGradient id="bg-sky-e21" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e21" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e21)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#065F46"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">SUSTAINABLE DEVELOPMENT: PANCHAMRIT &amp; GREEN FINANCE</text>
  <text x="50" y="72" fill="#A7F3D0" font-family="Arial, sans-serif" font-size="14">COP26 Net Zero 2070 Commitments, Sovereign Green Bonds &amp; Madhya Pradesh Clean Energy Pacesetters</text>

  <!-- Box 1: Panchamrit Commitments -->
  <g transform="translate(45, 105)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">PANCHAMRIT CLIMATE TARGETS</text>
    <rect x="15" y="55" width="315" height="215" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="75" fill="#065F46" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Five Sovereign Pledges (COP26):</text>
    <text x="25" y="95" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">1. 500 GW Non-Fossil Energy capacity by 2030.</text>
    <text x="25" y="115" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">2. 50% Energy requirements from Renewables.</text>
    <text x="25" y="135" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">3. Cut projected Carbon Emissions by 1 billion tonnes.</text>
    <text x="25" y="155" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">4. Reduce Carbon Intensity of GDP by &gt; 45%.</text>
    <text x="25" y="175" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">5. Achieve NET ZERO Carbon Emissions by 2070.</text>
    <text x="25" y="200" fill="#047857" font-family="Arial, sans-serif" font-size="11" font-weight="bold">LiFE Mission: Lifestyle for Environment</text>
  </g>

  <!-- Box 2: Sovereign Green Bonds -->
  <g transform="translate(425, 105)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">SOVEREIGN GREEN BONDS (SGrBs)</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1"/>
    <text x="25" y="85" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Framework &amp; Issuance:</text>
    <text x="25" y="105" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Issued by RBI on behalf of Government;</text>
    <text x="25" y="123" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">proceeds ring-fenced for public projects</text>
    <text x="25" y="141" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">reducing carbon intensity.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1"/>
    <text x="25" y="190" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Eligible Green Sectors:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">• Renewable Energy (Solar, Wind, Hydro)</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">• Clean Transportation (Metro, EV charging)</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">• Climate Resilient Agriculture &amp; Water</text>
  </g>

  <!-- Box 3: MP Green Landmarks -->
  <g transform="translate(805, 105)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FFFBEB" stroke="#D97706" stroke-width="1"/>
    <text x="172" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">MADHYA PRADESH GREEN PACE</text>
    <rect x="15" y="55" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="78" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Sanchi: First Solar City:</text>
    <text x="25" y="98" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Net-zero urban grid; 3 MW solar plant.</text>
    <rect x="15" y="128" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="151" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Omkareshwar Floating Solar:</text>
    <text x="25" y="171" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">600 MW capacity; saves reservoir water.</text>
    <rect x="15" y="201" width="315" height="65" rx="6" fill="#FEF3C7" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="224" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Rewa Mega Solar Project:</text>
    <text x="25" y="244" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">750 MW landmark; powers Delhi Metro.</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(45, 405)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="1105" height="135" rx="10" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <text x="20" y="26" fill="#065F46" font-family="Arial, sans-serif" font-size="14" font-weight="bold">CIRCULAR ECONOMY &amp; GREEN BUDGETING PRINCIPLES</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Green GDP:</tspan> Deducts economic cost of environmental degradation and resource depletion from conventional GDP.</text>
    <text x="20" y="74" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Carbon Credit Trading Scheme (CCTS):</tspan> Established under Energy Conservation (Amendment) Act 2022 to price carbon.</text>
    <text x="20" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Natural Capital Accounting:</tspan> Ministry of Statistics implements EnviStats India framework aligning with UN SEEA standards.</text>
    <text x="20" y="118" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">MP Forest Carbon Sinks: 77,493 sq km forest cover absorbs over 10% of India's terrestrial carbon footprint.</text>
  </g>

  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Sovereign Green Bonds issued in India adhere to the Green Bond Principles of the International Capital Market Association (ICMA).</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Panchamrit climate targets form the basis of India's updated Nationally Determined Contributions (NDCs) under Paris Agreement.</text>
</svg>
```

---

## 8. Forensic Verification Gate and Execution Command

Before committing or releasing any economy chapter module or narrative SVG, Auditor 2 must run:
```powershell
python -m unittest discover -s economy/work/tests
python tools/nodash.py
```
**Exit Condition**: 100% compliance across all 37 test cases, zero em-dashes and zero en-dashes.

---

## 4. Acceptance Verification Protocol

Run the economy verification suite:
```powershell
python -m unittest discover -s economy/work/tests
python tools/nodash.py
```
**Exit Condition**: 37 of 37 unit tests passing, zero dashes across all narrative SVGs and chapter modules.
