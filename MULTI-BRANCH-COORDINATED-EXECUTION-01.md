# Multi-Branch Coordinated Execution Architecture

**Branch Layout:**
- **Branch A (`arena/861081c9-mp`):** `iCline`, `Cline`, `Kilo`, `Auditor 2`, and `Antigravity`
  - **Focus:** Volume 4 (Economics) and Paper V (English) 100% completion + Bulk Image Generation & Narrative SVG Overlays.
- **Branch B (`arena/fee670f7-mp` / Remote Feature Branches):** `Implementor 1` and `Auditor 1`
  - **Focus:** Volume 1 (Polity) final chapter polish & Volume 2 (History) chapter authoring.

---

## 1. Branch A (`arena/861081c9-mp`): Economics & English Team

### A. Antigravity & Auditor 2 (Visual Generation & SVG Overlays)
- **Role:** Bulk Image & Narrative Infographic Factory.
- **Immediate Task:** Generate visual scene composites and narrative SVG infographics for the remaining core Economics Displays (D02 to D26) based on `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md` and `IMAGE-PROMPTS-REAL-INCIDENT-SCENES-02.md`.
- **Target Assets:**
  - `INFOG-E02-P01`: CPI vs WPI vs GDP Deflator (Headline vs Core Inflation Basket).
  - `INFOG-E03-P01`: Mahalanobis Heavy Industry Model vs 1991 LPG Structural Transition.
  - `INFOG-E04-P01`: Multidimensional Poverty Index (MPI) vs Tendulkar / Rangarajan Consumption Baskets.
  - `INFOG-E05-P01`: Union Budget Flow (Revenue Receipts + Capital Receipts to Capital Outlay).
  - `INFOG-E13-P01`: MSME Classification (Investment + Turnover Criteria) & Udyam Registration.
  - `INFOG-E14-P01`: PM Gati Shakti 7 Engines & National Logistics Policy (NLP 2022).
  - `INFOG-E21-P01`: MP Tribal Economy (Minor Forest Produce, PESA Rules 2022 & TRIFED Van Dhan).
  - `INFOG-E23-P01`: MP State Public Finance (Fiscal Deficit under MP FRBM Act & Capital Outlay).
- **Execution Script:** Run Python SVG builder `economy/assets/source/generate_story_infographics.py`.

### B. Kilo & Cline (Economics Displays 24-26 & Ledger Fixtures)
- **Role:** Production integrators for Volume 4.
- **Immediate Task:** Finalize `24-statistics-evidence.html`, `25-schemes-delivery-systems.html`, and `26-budgets-surveys-current-economy.html` in `economy/book/src/`.
- **Verification Gate:** `python book/auditor2-regression/scan_retest_399a52a.py` (0 narrow findings) and `python -m unittest discover -s economy/work/tests` (37/37 passing).

### C. iCline (English Paper V Final Polish)
- **Role:** Precision grammar & phonetics validator.
- **Immediate Task:** Run `python tools/check_english.py` to confirm all 16 stations (G00-G15) remain within strict sentence/word budgets with Devanagari acoustic phoneme mapping intact.

---

## 2. Branch B (`arena/fee670f7-mp`): Polity & History Team

### A. Implementor 1 (Polity Volume Finalization)
- **Role:** Constitutional Author & Patch Specialist.
- **Immediate Task:** Apply Researcher's findings from `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`:
  - Reconcile Article 370 Supreme Court judgment wording regarding conversion of states into Union Territories in `polity/book/07-union-and-territories.html`.
  - Clarify Article 243M(1) vs 243M(4)(b) and PESA Section 3 in `polity/book/01b-crown-rule.html`.
  - Re-classify 1885 Telegraph Act under Crown rule in `01b-crown-rule.html`.
  - Insert MP State Election Commission (Art 243K), MP State Finance Commission (Art 243I), MP Lokayukta Act 1981, and MP PESA 2022 Rules into local government modules.
  - Scrub any remaining informal coaching phrasing.

### B. Auditor 1 (History Volume Authoring & Audit)
- **Role:** Historian Author & Chief Verification Officer.
- **Immediate Task:**
  - Pull `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md` and candidate index `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`.
  - Author remaining chapters in `history/book/src/`:
    * Ancient India: H02 (`02-indus-valley-civilization.html`) to H08 (`08-post-gupta-harsha-kannauj.html`).
    * Medieval India: H09 (`09-early-medieval-tripartite.html`) to H15 (`15-maratha-swarajya-peshwas.html`).
    * Modern India: H16 (`16-european-arrival-buxar-diwani.html`) to H24 (`24-quit-india-ina-freedom-1947.html`).
    * Madhya Pradesh Dynasties: H25 (`25-ancient-mp-bhimbetka-avanti.html`) to H28 (`28-mp-freedom-struggle-tribal-heroes.html`).
  - Follow 4-phase sequence: Trigger -> Mechanism -> Outcome -> Exam Trap.
  - Run validation: `python history/work/tests/test_history_acceptance.py` (Must exit 0, 0 dashes, valid SVGs).
