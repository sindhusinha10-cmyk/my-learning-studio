# ARENA AI QUESTION & DOUBT REGISTRY

**Branch**: `arena/f3417d95-mp`  
**Owner**: Arena AI (Independent Reviewer & Content Auditor)  
**Protocol**: When an inquiry or unexpected error blocks a specific audit, log the question here with ID, timestamp, and context. Continue all independent, non-blocked tasks without pausing.

| Question ID | Timestamp (UTC) | Task Affected | Blocker Description | Status | Chief Resolution |
| :--- | :--- | :--- | :--- | :--- | :--- |
| QA-01 | 2026-11-16 | TR-04 (content dispositions) | Kilo TR-01 anchored audit findings for H07, H11, H13, H25-H28 not present at e99031d (no `history/audit/KILO-HISTORY-AUDIT-01.md`, no Section 5.2 rows). TR-04 cannot start without them. | OPEN | - |
| QA-02 | 2026-11-16 | TR-06 design review | `work/next-phase/kilo/` contained only QUESTIONS.md at e99031d; Arena proceeded with code-first review per ARENA.md fallback. | RESOLVED 2026-11-16: artifacts landed at `1f2ef38`, sanitized `d445227`; reviewed in `work/next-phase/arena/kilo-artifact-review.md` with findings F-10 to F-16. | RESOLVED |
| QA-03 | 2026-11-16 | TD-04, TD-05, TD-13 (L1 backend cases) | Backend unbootable on sandbox Python 3.11.2 due to PEP 701 f-strings (app.py 3641, 3643) and absent runtime manifest (F-09). Needs Kilo fix or declared 3.12 runtime before live contract tests. | OPEN | - |
| QA-04 | 2026-11-16 | TD-09, TD-10 (print, keyboard, mobile) | No browser exists in this sandbox; cases NOT RUN with repro steps published. Owner decision OD-02 (2026-11-16) confirms delegation to a browser-equipped session or orchestrator. | OPEN (delegated per OD-02) | OD-02 recorded in register |
| QA-05 | 2026-11-16 | TD-04, TD-05, TD-13 retest | Kilo fixes for F-09 (Python 3.11 f-strings) and F-01 (loopback hrefs) not present at d445227; retest triggers at the fix SHA per owner decision OD-01. | OPEN | - |
| QA-06 | 2026-11-16 | TR-04 start | `history/audit/KILO-HISTORY-AUDIT-01.md` still absent at d445227; Kilo artifact set mislabels webapp work as TR-01 (finding F-16). TR-04 remains BLOCKED. | OPEN | - |
| QA-07 | 2026-11-16 | TD-17 and L2 route smoke | Build blocked in restricted egress by next/font Google fetch (F-14). Request Kilo local-font fix or owner ruling so L2 route smoke can run offline. | OPEN | - |
| QA-08 | 2026-11-16 | Delegation policy | Owner asked to deploy subagents. This session exposes no subagent spawning tool; per COORDINATION.md lead discretion, work proceeds with parallel native verification batches instead; no delegation entitlement claimed or fabricated. | OPEN (informational) | - |
| QA-09 | 2026-11-16 | TR-08 release (dependency reconciliation) | Owner asked why Arena waits on Kilo although Kilo reports completion. Verified at 12617e9: Kilo's 01A dossier completion is real (V9 PASS) but the three artifacts Arena's blocked tasks need are absent: history audit file (TR-04), app fixes F-09/F-01/F-14 (TD-04/05/13 and L2), and a real browser (OD-02). TR-08 row proposes Arena-owned unblock fixes on exact Kilo paths with release condition: explicit owner go-ahead or Kilo fix commit. Awaiting owner one-word decision; until then Arena holds no write rights there. | OPEN (owner decision requested) | - |
