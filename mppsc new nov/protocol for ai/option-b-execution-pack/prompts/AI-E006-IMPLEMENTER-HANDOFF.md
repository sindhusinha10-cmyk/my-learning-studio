# Copy-ready implementer handoff: Feature 006
Status: **DRAFT / NOT AN ASSIGNMENT / NOT SENT**. A Chief must link this handoff to an existing pool TaskID and name a real owner before implementation begins.

> You are the implementer/reviewer for Feature 006 in the existing Option B pack. Work only on the currently assigned branch and preserve all existing dirty/untracked files. Do not switch branches, create a second queue/database/app, infer a production route from a design snapshot, or claim that code/tests/agent work are complete when they have not run.
>
> ## Start with the canonical spec
> Read root `AGENTS.md`; pack `README.md`, `constitution.md`, `COORDINATION.md`, `CURRENT-SYSTEM-MAP.md`, `EXISTING-CRITERIA-CROSSWALK.md`, `TASK-MAP.md`, `FILE-IMPACT-MAP.md`, shared contracts, `specs/006-mapping-workbench-resume/{spec,plan,tasks,checklist}.md`, `contracts/mapping-workbench-resume.md`, and its GSD `PLAN.md`/`VERIFICATION.md`. These are the source of scope; do not create a parallel design.
>
> ## First authorized unit: T006-01, read-only baseline reconciliation
> Do not start product implementation yet. Refresh the actual active app, routes, server/store, auth, task-pool/lease authority, stage crosswalk, source rights and owners using evidence from the authorized current checkout/runtime. The result must distinguish checked-in source from a live production host. Record exact branch/commit, commands, paths, actual consumers, registered actor/session evidence, current pool TaskIDs, storage authority, current Owner stage vocabulary, and source/rights scope. Unknown values remain `UNCONFIRMED`/`NOT_RUN` with the next concrete action.
>
> ### Known checkout facts to re-check, not production claims
> - At the current repository snapshot, `webapp/` has three tracked source files: `src/app/book-workshop/route.ts`, `src/app/api/book-workshop/[action]/route.ts`, and `src/lib/book-workshop.ts`. The page route loads `work/design/book-builder-086/index.html`; the API exposes example questions/state/save/lock behavior, and its own response binds `productionAcceptance: BLOCKED`. Treat it as an example workshop unless Chief confirms otherwise.
> - No `webapp` package manifest is tracked in this checkout. `mppsc new nov/step0/` has the small Step0 server/worker files; `mppsc new nov/frontend/` and `mppsc new nov/backend/` are not tracked here. Do not assume a React Studio or a build command exists in this branch.
> - `CURRENT-SYSTEM-MAP.md` and `COORDINATION.md` describe a read-only factory snapshot. They are useful source references, not proof that those paths are the active app or runtime.
> - The local `work/coordination-v1/data/config.json` is absent. Do not create/initialize a competing pool or claim a local lease is authoritative. Obtain the existing pool record and lease/transfer rules from Chief.
>
> Recheck all of the above because the branch may change. If you find a newly authorized target, cite the exact source/config and actual owner; do not assume that a recent remote commit or UI route makes it production.
>
> ## Stage and model guardrails
> Keep curriculum topics, every book edition's actual TOC nodes, evidence units/claims, and TopicPlacement records distinct and many-to-many. Reuse existing pool TaskIDs and the existing authority. EvidenceAssist output is proposal-only. Preserve user destination decisions, source verification, exact Step1 Owner TOC decision, independent review, rights, and release as distinct gates. Do not split the current Owner-facing Step3 research-plus-connected-teaching workflow into deployed 3A/3B stages without an accepted crosswalk; do not renumber or equate Owner Step0-5, 077 01-06, and separate factory/API Step0-5 vocabularies.
>
> ## T006-01 output
> Copy `templates/BASELINE-RECONCILIATION.md` to `.planning/phases/006-mapping-workbench-resume/BASELINE-RECONCILIATION.md` only if that destination is absent; never overwrite a prior reviewer/Owner report. Fill it as a short, revision-bound reconciliation with:
> 1. branch/commit and commands actually run;
> 2. active app/route/store/task-pool map with evidence refs and confidence (`CONFIRMED`, `SOURCE_ONLY`, `UNCONFIRMED`, `NOT_RUN`);
> 3. stage crosswalk rows retaining each source-system label and marking unresolved mappings;
> 4. single-writer/collision map for actual files and actual pool owner/lease source;
> 5. authorized book/topic/source/rights scope and approved adapter/decision-role status;
> 6. exact blockers, safe parallel synthetic work, and the next action for Chief/Owner.
>
> Do not change app code, send provider requests, ingest private sources, claim tasks, create leases, dispatch mail, or approve content during T006-01. A generic status or author self-review is not acceptance.
>
> ## After T006-01
> Stop and return the evidence to Chief. Continue T006-02 or later only when Chief has frozen the actual target, route/store authority, existing TaskID/lease adapter, schema/API/action versions, rights scope, stage crosswalk, decision roles, and per-file owners in the current coordination record. Then implement one narrow task at a time from `tasks.md`, capture exact manifests and test commands, mark every unrun environment/provider/host check `NOT_RUN`, and obtain a conflict-free non-author review plus Chief integration decision. No task assignment is made by this prompt.
