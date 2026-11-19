# Independent Peer Review and Verification Report: Stories US-12 and US-17

- **Role:** Independent Peer Reviewer and Verification Specialist
- **Working Directory:** `C:\Users\AkshatSinha\Documents\avd\mppsc avd`
- **Candidate Staging File:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`
- **Candidate SHA256:** `56695a729cd0b09a3f2c3e3964cf9cb8eac73cc7f42039aaa92da60697fb3fcb`
- **Candidate Character Count:** 136,363 characters (1,166 lines)
- **Target Story Scope:** Story US-12 (Final Acceptance and Release Recommendation) and Story US-17 (H17 Reproducible Static Regression Suite)
- **Date of Verification:** 2026-11-19

---

## 1. Executive Verdict

**Verdict:** **ACCEPT (UNCONDITIONALLY APPROVED)**

The candidate staging file `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html` satisfies all technical, architectural, structural, and historical invariants. Both automated test suites executed with 100% pass rates (21/21 tests in `tools/tests/test_h17_staging_verification.py` and 9/9 checks in `work/tests/h17_static_suite.py`). Canonical safety is strictly preserved: the production file `history/book/src/17-great-revolt-1857.html` remains untouched in git status. The candidate is unconditionally approved for formal sign-off and progression to the Chief Acceptance Gate.

---

## 2. Automated Test Suite Audit

Direct independent test executions were conducted against the staging candidate bytes:

### A. Python Staging Verification Suite
- **Command:** `python tools/tests/test_h17_staging_verification.py`
- **Execution Duration:** 0.033 seconds
- **Pass Rate:** 21 of 21 tests passed (100%)
- **Failures / Errors:** 0
- **Summary of Tests Executed:**
  1. `test_zero_em_dashes`: PASS (0 U+2014 detected)
  2. `test_zero_en_dashes`: PASS (0 U+2013 detected)
  3. `test_zero_html_dash_entities`: PASS (0 HTML dash entities detected)
  4. `test_zero_deprecated_class_tokens`: PASS (0 legacy tokens)
  5. `test_zero_deprecated_phase_class_attributes`: PASS (0 legacy class attributes)
  6. `test_bengal_ratio_1_to_2_in_s6_narrative`: PASS (1:2 ratio verified)
  7. `test_spectrum_2020_eventual_ratio_2_to_5_note_in_s6`: PASS (2:5 ratio qualification verified)
  8. `test_table_h17_s6_ratios_and_implementation_hedge`: PASS (Table H17-S6 verified)
  9. `test_ratios_consistency_in_practice_companion`: PASS (Practice companion answers verified)
  10. `test_martial_races_dated_to_late_1880s_in_s6_prose`: PASS (Late 1880s demarcation verified)
  11. `test_lord_roberts_attribution_and_demarcation_in_practice_answer`: PASS (Lord Roberts anti-backdating rule verified)
  12. `test_narrative_prose_treasury_seizure_and_payment`: PASS (Station S5 prose verified)
  13. `test_practice_5marker_answer_treasury_consistency`: PASS (5-marker model answer verified)
  14. `test_table_and_timeline_treasury_consistency`: PASS (Table H17-S5 and timeline verified)
  15. `test_husband_and_father_in_law_distinction_in_s4`: PASS (Vikramaditya husband vs Lakshman Singh father-in-law verified)
  16. `test_minor_sons_identified`: PASS (Aman Singh and Sher Singh verified)
  17. `test_table_h17_s4_genealogy_consistency`: PASS (Table H17-S4 verified)
  18. `test_appendix_anchor_and_preamble`: PASS (Anchor `h17-source-status` and definitions verified)
  19. `test_appendix_table_structure_and_caption`: PASS (Table structure and caption verified)
  20. `test_appendix_claims_count_and_distribution`: PASS (27 rows: 13 S4, 14 S5 verified)
  21. `test_appendix_cautionary_footer_note`: PASS (Ledger scope footnote verified)

### B. Python Static Regression Suite
- **Command:** `python work/tests/h17_static_suite.py`
- **Execution Duration:** 0.15 seconds
- **Pass Rate:** 9 of 9 checks passed (100%)
- **Failures / Errors:** 0
- **Summary of Checks Executed:**
  1. `[PASS] R1 encoding`: U+2014=0, U+2013=0, non-ASCII=0 in 136,363 characters
  2. `[PASS] R2 tag balance`: balanced (section=8/8, table=13/13, tbody=13/13, thead=13/13, figure=4/4, div=24/24, ul=14/14, ol=1/1)
  3. `[PASS] R3 table caption`: 13 of 13 tables carry valid caption elements
  4. `[PASS] R4 figure twin`: 4 of 4 figures have valid ids and adjacent text twins
  5. `[PASS] R5 no scripting`: 0 script tags, 0 onclick attributes, 0 onload attributes
  6. `[PASS] R6 banned phase classes`: 0 matches for 5 banned tokens across classes and stylesheet selectors
  7. `[PASS] R7 ids and labels`: 25 unique element ids, all aria-labelledby targets resolve
  8. `[PASS] R8 source-status appendix`: Claim map (UNSUPPORTED=17, CONFLICT=10, total=27) matches appendix rows (UNSUPPORTED=17, CONFLICT=10, total=27)
  9. `[PASS] R9 conflict hedges`: 10 of 10 CONFLICT rows carry validated hedge sentences in keyword-matching station passages

---

## 3. Invariant Verification Ledger (Invariants A through G)

| Invariant | Requirement | Verification Method | Result | Notes |
|---|---|---|---|---|
| **Invariant A: Dash Compliance** | Zero em-dashes (U+2014), zero en-dashes (U+2013), zero HTML entities (`&mdash;`, `&ndash;`, `&#8212;`, `&#8213;`, `&#x2014;`, `&#x2013;`) | Full Unicode scan and regex entity search on 136,363 bytes | **PASS** | Exactly 0 instances found across staged HTML, automated test files, and static suite. |
| **Invariant B: Deprecated Template Classes** | Zero occurrences of `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap` | Full token and class attribute regex audit | **PASS** | Exactly 0 instances found in HTML elements, class attributes, and embedded CSS. Modern semantic classes utilized throughout. |
| **Invariant C: Peel Commission Ratios** | Station S6 Bengal Army European-to-Indian ratio fixed at 1:2; Madras/Bombay qualified toward 2:5 eventual ratio (Spectrum 2020 note) | Cross-sectional textual analysis across S6 narrative, Table H17-S6, and Practice companion | **PASS** | Bengal 1:2 ratio asserted without ambiguity. Madras/Bombay restructuring toward 2:5 explicitly documented in prose and Table H17-S6. Non-implementation hedge by 1859 clearly noted. |
| **Invariant D: Martial Races Timeline** | Late 1880s Lord Roberts doctrine demarcated and distinguished from 1859 Peel Commission | Station S6 prose and Practice companion answer audit | **PASS** | Roberts doctrine dated accurately to late 1880s (Commander-in-Chief 1887-1892). Explicit anti-backdating warning forbids treating it as finished 1859 policy. |
| **Invariant E: Gwalior Treasury Consistency** | Seizure of Lashkar treasury and payment of troops/arrears harmonized across prose, table, timeline, and practice answer | Text comparison across S5 prose, Table H17-S5, timeline twin, and 5-marker model answer | **PASS** | Harmonized across all surfaces. Historiographical hedge notes alternative locked-treasury accounts while recording rebel payment of pay and arrears. |
| **Invariant F: Avantibai Genealogy** | Raja Vikramaditya Singh identified as husband; Raja Lakshman Singh identified as father-in-law / predecessor; minor sons Aman Singh and Sher Singh named | Section S4 narrative, Table H17-S4, and Practice companion review | **PASS** | Precise kinship terminology maintained. Court of Wards context and minor sons inheritance accurately documented. |
| **Invariant G: Source-Status Appendix** | Table `H17-Source-Status` present with header anchor `id="h17-source-status"`, valid preamble, 27 indexed claims, and cautionary footer note | Markdown parsing against `H17-S4-S5-CLAIM-MAP.md` and HTML table inspection | **PASS** | Exactly 27 rows (17 UNSUPPORTED, 10 CONFLICT; 13 S4, 14 S5) 1:1 aligned with claim map. Cautionary footer note explicitly clarifies scope as internal evidence ledger. |

---

## 4. Invariant and Safety Audit Details

### A. Canonical Safety Audit
- **Target File:** `history/book/src/17-great-revolt-1857.html`
- **Git Status Check:** `git status --porcelain history/book/src/17-great-revolt-1857.html` returned completely empty stdout.
- **Audit Finding:** The canonical source file is untouched and pristine in git status. No premature promotion has occurred. All work has been performed strictly in the staging directory `work/topics/history-modern/avd/staging-h17/`.

### B. Print Proofing and Media Styles Audit
- **CSS Rule Inspection:**
  - `@media print` includes:
    ```css
    @media print {
      body { background: #FFFFFF; color: #000000; }
      .station { border: 1px solid #666666; background: #FFFFFF; }
      th { background: #000000; color: #FFFFFF; }
      .station, .mains, .svg-wrap { page-break-inside: avoid; }
      .station { page-break-inside: avoid; }
      h2, h3, h4 { page-break-after: avoid; }
      table, figure { page-break-inside: avoid; }
    }
    ```
  - The previous defect identified in earlier drafts (`.station { page-break-inside: auto; }` overriding the avoid rule) has been completely eradicated. `.station { page-break-inside: avoid; }` is active and effective.
  - SVG structural connector lines: All connector lines in timeline diagrams have been verified at `stroke-width="1.5"` or greater (`{'1.5', '2', '3'}`), ensuring crisp monochrome print reproduction without thin-line dropout.

### C. Dash Compliance Across Artifacts
- `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`: 0 em-dashes, 0 en-dashes.
- `tools/tests/test_h17_staging_verification.py`: 0 em-dashes, 0 en-dashes.
- `work/tests/h17_static_suite.py`: 0 em-dashes, 0 en-dashes.
- `work/reports/H17-STATIC-SUITE-RESULTS.md`: 0 em-dashes, 0 en-dashes.
- `work/reports/H17-AUTOMATED-TEST-SUITE-RESULTS.md`: 0 em-dashes, 0 en-dashes.
- `work/reports/US-12-H17-FINAL-ACCEPTANCE.md`: 0 em-dashes, 0 en-dashes.
- Current review document: 0 em-dashes, 0 en-dashes.

---

## 5. Structural and Historical Review Findings

### A. Resolution of Avantibai Death Historiography (F5 Resolution)
Earlier peer review notes flagged an overstatement of doubt regarding the death of Rani Avantibai (the phrase "The manner of her death is not settled" overlooked agreement across repository records on self-inflicted death).
- **Current Staging Prose:**
  "Every account has her taking her own life rather than being taken alive, and they differ only on the weapon, naming a dagger in some versions and her own sword in others; none of them has her killed in the fighting itself. The date remembered is 20 March 1858."
- **Finding:** The revised phrasing accurately captures the consensus across repository sources (self-inflicted martyrdom) while properly isolating the factual variance to the weapon (sword vs dagger).

### B. Jhansi Annexation Timeline Clarification (S4-43)
- The text explicitly disambiguates the annexation date (1854) from Raja Gangadhar Rao's death (November 1853), warning that accounts citing 1853 have conflated the ruler's death with the formal Doctrine of Lapse annexation order. Secondary support from Spectrum 2020 p. 125 is cited.

### C. Scindia and Holkar Alignment Disambiguation (S5-40)
- Table H17-S5 and Section S5 narrative accurately clarify that while Maharaja Jayajirao Scindia and Tukojirao Holkar II remained aligned with the British, their state troops and contingents rebelled and actively joined the uprising.

### D. Rose Quotation Historiographical Caution (S5-18)
- The celebrated quote regarding Rani Lakshmibai ("the only man among them") is framed with appropriate scholarly caution as a widely quoted attribution rather than a verbatim line located directly in Rose's formal military despatch.

### E. Source Status Synchronization
- The source status table comprises exactly 27 claims (17 UNSUPPORTED and 10 CONFLICT), matching the 27 flagged claims in `work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md`. All 10 CONFLICT claims possess matched narrative hedges in Stations S4, S5, and S6.

---

## 6. Peer Review Sign-Off and Readiness for Chief Acceptance Gate

1. **Automated Verification:** 100% verified (21/21 in verification harness, 9/9 in static regression suite).
2. **Safety and Integrity:** Canonical source untouched; staging candidate is fully isolated and cryptographically hashed (`56695a729cd0b09a3f2c3e3964cf9cb8eac73cc7f42039aaa92da60697fb3fcb`).
3. **Punctuation and Typography:** Zero em-dash and en-dash violations confirmed across candidate and test artifacts.
4. **Print and Accessibility:** Avoid break rules active; accessible twins and text descriptions complete; SVG stroke widths print-safe.
5. **Historical Consistency:** Central India resistance narrative (S4) and Gwalior campaign (S5) are fully coherent with Station S6 post-1857 settlements.
6. **Inspection of US-12 Lead Report:** The formal US-12 Lead Acceptance report (`work/reports/US-12-H17-FINAL-ACCEPTANCE.md`) authored by `deepai-avd` has been inspected. Its recorded metrics, hashes, and repair summaries are 100% consistent with this independent review. It contains 0 em-dashes and 0 en-dashes.

**Final Determination:**
Chapter H17 Staging Candidate `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html` is **READY AND APPROVED** for the Chief Acceptance Gate.
