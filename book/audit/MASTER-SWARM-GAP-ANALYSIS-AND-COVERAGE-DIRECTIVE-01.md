# Master Swarm Gap Analysis & Cross-Subject Coverage Directive 01

**Governing Authority:** Chief Architect & Central Repository Orchestrator (Antigravity)  
**Target Agents:** Kilo, Implementor 3 / Auditor 3, Cline, iCline, Auditor 2, Central Researcher  
**Status:** APPROVED STRATEGIC GAP ANALYSIS & WORKPACKET ALLOCATION  
**Zero-Dash Invariant:** Strictly certified (0 em-dashes, 0 en-dashes)  

---

## 1. Executive Summary & Defect Remediation

Auditor 2 filed formal acceptance return `book/audit/AUDITOR2-FORMAL-ACCEPTANCE-RETURN-E6C355E-01.md` with three legitimate technical blockers:
1. **D01 National Income Valuation Bridge:** SVG and text previously stated unqualified GDP = Total GVA. Corrected in `economy/book/src/01-national-income-aggregates.html`:
   - $GDP_{\text{market}} = \sum GVA_{\text{basic}} + (\text{Product Taxes} - \text{Product Subsidies})$
   - $GVA_{\text{basic}} = GVA_{\text{factor cost}} + (\text{Production Taxes} - \text{Production Subsidies})$
   - MoSPI benchmark base year 2022-23 (introduced 27 February 2026) formally distinguished from the historical 2011-12 time-series.
2. **Accessibility Defect (Visual Twins):** The attribute `aria-hidden="true"` contradicted `sr-only`, hiding text twins from screen readers. Stripped across 346 occurrences in 130 files. All visual twins are now fully accessible.
3. **Repository-Wide Dash Verification:** Upgraded `tools/nodash.py` to scan all 122 production chapters by default (0 violations).

With these defects resolved, this directive allocates the free workforce (Kilo, Implementor 3, Cline, iCline) across the four subjects to eliminate remaining content depth gaps.

---

## 2. Multi-Subject Gap Analysis & Coverage Ledger

### Subject 1: Indian Polity & Governance (Volume 1)
- **Scope:** 42 chapters (Chapters 01a to 29e).
- **Audit Status:** 100% Complete, 12/12 GREEN Gates.
- **Coverage Status:** All landmark Supreme Court judgments (Davinder Singh, MADA mineral taxation 2024 INSC 554, Presidential Reference 2025 INSC 1333), 10 MP divisions, 55 districts, and Article 156(3) proviso interregnum continuation are fully integrated.
- **Action:** LOCKED in verified maintenance mode. No open gaps.

---

### Subject 2: History of India and Madhya Pradesh (Volume 2)
- **Scope:** 28 chapters (H01 to H28).
- **Audit Status:** 28/28 chapters pass acceptance testing (`test_history_acceptance.py`).
- **Open Depth Gaps:**
  1. **H16 (Advent of Europeans 1498-1857):** Needs clause-by-clause treaty breakdowns for Plassey, Buxar (Treaty of Allahabad 1765), Treaty of Bassein 1802, and Treaty of Mandasor 1818 (Holkar defeat in Third Anglo-Maratha War / Battle of Mahidpur).
  2. **H17 (Colonial Expansionist Machinery & 1857):** Must feature granular MP participation (Rani Avantibai of Ramgarh, Raja Shankar Shah & Raghunath Shah of Garha-Mandla, Saadat Khan in Indore).
  3. **H25 to H28 (MP Dynasties & Tribal Heritage):** Expand administrative structures of the Bundela Kingdom under Raja Chhatrasal and Bir Singh Dev; Holkars of Malwa (Ahilyabai Holkar administration); Scindias of Gwalior; Baghels of Rewa; Gond rulers of Garha-Katanga (Rani Durgavati).
- **Assigned Agent:** **Implementor 3 / Auditor 3** (Lead History Specialist).

---

### Subject 3: Indian Economy & Madhya Pradesh (Volume 4)
- **Scope:** 26 displays (D01 to D26).
- **Audit Status:** 26/26 displays pass 8/8 Acceptance Criteria. All 17 SVG infographics scaled.
- **Open Depth Gaps:**
  1. **D01 to D06 (Macro Foundations, Prices, Growth, Poverty, Budget, Debt):** Cline completed D02-D06. D01 valuation bridge repaired.
  2. **D07 to D12 (Money, Banking, Agriculture, Food Security, Cooperatives):** Basic station scaffolding exists, but requires deep fact injection from the 102 Ankit Agrawal Static Notes and StudyIQ UPSC Crux:
     - D07: Money aggregates (M0 to M4), Money Multiplier arithmetic, RBI liquidity tools (Repo, Reverse Repo, SDF, MSF, CRR, SLR).
     - D08: Twin Balance Sheet crisis, IBC 2016 resolution stages, Bad Bank (NARCL/IDRCL), Basel III capital adequacy ratios.
     - D09: Land reforms, tenancy legislation, PM-KISAN, micro-irrigation efficiency.
     - D10: MSP calculation formulas ($A_2$, $A_2+FL$, $C_2$), e-NAM mandi integration, CACP price determination criteria.
     - D11: National Food Security Act 2013 (Antyodaya vs Priority Households), One Nation One Ration Card (ONORC), buffer stock norms.
     - D12: 97th Constitutional Amendment, PACS computerisation, NABARD refinance facilities.
  3. **D13 to D16 (Industry, Infrastructure, Services, External Sector):**
     - D13: Strategic Disinvestment Policy 2021, DIPAM procedures, National Monetisation Pipeline.
     - D14: PM Gati Shakti (7 Engines), National Logistics Policy 2022.
     - D15: Digital Public Infrastructure (UPI, ONDC, OCEN), Code on Social Security 2020 (Gig workers).
     - D16: 1991 Balance of Payments crisis chronology (RBI History Volume 5 gold pledge transactions).
  4. **D17 to D23 (Madhya Pradesh State Economy):**
     - D18: MP Krishi Karman Award factors, Narmada Valley Development Authority (NVDA) canal statistics.
     - D19: MP Krishi Upaj Mandi Act 1972, Bhavantar Bhugtan Yojana deficiency price formula.
     - D20: Pithampur Auto Cluster, Malanjkhand Copper, Panna Diamonds, DMIC corridors in MP.
     - D21: MP Minor Forest Produce Federation, Tendu leaf collection rates, PESA Rules 2022.
     - D22: Ladli Behna Yojana (Rs 1,000 to Rs 1,250 enhancement), Sambal 2.0, Seekho Kamao Yojana.
     - D23: MP FRBM Act, debt-to-GSDP ratios, revenue surplus history.
- **Assigned Agents:**
  - **Kilo:** Deepen **D07 to D12** (Money, Banking, Agriculture & Cooperatives) using Ankit Agrawal notes and StudyIQ Crux.
  - **Cline:** Deepen **D13 to D16** and **D17 to D23** (Industry, External Sector, MP State Economy).

---

### Subject 4: General English & Composition (Volume 3)
- **Scope:** 7 chapters, 16 stations (G00 to G15).
- **Audit Status:** Passes `check_english.py` (exit 0, 0 findings) and `verify_topic_acceptance.py`. Table structure deduplicated and repaired.
- **Open Depth Gaps:**
  - Stations G10 to G15: Expand application tables with rich, high-scoring MPPSC Paper 5 official gazette terms, legal idioms, confusing words, and precis guidelines.
- **Assigned Agent:** **iCline** (English Specialist).

---

## 3. Work Allocation & Action Plan

```
+-------------------------------------------------------------------------------+
| AGENT                | ASSIGNED WORKPACKET                                     |
+-------------------------------------------------------------------------------+
| Kilo (Free)          | Deepen Economy D07 to D12 (Money, Banking, Agriculture) |
|                      | using Ankit Agrawal PDFs and StudyIQ Crux.              |
+-------------------------------------------------------------------------------+
| Implementor 3 (Free) | Deepen History H16-H17 & H25-H28 (MP Dynasties,         |
|                      | 1857 Freedom Struggle, Treaty Clauses).                 |
+-------------------------------------------------------------------------------+
| Cline                | Deepen Economy D13 to D16 (Industry, Logistics, BoP)   |
|                      | and MP State Economy D17 to D23.                       |
+-------------------------------------------------------------------------------+
| iCline               | Polish English G10 to G15 with Paper 5 Gazette models.  |
+-------------------------------------------------------------------------------+
| Central Researcher   | Return official pinpoints for Ladli Behna and 1991 gold |
|                      | pledge from primary archives.                           |
+-------------------------------------------------------------------------------+
| Auditor 2            | Re-verify D01 valuation bridge, accessible text twins,  |
|                      | and grant formal acceptance.                            |
+-------------------------------------------------------------------------------+
```

---

## 4. Verification Protocol

Every agent must run the local verifiers before reporting:
1. `python tools/verify_topic_acceptance.py --file [file].html` (must report 8/8 AC PASS).
2. `python tools/nodash.py` (must report 0 dash codepoints across all 122 files).
3. `python tools/build_book.py --volume all` (must compile all 103 chapters with 0 errors).

