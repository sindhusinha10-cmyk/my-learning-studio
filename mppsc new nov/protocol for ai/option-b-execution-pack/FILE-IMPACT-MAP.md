# Feature 006 file-impact map and implementation shape

Status: **PLANNING AID ONLY / NOT AN ASSIGNMENT / NO PRODUCTION FILES AUTHORIZED**. This map makes the intended code surfaces easier to discuss; it does not identify a confirmed production app or grant permission to edit it.

Repository snapshot inspected: `314e3808` (`arena/0bc8aeb1-mp`). Recheck the branch and working tree before acting on this map.

## Bottom line

Feature 006 has a detailed domain/API proposal and task sequence, but the exact production code paths are **not yet known**. The first task remains read-only T006-01. Do not turn the example `webapp` routes, the Step0 converter, or a design snapshot into the implementation target without Chief confirmation.

The intended shape is incremental: **one confirmed app, one existing data/task authority, one server-side mapping service, one reusable mapping panel, one work/resume panel, and focused tests**. Do not add a new app, database, task queue, provider, or stage system.

## What is confirmed in this checkout

| Exact path | What the tracked source shows | Safe interpretation |
| --- | --- | --- |
| `webapp/src/app/book-workshop/route.ts` | Serves the `work/design/book-builder-086` workshop assets. | Example workshop route, not proof of the production Studio. |
| `webapp/src/app/api/book-workshop/[action]/route.ts` | Example questions/state/save/lock API; saved bindings include `scope: WORKSHOP_EXAMPLE_ONLY` and `productionAcceptance: BLOCKED`. | Do not extend this as the Feature 006 production API unless Chief explicitly confirms it is the target and authorizes the change. |
| `webapp/src/lib/book-workshop.ts` | Locates workshop assets and a local/private JSON state path. | Example-workshop helper, not established as the authoritative Feature 006 store. |
| `mppsc new nov/step0/server.py`, `mppsc new nov/step0/worker.py`, `mppsc new nov/step0/test_step0.py` | A separate tracked Step0 conversion slice and its tests. | Do not add mapping/work-packet state here unless the route, ownership, and relationship to the active app are confirmed. |
| `contracts/mapping-workbench-resume.md` | Proposed domain, actions, API operations, UI behavior, resume and invalidation rules. | Draft contract; not frozen or implemented. |
| `specs/006-mapping-workbench-resume/{spec,plan,tasks,checklist}.md` and `.planning/phases/006-mapping-workbench-resume/{PLAN,VERIFICATION}.md` | Feature scope, sequencing, acceptance and phase guidance. | Planning sources; task status remains unassigned/not started. |
| `templates/BASELINE-RECONCILIATION.md` | Evidence template for actual app/route/store/pool/stage/source mapping. | T006-01 output template. The phase report should be created only if absent; never overwrite a prior report. |

No `webapp/package.json` is tracked, and `mppsc new nov/frontend/` and `mppsc new nov/backend/` are not tracked in this snapshot. The exact build/test commands and the production API, UI, database, task-pool adapter, migration directory, and test directory therefore still need to be discovered from the authorized current checkout/runtime.

## File-impact matrix

“Exact application path: TBD” is intentional. T006-01 must replace it with an evidence-backed path before product edits. Lane names below are proposed coordination roles, not actual assignments.

| Task | Existing docs/contracts to use or update | Application files to locate after T006-01 | Change boundary and evidence |
| --- | --- | --- | --- |
| **T006-01 Baseline** | `templates/BASELINE-RECONCILIATION.md`; output: `.planning/phases/006-mapping-workbench-resume/BASELINE-RECONCILIATION.md` | None. Read-only inspection only. | Record branch/commit, real entrypoints and consumers, auth/store, existing TaskID and lease authority, stage vocabulary, source/rights scope, file owners, and blockers. |
| **T006-02 Contract freeze** | `contracts/mapping-workbench-resume.md`; reconcile relevant shared `contracts/data-model.md`, `contracts/api.md`, `contracts/gate-policy.md`; record one-writer ownership in `COORDINATION.md`. | No application path until the actual model/store is identified. | One authorized writer freezes IDs, revisions, statuses, permissions, hashes, idempotency, API semantics, and stage/Owner crosswalk. No migration or parallel contract authority yet. |
| **T006-03 EvidenceAssist** | Feature contract sections on action, strict validation, and provider absence. | Existing server-side action/service registry, approved adapter, proposal schema/validator, and their unit tests. Exact paths: TBD. | Validate request manifest and rights; call only an existing approved server adapter; reject unknown/stale IDs and hashes; persist proposal-only output. If no adapter exists, return typed `NOT_CONFIGURED`; live inference stays `NOT_RUN`. |
| **T006-04 Intake and decisions** | Feature contract API/record sections; shared API and gate contracts after freeze. | Existing authenticated API handlers, domain service, source/evidence persistence adapter, and API tests. Exact paths: TBD. | Immutable source/evidence revisions, stable locators, per-target decisions, auth/rights checks, idempotency, and atomic stale-manifest conflict. No AI proposal writes an accepted placement. |
| **T006-05 Mapping UI** | Feature spec US25-US27 and the confirmed route/component conventions. | One shared `EvidenceMappingPanel`, typed client/API adapter, confirmed intake/Step1/Step2/Step3 call sites, and component/accessibility tests. Exact paths: TBD. | Keep curriculum topics, each edition's actual TOC and source evidence distinct. Preview exact batch targets; record one decision per placement. Do not create a new app or assume a Step3A/Step3B route. |
| **T006-06 Checkpoint/resume** | Feature contract work-packet and lease rules; shared task/job/manifest contract. | Existing persistence model/migration, task-pool/StageRun adapter, checkpoint service, and restart/concurrency tests. Exact paths: TBD. | Add a packet/checkpoint linked to an existing authoritative TaskID/StageRun. Reuse its lease/fencing rules. Never create another queue or claim ownership from a saved UI status. |
| **T006-07 Progress UI** | Feature spec US28-US29. | One shared `BookWorkPanel`, typed client, confirmed Studio call sites, and UI tests. Exact paths: TBD. | Render actual last-observed task/lease events, artifacts, blocker, next action, and separate execution/review/Owner states. Unknown totals stay indeterminate; no fake heartbeat. |
| **T006-08 Impact/invalidation** | Feature contract dependency-edge and stale rules; shared manifest contract. | Existing dependency/manifest service or an additive module in the confirmed app, plus mutation/invalidation tests. Exact paths: TBD. | Invalidate only hash-bound dependents; preserve prior artifacts/decisions and prove unrelated books/nodes stay unchanged. |
| **T006-09 Verification** | `VERIFICATION-MATRIX.md` V38-V49; Feature 006 checklist. | Tests in the actual app's existing test runner and CI conventions. Exact paths/commands: TBD. | Cover model/API/UI, rights/auth, accessibility, stale IDs/hashes, row decisions, lease collision, restart/resume, dependency impact, and no-adapter behavior. Mark unavailable host/provider/source checks `NOT_RUN`. |
| **T006-10..12 Closeout** | `templates/COMPLETION.md`, `COORDINATION.md`, task map and integration/rollback records. | Only the files actually changed by assigned tasks, plus their exact test/evidence manifests. | Author self-check, conflict-free non-author review and retest, then Chief integration/rollback disposition. Feature completion is not book acceptance or deployment. |

## Recommended implementation sequence

1. **Read-only discovery:** finish T006-01 and obtain Chief confirmation of app, routes, auth, store, existing pool ID/lease protocol, rights, Owner roles, and file ownership. If any is unknown, keep that surface blocked.
2. **Freeze shared contracts:** agree the existing-authority model and route semantics before parallel edits. Keep proposal, evidence verification, placement decision, review, exact TOC acceptance, and release as separate states.
3. **Build a synthetic contract slice:** two books with different TOCs, one shared curriculum topic, a short unsourced note, and a multi-claim Markdown file. Prove stable IDs/hashes and one decision per target without using restricted sources or a live provider.
4. **Implement server-first:** input/rights validation -> approved adapter or `NOT_CONFIGURED` -> strict proposal validation -> immutable proposal records -> authenticated per-target decisions. UI disablement is not the authority; the server rechecks every transition.
5. **Reuse one UI:** integrate the mapping panel at confirmed call sites. Keep book work in the existing task pool; add checkpoint/resume only after its lease and durable-job contract are known.
6. **Add targeted invalidation and verification:** change one source/TOC/claim and assert the exact affected set, stale decisions, and unchanged unrelated work. Run tests from the discovered project tooling, then get non-author review and Chief disposition.

## Before changing any product file

- Capture `git status` and preserve all existing dirty/untracked work.
- Fill the baseline report with exact branch/commit and source evidence; distinguish repository evidence from a live host observation.
- Ask Chief to name the existing pool TaskID/lease authority, one writer per shared file, and a conflict-free reviewer.
- Ask Owner/Chief to freeze the pilot book/topic, source rights, actual TOC revision, role permissions, and stage crosswalk.
- Locate and record the current route, store/migration, test command, deployment/runtime, and rollback method.
- If the target remains uncertain, stop product edits and continue only read-only or rights-cleared synthetic work.

## Explicit non-targets unless formally confirmed

- Do not treat the `webapp/src/app/book-workshop` route or `work/design/book-builder-086` as production.
- Do not put Feature 006 state into `mppsc new nov/step0/` just because it has a server and worker.
- Do not add a new queue/database, app, provider client, route authority, stage numbering, or parallel prompt implementation.
- Do not implement against a guessed `src/` tree or add a guessed package/build system to make the plan appear concrete.
