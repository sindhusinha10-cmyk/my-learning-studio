# KILO MASTER DIRECTIVE: ECONOMICS DISPLAYS 24-26 FINALIZER & NARRATIVE SVG EMBEDDER

**Assigned AI:** Kilo  
**Working Branch:** `arena/861081c9-mp` (or `main`)  
**Mission:** Complete the final production formatting of Displays 24, 25, and 26 in `economy/book/src/`, and embed the 16 newly generated narrative story SVGs across all Displays.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS.
   - Absolutely ZERO JavaScript runtime logic, zero dynamic DOM.
   - Every diagram must be static inline SVG. Complete rendering with JavaScript disabled.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`-`, U+2014) and ZERO en-dashes (`-`, U+2013).
   - Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **PowerShell Environment Safe Rule:**
   - NEVER execute inline python one-liners with brackets `[]` or nested quotes in PowerShell.
   - Always run test scripts directly:
     ```powershell
     python book/auditor2-regression/scan_retest_399a52a.py
     python -m unittest discover -s economy/work/tests
     ```
   - Target files are in `economy/book/src/`. Narrative SVGs are in `economy/assets/generated/infographics/narratives/`.

---

## 2. Immediate Workflow: 2-Phase Execution

### Phase 1: Planning & Display Station Mapping
1. Inspect Displays 24, 25, and 26 in `economy/book/src/`:
   - `24-statistics-evidence.html` (Statistical evidence, data sources, surveys)
   - `25-schemes-delivery-systems.html` (Centrally sponsored schemes, DBT mechanisms)
   - `26-budgets-surveys-current-economy.html` (Recent Union & MP Budgets, economic survey aggregates)
2. Map the 16 newly generated narrative SVGs to their corresponding display chapters:
   - `INFOG-E01-P01` & `INFOG-E01-P02` $\to$ `01-national-income-aggregates.html`
   - `INFOG-E02-P01` $\to$ `02-price-indices-and-macro-stability.html`
   - `INFOG-E03-P01` $\to$ `03-growth-planning-structural-change.html`
   - `INFOG-E04-P01` $\to$ `04-poverty-work-human-development.html`
   - `INFOG-E05-P01` $\to$ `05-budget-tax-expenditure.html`
   - `INFOG-E06-P01` $\to$ `06-deficits-debt-fiscal-federalism.html`
   - `INFOG-E07-P01` $\to$ `07-money-inflation-rbi.html`
   - `INFOG-E08-P01` $\to$ `08-banking-markets-inclusion.html`
   - `INFOG-E12-P01` $\to$ `12-food-security-allied-livelihoods.html`
   - `INFOG-E13-P01` $\to$ `13-industrial-policy-disinvestment.html`
   - `INFOG-E14-P01` $\to$ `14-infrastructure-logistics.html`
   - `INFOG-E16-P01` $\to$ `16-external-sector-bop-forex.html`
   - `INFOG-E18-P01` $\to$ `18-mp-agriculture-water-food.html`
   - `INFOG-E21-P01` $\to$ `21-mp-tribal-rural-economy.html`
   - `INFOG-E23-P01` $\to$ `23-mp-public-finance-administration.html`

### Phase 2: Embedding & Verification Gate
1. Embed the narrative SVGs using the standard wrapper:
   ```html
   <div class="svg-wrap">
     <!-- Inlined SVG content from economy/assets/generated/infographics/narratives/<name>.svg -->
   </div>
   ```
2. Verify Displays 24, 25, and 26 carry their complete station headings, data tables, and Mains questions.
3. Run the complete automated acceptance gates:
   ```powershell
   python book/auditor2-regression/scan_retest_399a52a.py
   python -m unittest discover -s economy/work/tests
   ```
   *(Must exit 0 with 0 narrow findings and 37/37 tests OK).*
4. Git commit and push to `arena/861081c9-mp`.

---

## 3. Reference Files & Artifacts
- Source HTML Directory: `economy/book/src/`
- Narrative SVGs: `economy/assets/generated/infographics/narratives/`
- Unit Test Suite: `economy/work/tests/` (37 tests)
- Regression Tool: `book/auditor2-regression/scan_retest_399a52a.py`
