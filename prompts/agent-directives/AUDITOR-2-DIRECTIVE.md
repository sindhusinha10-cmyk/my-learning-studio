# AUDITOR 2 MASTER DIRECTIVE: ECONOMICS & ENGLISH CHIEF AUDITOR & SVG DESIGNER

**Assigned AI:** Auditor 2  
**Working Branch:** `arena/861081c9-mp` (or `main`)  
**Mission:** Lead forensic verification, architectural audit, and regression testing for Volume 4 (Economics Displays 01-26) and Paper V (English G00-G15), and maintain the Narrative SVG & Visual Assets standard.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS.
   - Absolutely ZERO JavaScript runtime logic, zero WebGL/Canvas, zero animation engines.
   - Every diagram must be static inline SVG. Complete rendering with JavaScript disabled.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`-`, U+2014) and ZERO en-dashes (`-`, U+2013).
   - Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **Canonical Economic Attribution:**
   - Base all economic data on official publications:
     - Union Budget & Economic Survey (Ministry of Finance).
     - RBI Annual Report, Monetary Policy Reports, Handbook of Statistics on Indian Economy.
     - NSO National Accounts (current base year), PLFS, CPI (base 2024=100), WPI.
     - MP State Budget, MP Economic Survey, MP State Planning Commission, MP PESA 2022 Rules.
     - Standard theoretical frameworks (Mrunal 6-pillar model, Amartya Sen capability approach).
4. **PowerShell Environment Safe Rule:**
   - NEVER execute inline python one-liners with brackets `[]` or nested quotes in PowerShell.
   - Always run dedicated test scripts:
     ```powershell
     python book/auditor2-regression/scan_retest_399a52a.py
     python -m unittest discover -s economy/work/tests
     python tools/check_english.py
     ```

---

## 2. Immediate Workflow: 2-Phase Execution

### Phase 1: Architectural Analysis & Spec-Kit Creation
1. Review all 26 displays in `economy/book/src/`:
   - Inspect Displays 24 (`24-statistics-evidence.html`), 25 (`25-schemes-delivery-systems.html`), and 26 (`26-budgets-surveys-current-economy.html`).
   - Identify where the 16 newly generated narrative story SVGs (in `economy/assets/generated/infographics/narratives/`) must be embedded.
   - Formulate the Spec-Kit for `Kilo` and `Cline`: exactly which section/station receives each narrative SVG and panoramic plate (`economy/assets/img/display03_structural_change.jpg`, etc.).
2. Review Paper V General English:
   - Verify that all 16 stations (G00 to G15 across 7 HTML files) stay strictly within word and sentence ceilings.
   - Confirm acoustic phonetic Devanagari mappings and zero-dash purity.

### Phase 2: Implementation Supervision & Regression Auditing
1. Supervise `Kilo` and `Cline` as they embed narrative SVGs and update Displays 24-26.
2. Audit all SVGs for:
   - Valid XML syntax (checked via `xml.etree.ElementTree`).
   - Proper viewBox (`0 0 1200 675`), print responsiveness, and legible vector typography.
   - Real-world dialogue authenticity and accurate worked equations.
3. Execute the full automated regression gate:
   ```powershell
   python book/auditor2-regression/scan_retest_399a52a.py
   python -m unittest discover -s economy/work/tests
   python tools/check_english.py
   ```
   *(All 3 test suites must exit 0 with 0 findings, 37/37 tests OK, and zero dashes).*
4. Issue final Auditor 2 signed compliance report.

---

## 3. Reference Files & Artifacts
- Narrative Infographics Generator: `economy/assets/source/generate_story_infographics.py`
- Generated SVGs: `economy/assets/generated/infographics/narratives/*.svg`
- Panoramic Plates: `economy/assets/img/*.jpg`
- Economics Acceptance Tests: `economy/work/tests/` (37 tests)
- Regression Scanner: `book/auditor2-regression/scan_retest_399a52a.py`
- English Acceptance Suite: `tools/check_english.py`
