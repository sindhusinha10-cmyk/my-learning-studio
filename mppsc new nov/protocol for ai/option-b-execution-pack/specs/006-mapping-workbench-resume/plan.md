# Plan 006: mapping workbench and resumable book work
Status: DRAFT_FOR_OWNER_CHIEF_REVIEW; implementation is NOT_STARTED and no task is assigned by this plan.

Read the pack README, constitution, COORDINATION.md, current-system map, criteria crosswalk, `contracts/mapping-workbench-resume.md` (proposed, not frozen), other shared contracts, `.planning/` files, and Feature 006 spec first. This plan extends the existing implementation pack. It creates neither a second queue nor a new AI orchestration platform.

## Preparation and authority

1. Refresh the assigned branch, current `git status`, actual webapp entrypoint, real Studio route, server/store, source roots, auth, and exact stage crosswalk. Preserve existing dirty work. The current local inventory showed only a small `webapp` book-workshop route, a POC, and a separate factory snapshot. Do not treat any of these as the production UI without owner confirmation.
2. Chief confirms the existing pool's authoritative task IDs, active owners, lease/transfer rules, current book work, current approved curriculum/TOC revisions, and authorized pilot scope. Do not create a new story queue or duplicate existing assignments.
3. Freeze IDs, schemas, rights/export rules, approval roles, action schemas, and dependency-hash semantics in the shared contracts before parallel code work.
4. Identify the actual AI adapter/provider route or record `AI_ADAPTER_NOT_CONFIGURED`. Do not install a model, send restricted source text, add a provider key, or claim a live agent.
5. Build a synthetic fixture only after contracts freeze: two books with different TOCs, one shared curriculum topic, multiple source Markdown evidence blocks, one unsourced short note, one multi-claim research file, one conflicting claim, and a resumable work packet.

## Ownership and collision rules (proposed lanes; Chief assigns real sessions)

- A is the single editor of shared authority, schema, task-packet/checkpoint persistence, gate integration and dependency invalidation. B may propose a service adapter or migration but does not edit A-owned shared files concurrently.
- B owns the bounded intake/parser, EvidenceAssist server adapter and proposal/decision API after the authority interface freezes. Pool claim/lease mutations remain with the existing pool owner; B only integrates its authorized adapter.
- C owns the confirmed existing Studio mapping/work panels and client adapter. C does not create another application, route authority, database, provider call or copied prompt workflow.
- D or the assigned conflict-free reviewer owns independent challenge/test evidence only; a reviewer cannot author the semantic change under review. In a three-lane deployment, Chief rotates a real uninvolved session and records conflicts.
- For every shared file, route, store, migration, build config or schema, COORDINATION.md names one current writer and handoff point before edits. No overlapping writes, dual writers, reset/clean of dirty work, or guessed ownership. If the active app, schema, pool lease or source permission conflicts with this plan, stop only the affected task and ask Chief to reconcile; continue disjoint synthetic/read-only work.

## Implementation sequence

### W006-A: model and shared action contract

- Add additive data records/migrations or the authorized storage adapter for curriculum topics, per-edition book TOC nodes, source artifacts, evidence units, claims, topic placements, proposal batches, action definitions/runs, work packets, checkpoint events, and dependency edges.
- Enforce foreign keys, immutable revisions, canonical manifest hashing, source rights, relative storage keys, and unique idempotency semantics.
- Create the shared EvidenceAssist service contract: validate input, build permitted context, dispatch via an existing approved adapter, parse/validate outputs, and persist proposal-only results.
- Add typed candidate proposal schema and deterministic post-validation. Unknown IDs, stale hashes, unapproved context, and malformed output fail closed.
- Keep current route/store compatibility; no dual writer. New records use the one authority selected by the actual code/Chief contract.

### W006-B: intake, mapping, and review API

- Add or adapt endpoints only after T006-01 route mapping and API contract freeze.
- Support list/read for topic registry, per-book TOC, evidence, proposal batches, source-forward coverage, and impacted dependencies.
- Accept short user intake and authorized research Markdown as immutable revisions; parse file-level source into stable section/evidence units.
- Create candidate mappings from exact evidence IDs to canonical topic and actual book TOC node. Do not let AI write acceptance or final book content.
- Record batch approve/reject/defer commands as atomic, authenticated, per-placement decisions bound to the exact reviewed manifest. Stale requests return a stable conflict response.
- Bind downstream promotion to Step1 Owner TOC approval and relevant Step2/3A evidence gates. Browser, CLI, API, and runner use the same eligibility policy.

### W006-C: reusable mapping UI

- Map the current real Studio and choose its existing navigation/component conventions. Do not mount production UI into the POC or create a new app to avoid this task.
- Build one accessible `EvidenceMappingPanel` and typed client adapter. Reuse it from home intake, Step1, Step2, and the current Owner-named Step3 research-plus-connected-teaching workflow through configuration/props, not copied prompt forms. Do not expose a Step3A route unless the accepted stage crosswalk maps it.
- Display curriculum tree, actual TOC tree, source/evidence list, candidate relationship, exact revisions, evidence rationale, uncertainty, book-specific purpose, and decision history.
- Support candidate filters, per-row approve/reject/defer, and batch selection with a row-level preview. Show all blockers and reasons; approval does not imply content publication.
- Expose safe excerpt/locator and artifact links according to rights and auth. Show full eligible output/report on demand, not status counts alone.

### W006-D: durable work packets and resume UX

- Reuse the existing authoritative pool TaskID and durable job/event service. `BookWorkPacket` is a scoped checkpoint and artifact manifest, not a queue.
- Store current owner/lease and attempt, stage/task IDs, input/output hashes, completed subtask IDs, cursor, findings/blockers, tests, next action, and last observed time transactionally.
- Implement resume/retry/transfer commands with idempotency and lease fencing. Reject stale inputs and simultaneous owners; preserve old outputs and attempts.
- Build a shared book-work panel showing real assignment/execution/review/Owner states, artifacts, blockers, checkpoint, current observation and safe next action.
- Reopening a browser reads server/pool state. It must never claim a session is live from a saved `RUNNING` value or infer that a model can be spawned. If no agent adapter/lease exists, show `READY_FOR_AGENT` or `WAITING_FOR_AGENT` and provide an authorized handoff packet.

### W006-E: targeted impact and invalidation

- Build a dependency traversal over exact source/evidence/topic/placement/book-output manifest edges.
- On relevant mutation, emit an immutable impact plan and mark only dependent items stale. Leave unrelated accepted artifacts untouched and prove the unaffected set.
- Require fresh test/review/Owner action only where the changed dependency crosses an existing gate. Rebuilt book bytes invalidate the old exact-hash release decision.
- Provide explainable impact UI with old/new hashes and the specific affected mappings and outputs.

### W006-F: verification and integration

- Implement V38-V49 tests before promotion; use synthetic, rights-cleared fixtures only.
- Add contract, model, API, component, keyboard/accessibility, concurrency, process-restart, and stale-input tests using existing project tooling.
- Test no-adapter, missing-source, restricted-source, partial-approval, stale-TOC, model-invented-ID, failed agent, expired lease, duplicate resume, changed-source, and cross-book isolation cases.
- Perform a real book/topic pilot only when Chief confirms source rights, actual book/TOC revisions, owner role, independent reviewer and target runtime. Use an actual non-author review and repair/retest exact changed hashes.
- Keep tests/browser/host/source-quality that cannot run marked `NOT_RUN` with exact blocker and next action. Feature acceptance is not a book acceptance or release.

## Minimum manual gate policy to confirm

- No approval for hashes, parsing, read-only retrieval, candidate generation, event rendering, or same-manifest resume.
- Allow one reviewer to decide a disclosed mapping batch in the UI, while storing a separate result for every target. Cross-book targets remain independently selectable.
- Require explicit Owner acceptance for an exact changed Step1 TOC; block downstream placement if absent/stale.
- Require qualified review on consequential new/current/legal/disputed facts and policy-defined source/rights exceptions. Batch review may reduce page navigation, not suppress per-claim evidence.
- Require actual independent review and separate Owner release at existing final gates.
- Do not add a human gate to every prompt call or retry. Do not allow automation to invent missing authority or turn a candidate into accepted content.

## Compatibility and rollback

Use additive versioned records and adapters. Back up current store and artifact manifest before schema changes. Dry-run migrations on an isolated copy. Preserve legacy routes and accepted bytes until consumer parity and restore are proven. No dual-writes. On rollback, restore pointers/state and reconcile events written after the checkpoint; never delete source data or accepted book artifacts.

## Independent return and exit

An author self-check is not acceptance. A distinct, actual, conflict-free reviewer tests the exact code and data manifest, including a book-to-topic many-to-many case and stale-resume case. The original author repairs; a non-author retests the changed hash. Chief records integration/rollback and open risks. If authority, active target, reviewer identity, source rights, or real agent adapter is unknown, keep that sub-scope pending and continue only independent safe contract work.
