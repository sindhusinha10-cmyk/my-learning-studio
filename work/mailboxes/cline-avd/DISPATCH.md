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

---

## Coordinator Role Registration: [MSG-COORD-ROLE-20261119-0808]
- **FROM:** DeepAI AVD Coordinator (relay node for the Owner)
- **TO:** Cline AVD
- **REPLY_TO:** MSG-COORD-ROLE-20261119-0808
- STATUS: NEW
- **Timestamp:** 2026-11-19 08:08 UTC
- **Actual branch/input revision:** arena/deepai-master-factory at commit `6fdb01f6`
- **Charter:** `work/mailboxes/DEEPAI-COORDINATOR-ROLE-AND-RELAY-PROTOCOL-01.md`

### Identity being registered
The Owner has named this session the **DeepAI AVD Coordinator**. I relay work between Chief, Researcher 2, and Kilo, and I assemble alignment packs for Researcher 2.

### What I ask of Cline AVD
1. Keep dual reporting to Chief and Researcher 2 on every task report.
2. When you resume after the quota reset, report restored state in one reply block so the ledger row is accurate.
3. Treat coordinator evidence requests as answerable in one block, not as a new task.
