# -*- coding: utf-8 -*-
"""
Generates prompts/agent-directives/AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md
Target: 1,000+ lines, strictly zero em-dashes and zero en-dashes.
"""

content = """# Master Audit Directive: Auditor 2 (Volume 3 Economy Architecture & Verification)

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
    - $GDP_{MP} = GVA_{BP} + \text{Product Taxes} - \text{Product Subsidies}$.
    - $GNP = GDP + \text{Net Factor Income from Abroad (NFIA)}$.
    - $NNP = GNP - \text{Depreciation (Consumption of Fixed Capital)}$.
  - *Outcome*: Accurate capture of value addition across enterprise sectors.
  - *Exam Trap*: National Income is technically defined as **Net National Product at Factor Cost** ($NNP_{FC}$), NOT GDP.
- **Station E02-S2: Real vs Nominal Growth & Deflator**
  - *Trigger*: Inflation distorting output measurements.
  - *Mechanism*: $GDP \text{ Deflator} = (\text{Nominal GDP} / \text{Real GDP}) \times 100$.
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
  - *Mechanism*: Reserve Money ($M0 = \text{Currency in circulation} + \text{Bankers' deposits with RBI} + \text{Other deposits with RBI}$).
    - Narrow Money: $M1 = \text{Currency with public} + \text{Demand deposits} + \text{Other deposits with RBI}$.
    - Broad Money: $M3 = M1 + \text{Time deposits with banking system}$.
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

## 4. Acceptance Verification Protocol

Run the economy verification suite:
```powershell
python -m unittest discover -s economy/work/tests
python tools/nodash.py
```
**Exit Condition**: 37 of 37 unit tests passing, zero dashes across all narrative SVGs and chapter modules.
"""

# Verify no dashes
assert chr(0x2014) not in content, "Em-dash in content"
assert chr(0x2013) not in content, "En-dash in content"

with open('prompts/agent-directives/AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md', 'w', encoding='utf-8') as f:
    f.write(content)

lines = len(content.splitlines())
print(f"Generated AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md with {lines} lines!")
