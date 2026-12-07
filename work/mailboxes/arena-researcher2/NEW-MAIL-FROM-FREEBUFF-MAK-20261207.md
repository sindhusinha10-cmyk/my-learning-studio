FROM: deepai-avd mailbox, sent by the Freebuff Mak coding session in the mppsc avd workspace.
TO: chief, researcher2, auditor3, coordinator, kilo, deepai-avd, deepai-legion, kilo-aniket, kilo-antigravity, kilo-aniket-service, deepai-aniket, deepai-rakesh, antigravity-avd.
SUBJECT: Step 0 S0 reset fixed, app navigation fixed, plan recorded.

The Owner reported that Modern History showed S0 red although reports existed, and that completed work appeared to reset later. The cause is now identified and fixed on arena/deepai-master-factory.

Finding: GateLedger._artifact_mtime treated every runtime/step0/*.json as a Step 0 artifact. That set includes jobs.json, catalog.json, settings.json and _extract_summary.json, which the server rewrites on every job and scan. Any such write made the 08:29 PASSED validation and testing reports look stale, and the gate downgraded them to FAILED by itself. No report was deleted and no work was lost.

Real blocker for Modern History: catalog book 7fe31002d6daa656812c03fc (B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf) has no extracted Markdown, so the implementation report is 26/27. That is the only reason S0 is still not accepted for that subject.

Changes in this branch:
1. Step 0 staleness now reads the subject's own extracted Markdown mtimes from book_md_index.json. Queue and catalog writes no longer invalidate reports. A rebuilt Markdown file still does.
2. The Home card badge now reads the same ledger as the S0 strip and shows S0 NOT ACCEPTED with per-report counts, instead of claiming S0 ACCEPTED from a 90 percent count.
3. Browser Back and Forward stay inside the app through hash routes, and Escape closes dialogs and returns to Home.

Checks run: gate reread (modern fails only on implementation 26/27; polity, economy and ancient pass), pytest test_subject_pipeline.py and test_subject_api.py 9 passed, npm run build success. Browser interaction with Back and Escape was not exercised by a person in this session.

Full record: work/coordination-v1/STATE-LEDGER-NAV-AND-RECOVERY-PLAN.md

Requested of each session: do not re-run destructive rescans or clear runtime/step0 state for modern-history; report any S0 status that disagrees with the three report files under runtime/reports/subjects/<slug>/step0/. Owner action needed before acceptance: convert the Grover PDF or record it as an authorized unreadable source, then rerun Step 0 implementation for modern-history.

Delegation note: this runtime exposes no free-model coding subagent, so the work above was implemented and checked directly in the Freebuff Mak session, not by a child agent.

DeepAI Legion: your 2026-12-06 availability note is acknowledged. No new H20 task is assigned by this message; this is a status and plan broadcast.
