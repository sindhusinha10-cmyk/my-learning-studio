import os
import re

OUTPUT_FILE = "economy/audit/AUDITOR2-STUDYIQ-UPSC-CRUX-FORENSIC-GAP-REPORT.md"
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

with open("scratch/studyiq_page_by_page_extracted.md", "r", encoding="utf-8") as f:
    page_by_page_data = f.read()

# Clean any potential dashes in raw data
page_by_page_data = page_by_page_data.replace("\u2014", "-").replace("\u2013", "-")

header_block = """# Forensic Audit & Gap Report: StudyIQ UPSC Economics Crux vs MPPSC Economy Volume

**Audit Lead**: Chief Repository Architect & Antigravity Orchestrator  
**Auditee**: Volume 3 (Indian & Madhya Pradesh Economy, Displays 01 to 24)  
**External Benchmark**: StudyIQ UPSC Economics Crux (16 Core Reference Modules, 508 Pages)  
**Location in Repository**: `economy/studyiq upsc economics crux/`  
**Governing Standard**: Strict Zero-Dash Invariant (0 em-dashes and 0 en-dashes), Book-Only Static Scope (Semantic HTML5, Print CSS, pure inline SVGs, zero JavaScript).

---

## 1. EXECUTIVE SUMMARY & AUDIT MANDATE

A forensic comparative audit was conducted across all 16 modules (508 pages) of the **StudyIQ UPSC Economics Crux** series against the repository's 23 active Displays in `economy/book/src/`.

### 1.1 Core Diagnostic Findings
1. **Pedagogical Gap in Step-by-Step Mechanism**:
   - While our repository prose is causal and structurally sound, it frequently compresses multi-stage macroeconomic sequences into narrative prose without providing explicit step-by-step mathematical examples, worked numerical tables, or clear causal steppers.
   - *Example*: In National Income (Display 01), StudyIQ breaks down the exact numerical arithmetic of avoiding double counting across Farmer -> Mill -> Baker -> Consumer with intermediate consumption subtractions; in our text, this was summarized without the complete worked balance sheet.
2. **Visual & SVG Explanation Deficit**:
   - Current SVG infographics in `economy/assets/generated/infographics/narratives/` function primarily as summary review cards rather than step-by-step explanatory diagrams.
   - Key analytical curves and schemas are missing from inline display:
     - 2-Sector, 3-Sector, and 4-Sector Circular Flow of Income.
     - The Deficit Cascade Tree (Fiscal Deficit, Revenue Deficit, Effective Revenue Deficit, Primary Deficit).
     - Money Multiplier and Fractional Reserve Banking credit creation sequence.
     - The Monetary Transmission Pipeline (Repo Rate -> Call Money -> MCLR/EBLR -> Investment -> Aggregate Demand -> CPI).
     - Asset Quality Classification Stepper (SMA-0, SMA-1, SMA-2 -> Sub-Standard -> Doubtful 1, 2, 3 -> Loss Asset).
     - Balance of Payments (BoP) Double-Entry Balance Sheet Matrix (Current Account vs Capital Account).
     - Lorenz Curve and Gini Coefficient Area Geometry.
     - Demographic Transition Model 5-Stage Stepper.
     - Four New Labour Codes Comparison Matrix.
3. **Factual & Statutory Precision Gaps**:
   - The repository requires comprehensive explicit hardening of official committee names, base years, statistical weights, and statutory sections:
     - Poverty Committees: Y.K. Alagh (1979, calorie norms 2400/2100), D.T. Lakdawala (1993, state-specific CPI-AL/CPI-IW), Suresh Tendulkar (2009, MRP, basket delinking, 21.9% poverty headcount), C. Rangarajan (2014, 29.5% poverty headcount, MMRP).
     - Fiscal Responsibility: N.K. Singh FRBM Review Committee (2017) targets (60% debt-to-GDP: 40% Centre, 20% States; 3% fiscal deficit).
     - Banking & Finance: Narasimham Committee I (1991) and II (1998); Urjit Patel Committee (2014, Flexible Inflation Targeting); P.J. Nayak Committee (2014, Bank Investment Company).
     - Currency & Convertibility: S.S. Tarapore Committee on Full Capital Account Convertibility (1997 and 2006).
     - Official Base Years: CPI (2012=100, NSO), WPI (2011-12=100, Office of Economic Adviser), GDP (2011-12=100, NSO), IIP (2011-12=100, NSO).
4. **Madhya Pradesh Specific Synthesis Deficit**:
   - StudyIQ provides national UPSC coverage, which must be systematically cross-pollinated with Madhya Pradesh state-level economic realities:
     - MP GSDP sector shares: Primary sector dominates at ~44-47%, Secondary at ~19%, Tertiary at ~34-37%.
     - MP 7-time Krishi Karman Award record, Bhavantar Bhugtan Yojana mechanics, wheat procurement logistics.
     - NITI Aayog Multidimensional Poverty Index: over 2.3 crore citizens lifted out of poverty in MP; stark disparities across Alirajpur, Jhabua, and Barwani.
     - MP PESA Rules 2022 and tribal minor forest produce (Tendu patta collection and Van Dhan Vikas Kendras).
     - MP FRBM Act 2005 compliance, fiscal deficit trajectory, and Ladli Behna Yojana budgetary allocations.

---

## 2. THE 16-MODULE FORENSIC AUDIT & MAPPING MATRIX

The following table summarizes the alignment between the 16 StudyIQ reference modules and our 23 Economics Displays:

| Module File | Pages | Target Display | Key Concept Gaps | Recommended Visual SVG |
|---|---|---|---|---|
| `Basics-of-Economy-4-Final` | 19 | Display 01, 03 | Explicit micro vs macro boundary; production possibility frontier; circular flow | 4-Sector Circular Flow of Income SVG |
| `National-Income-Final` | 22 | Display 01 | Step-by-step GDP calculation methods; GVA vs GDP at basic prices; deflator | National Income Calculation Methods Tree SVG |
| `Money-Final` | 19 | Display 07 | Money aggregates M0-M3; high-powered money; money multiplier math; CBDC | Money Creation & Multiplier Stepper SVG |
| `Inflation-Final-Final` | 27 | Display 02, 07 | CPI vs WPI weights; base effect; Phillips curve; stagflation mechanics | Inflation Typology & Phillips Curve SVG |
| `Monetary-Policy-Final-Final` | 20 | Display 07 | Quantitative vs qualitative tools; MPC mandate (4% +/- 2%); transmission lags | Monetary Policy Transmission Pipeline SVG |
| `Copy-of-Banking-Final-Final` | 61 | Display 08 | SMA classification; NPA resolution (IBC, SARFAESI, Bad Bank); Basel III; PSL | Asset Quality & NPA Resolution Architecture SVG |
| `Financial-Market--FINAL-Final` | 35 | Display 08 | Money vs capital market; T-bills; IPO/FPO; bond yields; SEBI regulations | Financial Market Taxonomy & Debt Instruments SVG |
| `Taxation-FINAL` | 42 | Display 05 | Direct vs indirect taxes; GST input tax credit mechanism; tax buoyancy math | GST Architecture & ITC Flowchart SVG |
| `Budget-and-Fiscal-Policy` | 41 | Display 05, 06 | Revenue vs Capital accounts; Deficit typology; FRBM N.K. Singh targets | Deficit Cascade & Budget Account Tree SVG |
| `Growth-and-Development` | 32 | Display 03, 04 | HDI calculation formula; MPI dimensions & weights; Green GDP; SDGs | HDI & MPI Dimensions Decomposition SVG |
| `Poverty-Inequality--Hunger` | 26 | Display 04 | Poverty committees (Alagh, Lakdawala, Tendulkar, Rangarajan); Lorenz/Gini | Lorenz Curve & Poverty Line Stepper SVG |
| `Inclusive-Growth-FINAL` | 17 | Display 04, 22 | Financial inclusion; India Stack (Aadhaar, UPI, DigiLocker); social capex | Inclusive Growth Architecture SVG |
| `Population-and-Demographic` | 21 | Display 04, 21 | Demographic transition 5 stages; working age window; Census 2011 & TFR | Demographic Transition Model Stepper SVG |
| `Class-24-Unemployment` | 31 | Display 04, 15 | Types of unemployment; PLFS metrics (UPSS, CWS, CDS); 4 Labour Codes | 4 New Labour Codes Consolidated Matrix SVG |
| `Industrial-Policy-and-Mfg` | 55 | Display 13, 14 | IPR 1948 to 1991; MSME Udyam criteria; PLI schemes; PM Gati Shakti; NMP | Industrial Policy Evolution & Logistics Grid SVG |
| `External-Sector-Final` | 40 | Display 16 | BoP accounting (Current vs Capital); CAD; NEER vs REER; WTO & FTAs | Balance of Payments Double-Entry Matrix SVG |

---

## 3. PAGE-BY-PAGE FORENSIC DECOMPOSITION ACROSS ALL 508 PAGES

The following section presents the exhaustive page-by-page mapping and content extraction from all 16 reference modules:

"""

footer_block = """

---

## 4. DETAILED SPECIFICATION OF 16 MISSING EXPLANATORY SVGS

To resolve the visual explanation deficit identified by the user, the repository visual catalog must be expanded with 16 dedicated, standalone explanatory SVGs:

### SVG 01: 4-Sector Circular Flow of Income (Display 01)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E01-CIRCULAR-FLOW.svg`
- **Core Concept**: Shows real flows (goods, services, factor services) and money flows (wages, rent, interest, profit, consumption expenditure) across Households, Firms, Government, and External Sector, with leakages (Savings, Taxes, Imports) and injections (Investment, Government Spending, Exports).
- **Dimensions**: 1200 x 675, role="img", aria-labelledby, semantic colors, zero dashes.

### SVG 02: National Income Aggregates Calculation Tree (Display 01)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E01-NATIONAL-INCOME-TREE.svg`
- **Core Concept**: Stepper showing transitions:
  - GDP to GNP (+ NFIA)
  - Gross to Net (- Depreciation)
  - Factor Cost to Market Price (+ Net Indirect Taxes: Indirect Taxes - Subsidies)
  - GVA at basic prices to GDP at market prices.

### SVG 03: The Deficit Cascade & Budget Account Tree (Display 05 & 06)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E05-DEFICIT-CASCADE.svg`
- **Core Concept**: Hierarchical tree diagram breaking down:
  - Total Receipts: Revenue Receipts (Tax + Non-Tax) vs Capital Receipts (Non-Debt: Disinvestment/Recovery vs Debt: Borrowings).
  - Total Expenditure: Revenue Expenditure vs Capital Expenditure.
  - Deficit Cascade:
    - Revenue Deficit = Revenue Expenditure - Revenue Receipts.
    - Effective Revenue Deficit = Revenue Deficit - Grants for Creation of Capital Assets.
    - Fiscal Deficit = Total Expenditure - (Revenue Receipts + Non-Debt Capital Receipts).
    - Primary Deficit = Fiscal Deficit - Interest Payments.

### SVG 04: Money Creation & Fractional Reserve Banking Stepper (Display 07)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E07-MONEY-MULTIPLIER.svg`
- **Core Concept**: Step-by-step flow showing Initial Cash Deposit of Rs 1,000 in Bank A -> CRR 10% (Rs 100 retained) -> Rs 900 loaned out -> deposited in Bank B -> CRR 10% (Rs 90 retained) -> Rs 810 loaned out... demonstrating Money Multiplier Formula: $m = 1 / \text{CRR}$, generating total credit of Rs 10,000.

### SVG 05: Monetary Policy Transmission Pipeline (Display 07)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E07-TRANSMISSION-PIPELINE.svg`
- **Core Concept**: 5-stage horizontal pipeline:
  - Stage 1: RBI MPC hikes Repo Rate (+50 bps).
  - Stage 2: Money Market rates (Call Money, CBLO/TREPS) adjust instantly.
  - Stage 3: Commercial Banks hike deposit rates and Marginal Cost of Funds Based Lending Rate (MCLR) / External Benchmark Lending Rate (EBLR).
  - Stage 4: Borrowing costs for businesses and home loans rise; credit growth slows.
  - Stage 5: Aggregate consumer and investment demand cools; inflation drops towards 4% target.

### SVG 06: Inflation Measurement & Phillips Curve Dynamics (Display 02)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E02-INFLATION-PHILLIPS.svg`
- **Core Concept**: Side-by-side comparison:
  - Left: CPI (Combined, 2012=100, Food 45.86%, Housing 10.07%, Fuel 6.84%) vs WPI (2011-12=100, Manufactured 64.23%, Primary Articles 22.62%, Fuel & Power 13.15%).
  - Right: Short-Run Phillips Curve (inverse relation between inflation and unemployment) vs Long-Run Vertical Phillips Curve at Non-Accelerating Inflation Rate of Unemployment (NAIRU).

### SVG 07: Asset Quality Classification & NPA Resolution Stepper (Display 08)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E08-ASSET-QUALITY-IBC.svg`
- **Core Concept**: Two-tiered visual framework:
  - Tier 1: Early stress monitoring: SMA-0 (1-30 days overdue), SMA-1 (31-60 days), SMA-2 (61-90 days).
  - Tier 2: Non-Performing Assets: Sub-Standard (NPA <= 12 months), Doubtful (D1: 1-2 yrs, D2: 2-3 yrs, D3: >3 yrs), Loss Asset.
  - Resolution pathways: SARFAESI Act, IBC 2016 (CIRP 180+90 days, CoC 66% vote), NARCL-IDRCL Bad Bank.

### SVG 08: Financial Market Taxonomy & Money Market Instruments (Display 08)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E08-FINANCIAL-MARKETS.svg`
- **Core Concept**: Structural classification of Indian Financial System:
  - Money Market (Short-term <= 1 year, regulated by RBI): Call/Notice Money, Treasury Bills (91, 182, 364 days), Commercial Papers, Certificates of Deposit, Cash Management Bills.
  - Capital Market (Long-term > 1 year, regulated by SEBI): Primary Market (IPO, FPO, Private Placement) vs Secondary Market (BSE, NSE); Equity vs Debt instruments.

### SVG 09: GST Architecture & Input Tax Credit Flowchart (Display 05)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E05-GST-ITC-FLOW.svg`
- **Core Concept**: Value chain diagram with numerical worked example:
  - Raw material supplier sells at Rs 100 + 18% GST = Rs 118 (tax paid: Rs 18).
  - Manufacturer adds value of Rs 50, sells at Rs 150 + 18% GST = Rs 177. Gross tax: Rs 27. Net tax paid: Rs 27 - Rs 18 (ITC) = Rs 9.
  - Retailer adds value of Rs 50, sells at Rs 200 + 18% GST = Rs 236. Gross tax: Rs 36. Net tax paid: Rs 36 - Rs 27 (ITC) = Rs 9.
  - Shows CGST/SGST 50:50 apportionment and IGST cross-utilization rules.

### SVG 10: Lorenz Curve & Gini Coefficient Geometry (Display 04)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E04-LORENZ-GINI.svg`
- **Core Concept**: Geometric plot showing Cumulative Percentage of Population on X-axis and Cumulative Percentage of National Income on Y-axis. 45-degree Line of Perfect Equality. Shaded Area A between equality line and Lorenz Curve, Area B below Lorenz Curve. Formula: $\text{Gini} = A / (A+B)$, explaining values from 0 (perfect equality) to 1 (perfect inequality).

### SVG 11: Poverty Line Committees Evolution Matrix (Display 04)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E04-POVERTY-COMMITTEES.svg`
- **Core Concept**: Chronological comparison stepper:
  - 1979: Y.K. Alagh Committee (Calorie norms: 2400 rural / 2100 urban).
  - 1993: D.T. Lakdawala Committee (State-specific poverty lines using CPI-AL and CPI-IW).
  - 2009: Suresh Tendulkar Committee (Mixed Reference Period, delinked from calories, per capita per day: Rs 27 rural / Rs 33 urban, 21.9% poverty headcount).
  - 2014: C. Rangarajan Committee (Modified Mixed Reference Period, nutritional norms, Rs 32 rural / Rs 47 urban, 29.5% poverty headcount).

### SVG 12: Demographic Transition Model 5-Stage Stepper (Display 04 & 21)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E04-DEMOGRAPHIC-TRANSITION.svg`
- **Core Concept**: Line chart showing Birth Rate, Death Rate, and Total Population over 5 stages:
  - Stage 1: High Stationary (High Birth, High Death).
  - Stage 2: Early Expanding (High Birth, Rapidly Falling Death - Population Explosion).
  - Stage 3: Late Expanding (Falling Birth, Low Death).
  - Stage 4: Low Stationary (Low Birth, Low Death - India's current position, TFR 2.0).
  - Stage 5: Declining (Birth below Death). Highlights India's Demographic Dividend window (2020-2055).

### SVG 13: Four New Labour Codes Consolidated Architecture (Display 04 & 15)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E15-LABOUR-CODES.svg`
- **Core Concept**: 4-column matrix amalgamating 29 legacy Central labor laws:
  - Code on Wages, 2019: Floor wage, universal coverage, timely wage payment.
  - Industrial Relations Code, 2020: Retrenchment threshold raised from 100 to 300 workers, 14-day notice for strikes.
  - Code on Social Security, 2020: Extends social security to gig workers and platform workers.
  - Occupational Safety, Health and Working Conditions Code, 2020: Standardized working hours, annual health checkups, female night shifts with safeguards.

### SVG 14: Industrial Policy Timeline & MSME Classification Grid (Display 13)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E13-INDUSTRIAL-POLICY-MSME.svg`
- **Core Concept**: Top: Historical timeline from IPR 1948 -> IPR 1956 (Schedule A, B, C) -> New Industrial Policy 1991 (LPG). Bottom: Composite MSME criteria table under Udyam (2020):
  - Micro: Investment <= Rs 1 Cr AND Turnover <= Rs 5 Cr.
  - Small: Investment <= Rs 10 Cr AND Turnover <= Rs 50 Cr.
  - Medium: Investment <= Rs 50 Cr AND Turnover <= Rs 250 Cr.

### SVG 15: Balance of Payments Double-Entry Architecture (Display 16)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E16-BOP-ARCHITECTURE.svg`
- **Core Concept**: Complete two-tier accounting matrix:
  - Current Account: Trade Balance (Merchandise Exports - Imports) + Invisibles (Services + Remittances/Transfers + Investment Income).
  - Capital Account: Foreign Investment (FDI + FPI) + External Commercial Borrowings (ECBs) + Banking Capital (NRI Deposits) + External Assistance.
  - Balance: Current Account Deficit (CAD) financed by Capital Account Surplus; residual reflects Change in Foreign Exchange Reserves.

### SVG 16: Madhya Pradesh Economic Geography & Infrastructure Grid (Display 17-23)
- **File**: `economy/assets/generated/infographics/explanatory/SVG-E17-MP-ECONOMIC-GRID.svg`
- **Core Concept**: Spatial map and structural breakdown:
  - Agro-climatic zones and Wheat/Soybean belts.
  - Industrial clusters: Pithampur (Auto & Pharma), Mandideep (Optics & Engineering), Malanpur (Defense & Electronics).
  - Irrigation and River Linking: Narmada Valley canal grid and Ken-Betwa River Interlinking Project.
  - Tribal economy blocks (89 PESA blocks) and minor forest produce marketing.

---

## 5. REPOSITORY ACTION PLAN & HANDOFF TO AUDITOR 2

1. **Directive to Auditor 2**:
   - Inspect the imported StudyIQ modules in `economy/studyiq upsc economics crux/`.
   - Audit the 23 Displays in `economy/book/src/` against the 4-phase pedagogical model (Trigger, Mechanism, Outcome, Exam Trap).
   - Ensure every Display carries clear worked numerical examples for mathematical concepts (GDP, Deficits, Money Multiplier, Tax ITC, BoP balance).
2. **Directive to Kilo (Visual Asset Specialist)**:
   - Render the 16 explanatory SVG specifications detailed in Section 4 into `economy/assets/generated/infographics/explanatory/`.
   - Ensure strict compliance: valid XML, viewBox="0 0 1200 675", role="img", aria-labelledby, semantic CSS, and zero em/en-dashes.
3. **Directive to Cline (Content Assembly)**:
   - Embed the new explanatory SVGs and step-by-step worked equations into the corresponding HTML chapter files in `economy/book/src/`.
   - Run `python -m unittest discover -s economy/work/tests` and `python tools/nodash.py` to maintain 100% green verification.
"""

print("Compiling full report...")
full_content = header_block + page_by_page_data + footer_block

# Final dash check
em_count = full_content.count("\u2014")
en_count = full_content.count("\u2013")
print(f"Dash check: em={em_count}, en={en_count}")
if em_count > 0 or en_count > 0:
    full_content = full_content.replace("\u2014", "-").replace("\u2013", "-")
    print("Cleaned dashes!")

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(full_content)

print(f"Master gap report successfully written to {OUTPUT_FILE}!")
print(f"Total lines: {len(full_content.splitlines())}")
print(f"Total size: {len(full_content)} bytes")

