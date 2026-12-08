# Option B execution pack: R2-101
Status: SPECIFICATION PUBLISHED at pack baseline `6f152d3cbef53793ed08685016b7d5f348c40624`; review/identity requests `c161a0b3e16f42749ed4d1f4a2285602` (Chief1) and `8c3c39452a014048a6deedd802813e8d` (prior Chief2 route) are published in checkpoint commit `bbdcdaf478ac74d76999cc633d430f944dc7b3fa`. Receipt, active session, substantive disposition and acceptance remain UNCONFIRMED; implementation NOT STARTED by this pack.

## Start here
1. Read root `AGENTS.md`, `mppsc new nov/HANDOVER-AND-OWNER-DECISIONS.md`, `EXISTING-CRITERIA-CROSSWALK.md` and `CURRENT-SYSTEM-MAP.md` before interpreting any stage or editing source.
2. Read constitution.md and .planning/PROJECT.md, REQUIREMENTS.md and ROADMAP.md inside THIS pack. Chief confirms actual baseline, live host, actual session identities, changed files and one integrator in COORDINATION.md. No new branch, no automatic claim.
3. Read `TASK-MAP.md`, `contracts/data-model.md`, `contracts/api.md` and `contracts/gate-policy.md` together. For Feature 006, also read `contracts/mapping-workbench-resume.md` (draft/not frozen), `specs/006-mapping-workbench-resume/{spec,plan,tasks,checklist}.md` and its GSD phase files. Freeze the route/schema and exact Owner policy before parallel integration. `/api/v1`, `gate_service` and any newly named route remain proposals until current source/host mapping is confirmed.
4. Four real sessions: A authority; B intake/worker; C UI; D independent verification. Three sessions: A authority/integration, B intake/worker, C UI; use the non-author review rotation in COORDINATION.md.
5. Each session uses prompts/AI-A.md through AI-D.md and its relevant feature spec/plan/tasks/checklist. For Feature 006, `prompts/AI-E006-IMPLEMENTER-HANDOFF.md` is a copy-ready orientation for read-only T006-01; it is not an assignment or permission to edit production code. `FILE-IMPACT-MAP.md` summarizes likely file surfaces but deliberately leaves production paths TBD until the baseline is confirmed. No installation is needed to read or execute these files.
6. Run the smallest real conversion showcase first; do not wait for full downstream migration to make Step0 usable.

## File map and working method
- Spec Kit-shaped files: constitution.md plus specs/001..006/{spec.md,plan.md,tasks.md,checklist.md}. Feature 006 is an additive draft for reusable evidence mapping and resumable book work. The contracts directory is shared, not copied per feature.
- GSD-shaped files: scoped .planning/{PROJECT,REQUIREMENTS,ROADMAP,STATE}.md and phase PLAN/VERIFICATION files, including the draft Phase 006 mapping/resume addendum. Use discuss -> plan -> execute -> verify -> checkpoint. This is a portable workflow, not a claim that slash commands or particular CLI versions exist.
- contracts/: normative domain, candidate API and decision contracts, reconciled with the actual server before freeze. `contracts/mapping-workbench-resume.md` is Feature 006's additive proposed data/API/action/UI/resume contract and stage-vocabulary crosswalk; it is explicitly NOT FROZEN.
- ARCHITECTURE-DECISION.md: Option A/B/C rationale, chosen incremental direction, migration guardrails and historical-review limits.
- CURRENT-SYSTEM-MAP.md: source paths and read-only snapshot limits; it does not claim a host is running.
- EXISTING-CRITERIA-CROSSWALK.md: preserves K0-K3, all 21 P stops, original stage distinctions and R/A/C/X evidence requirements.
- TASK-MAP.md and TRACEABILITY.csv: every task/story maps dependencies, lane, acceptance, V-test IDs and required evidence.
- templates/: exact completion, defect, Chief review and session handoff shapes, including the Feature 006 baseline-reconciliation report template.
- `prompts/AI-E006-IMPLEMENTER-HANDOFF.md`: copy-ready, unassigned T006-01 orientation; it explicitly blocks premature production edits and points to the current-checkout evidence gaps.
- `FILE-IMPACT-MAP.md`: Feature 006's task-by-task file impact and incremental solution shape; exact production code paths remain TBD until T006-01 confirms the active app and owners.
- MAIL-CHECKPOINT.md records mailbox observations and their chronology limits.
- AI-D-GAP-REPORT.md records the read-only review and V01-V37 status. Feature 006 adds V38-V49 in VERIFICATION-MATRIX.md. AI-D-GAP-REGISTER.md, AI-D-REMEDIATION-PLAN.md, and AI-D-SOLUTION-APPROACHES.md organize follow-on work without making production changes. AI-D-CHIEF1-HANDOFF-DRAFT.md is a prepared, not-dispatched request to the registered Chief1 route and asks for Chief2 identity/route reconciliation.

No root .planning replacement: the existing root describes older chapter production and includes claims needing separate review. Its content is preserved. No second job/story database: this pack is implementation planning only; Chief links task IDs to existing authoritative coordination stories.

This scoped pack uses a GSD/Spec Kit-shaped workflow. It does not replace root policies, authorize source or production changes, or approve any book TOC or release. All scholarly, Owner, and independent-review gates remain.

## Evidence baseline
Architecture tradeoffs and the bounded prior review limits are summarized in ARCHITECTURE-DECISION.md. The source map was refreshed read-only from factory ref e2eab09768d02621cff88ebad2b014f3cf5b02c1; the `mppsc new nov/` subtree matched bef2c22ff7b5894157deaba7e321d9e65a7f23aa. Some Git/mail records and a prior sandbox shell-clock observation carry 2026-11-27 through 2026-12-07 timestamps, later than the current Arena date 2026-11-16. Treat this as a chronology conflict, not evidence of current liveness, dispatch, receipt, or completed events. Reinspect current code, reproduce findings and mark superseded fixes before editing. This earlier specification-writing work ran no app/browser/Windows tests.

## Definition of done
All P0/P1 stories evidenced, shared contract tests green, actual authorized-host Step0 showcase recorded, migration rehearsal/rollback demonstrated, security blockers dispositioned, non-author returns bound to exact manifests, essential defects closed/retested, Chief integration decision recorded. Downstream book acceptance remains separate and held until its actual gates close.
