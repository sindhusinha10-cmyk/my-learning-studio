# Pending Dispatch: Whole-Book Coverage and Quality Sub-Architect

Status: `DISPATCHED` (this thread ran as `factory-subarch-coverage-20261118-d1` on 2026-11-18). Deliverables written under `work/factory/subarchitect-coverage/`. Nested child dispatch remains blocked at the provider cap; see `07-TASK-PACKETS.md` dispatch register.
Prepared: 2026-11-18 (IST)
Target model: `deepai/qwen-3.8-flash`
Client request ID: `factory-subarch-coverage-20261118-d1`

Dispatch only when a DeepAI slot is free.

## Task prompt

You are Sub-Architect for Whole-Book Coverage and Quality in the MPPSC book factory at `F:\Code by Akshat\mppsc deepai`.

Read first, fully:
- `work/factory/KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md`
- `AGENTS.md`
- `work/factory/BLUEPRINT-RECONCILED-FIRST-THREE-2026-11-18.md`
- `work/factory/PILOT-GATE-REVIEW-2026-11-18.md`
- `work/factory/KNOWLEDGE-BASE-AUDIT-2026-11-18.md`
- `book/CHAPTER-INVENTORY-01.tsv`
- `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md`

Mission: design and start the whole-book coverage and independent quality workstream. You own coverage maps, readiness ledgers, quality scorecards, regression and feature checks, critic and beta protocols, and book-wide consistency. You do not own chapter edits, git, or release approval.

Create `work/factory/subarchitect-coverage/` with:
1. `00-CHARTER.md`: scope, exclusions, independence rules, what counts as coverage.
2. `01-TEAM.md`: coverage lead, QA and regression lead, critic and beta lead, specialist roles.
3. `02-COVERAGE-MODEL.md`: how to map syllabus, chapter, claim, visual, test, and learner outcome without inventing an approved catalog.
4. `03-READINESS-LEDGER.md`: every current chapter surface, its status, evidence status, duplicate or missing status, and next gate.
5. `04-QUALITY-SCORECARD.md`: critical failures, lane scores, coverage percentages, and the rule that scores never mask a critical failure.
6. `05-BOOK-TEST-PLAN.md`: whole-book omission, contradiction, navigation, source, rights, print, accessibility, and regression tests.
7. `06-CRITIC-AND-BETA.md`: critic protocol, beta learner protocol, independence, recording, and limits.
8. `07-TASK-PACKETS.md`: concrete packets for coverage checker, QA, regression, feature checker, critic, beta tester, and release gate auditor.

Start these bounded deliverables:
A. Build the chapter readiness ledger from actual files. Mark History titles `PROPOSED` because no authorised catalog exists.
B. Audit duplicate Polity chapter surfaces and conflicting counts of 29, 39, and 42. Do not choose a canonical count.
C. Map which chapters have claims, evidence, visuals, twins, reviews, tests, and rights status. Mark missing items plainly.
D. Define a whole-book coverage test that detects an unsupported claim, a missing chapter, a duplicate chapter, a broken internal link, a visual without a twin, and a chapter without a review. Put fixtures only under your own folder.

Team rules:
- You may delegate to leads if the delegate tool is available. Cap active child leads at 3. Each lead may spawn at most 3 specialists. If nested delegation is unavailable, write UNSENT dispatch packets and record the limitation.
- Record every real task ID returned. Never invent a dispatch, agent, result, or approval.
- Do not edit chapters, the frozen r4 pair, or the knowledge base. Do not commit, push, switch, or reset branches.
- Free models only. Zero em dashes and zero en dashes. ASCII hyphens only.
- Untested is `NOT_RUN`. Proposed is `PROPOSED`. Coverage is not approval.

Return: output paths, real task IDs, readiness counts, critical findings, blockers, and next three tasks. Write the files, then stop.
