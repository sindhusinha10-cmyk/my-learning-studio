# Research Brief 02: Economics Macro Identities, Crises and MPPSC Mains

**Volume:** 4, Indian and Madhya Pradesh Economy  
**Use:** Research dossier for subsequent chapter integration. Figures and administrative scheme details should be rechecked against the latest MoSPI, RBI, Union and Madhya Pradesh publications before a dated edition is frozen.

## Part 1. Macro identities and valuation bridges

### 1.1 Valuation bridge: production, income and depreciation

The labels identify both the boundary of production and the valuation basis. Keep the bridge in this order:

1. **GVA at Basic Prices** records the value added by resident producing units. For each producer, output at basic prices less intermediate consumption at purchasers' prices gives GVA at basic prices. Product taxes and product subsidies are not included in the basic-price value of output.
2. **GDP at Market Prices** adds taxes on products and subtracts subsidies on products from aggregate GVA at basic prices:

   `GDP_MP = GVA_basic + taxes_on_products - subsidies_on_products`

   Equivalently, `GDP_MP = GVA_basic + net taxes on products`. Do not casually substitute all production taxes and subsidies for product taxes and subsidies in this bridge. In the national accounts sequence, other taxes less other subsidies on production help bridge factor-cost and basic-price concepts, not basic prices to market prices.
3. **Gross National Product at Market Prices (GNP_MP)** adjusts domestic production for primary income crossing the national boundary:

   `GNP_MP = GDP_MP + NFIA`

   `NFIA = primary income receivable by residents from the rest of the world - primary income payable to non-residents`

   GDP is territorial: production within the domestic economic territory. GNP, now commonly presented as gross national income (GNI) in the System of National Accounts, is residence based.
4. **Net National Product at Market Prices (NNP_MP)** deducts consumption of fixed capital, commonly called depreciation in exam shorthand:

   `NNP_MP = GNP_MP - CFC`
5. **Factor-cost conversion, for the traditional examination identity:** factor cost is obtained by removing net taxes on production and products from market prices. Define `NIT = all relevant taxes on production and imports - corresponding subsidies`. Then:

   `GDP_FC = GDP_MP - NIT`

   `GNP_FC = GDP_FC + NFIA`

   `NNP_FC = GNP_FC - CFC`

   `NNP_FC` is the traditional textbook measure called **National Income**.

MoSPI's contemporary national accounts release emphasizes GVA at basic prices and GDP at market prices; factor-cost aggregates are legacy analytical concepts, not the principal headline valuation in the current presentation. For a strict MoSPI table, follow the table's stated valuation and terminology. The compact textbook bridge from GVA basic to GDP market uses net product taxes; the broader factor-cost conversion uses net taxes on production and imports. Do not conflate these two adjustments.

### 1.2 Worked example and the no-double-depreciation check

Given: `GDP_FC = 100`, `CFC = 10`, `NFIA = +5`.

1. `GNP_FC = GDP_FC + NFIA = 100 + 5 = 105`.
2. `NNP_FC = GNP_FC - CFC = 105 - 10 = 95`.
3. The cross-check is `NNP_FC = GDP_FC + NFIA - CFC = 100 + 5 - 10 = 95`.

Depreciation is subtracted **once**. It is not subtracted once to obtain GNP and again to obtain NNP. GNP is a gross aggregate, so step 1 adds NFIA without deducting depreciation. The sole gross-to-net conversion occurs in step 2. If a question instead supplies NDP, do not deduct depreciation again when moving to NNP: `NNP = NDP + NFIA`.

### 1.3 RBI monetary aggregates: definitions and boundary warning

Use the RBI's published definitions and the exact statistical series relevant to the question. The core components are:

- **Reserve Money (M0):** currency in circulation + bankers' deposits with the RBI + other deposits with the RBI. In RBI balance-sheet presentations, this is the monetary base. Currency in circulation includes notes and coins held by the public and cash held in bank vaults; it is not the same as currency with the public.
- **M1 (narrow money):** currency with the public + demand deposits with the banking system + other deposits with the RBI.
- **M2:** M1 + savings deposits with post office savings banks.
- **M3 (broad money):** M1 + time deposits with the banking system. It is the common broad-money indicator in India.

**Critical distinction:** `Currency with the public = currency in circulation - cash held by banks`. Currency in circulation is the wider RBI-issued currency measure, whereas currency with the public excludes banks' vault cash. Neither is a synonym for reserve money. RBI has introduced revised monetary aggregate compilation reflecting institutional and instrument coverage; cite the applicable RBI handbook / Database on Indian Economy table and vintage when reproducing a table. Do not silently mix older textbook formulae with a revised series.

## Part 2. Real-world crisis case studies

### 2.1 India's 1991 balance of payments crisis

**Trigger.** By 1990-91, India faced a severe external payments squeeze. The Gulf crisis raised the oil import bill and disrupted remittances, while political instability, weak confidence and accumulated fiscal and external imbalances impaired access to fresh financing. Foreign exchange reserves fell to a level commonly described as sufficient for roughly two weeks of imports, often rounded in exam material to about 15 days. This is an approximate historical description, not a single universally reported daily observation; use the RBI's period-end reserve series for a precise date-specific figure.

**Emergency mechanism.** In May 1991, the Reserve Bank of India arranged to pledge and move 20 tonnes of gold to the Union Bank of Switzerland to raise foreign currency. In July 1991, a further 47 tonnes were shipped to the Bank of England under a separate transaction. These were collateralised financing operations, not a sale of India's entire gold stock. They demonstrated how acute the immediate liquidity constraint had become and helped secure bridge foreign exchange.

**Stabilisation and adjustment.** The new government devalued the rupee in two steps in July 1991, tightened fiscal policy and initiated trade, industrial and investment reforms. India sought IMF support. The IMF approved a stand-by arrangement in 1991 and an arrangement under the Compensatory and Contingency Financing Facility. The reform programme combined immediate balance-of-payments stabilisation with structural changes, including industrial delicensing, trade liberalisation and a more open exchange-rate regime. It is imprecise to describe this as one undifferentiated IMF-imposed programme: the authorities designed and implemented domestic policy measures alongside IMF-supported financing and commitments.

**Outcome and lesson.** The crisis was contained, imports and payments were maintained, and subsequent reforms changed the structure of the economy. The gold transactions remain a vivid indicator of vulnerability, but the longer lesson is about external buffers, credible macroeconomic management, export capacity and the sequencing of adjustment. For MPPSC, distinguish the 20-tonne UBS pledge in May from the 47-tonne Bank of England shipment in July, and distinguish the liquidity emergency from the longer reform process.

### 2.2 IL&FS collapse and the 2018 NBFC liquidity freeze

**Trigger and structure.** Infrastructure Leasing & Financial Services (IL&FS) was a large infrastructure-finance group with a complex network of holding, operating and project entities. Infrastructure assets generate cash over long periods and may face construction, regulatory and toll-revenue uncertainty. Parts of the group's financing structure relied on shorter-tenor borrowing, including commercial paper and other market instruments. Where short-term obligations fund long-gestation assets, refinancing must remain available until project cash flows mature. That maturity and liquidity mismatch becomes dangerous when lenders doubt repayment capacity.

**Event and transmission.** In 2018, IL&FS group entities began defaulting on obligations. The defaults and rating downgrades damaged confidence in the group's governance, disclosures and ability to meet near-term liabilities. Investors and mutual funds became more cautious about commercial paper and other short-term debt issued by NBFCs and housing finance companies. Funding did not vanish uniformly, but riskier and less transparent borrowers faced a sharp increase in borrowing costs, reduced rollover access and tighter liquidity. Since many NBFCs funded loans to firms, small businesses, vehicle buyers and households through market borrowing, the repricing propagated to credit supply and economic activity.

**Institutional response.** The Union government moved the National Company Law Tribunal for intervention; the tribunal superseded the IL&FS board in October 2018 and a new board was appointed to resolve the group. RBI strengthened supervision and liquidity oversight of NBFCs, while the broader response included resolution and asset-sale efforts. The IL&FS episode exposed weaknesses in group complexity, risk assessment, maturity transformation and the assumption that market funding would always roll over.

**Assessment.** This was a prominent catalyst and confidence shock in the NBFC liquidity squeeze, not the sole cause of every later credit slowdown. Distinguish liquidity risk, inability to roll over obligations on time, from solvency risk, where asset value is insufficient to cover liabilities. Long-term infrastructure needs long-term capital, transparent project cash flows, robust governance and liability structures matched to asset duration. Avoid describing all NBFCs as insolvent or claiming that the collapse alone caused the entire slowdown.

## Part 3. Madhya Pradesh state economy and schemes

### 3.1 Krishi Karman recognition: trajectory, mechanisms and caution

Madhya Pradesh received the Krishi Karman Award repeatedly for foodgrain production performance, often summarised as seven awards in the period of the national award scheme. The award should be presented as recognition of measured production and productivity performance in the relevant category and year, not as proof that one intervention alone caused the outcome. Confirm the exact years and category against Ministry of Agriculture award lists before inserting a year-by-year table.

**Plausible enabling channels:**

1. **Irrigation and Narmada basin infrastructure.** Expansion of canal networks and irrigation projects, alongside groundwater and local water-conservation works, reduced dependence on uncertain rainfall in command areas and supported a more reliable crop calendar. Benefits varied by command-area completion, distribution infrastructure, water access and crop choice. Avoid implying that all of MP's agricultural growth came from Narmada canals.
2. **Power and irrigation access.** The Jyotigram model is associated principally with Gujarat's feeder separation and rural power reforms. It must not be attributed to Madhya Pradesh as a state programme. For MP, discuss state-specific agricultural feeders, rural electrification and power supply reforms only with a dated official source. Reliable power can lower irrigation uncertainty, but also raises concerns around groundwater extraction and fiscal subsidy costs.
3. **Price-risk intervention.** Madhya Pradesh's **Bhavantar Bhugtan Yojana**, introduced in 2017, aimed to compensate eligible farmers for the gap between a notified model price and the market/modal price for selected crops, rather than universally buying all produce at MSP. Its rationale was to support market sales while cushioning price falls. Design and implementation issues included benchmark-price selection, market-price manipulation risks, registration and sale verification, payment timing, and the gap between the scheme's reference price and an individual farmer's realised price. It is not a procurement scheme equivalent to FCI's physical procurement.
4. **Other contributors.** Improved seed, extension, mechanisation, procurement support for wheat, roads, market access and favourable rainfall also shaped outcomes. A sound answer uses a multi-causal explanation and separates output growth from farmer income growth.

### 3.2 Mukhyamantri Ladli Behna Yojana: socio-economic mechanism

The Madhya Pradesh scheme provides eligible women with a recurring cash transfer paid directly into a linked bank account, subject to the scheme's current eligibility rules and payment amount. The amount and conditions have changed over time and must be date-stamped from the latest state order.

**Transmission chain:** public transfer to beneficiary account, greater control over liquid resources, spending on food, health, education, transport and household essentials, then local demand for goods and services. Where recipients face liquidity constraints and spend a high share of additional income locally, the first-round consumption effect can support kirana shops, local services and small producers. This is a plausible multiplier channel, not a measured causal estimate unless supported by a rigorous evaluation.

**Inclusion channels:** an account-based DBT can make women's receipt of public benefits more visible, encourage account use and improve direct access to formal finance. Actual empowerment depends on whether the beneficiary controls the account and PIN, can access a nearby banking correspondent, receives the full transfer on time, and has accessible grievance redress. A bank transfer alone does not guarantee intra-household bargaining power or financial literacy.

**Fiscal and design appraisal:** assess coverage, exclusion and inclusion errors, payment regularity, inflation-adjusted adequacy, fiscal opportunity cost, and complementarity with nutrition, health, skills, livelihoods and public services. Cash support can ease immediate constraints; it cannot substitute for employment, quality services or women's safety and asset ownership. For an exam answer, frame the scheme as social protection and a potential local-demand stimulus, while clearly distinguishing intended mechanisms from proven outcomes.

## Part 4. MPPSC mains model answers

### 4.1 Three-marker: Effective Revenue Deficit

**Answer, 18 words:** Effective Revenue Deficit is revenue deficit minus grants for creation of capital assets, indicating revenue expenditure financing non-capital transfers.

### 4.2 Five-marker: MSP procurement and FCI buffer storage

**Answer, 50 words, four points:**

1. Procurement remains concentrated in selected crops and states, excluding many farmers from MSP support.
2. Smallholders face access, quality, transport and payment delays.
3. Open-ended procurement distorts crop choice, groundwater use and fiscal costs.
4. FCI faces uneven capacity, carrying costs, ageing stocks and wastage; decentralised buying, scientific storage and transparent norms are vital.

### 4.3 Eleven-marker: PM Gati Shakti and logistics costs

**Introduction:** India's logistics costs are often cited near 14 percent of GDP, but estimates vary by methodology and year. The policy objective is efficient, reliable multimodal logistics, not a guaranteed numerical fall to single digits.

**Institutional mechanism:** PM Gati Shakti, launched in 2021, provides a GIS-based National Master Plan integrating infrastructure data across ministries and states. Its 7 engines include roads, railways, airports, ports, mass transport, waterways and logistics infrastructure. Network planning, multimodal connectivity, common data layers and project monitoring can identify missing links, reduce duplication, improve last-mile access and support coordinated clearances. The National Logistics Policy complements it through process reform, digital systems and logistics performance measures. Neither platform by itself builds infrastructure or removes land, financing and execution constraints.

**Madhya Pradesh logistics nodes:** MP's landlocked position makes east-west and north-south freight links central. Relevant nodes and corridors include the Western Dedicated Freight Corridor's Madhya Pradesh interface around the Ratlam region, the Delhi-Mumbai Industrial Corridor influence around Pithampur and Indore, the Indore-Mhow logistics and industrial belt, Bhopal, Jabalpur and Gwalior freight demand, and road-rail links to ports and neighbouring states. Specific PM Gati Shakti project status should be checked against the latest official map; these are strategic connectivity references, not a claim that every node is a notified hub.

**Conclusion:** Integrated mapping can lower avoidable time, inventory and transshipment costs and attract investment. Single-digit logistics costs require completed multimodal links, competitive freight markets, warehousing, reliable data, skilled operators and credible measurement. Evaluate outcomes through transit time, reliability and cost per tonne-kilometre, not aspiration alone.

## Source and verification ledger

Primary references for final editorial verification: MoSPI, National Accounts Statistics and methodology notes; RBI, Handbook of Statistics on the Indian Economy and monetary aggregates documentation; RBI Annual Reports for 1990-91 and 1991-92; IMF country programme documentation for India in 1991; NCLT orders and IL&FS resolution disclosures; Ministry of Agriculture and Farmers Welfare Krishi Karman award records; Madhya Pradesh government scheme orders and budget documents; Department for Promotion of Industry and Internal Trade, PM Gati Shakti and National Logistics Policy material; Economic Survey and Union Budget documents. Cite document, table/page and vintage in the production chapter rather than relying on this short ledger.
