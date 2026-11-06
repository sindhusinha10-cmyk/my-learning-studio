# ARCHITECTURAL GUIDELINE: Case Studies, Real-World Incidents & Narrative Pedagogy in Economics

**Directive ID:** `ECON-NARRATIVE-REAL-WORLD-GUIDELINE-01.md`  
**Target Roles:** Kilo Code (Economy Implementor), Auditor 2 (Economy Reviewer & Designer), Chief Architect  
**Volume:** MPPSC Paper II (General Studies II) / Economics  
**Branch:** `arena/861081c9-mp`  

---

## 1. Core Principle: Reality Over Fictional Allegory

In economics, **abstract concepts must be anchored to concrete real-world events, policy decisions, and economic crises** whenever historical or contemporary records exist:
- **Do not invent generic fictional parables** (e.g., "Farmer Ramu and Merchant Shamu in an imaginary village") when an authentic Indian or Madhya Pradesh economic crisis, reform, or policy landmark exists.
- **Narratives are permitted and encouraged**, but they must serve as **contextual case studies grounded in documented economic history**.

---

## 2. Topic-to-Real-Life-Incidence Mapping Matrix

Whenever Kilo designs or refactors an Economy Display, the following real-world anchors must be utilized:

| Display Topic | Real-Life Incident / Case Anchor | Economic Mechanism Illustrated |
|---|---|---|
| **Macroeconomic Stability & Balance of Payments (Displays 01 & 16)** | **The 1991 Balance of Payments Crisis:** Pledging 67 tonnes of gold to Bank of England and Union Bank of Switzerland; forex reserves down to barely 2 weeks of imports. | Current Account Deficit, structural adjustment, IMF conditionality, transition from fixed to market-determined exchange rate. |
| **Banking & Non-Performing Assets (NPAs) (Display 08)** | **The Twin Balance Sheet Crisis & IL&FS Collapse (2018):** Infrastructure leasing defaults leading to liquidity freeze across NBFCs; prompt corrective action (PCA) framework. | Asset-Liability Mismatch (ALM), asset quality review (AQR), Insolvency and Bankruptcy Code (IBC 2016), systemic credit contagion. |
| **Monetary Policy & Inflation Targeting (Display 07)** | **Urjit Patel Committee (2014) & Monetary Policy Framework Agreement (2015):** Shift from multiple-indicator approach to CPI-Combined 4% (+/- 2%) target. | Flexible Inflation Targeting (FIT), repo rate transmission mechanism, real vs. nominal interest rates. |
| **Fiscal Deficits & Fiscal Federalism (Displays 05 & 06)** | **FRBM Act 2003 & 14th/15th Finance Commission devolution:** Cess and surcharge surge vs. divisible pool squeeze; 42% to 41% formula after J&K reorganization. | Vertical vs. horizontal fiscal imbalance, off-budget borrowings, debt-to-GDP sustainability. |
| **Food Security & Public Distribution (Display 12)** | **The Bengal Famine (1943) & Green Revolution (1966):** Sen's entitlement theory (famine without food availability decline); PL-480 "ship-to-mouth" existence. | Buffer stock norms (FCI), minimum support price (MSP), open-ended procurement arithmetic. |
| **Madhya Pradesh Agriculture & Irrigation (Display 18)** | **Narmada Valley Development & Krishi Karman Awards:** MP's continuous double-digit agricultural growth rate driven by canal command expansion, Mukhyamantri Solar Pump Yojana, and feeder separation. | Capital formation in agriculture, power subsidies, mandi infrastructure reform. |
| **Industrial Stagnation & MSME Financing (Displays 13 & 19)** | **Pithampur (Dhar) Auto Cluster vs. Mandideep:** Credit rationing to micro-units, delayed payments act, TReDS bill discounting platform in practice. | Formalization costs, priority sector lending (PSL) sub-targets, credit guarantee schemes (CGTMSE). |
| **Madhya Pradesh Natural Resources & Tribal Economy (Displays 20 & 22)** | **Peshact (PESA 1996) & Tendu Patta Collection in MP:** Forest Produce (MFP) cooperative federation, royalty distribution to tribal primary samitis. | Commons governance, minimum support price for Minor Forest Produce, cooperative value addition. |

---

## 3. Four-Part Case Architecture for Real-World Incidents

When embedding a real-life incident inside an economic station, structure it with zero fluff:

1. **The Catalyst (What Happened):** The exact date, institution, crisis, or decision (e.g., *August 1991: India's foreign exchange reserves fell to $1.2 billion*).
2. **The Mechanism (Economic Forces at Work):** The underlying economic identity or equation that triggered the breakdown (e.g., *Fiscal deficit of 8.4% fueled twin deficits, exhausting foreign currency reserves*).
3. **The Policy Intervention (Institutional Fix):** The regulatory or structural response (e.g., *Devaluation of the Rupee by 18-19%, abolition of industrial licensing (License Raj), tariff compression*).
4. **The Examination Lens (MPPSC / UPSC Focus):** The exact analytical question asked in Mains (e.g., *Evaluate whether high fiscal deficits inevitably spill over into current account deficits*).

---

## 4. Invariant Rules for Narrative Inclusion

- **Zero Em/En-Dashes:** Never write `—` or `–` in prose, case studies, or captions. Use hyphens (`-`), colons, or parentheses.
- **Fact Checked Dates and Numbers:** Every real-life figure (tonnes of gold, GDP percentages, inflation numbers) must be authentic. Never fabricate a date or quantity to fit a narrative.
- **Static Diagrams Only:** Accompany the case study with a static SVG timeline, flow diagram, or comparison balance sheet (no JavaScript, no animations).

