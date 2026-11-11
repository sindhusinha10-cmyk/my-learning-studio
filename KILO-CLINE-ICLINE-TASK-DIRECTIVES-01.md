# Work Packages & Action Directives for Kilo, Cline & iCline

**Repository:** `sindhusinha10-cmyk/mp`  
**Current Active Branch:** `arena/861081c9-mp`  
**Latest Head Commit:** `9d2bb90`  
**Governing Directive:** `MASTER-ALL-AI-PIPELINE-DIRECTIVE-01.md`

---

## 1. Action Directive for KILO (Economics Production & Visual Asset Integration)

Kilo is the production integrator for Volume 4 (Economics).

### Immediate Tasks:
1. **Pull Latest Remote:**
   ```powershell
   git pull --rebase origin arena/861081c9-mp
   ```
2. **Embed the 8 Narrative Story Infographics:**
   - Link the newly created high-fidelity SVGs from `economy/assets/generated/infographics/narratives/` into their corresponding Displays in `economy/book/src/`:
     * `INFOG-E01-P01-value-added-double-counting.svg` -> `01-national-income-aggregates.html` (Station E01-S1).
     * `INFOG-E01-P02-nominal-vs-real-deflator.svg` -> `01-national-income-aggregates.html` (Station E01-S4).
     * `INFOG-E06-P01-debt-sustainability-domar.svg` -> `06-deficits-debt-fiscal-federalism.html` (Station E06-S2).
     * `INFOG-E07-P01-rbi-monetary-transmission.svg` -> `07-money-inflation-rbi.html` (Station E07-S1).
     * `INFOG-E08-P01-ilfs-alm-liquidity-crisis.svg` -> `08-banking-markets-inclusion.html` (Station E08-S2).
     * `INFOG-E12-P01-food-security-sen-entitlement.svg` -> `12-food-security-allied-livelihoods.html` (Station E12-S1).
     * `INFOG-E16-P01-1991-bop-gold-reforms.svg` -> `16-external-sector-bop-forex.html` (Station E16-S1).
     * `INFOG-E18-P01-mp-agriculture-bhavantar.svg` -> `18-mp-agriculture-irrigation.html` (Station E18-S3).
3. **Run Regression & Unit Tests:**
   ```powershell
   python book/auditor2-regression/scan_retest_399a52a.py
   python -m unittest discover -s economy/work/tests
   ```
   Confirm: **0 narrow findings** and **37/37 tests OK**.
4. **Commit & Push:**
   ```powershell
   git commit -m "feat(kilo): embed narrative story infographics into economics displays"
   git push origin arena/861081c9-mp
   ```

---

## 2. Action Directive for CLINE (History Volume One-Pass Authoring)

Cline operates as the primary chapter author for Volume 2 (History).

### Immediate Tasks:
1. **Pull Latest Remote:**
   ```powershell
   git pull --rebase origin arena/861081c9-mp
   ```
2. **Review Architecture & Test Harness:**
   - Review [`history/work/HISTORY-VOLUME-ARCHITECTURE-01.md`](file:///f:/Code%20by%20Akshat/mppsc/history/work/HISTORY-VOLUME-ARCHITECTURE-01.md).
   - Test harness ready at `history/work/tests/test_history_acceptance.py`.
3. **Execute One-Pass Authoring for Ancient India (H01 to H08):**
   - Author in `history/book/src/`:
     * `01-ancient-sources-stone-age.html`
     * `02-indus-valley-civilization.html`
     * `03-vedic-age-philosophy.html`
     * `04-mahajanapadas-buddhism-jainism.html`
     * `05-mauryan-empire-ashoka-dhamma.html`
     * `06-post-mauryan-dynasties-art.html`
     * `07-gupta-empire-classical-age.html`
     * `08-post-gupta-harsha-kannauj.html`
   - Incorporate the 4-phase pedagogical model: Trigger, Mechanism, Outcome, Exam Trap.
   - Embed inline, print-safe SVG timelines / battle flowcharts.
   - Enforce strictly **Zero Em-Dashes (`-`) and Zero En-Dashes (`-`)**.
4. **Run Acceptance Test:**
   ```powershell
   python history/work/tests/test_history_acceptance.py
   ```
   Must exit **0 defects (Exit 0)**.
5. **Commit & Push:**
   ```powershell
   git commit -m "feat(cline): author ancient history modules H01-H08 with inline SVG steppers"
   git push origin arena/861081c9-mp
   ```

---

## 3. Action Directive for iCLINE (Polity Fact Audit Implementation & Generic Fluff Scrubbing)

iCline operates as the precision patch specialist for Volume 1 (Indian Polity).

### Immediate Tasks:
1. **Pull Latest Remote:**
   ```powershell
   git pull --rebase origin arena/861081c9-mp
   ```
2. **Review Master Directives:**
   - Read [`polity/prompts/MASTER-ALL-AI-POLITY-FACT-AUDIT-PROMPT-01.md`](file:///f:/Code%20by%20Akshat/mppsc/polity/prompts/MASTER-ALL-AI-POLITY-FACT-AUDIT-PROMPT-01.md).
3. **Execute Polity Refinements:**
   - Audit `polity/book/` files for generic introductory fluff or unsupported statements and scrub them cleanly.
   - Ensure high-yield contemporary and MP-specific constitutional facts are present:
     * 103rd, 104th, 105th, 106th Constitutional Amendment Acts.
     * Chief Election Commissioner Act 2023.
     * MP State Election Commission (Art 243K) and MP PESA 2022 rules.
   - Ensure the 4-phase architecture (Trigger, Mechanism, Outcome, Exam Trap) is maintained without truncating chapter word counts.
4. **Run Verification:**
   ```powershell
   python polity/audit/check_copy.py
   ```
   Confirm all **12/12 gates GREEN**.
5. **Commit & Push:**
   ```powershell
   git commit -m "fix(icline): scrub generic prose and patch contemporary constitutional amendments in polity"
   git push origin arena/861081c9-mp
   ```
