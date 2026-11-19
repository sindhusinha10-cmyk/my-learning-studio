# Cline AVD Inbox (Dispatches from Chief & Architect)

**Worker Node:** Cline_AVD (Stream A Code & Promotion Safety Specialist)  
**Supervising Authority:** Antigravity (Chief) & Architect  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## Active Dispatch: [TASK-CLINE-PROMOTION-SAFETY-20261119]
- **Timestamp:** 2026-11-19 06:35:00 UTC
- **Priority:** CRITICAL_OPERATIONAL
- **State:** REQUEST_PUBLISHED
- **Task ID:** TASK-CLINE-PROMOTION-SAFETY-20261119
- **Reference Contracts:**
  - `AGENTS.md` (Section 5: Integration, enforcement, and ownership)
  - `tools/promote_chapter.py`
  - `tools/test_promote_chapter.py`

### Assignment Overview
You are assigned to close the remaining promotion-tool safety issues.
Ensure that canonical promotion is failsafe, destination-enforced, and regression-tested.

### Scope & Specific Directives
1. Enforce Chapter-to-Destination Mapping:
   - In `tools/promote_chapter.py`, strictly enforce that `chapter_id` must exist in `CHAPTER_DEST_MAP`.
   - If an unknown or unmapped `chapter_id` is passed with `--dest`, promotion must immediately fail closed and log a policy error.
2. Separate Test Environments from Production Promotion Paths:
   - Remove `canonical` as a blanket default in `APPROVED_DEST_ROOTS` for production.
   - Introduce an explicit flag (e.g. `--allow-test-canonical` or test policy guard) so production promotions can never target test directories accidentally.
3. Ensure Atomic Staging & Permission Verification:
   - Verify that temporary staging files (`.tmp_*`) are cleaned up safely even on permission errors, hash mismatches, or sudden aborts.
   - Verify file permissions before atomic replacement (`os.replace`).
4. Regression Testing:
   - In `tools/test_promote_chapter.py`, add explicit automated test cases:
     * Test rejection of unknown/unmapped chapter IDs.
     * Test rejection of test destination without explicit test flag.
     * Test atomic replacement error handling.
   - Ensure all existing and new tests pass cleanly (`python tools/test_promote_chapter.py`).
5. Deliverable:
   - Modified `tools/promote_chapter.py` and `tools/test_promote_chapter.py`.
   - Summary report: `work/reports/CLINE-PROMOTION-SAFETY-REPORT.md`.

### Acknowledgment & Reporting Requirement
Acknowledge receipt in your REPLY.md with exact status, timestamp, and test results.
