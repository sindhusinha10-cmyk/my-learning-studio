# Multi-Agent Coordinated Execution Runbook 01

**Date:** 12 November 2026  
**Repository:** `sindhusinha10-cmyk/mp`  
**Governing Authority:** Master Pipeline Directive (`AGENTS.md`, `MULTI-BRANCH-COORDINATED-EXECUTION-01.md`)

---

## 0. Critical Environment & Shell Unblocker (Read First!)

### A. The `Missing type name after '['` Error Resolved
- **Root Cause:** In Windows PowerShell, inline commands like `python -c "x = [1, 2]"` cause PowerShell's tokenizer to misinterpret `[something]` as a .NET type cast (e.g. `[int]`, `[string]`), triggering:
  ```powershell
  Missing type name after '['
  ```
- **The Safe Rule for All Agents:**
  1. **NEVER** run inline Python code with square brackets `[]` or nested double quotes directly in the PowerShell shell command line.
  2. **ALWAYS** write a standalone `.py` script (or use your native file read/write/edit tools), then execute:
     ```powershell
     python path/to/script.py
     ```
  3. When running shell commands, use PowerShell cmdlets or simple executables:
     - Use `Get-ChildItem <dir>` or `cmd /c dir /b <dir>` instead of `dir /b`.
     - Use simple test invocations without complex shell quotes.

### B. Canonical Directory Map (Prevent Path Errors)
- **Polity Volume:**
  - Production HTML files live in: `polity/book/` and `polity/src/`
  - *(DO NOT look in `book/polity/` — that path does not exist!)*
- **Economy Volume:**
  - Production HTML files live in: `economy/book/src/` (Displays 01 to 26)
  - Generated Narrative SVGs live in: `economy/assets/generated/infographics/narratives/`
  - SVG Generator script: `economy/assets/source/generate_story_infographics.py`
- **History Volume:**
  - Production HTML files live in: `history/book/src/` (`01-ancient-sources-stone-age.html` to `28-mp-freedom-struggle-tribal-heroes.html`)
  - Source Candidate Index: `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`
  - Test Harness: `python history/work/tests/test_history_acceptance.py`
- **English Paper V:**
  - Production HTML files live in: root directory (`00-primer-sentence-anatomy.html`, `01-grammar-foundations.html`, `06-prepositions-phrasal-verbs.html`, etc.)
  - Test Harness: `python tools/check_english.py`

---

## 1. Branch A: `arena/861081c9-mp` (Economics, English & Visuals)

### A. Antigravity & Auditor 2 (Visual Generation & SVG Factory)
- **Status:**
  - 16 high-fidelity narrative story infographics authored and verified with 0 XML errors and 0 dashes in `economy/assets/generated/infographics/narratives/`:
    1. `INFOG-E01-P01`: Value-Added Supply Chain (Wheat -> Flour -> Bread)
    2. `INFOG-E01-P02`: Nominal vs Real GDP & Deflator Decomposition
    3. `INFOG-E02-P01`: CPI vs WPI vs GDP Deflator Inflation Matrix
    4. `INFOG-E03-P01`: Mahalanobis Heavy Industry Model vs 1991 LPG Delicensing
    5. `INFOG-E04-P01`: Multidimensional Poverty Index (MPI) vs Tendulkar / Rangarajan Baskets
    6. `INFOG-E05-P01`: Union Budget Flow & Deficit Cascade (FD, RD, PD)
    7. `INFOG-E06-P01`: Sovereign Debt Dynamics & Domar Condition (r vs g)
    8. `INFOG-E07-P01`: RBI Monetary Policy Transmission & Inflation Targeting
    9. `INFOG-E08-P01`: 2018 IL&FS Asset-Liability Mismatch (ALM Spiral)
    10. `INFOG-E12-P01`: Amartya Sen Entitlement Approach & Food Security
    11. `INFOG-E13-P01`: Revised MSME Composite Classification (Udyam & Export Exemption)
    12. `INFOG-E14-P01`: PM Gati Shakti 7 Engines & National Logistics Policy (NLP 2022)
    13. `INFOG-E16-P01`: 1991 Balance of Payments Crisis & Rupee Devaluation
    14. `INFOG-E18-P01`: MP Agriculture Transformation & Bhavantar Bhugtan
    15. `INFOG-E21-P01`: MP Tribal Economy (PESA Rules 2022 & Van Dhan Vikas Kendras)
    16. `INFOG-E23-P01`: MP State Public Finance (MP FRBM Act 2005 & Capex Multiplier)
  - Bulk image generation underway via `image-generator` subagent and panoramic prompt catalog in `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md`.

### B. Kilo & Cline (Economics Displays 24-26 & Embeddings)
- **Immediate Task:**
  1. Inspect `24-statistics-evidence.html`, `25-schemes-delivery-systems.html`, and `26-budgets-surveys-current-economy.html` in `economy/book/src/`.
  2. Embed narrative infographics from `economy/assets/generated/infographics/narratives/` into relevant display stations using standard `<div class="svg-wrap">` wrappers.
  3. Run verification gates:
     ```powershell
     python book/auditor2-regression/scan_retest_399a52a.py
     python -m unittest discover -s economy/work/tests
     ```
     *(Both must exit 0 with 0 findings and 37/37 tests OK).*

### C. iCline (English Paper V Precision Gatekeeper)
- **Immediate Task:**
  1. Verify all 16 stations across 7 files remain intact and within limits:
     ```powershell
     python tools/check_english.py
     ```
  2. Expected output: `check_english.py: 7 page(s), 16 station(s), 0 finding(s), exit 0`.
  3. Ensure no em-dashes (`—`) or en-dashes (`–`) are introduced.

---

## 2. Branch B: `arena/fee670f7-mp` (Polity & History)

### A. Implementor 1 (Polity Volume Finalization)
- **Target Files:** Located in `polity/book/`
- **Immediate Tasks (Forensic Patches from `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`):**
  1. **Article 370 UT Conversion Nuance (`polity/book/07-union-and-territories.html`):**
     - Accurately state that the Supreme Court in *In Re: Article 370* (2023) did NOT rule on whether Parliament under Article 3 can extinguish State status and convert it entirely into Union Territories, because the Solicitor General formally undertook that Jammu & Kashmir statehood will be restored (except Ladakh).
  2. **Crown Rule & PESA Section 3 (`polity/book/01b-crown-rule.html`):**
     - Re-classify the 1885 Indian Telegraph Act under Crown Rule (statutory mechanism).
     - Clarify Article 243M(1) (non-application of Part IX to Scheduled Areas) vs Article 243M(4)(b) (Parliamentary power to extend Part IX via PESA Act 1996).
     - Emphasize Section 3 of PESA (State legislation must conform to customary law, traditional practices, and traditional community dispute resolution).
  3. **MP Constitutional Institutions (`polity/book/` local government chapters):**
     - Madhya Pradesh State Election Commission: Established 1 February 1994 under Article 243K (Panchayats) and 243ZA (Municipalities). First State Election Commissioner: N.B. Lohani.
     - Madhya Pradesh State Finance Commission: Constituted under Article 243I and 243Y.
     - Madhya Pradesh Lokayukta Act 1981 (Statutory anti-corruption ombudsman, Chief Justice consultation).
     - MP PESA Rules 2022 notified on 15 November 2022 (Janjatiya Gaurav Diwas) across 89 Scheduled development blocks.
  4. **Attribution Sanitization:**
     - Scrub any residual mentions of third-party coaching platforms or informal handles. Use standard canonical sources (CAD, Granville Austin, D.D. Basu, J.N. Pandey, Laxmikanth).
  5. **Run Verification:**
     ```powershell
     python polity/audit/check_copy.py
     ```

### B. Auditor 1 (History Volume Authoring)
- **Target Directory:** `history/book/src/`
- **Reference Model:** `01-ancient-sources-stone-age.html` (100% compliant model with 4 phases, inline SVG, and MPPSC 3/5/11-marker templates).
- **Immediate Tasks:**
  1. Author chapters using verified page citations in `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`:
     - **Ancient India:**
       * H02: `02-indus-valley-civilization.html` (Town planning, trade, decline)
       * H03: `03-vedic-age-philosophy.html` (Rigvedic vs Later Vedic, Upanishads)
       * H04: `04-mahajanapadas-buddhism-jainism.html` (16 Mahajanapadas, heterodox philosophies)
       * H05: `05-mauryan-empire-ashoka-dhamma.html` (Arthashastra, Ashoka edicts, Dhamma)
       * H06: `06-post-mauryan-dynasties-art.html` (Shungas, Satavahanas, Kushans, Gandhara/Mathura art)
       * H07: `07-gupta-empire-classical-age.html` (Administration, literature, science, Golden Age debate)
       * H08: `08-post-gupta-harsha-kannauj.html` (Harsha, Xuanzang, tripartite prelude)
     - **Medieval India (H09-H15)** & **Modern India (H16-H24)** & **MP Dynasties (H25-H28)**.
  2. Maintain strict 4-phase pedagogical sequence:
     - Trigger -> Mechanism -> Outcome -> Exam Trap
  3. Maintain Zero-Dash Invariant (0 `—` and 0 `–`).
  4. Run validation:
     ```powershell
     python history/work/tests/test_history_acceptance.py
     ```

---

## 3. Communication & Synchronization Protocol

- **Branch A Agents (`iCline`, `Cline`, `Kilo`, `Auditor 2`, `Antigravity`):**
  - Work directly on `arena/861081c9-mp`.
  - Always `git pull origin arena/861081c9-mp` before staging new commits.
  - Push tested, zero-defect commits to `origin/arena/861081c9-mp`.
- **Branch B Agents (`Implementor 1`, `Auditor 1`):**
  - Work on `arena/fee670f7-mp` (or remote feature branch).
  - Push verified Polity and History modules.
  - Antigravity will handle clean remote cross-branch verification and integration.

