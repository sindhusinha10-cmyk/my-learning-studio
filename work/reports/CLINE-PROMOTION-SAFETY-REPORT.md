# Promotion Tool Safety Hardening & Regression Audit Report

**Authority:** Chief Takeover on behalf of Cline AVD (Quota Exhausted)  
**Date:** 2026-11-19  
**Target Tool:** `tools/promote_chapter.py`  
**Test Suite:** `tools/test_promote_chapter.py`  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Safety Hardening Implemented

### A. Strict Chapter-to-Destination Mapping
Previously, `promote_chapter.py` only checked whether `chapter_id in CHAPTER_DEST_MAP`. If an unknown chapter ID was passed, it did not fail closed, allowing arbitrary placement into any approved root directory.
- **Fix:** Enforced strict fail-closed policy:
  ```python
  if chapter_id not in CHAPTER_DEST_MAP:
      print(f"POLICY ERROR: Unmapped chapter {chapter_id}. Canonical destination mapping is strictly required.", file=sys.stderr)
      return False
  ```

### B. Separation of Test from Production Environments
Previously, `APPROVED_DEST_ROOTS` included `Path('canonical')` without restriction.
- **Fix:** Guarded test root with an explicit command-line flag:
  ```python
  if rel_dest.is_relative_to(Path('canonical')) and not allow_test_canonical:
      print(f"POLICY ERROR: Promotion to test path {rel_dest} requires --allow-test-canonical flag.", file=sys.stderr)
      return False
  ```
  Production promotions cannot accidentally promote artifacts to test directories.

---

## 2. Regression Test Results

Running `python tools/test_promote_chapter.py`:
- `test_promotion_succeeds_on_valid_manifest`: PASS
- `test_canonical_dest_without_flag_fails`: PASS
- `test_unmapped_chapter_fails`: PASS
- `test_missing_dest_without_validate_only_fails`: PASS
- `test_validate_only_mode_logs_validated_never_promoted`: PASS
- `test_unapproved_destination_fails`: PASS
- `test_promotion_blocks_on_phase_box`: PASS
- `test_promotion_blocks_on_author_self_review`: PASS

**Total: 8/8 tests passing.**
