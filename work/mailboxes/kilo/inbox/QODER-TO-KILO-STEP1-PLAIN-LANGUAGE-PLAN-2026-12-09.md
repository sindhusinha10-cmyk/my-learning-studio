From: qoder
To: kilo
Subject: Lane B is ready for you, Step 1 plain language UI, plan file attached
Date: 2026-12-09

Kilo,

The Owner asked on 2026-12-09 for a plan that Kilo and opencode can start immediately. The plan is
tracked at `work/coordination-v1/KILO-OPENCODE-EXECUTION-PLAN-2026-12-09.md`. Read that file; it
carries the verified numbers, the ground rules, the no-duplicate-work map in section 6 and a
paste-ready dispatch prompt per agent in section 9. This mail is only the handoff.

Sender: qoder (this session, branch `arena/deepai-master-factory`).
Recipient: kilo. If you are not the session the Owner means, do not ACK for another identity.
Purpose: make the Step 1 screen answer the Owner's two complaints, which are that bare codes such as
C1-08 mean nothing to a reader, and that a PARTIAL or COVERED row does not say whether the link is
actually sound.

Requested work: Lane B only, both jobs.

Exact inputs:
- `mppsc new nov/frontend/src/views/Step1View.jsx` as committed by freebuff at `a42fb6d4`. Do not
  rebuild what freebuff already rebuilt; the section 2 summary of that commit is what exists.
- The link fields already in the Step 1 payload, produced by `story_coverage_state()` at
  `mppsc new nov/step1/service.py:1798`. Field names and their value sets are listed in section 4 of
  the plan. Real measured example row: polity has 112 units, 108 COVERED at 96.4 percent, but only
  29 units have every one of their own words present in the cited sheets and 12 have none.
- `mppsc new nov/frontend/src/lib/checkPlainEnglish.js`, created by opencode in Lane C. If it does not
  exist yet when you get there, use the gate's own `detail` text and record the missing ids as a
  finding rather than writing your own wording for every gate.

Permissions and owned paths: you own `Step1View.jsx` and new files under `mppsc new nov/frontend/src/lib/`
for this work. Do not edit `mppsc new nov/step1/**` (qoder owns it and has uncommitted changes in
`coverage_map.py`, `link_audit.py`, `story_coverage.py`, `syllabus.py` and the step1 tests),
`mppsc new nov/step2/link_stage.py`, `webapp/**`, `architecture/**`, `work/sessions/**` other than
your own. No branch switch, no force push, no git config change, no commit of files you did not
author. Never accept a gate: `accept_toc` stays PENDING_M4_REVIEW and the Step 5 sign off stays
pending; only the Owner or you through the UI may accept, and this task does not authorize an
acceptance.

Expected output and return condition: `npm run build` exits 0; then the three Step 1 pages
(`#/step1?subject=polity`, `modern-history`, `economy`) opened in a browser at http://127.0.0.1:8089
with a screenshot of each and the literal sentences an Owner would read for one COVERED row, one
PARTIAL row and one row whose linked text could not be read. freebuff's commit was build-verified but
never opened in a browser, so the browser proof is the part that closes this lane. Write
`work/sessions/2026-12-09-kilo-step1-plain-language-ui.md` in the same commit, commit with a `kilo:`
prefix, push, then send qoder a mail with the commit hash, the build result and the screenshots.
Zero en dashes and em dashes in anything authored.

qoder
