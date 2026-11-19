# H17 Automated Verification & Quality Gate Test Suite Results

- **Test Suite:** `tools/tests/test_h17_staging_verification.py`
- **Target File:** `work\topics\history-modern\avd\staging-h17\17-great-revolt-1857.staged.html`
- **File SHA256:** `8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c`
- **File Size:** 136,122 characters (1,300 lines)
- **Execution Timestamp:** 2026-11-19 15:17:48 UTC
- **Test Runner:** Python `unittest` standard suite
- **Overall Verdict:** **100% PASS (21/21 Tests Passed in 0.0275s)**

---

## 1. Test Invariant Breakdown

| Invariant | Description | Tests | Failures | Status |
|---|---|---|---|---|
| **Invariant A** | Dash Compliance (0 U+2014, 0 U+2013, 0 HTML entities) | 3 | 0 | **PASS** |
| **Invariant B** | Deprecated Template Classes (0 .phase-trigger, .phase-mech, etc.) | 2 | 0 | **PASS** |
| **Invariant C** | Station S6 Peel Commission Ratios (Bengal 1:2, Madras/Bombay 2:5 note) | 4 | 0 | **PASS** |
| **Invariant D** | Station S6 Martial Races Timeline (Late 1880s Lord Roberts doctrine) | 2 | 0 | **PASS** |
| **Invariant E** | Station S5 Gwalior Treasury Consistency (Prose, table, & 5-marker) | 3 | 0 | **PASS** |
| **Invariant F** | Avantibai Genealogy (Vikramaditya husband, Lakshman Singh father-in-law) | 3 | 0 | **PASS** |
| **Invariant G** | Station S4/S5 Source-Status Appendix (31 claims, structure, notes) | 4 | 0 | **PASS** |

---

## 2. Detailed Test Method Executions

| Test Class | Method Name | Invariant | Result |
|---|---|---|---|
| `TestInvariantA_DashCompliance` | `test_zero_em_dashes` | InvariantA | **PASS** |
| `TestInvariantA_DashCompliance` | `test_zero_en_dashes` | InvariantA | **PASS** |
| `TestInvariantA_DashCompliance` | `test_zero_html_dash_entities` | InvariantA | **PASS** |
| `TestInvariantB_DeprecatedTemplateClasses` | `test_zero_deprecated_class_tokens` | InvariantB | **PASS** |
| `TestInvariantB_DeprecatedTemplateClasses` | `test_zero_deprecated_phase_class_attributes` | InvariantB | **PASS** |
| `TestInvariantC_PeelCommissionRatios` | `test_bengal_ratio_1_to_2_in_s6_narrative` | InvariantC | **PASS** |
| `TestInvariantC_PeelCommissionRatios` | `test_ratios_consistency_in_practice_companion` | InvariantC | **PASS** |
| `TestInvariantC_PeelCommissionRatios` | `test_spectrum_2020_eventual_ratio_2_to_5_note_in_s6` | InvariantC | **PASS** |
| `TestInvariantC_PeelCommissionRatios` | `test_table_h17_s6_ratios_and_implementation_hedge` | InvariantC | **PASS** |
| `TestInvariantD_MartialRacesTimeline` | `test_lord_roberts_attribution_and_demarcation_in_practice_answer` | InvariantD | **PASS** |
| `TestInvariantD_MartialRacesTimeline` | `test_martial_races_dated_to_late_1880s_in_s6_prose` | InvariantD | **PASS** |
| `TestInvariantE_GwaliorTreasuryConsistency` | `test_narrative_prose_treasury_seizure_and_payment` | InvariantE | **PASS** |
| `TestInvariantE_GwaliorTreasuryConsistency` | `test_practice_5marker_answer_treasury_consistency` | InvariantE | **PASS** |
| `TestInvariantE_GwaliorTreasuryConsistency` | `test_table_and_timeline_treasury_consistency` | InvariantE | **PASS** |
| `TestInvariantF_AvantibaiGenealogy` | `test_husband_and_father_in_law_distinction_in_s4` | InvariantF | **PASS** |
| `TestInvariantF_AvantibaiGenealogy` | `test_minor_sons_identified` | InvariantF | **PASS** |
| `TestInvariantF_AvantibaiGenealogy` | `test_table_h17_s4_genealogy_consistency` | InvariantF | **PASS** |
| `TestInvariantG_SourceStatusAppendix` | `test_appendix_anchor_and_preamble` | InvariantG | **PASS** |
| `TestInvariantG_SourceStatusAppendix` | `test_appendix_cautionary_footer_note` | InvariantG | **PASS** |
| `TestInvariantG_SourceStatusAppendix` | `test_appendix_claims_count_and_distribution` | InvariantG | **PASS** |
| `TestInvariantG_SourceStatusAppendix` | `test_appendix_table_structure_and_caption` | InvariantG | **PASS** |

---

## 3. Cryptographic Verification & Audit Integrity

- **Candidate File:** `work\topics\history-modern\avd\staging-h17\17-great-revolt-1857.staged.html`
- **Candidate SHA256:** `8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c`
- **Total Tests Executed:** 21
- **Pass Rate:** 100.0%
- **Total Failures:** 0
- **Total Errors:** 0
- **Execution Duration:** 0.0275 seconds

### Key Evidence Audited:
1. **Punctuation:** Zero em-dashes and zero en-dashes confirmed across all 134,835 characters.
2. **Templates:** Complete eradication of legacy `.phase-*` boilerplate classes; modern semantic structure validated.
3. **Peel Commission Ratios:** 1:2 European-to-Indian ratio in Bengal Army verified. Madras/Bombay ratio properly qualified with subsequent commissions toward 2:5 (Spectrum 2020 note) in prose, Table H17-S6, and Practice 11-marker answer.
4. **Martial Races Timeline:** Explicitly dated to late 1880s under Commander-in-Chief Lord Roberts (1887-1892), with anti-backdating rule to prevent confusion with 1859 Peel Commission.
5. **Gwalior Treasury:** Harmonized between Station S5 prose ('treasury at Lashkar ... seized to pay arrears'), Table H17-S5 ('bought paid army for 20 days'), and Practice 5-marker model answer ('treasury itself had already been seized and used to pay the troops').
6. **Avantibai Genealogy:** Raja Lakshman Singh verified as predecessor/father-in-law, Raja Vikramaditya Singh verified as deceased husband, Aman Singh and Sher Singh verified as minor sons.
7. **Source-Status Appendix:** Table `H17-Source-Status` confirmed with exactly 31 claims (14 from S4, 17 from S5), proper column schema, and authoritative cautionary ledger footnote.
