# Master Execution Prompt: Auditor 2 & Kilo (Economy & Cross-Volume SVG Standards)

**Target AI**: Auditor 2 (Audit & QA) / Kilo (Visual Design)  
**Target Repository**: `economy/book/src/`, `economy/assets/generated/infographics/narratives/`, `history/assets/svg/`  
**Mission**: Verify all 37 Economy unit tests, validate accessibility standards across all SVGs, and integrate the 2024-2025 Madhya Pradesh Budget & MPI Quantitative Tables.  
**Invariants**: Strictly zero em-dashes (U+2014) and zero en-dashes (U+2013). Pure semantic HTML5 with @media print CSS, zero JavaScript.

---

## 1. Economy Quantitative Verification from Primary Sources

Audit and update the Economy modules using [`economy/research/17-mp-survey-budget-mpi-quantitative-tables.md`](file:///f:/Code%20by%20Akshat/mppsc/economy/research/17-mp-survey-budget-mpi-quantitative-tables.md):

### A. Madhya Pradesh Budget 2024-2025 (BE vs RE)
- **Total Expenditure (2024-25 BE)**: ₹3,56,078 crore (11.0% increase over 2023-24 RE of ₹3,20,753 crore).
- **Net Expenditure (excluding debt repayment)**: ₹3,26,381 crore.
- **Fiscal Deficit (2024-25 BE)**: ₹62,564 crore, targeted at 4.11% of GSDP (within permissible FRBM limits including power sector conditionalities).
- **Revenue Surplus (2024-25 BE)**: ₹1,700 crore (0.11% of GSDP), continuing MP's status as a revenue-surplus state.
- **Primary Deficit (2024-25 BE)**: ₹35,164 crore.

### B. NITI Aayog National Multidimensional Poverty Index (MPI Progress Review 2023)
- **Headcount Ratio (H) Reduction**: Declined from 36.57% (NFHS-4, 2015-16) to 20.63% (NFHS-5, 2019-21), marking an unprecedented drop of 15.94 percentage points.
- **Individuals Lifted from Poverty**: Approximately 2.30 crore individuals in Madhya Pradesh escaped multidimensional poverty between the two survey rounds.
- **Rural vs Urban Headcount (NFHS-5)**: Rural headcount ratio stood at 25.32%, while urban headcount ratio stood at 7.10%.
- **MPI Index Value (H x A)**: Dropped from 0.173 to 0.090, reflecting improvements across all 12 indicators (nutrition, child mortality, maternal health, schooling, sanitation, clean cooking fuel).

---

## 2. Universal SVG Accessibility & Quality Standards

Auditor 2 must enforce that every SVG graphic across all four subject volumes complies with the following five structural rules:
1. **Valid XML**: Must parse cleanly under `xml.etree.ElementTree` without syntax errors. All ampersands inside text nodes must be escaped as `&amp;`.
2. **Explicit Accessibility Attributes**:
   - `role="img"`
   - `aria-labelledby="[uniqueTitleId] [uniqueDescId]"`
   - Child `<title id="[uniqueTitleId]">Clear Descriptive Title</title>`
   - Child `<desc id="[uniqueDescId]">Detailed explanation of the visual components and educational purpose</desc>`
3. **Responsive ViewBox**: Must define `viewBox="0 0 W H"` with `width="100%"` and `height="auto"`.
4. **Zero-Typography Inside Scene Plates**: Photographic and illustrative plates must carry zero text or words inside the graphic layer; labels belong in SVG vector flowcharts or semantic HTML captions.
5. **Zero-Dash Rule**: Strictly zero em-dashes (U+2014) and zero en-dashes (U+2013).

---

## 3. Verification Command Suite

Execute the following test suites to certify readiness:
```powershell
# 1. Economy Unit Test Suite
python -m unittest discover -s economy/work/tests

# 2. History Acceptance Suite
python history/work/tests/test_history_acceptance.py

# 3. English Word and Rule Checker
python tools/check_english.py

# 4. Zero-Dash Scanner
python tools/nodash.py
```
**Acceptance Condition**: All suites exit 0 with zero findings and zero regressions.

