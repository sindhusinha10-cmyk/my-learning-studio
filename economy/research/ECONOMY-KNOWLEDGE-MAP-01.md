# Economy Volume 4 Knowledge Map

**Volume:** Volume 4 - Indian Economy & Madhya Pradesh State Economy
**Branch:** arena/fee670f7-mp
**Output Target:** `economy/research/ECONOMY-KNOWLEDGE-MAP-01.md`
**Punctuation Standard:** Zero-Dash Rule (0 em-dashes, 0 en-dashes across all text)

---

## 1. Volume Architecture Overview

| Layer | Path | Contents |
|-------|------|----------|
| Source books | `economy/resource/` | 18 deposited PDF resources |
| Research ledgers | `economy/research/` | TOC coverage ledger, number ledger, build provenance ledger |
| Production chapters | `economy/book/src/` | 26 HTML displays (D01-D26) |
| Generated SVGs | `economy/assets/generated/infographics/narratives/` | Narrative infographic SVGs |
| SVG generator | `economy/assets/source/generate_story_infographics.py` | Python script for SVG generation |

---

## 2. Deposited Source Books (18 Resources)

| Slot | Resource ID | Book Title | Author | Pages | Role | OCR Status | Auditor Status |
|------|-------------|------------|--------|-------|------|------------|----------------|
| BK-SLOT-01 | ER-01 | Drishti IAS Indian Economy | Drishti IAS | 274 | DATA | OCR_COMPLETED_PARTIAL | PENDING |
| BK-SLOT-02 | ER-02 | MicroEconomics Handout (PCB9) | Mrunal | 29 | SECONDARY | TEXT_LAYER | PENDING |
| BK-SLOT-03 | ER-03 | Economics | Afreen Ma'am | 89 | DATA | TEXT_LAYER | PENDING |
| BK-SLOT-04 | ER-04 | NCERT Class X: Understanding Economic Development | NCERT | 44 | DATA | OCR_COMPLETED_PARTIAL | PENDING |
| BK-SLOT-05 | ER-05 | Economics Study Notes (Afreen Mam, updated series) | Afreen Mam | 89 | DATA | TEXT_LAYER | PENDING |
| BK-SLOT-06 | ER-06 | Mrunal Economy FAQ Masterfile (PCB5) | Mrunal | 321 | SECONDARY | TEXT_LAYER | PENDING |
| BK-SLOT-07 | ER-07 | Thorpe & Thorpe: Indian Polity and Economy | Edgar Thorpe, Showick Thorpe | 505 | SECONDARY | TEXT_LAYER | PENDING |
| BK-SLOT-08 | ER-08 | Indian Economy for Civil Services | Ramesh Singh | 800 | PRIMARY | TEXT_LAYER | PENDING |
| BK-SLOT-09 | ER-09 | (continuing) | | | | | |
| BK-SLOT-10 | ER-10 | | | | | | |
| BK-SLOT-11 | ER-11 | | | | | | |
| BK-SLOT-12 | ER-12 | Indian Economy: Key Concepts | Sankarganesh Karuppiah | 102 | DATA | TEXT_LAYER | PENDING |
| BK-SLOT-13 | ER-13 | The Indian Economy | Sanjiv Verma | 350 | PRIMARY | TEXT_LAYER | PENDING |
| BK-SLOT-14 | ER-14 | Vision IAS Mains 365 Economy 2020 | Vision IAS | 149 | SECONDARY | TEXT_LAYER | PENDING |
| BK-SLOT-15 | ER-15 | Indian Economy | Vivek Singh | 475 | PRIMARY | TEXT_LAYER | PENDING |
| BK-SLOT-16 | ER-16 | PMF IAS Economic Geography - Mineral Resources | PMF IAS | 168 | DATA | TEXT_LAYER | PENDING |
| BK-SLOT-17 | ER-17 | UPSC Wallah Economics-I | UPSC Wallah | 278 | PRIMARY | TEXT_LAYER | PENDING |
| BK-SLOT-18 | ER-18 | UPSC Wallah Economics-II | UPSC Wallah | 282 | PRIMARY | TEXT_LAYER | PENDING |

---

## 3. Twenty-Six Display Map (D01-D26)

### Phase 1: Foundation & Macro Aggregates (D01-D06)

| Display | File | Title | Core Topics |
|---------|------|-------|-------------|
| D01 | `01-national-income-aggregates.html` | National Income Aggregates | Circular flow of income (four-sector model), GDP identity, GNP, NNP, NDP, GVA, nominal vs real GDP, GDP deflator |
| D02 | `02-price-indices-and-macro-stability.html` | Price Indices and Macro Stability | CPI (base 2024=100), WPI (base 2022-23), PPI, GDP deflator, four price lenses |
| D03 | `03-growth-planning-structural-change.html` | Growth Planning Structural Change | Mahalanobis heavy industry model, LPG reforms 1991, structural transformation |
| D04 | `04-poverty-work-human-development.html` | Poverty, Work & Human Development | Tendulkar and Rangarajan poverty lines, MPI, PLFS data, informal sector, demographic dividend |
| D05 | `05-budget-tax-expenditure.html` | Budget, Tax & Public Expenditure | Article 112, Revenue vs Capital Budget, Direct vs Indirect Taxes, GST architecture, Fiscal Drag |
| D06 | `06-deficits-debt-fiscal-federalism.html` | Deficits, Debt & Fiscal Federalism | Fiscal deficit, Revenue deficit, Primary deficit, FRBM Act 2003, NK Singh Committee, 15th & 16th Finance Commission devolution |

### Phase 2: Monetary, Banking & External Sector (D07-D12, D16)

| Display | File | Title | Core Topics |
|---------|------|-------|-------------|
| D07 | `07-money-inflation-rbi.html` | Money, Inflation & The RBI | Money aggregates M0-M4, Money Multiplier, RBI Act 1934, Repo, Reverse Repo, SDF, MSF, CRR, SLR |
| D08 | `08-banking-markets-inclusion.html` | Banking, Financial Markets & Inclusion | Commercial banks, Scheduled banks, NPA crisis (Twin Balance Sheet), IBC 2016, NARCL, Basel III, PMJDY |
| D09 | `09-land-agriculture-climate.html` | Land, Agriculture & Climate Resilience | Land reforms, Tenancy systems, Green Revolution, Cropping patterns, Micro-irrigation, PM Fasal Bima Yojana, PM-KISAN |
| D10 | `10-agricultural-marketing-prices.html` | Agricultural Marketing, MSP & Supply Chains | APMC Acts, e-NAM, Model APMC Act, MSP calculation (A2, A2+FL, C2), Buffer stock norms, FCI economic cost |
| D11 | `11-food-security-pds-nutrition.html` | Food Security, PDS & Nutrition | NFSA 2013, Antyodaya & Priority Households, Targeted PDS, One Nation One Ration Card, Poshan Abhiyaan |
| D12 | `12-rural-development-cooperatives.html` | Rural Development & Cooperatives | 97th Constitutional Amendment, Ministry of Cooperation, PACS computerisation, NABARD, SHG-Bank Linkage |
| D16 | `16-external-sector-bop-forex.html` | External Sector, Balance of Payments & Forex | Current Account, Capital Account, 1991 BoP crisis with gold audit, Forex Reserves, NEER/REER |

### Phase 3: Industry, Infrastructure & Services (D13-D15)

| Display | File | Title | Core Topics |
|---------|------|-------|-------------|
| D13 | `13-industrial-policy-disinvestment.html` | Industrial Policy & Disinvestment | Industrial Policy Resolutions 1948/1956/1991, Strategic Disinvestment Policy 2021, DIPAM, National Monetisation Pipeline |
| D14 | `14-infrastructure-logistics.html` | Infrastructure & Logistics Architecture | PM Gati Shakti (7 Engines), National Logistics Policy 2022, Sagarmala, Bharatmala, National Infrastructure Pipeline |
| D15 | `15-services-sector-gig-economy.html` | Services Sector, Digital Economy & Gig Work | IT-BPM, Tourism, Financial Services, Code on Social Security 2020, Digital Public Infrastructure (UPI, ONDC) |

### Phase 4: Madhya Pradesh State Economy (D17-D23)

| Display | File | Title | Core Topics |
|---------|------|-------|-------------|
| D17 | `17-mp-macroeconomic-profile.html` | MP Macroeconomic Profile & Demography | MP GSDP growth, Sectoral shares (Primary/Secondary/Tertiary), Per capita income, MP Demography and Human Capital |
| D18 | `18-mp-agriculture-irrigation.html` | MP Agriculture, Irrigation & Krishi Karman | Krishi Karman Awards, Soya state, Pulse production, Irrigation potential, Narmada project, Ken-Betwa |
| D19 | `19-mp-mandi-bhavantar-scheme.html` | MP Mandi Architecture & Bhavantar Bhugtan | MP Krishi Upaj Mandi Act 1972, Bhavantar Bhugtan Yojana design and arithmetic, e-Mandi portals |
| D20 | `20-mp-industrial-corridors.html` | MP Industrial Corridors & Natural Resources | Diamond (Panna), Copper (Malanjkhand), Manganese (Balaghat), DMIC in MP, Pithampur Auto Cluster |
| D21 | `21-mp-tribal-rural-economy.html` | MP Tribal Economy & Minor Forest Produce | MP Minor Forest Produce Federation, Tendu leaf procurement, Van Dhan Vikas Kendras, PESA 2022 Rules |
| D22 | `22-mp-welfare-dbt-schemes.html` | MP Welfare, DBT & Women Empowerment | Ladli Behna Yojana, Sambal Yojana, Ladli Laxmi Yojana 2.0, Mukhya Mantri Seekho Kamao Yojana |
| D23 | `23-mp-state-finance-budget.html` | MP State Finance, Debt & Budgetary Health | MP FRBM Act, Revenue surplus/deficit history, State debt-to-GSDP ratio, Capital expenditure outlays |

### Phase 5: Prelims/Mains Exam Hub & Final Audit (D24-D26)

| Display | File | Title | Core Topics |
|---------|------|-------|-------------|
| D24 | `24-statistics-evidence.html` | Economy Statistics Evidence | Statistical sources, evidence tables, data verification protocols |
| D25 | `25-schemes-delivery-systems.html` | Economy Schemes Delivery Systems | Government schemes, delivery mechanisms, DBT architecture, implementation tracking |
| D26 | `26-budgets-surveys-current-economy.html` | Budgets, Surveys & Current Economy | Union Budget, Economic Survey, MP Budget, current economy 2024-25 |

---

## 4. Station Structure Standard

Each display contains multiple stations following the pattern `E##-S#` where:
- `##` = Display number (01-26)
- `#` = Station number within the display

**Standard Station Components:**
- Station header with ID (e.g., "Station E01-S1 · Circular Flow of Income and GDP Identity")
- H2 section heading
- Explanatory paragraph text
- SVG analytical diagram (wrapped in `.svg-wrap`, viewBox="0 0 1200 675")
- Formula cards (`.formula-card`) for mathematical relationships
- Example cards (`.example-card`) for worked examples
- Caution panels (`.caution-panel`) for common errors
- Source attribution (`.source`)
- Hindi equivalents (`.hindi`) for key terms

**Example Station Chain (D01):**
- E01-S1: Circular Flow of Income and GDP Identity
- E01-S2 through remaining stations in D01 follow same pattern

---

## 5. Visual Architecture Standards

### Tier 1: Master Realistic Atmospheric Plate
- Exactly one 16:9 panoramic visual plate per chapter/display
- Anchors the historical, institutional, or real-world setting
- No decorative clutter

### Tier 2: Analytical SmartArt SVG Diagrams
- 2-3 high-impact inline SVG diagrams per display
- Minimum 1 SVG per 2 stations
- Depicts functional economic mechanisms: circular flows, transmission channels, 4-tier regulatory hierarchies, tax matrices, macroeconomic feedback loops

### Accessibility & Print Invariants
- No `<figcaption>` nested inside `<svg>`
- Every SVG wrapped in semantic `<figure>` with adjacent `<figcaption>`
- Off-screen text twin (`<div class="sr-only visual-twin">`) for screen readers
- Print CSS (`@media print`) for clean A4 output

---

## 6. Economic Dilemma Chamber

Appears in every display where economic policy involves sharp trade-offs, rival theoretical doctrines, or fiscal controversies.

**4-Column Layout:**
1. **Prosecution / Interventionist Stance (Thesis):** Arguments for market failure, state intervention, social welfare, fiscal stimulus, protectionism
2. **Defense / Market Discipline Stance (Antithesis):** Arguments for fiscal prudence, market efficiency, deregulation, supply-side incentives, deficit containment
3. **Judicial Evidence & Empirical Precedent:** Hard historical data, case studies, empirical outcomes
4. **Verdict / Synthesis:** Balanced policy recommendation with conditions and safeguards

---

## 7. Cross-Book Coverage Mapping

| Theme | Primary Sources | Secondary Sources | Data Sources |
|-------|----------------|-------------------|--------------|
| National Income & GDP | Ramesh Singh (BK-08), NCERT Class X (BK-04) | Mrunal FAQ (BK-06) | MoSPI National Accounts Statistics |
| Price Indices & Inflation | Ramesh Singh (BK-08), Vivek Singh (BK-15) | Vision IAS Mains 365 (BK-14) | MoSPI PLFS, CPI data |
| Budget & Fiscal | Ramesh Singh (BK-08), Sankarganesh (BK-12) | Drishti IAS (BK-01) | Union Budget documents, FRBM Act |
| Money & Banking | Ramesh Singh (BK-08), Mrunal Handout (BK-02) | Afreen Ma'am notes (BK-03/05) | RBI Act 1934, MPC resolutions |
| Agriculture | NCERT Class X (BK-04), Sanjiv Verma (BK-13) | Drishti IAS (BK-01) | MP Krishi Upaj Mandi Act 1972 |
| Industry & Infrastructure | Ramesh Singh (BK-08), Vivek Singh (BK-15) | Vision IAS (BK-14) | PM Gati Shakti, NIP documents |
| External Sector | Ramesh Singh (BK-08) | Mrunal FAQ (BK-06) | RBI BoP data, 1991 crisis records |
| MP State Economy | Vivek Singh (BK-15), PMF IAS (BK-16) | UPSC Wallah I & II (BK-17/18) | MP Economic Survey, MP Budget |

---

## 8. Zero-Dash Compliance

- All HTML files in `economy/book/src/` verified with `python tools/nodash.py`
- Zero em-dash codepoints U+2014 and zero en-dash codepoints U+2013 across all code, text, attributes, and comments
- Only standard hyphens (-) used

---

## 9. Knowledge Map Navigation

**Entry Points by User Need:**

| If you need... | Start at... |
|----------------|-------------|
| Macro aggregates & GDP | D01 `01-national-income-aggregates.html` |
| Inflation & price indices | D02 `02-price-indices-and-macro-stability.html` |
| RBI & monetary policy | D07 `07-money-inflation-rbi.html` |
| Banking & financial inclusion | D08 `08-banking-markets-inclusion.html` |
| Agriculture & MSP | D09-D11 |
| Industry & infrastructure | D13-D15 |
| MP state-specific economy | D17-D23 |
| Exam preparation (Prelims/Mains) | D24-D26 |

**Cross-References:**
- D01 (National Income) → D02 (Price Indices) → D06 (Fiscal Federalism) → D16 (External Sector)
- D09-D12 (Agriculture & Rural) → D19-D22 (MP-specific implementations)
- D13-D15 (Industry/Services) → D20 (MP Industrial Corridors)

---

## 10. Build & Verification Commands

```bash
# Zero-dash compliance check
python tools/nodash.py economy/book/src/*.html

# Economy-specific audit
python economy/work/audit_economy.py

# Research result check
python economy/work/research_result_check.py economy/research/research-result/RR-07-books-ocr-toc-mapping.md
```

---

## 11. Pending Gaps

| Gap ID | Display | Description | Required Action |
|--------|---------|-------------|-----------------|
| G-01 | D01-D03 | Some station content marked as pending in source | Complete station text and SVG |
| G-02 | D24-D26 | Exam hub displays need final PYQ integration | Add 150+ solved MPPSC/UPSC Prelims PYQs |
| G-03 | All | OCR completion for image-based PDFs (BK-01, BK-04) | Complete OCR and TOC extraction |
| G-04 | D17-D23 | MP-specific data tables need 2024-25 updates | Deposit MP Economic Survey 2024-25 |

---

*End of Knowledge Map*
