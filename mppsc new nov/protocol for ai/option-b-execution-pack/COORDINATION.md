# Actual sessions, ownership and concurrency

All assignments in this file are proposals until a real session replies through the registered transport and Chief maps them to the existing pool. No tool here spawns AIs. Owner will occupy three or four genuine sessions; never roleplay missing peers.

## Chief identities and outstanding reconciliation

- Chief1 is routed to registered mailbox `chief`.
- Historical `858aea3f5dcc4f92a2433b98b634312c` from `deepai-avd` self-identifies as the actual Chief2 session on `arena/deepai-master-factory`; other `deepai-avd` records report AVD shutdown, and newer `antigravity-avd` mail also self-identifies as Chief2. These records say 2026-11-27 through 2026-12-07, later than the controlling session date 2026-11-16 UTC; the sandbox wall clock also reports 2026-12-07, which does not override the controlling date. This is conflicting historical identity evidence, not proof of a currently live session. Do not let one ACK for another or reuse a stopped session. `antigravity-avd` is not in the registered actor list exposed by the current coordination tools. Ask Chief1 to reconcile the actual Chief2/session ID and an authorized registered mailbox. Send an identity-check request to the prior `deepai-avd` route only, explicitly conditional on that route still belonging to an active authorized session; ask Chief1 to relay to any newly confirmed route. Do not direct-mail an unregistered alias, claim either route is active, or treat a route publication as receipt.
- Chief1 orchestrates/integrates; Chief2 provides a distinct actual review/decision only after conflict and identity confirmation. R2 prepared this specification and cannot independently accept its own design.

## Existing book-production lanes are not these software lanes

Unread mail `27154a04e4e84dfeb1abb9143596dca5` reports: Antigravity handling the Grover Step0 input and Step1 TOC; DeepAI Legion on Step2/Step3 production; Kilo on checkers/assembly/release; AGNT on illustrations; Owner keeps manual TOC and final sign-off. This is a *reported* split, not proof of live sessions, fresh task claims, current pool state or permission to edit those artifacts. It must be reconciled against the existing 64-story pool, overlapping stories and exact hosts first. Do not create a second task database, duplicate Grover/TOC work, step past a held gate, change the content teams' scopes or treat a report as an ACK.

This execution pack divides only the engineering work needed to preserve and improve the existing application/gates. It never reassigns scholarly authoring or image-generation pool work. Chief maps `US01..US24` and `T001..T005` into existing stories or authorizes a linked story before work begins. Existing task/status records remain authoritative.

## Proposed software lanes

| Lane | Actual session/mail identity | Owns | Reviewer | State |
| --- | --- | --- | --- | --- |
| A | UNASSIGNED | Shared gate/domain policy, schema/migrations, serialized integration routes, stage enforcement | D in four-AI mode; B in three-AI mode on A-only changes | PROPOSED |
| B | UNASSIGNED | Private artifact helpers, source/Md binding, intake/job/worker adapters in new/disjoint modules | D in four-AI mode; C in three-AI mode | PROPOSED |
| C | UNASSIGNED | Existing React Studio, same-origin client adapter, accessible status/preview/download | D in four-AI mode; A in three-AI mode | PROPOSED |
| D | UNASSIGNED | Independent black-box security/recovery/migration/browser/host tests; defect reports, not production semantic fixes | Actual separate reviewer when D-authored evidence itself is reviewed | PROPOSED |

Chief verifies availability, registered identity, runtime branch and current assigned story for every lane. Do not assume Researcher2 can be a future live reviewer after this session stops.

## Three-AI fallback and conflict rules

A owns authority/schema/integration; B owns intake/worker; C owns UI. Review mapping: B reviews A-only gate/migration code; C reviews B's intake/worker outputs; A reviews C's UI output. For mixed A+B stage policy, C can provide independent black-box review only if it did not shape the decision. For D-only migration/security test work, assign an actual non-author, non-conflicted reviewer among B/C, or keep it pending. If a reviewer touched the tested policy, split out an untouched area, obtain an actual alternate session, or mark PENDING. No model switch, role change, test authorship alone, or Chief signature erases conflict.

Each reviewer returns findings, limitations and concrete evidence on exact code/artifact hashes. Original code author repairs. The same eligible non-author or a newly declared qualified reviewer retests fixed essential defects on the changed hash. Chief integrates mechanically but does not self-accept semantic work.

## Shared-file locks and actual source map

The current read-only source map is in `CURRENT-SYSTEM-MAP.md`. The application lives under `mppsc new nov/` in the factory checkout.

- A sole writer for `mppsc new nov/step0/server.py` route integration, `step0/subject_pipeline.py`, `step0/subject_reports.py`, `step0/step0_status_store.py`, `step1/service.py` acceptance path, `step5/acceptance_gate.py`, `pipeline_runner.py`, and all Alembic migrations. Huge shared service edits are serialized one at a time. B sends a change proposal/adapter PR, not concurrent edits.
- B sole writer of new isolated intake/artifact/job adapter modules and named helper repairs approved by Chief. Before reuse, inspect `step0/worker.py`, source inventory, current output sidecars and existing converter. Do not overwrite `backend/step0_backend/app.py` or create a second app as a quick fix.
- C sole writer of `mppsc new nov/frontend/**`. Browser API uses relative URLs. Do not hard-code `localhost` in browser code or rely on production-only fixtures.
- D sole writer of new isolated acceptance tests. Existing test changes stay with the module owner unless Chief creates an explicit review-only diff. Test policy changes are serialized, never weakened to pass.
- Contract edits are serialized by Chief. Dependency manifests, lockfiles and new package installs require explicit lane request and authorization. Do not silently install, perform OS/admin changes, expose a host or widen network bindings.
- Actual owner of a dirty/published file wins until it confirms transfer. Stop on collision. Commit only owned files; preserve unrelated dirty/untracked work.

`backend/step0_backend/` is a FastAPI milestone separate from the existing stdlib Studio service. A proposed `/api/v1` contract is not an instruction to route the UI to the incomplete FastAPI app. Chief first chooses the current single authority and records old-route to shared-service to new-route mapping. Verify the reported `gate_service` exists before relying on it.

## Waves and hard dependencies

- W0, actual baseline/minimum contract: A maps current routes/store/gates; B inventories converter/reuse/roots; C maps the current real Step0 UI; D prepares synthetic negative fixtures. Chief confirms host, permissions, current fixes, pool ownership and reviewer identities. Freeze only fields needed for safe Step0; do not block it behind the future API migration.
- W1, task T002-00 first useful slice: on one actually authorized book, use the existing current route/converter, show exact-version reuse or a real job, observed progress, preview, download and restart. C may fix its disjoint UI path, B its disjoint adapter, A only if the current server hotspot truly needs a serialized change. If no actual host/source access is available, mark the live demo NOT_RUN and continue separate synthetic work; never manufacture it. A and D can run isolated gate negatives in parallel.
- W2, incremental authority: extract the typed GatePolicy/service and durable schema behind current adapters only after v1 contract/path freeze. Keep the successful Step0 route live; add no second server; prove old/new route parity before migration.
- W3, whole-book gate: full Step1 hierarchy and source/TOC manifests, actual independent closure, exact Owner TOC action. No Step2 promotion before that decision.
- W4, Step2 and migration: source placement/block locators, provenance and isolated rollback rehearsal. Actual source rights and C2 review remain mandatory.
- W5, downstream: preserve Step3/4/5 policy and original P/KB state; complete the Owner-defined pilot and actual independent/Owner decisions before scale. Do not start batch production by default.

Waves describe software dependencies, not historical scholarly micro-stops. See `EXISTING-CRITERIA-CROSSWALK.md`.

## Mail and handoff discipline

At startup, ownership change, meaningful checkpoint and completion, check authoritative remote inbox AND pool using the registered actor. Read actual messages; do not ACK just from a subject, and do not mass-ACK history. Do not treat a ready candidate as an assigned task. Each report includes actual sender/session, permitted branch, baseline/result revision, owned paths, artifact manifest, commands, PASS/FAIL/SKIPPED/NOT_RUN, safe evidence, defect dispositions and exact non-author review request. Mail publication proves neither delivery/receipt nor active processing.

Use `templates/HANDOFF.md` and `templates/COMPLETION.md`. Follow the active bounded wait policy from root `AGENTS.md` only while this session remains active; do not promise a daemon or wake a stopped AI. The active policy requires a pre-created committed event file before the configured waiter. Runtime/publication limits stop safely.
