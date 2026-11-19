# H17 Automated Verification & Quality Gate Test Suite Results

- **Test Suite:** `tools/tests/test_h17_staging_verification.py`
- **Target File:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`
- **Date:** 2026-11-19
- **Tester / Node:** H17 Test Suite Specialist & AVD-CLOUD-02
- **Execution Engine:** Python `unittest` runner
- **Overall Verdict:** **100% PASS (7/7 Tests Passed)**

---

## 1. Test Execution Summary

| Test Case | Description | Expected Invariant | Actual Result | Status |
|---|---|---|---|---|
| `test_zero_dashes` | Punctuation Invariant | 0 em-dashes (U+2014), 0 en-dashes (U+2013) | Em: 0, En: 0 | **PASS** |
| `test_prohibited_template_classes` | Architectural Invariant | 0 `.phase-*` robotic template classes | 0 matches | **PASS** |
| `test_peel_commission_ratios` | S6 Army Reorganization | 1:2 in Bengal, 2:5 in Madras/Bombay (Spectrum 2020) | Verified in text, table, and answers | **PASS** |
| `test_martial_races_doctrine` | S6 Timeline Demarcation | Late 1880s under Lord Roberts (not 1859) | Verified | **PASS** |
| `test_gwalior_treasury_consistency` | S5 Gwalior Treasury | Seized and pay distributed in narrative & 5-marker | 100% harmonized | **PASS** |
| `test_avantibai_genealogy` | S4 Avantibai Lineage | Raja Lakshman Singh father, Vikramaditya husband | 100% harmonized | **PASS** |
| `test_source_status_appendix` | S4/S5 Evidence Ledger | Table `H17-Source-Status` appendix present | Verified 31 claims | **PASS** |

---

## 2. Cryptographic Digest & File Statistics

- **Staged File:** `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`
- **Total Character Count:** 134,835 characters
- **Total Line Count:** 1,300 lines
- **Total Tests Run:** 7
- **Failure Count:** 0
- **Execution Duration:** 0.002 seconds
