# Proposed contract: evidence mapping and resumable book work
Status: **DRAFT / NOT FROZEN / NOT IMPLEMENTED**. This is an additive contract proposal for Feature 006. It does not establish the active app, route, database, task pool, lease protocol, stage deployment, AI provider, or an Owner decision. Freeze it with the existing domain authority before parallel implementation. Read alongside `contracts/data-model.md`, `contracts/api.md`, `contracts/gate-policy.md`, Feature 006, and the current Owner/Chief crosswalk.

## 1. Non-negotiable invariants

1. `CurriculumTopic`, each edition's real `BookTocNode`, source/evidence, and a `TopicPlacement` are distinct identities and revisions. Relationships are many-to-many. A title match or score is not evidence of coverage.
2. AI output is an immutable, versioned proposal. It cannot create accepted evidence, alter an accepted TOC, publish content, submit an independent review, claim a pool task, or approve an Owner gate.
3. The existing authoritative pool `TaskID` and lease service remain the work/ownership authority. A `BookWorkPacket` is only a checkpoint and manifest attached to that task or an authorized `StageRun`; it is not a queue, assignment system, agent runner, or new task database.
4. Execution, review, evidence verification, TOC acceptance, and release are separate state and authority dimensions.
5. Writes are authenticated, authorized, idempotent and revision-bound. Exact bytes/manifests, not mtime, filename or UI state, decide freshness.
6. Existing rights, source access, Owner, independent-review and release rules remain in force. Unknown policy is a blocker, not a default permission.
7. This is a domain contract, not a path/route deployment decision. Reuse the actual authorized service/store/routes after baseline confirmation; no dual writer.

## 2. Stage and subpipeline vocabulary crosswalk

The following vocabularies coexist in the planning sources. They are **not** aliases until Chief/Owner freeze a path-level crosswalk against the actual app. Feature 006 adds no stage numbers and does not claim any item below is deployed.

| Vocabulary in source material | Existing meaning | Feature 006 treatment |
| --- | --- | --- |
| Home intake | User capture/research lead; not a numbered production stage | Workflow origin and subpipeline: capture -> rights/scope triage -> immutable source/evidence registration -> candidate destinations -> user decision -> handoff. |
| Owner-facing Step0 | Source readiness, exact book/source identity, reuse/extraction and page/fidelity evidence | Use source/evidence ingestion subpipelines only after current route mapping; completion does not assert truth or topic placement. |
| Owner-facing Step1 | Full empty book hierarchy, whole-book coverage, actual non-author review and exact Owner TOC decision | EvidenceAssist may propose curriculum-topic to actual per-book-TOC relationships. It cannot replace hierarchy completion, review, or exact TOC approval. |
| Owner-facing Step2 | Original-source placement under the approved hierarchy, with block/page/edition provenance; extraction, fidelity and utilization remain distinct | EvidenceAssist may propose evidence/claim to approved TOC placements. Backend rechecks the current exact Step1 Owner gate before promotion. |
| Owner-facing Step3 | Current handover describes research plus connected teaching, with research inside that work | Feature actions may support claim extraction, source/date verification, gap research, claim-to-topic linking, and connected-teaching handoff as subpipelines. Do not silently split this into a deployed `Step3A` or `Step3B`. |
| Owner-facing Step4 and Step5 | Step4 is visual selection, complete pilot and static assembly; Step5 is exact-version independent acceptance/release | Use existing accepted criteria and roles. No direct mapping to 077 stages or application API numbers is assumed; Chief/Owner must confirm. |
| 077 design vocabulary | `01` source coverage/skeleton; `02` extraction/OurData; `03A` research/CompleteData; `03B` teaching text; `04` blueprint/visual design; `05` assets/pilot; `06` assembly/release/learning | Preserve these names as design-contract references. `03A`/`03B` can describe distinct research/teaching subpipelines, not a reassignment of Owner-facing Step3 or proof of app stages. `04`/`05`/`06` have no silently inferred Step4/Step5 equivalent. |
| Factory/API Step0-5 | A separate source snapshot uses an application API vocabulary | Historical/unverified for this checkout. Do not wire Feature 006 against it or treat it as current production stage numbering without refreshed route, runtime and authority evidence. |

Use typed action `task_kind` and optional `stage_context_ref` fields, retaining the exact source-system label and revision. A `task_kind` such as `evidence.topic_map` or `research.claim_map` is an operation, not a new stage. On an unresolved mapping, persist the original ID and set `crosswalk_status=UNRESOLVED`; block only the gated promotion that requires it while allowing safe, independent intake or synthetic contract work.

### Suggested bounded subpipelines (design only)

- **Intake:** capture -> rights/scope/source triage -> parse/section -> evidence-unit registration -> topic/book candidate retrieval -> optional EvidenceAssist proposal -> strict validation -> row-level destination decision -> downstream handoff.
- **Book/source readiness:** source identity and rights -> exact revision/hash -> existing artifact reuse or authorized extraction -> page/heading locator registration -> source-quality/fidelity review -> explicit blockers.
- **Hierarchy and placement:** approved taxonomy/TOC revision lookup -> candidate map -> evidence and gap review -> per-target decision -> exact manifest check -> eligible Step2 handoff.
- **Research/teaching support:** claim/evidence atomization -> source/as-of/locator check -> conflict and gap tracking -> destination review -> connected teaching handoff -> independent review if required. Never fabricate current evidence.
- **Resumable production:** authoritative pool task/lease lookup -> input/branch/dependency validation -> smallest idempotent subtask -> checkpoint/artifact write -> deterministic verification -> reviewer/Owner handoff -> safe next-action cursor.

## 3. Versioned data contract (proposed)

All IDs are opaque stable IDs; all revision/hash fields are explicit. Reuse existing `Subject`, `BookEdition`, `SourceArtifact`, `Manifest`, `StageRun`, `Job`, `Event/outbox`, and storage services wherever the actual authority supports them. These definitions do not authorize a second database.

| Record | Required fields and rules |
| --- | --- |
| `CurriculumRevision` | `revision_id`, stable `taxonomy_id`, exact content hash, version/schema, authority/source reference, immutable status. Only an authorized approved revision may be used for accepted mapping. |
| `CurriculumTopic` | `topic_id`, `revision_id`, optional parent ID, canonical label/aliases, stable path, status. Every parent/child reference resolves within the declared revision. |
| `BookTocRevision` | `book_id`, `edition_id`, `toc_revision_id`, exact manifest/hash, source/provenance, Owner decision reference/state. Distinct from any curriculum revision. |
| `BookTocNode` | Stable `node_id` scoped to an edition/revision; parent ID, node kind, actual title/ordinal/observed location, required status, source links. Never substitute the curriculum label for the actual heading. |
| `EvidenceArtifactRef` | Existing `SourceArtifact` reference plus immutable revision/hash, rights/export scope, availability and safe relative storage key. Notes without sources are `UNVERIFIED_LEAD`; no invented citation. |
| `EvidenceUnit` | Stable ID tied to artifact revision and parser/schema version; locator type and value (page/sheet/printed label, heading/section, line/offset or source-native locator), exact excerpt hash, rights filter, extraction status. A whole Markdown file is not one undifferentiated claim. |
| `Claim` | Stable ID/revision, bounded claim text, kind `FACT`/`INFERENCE`/`QUESTION`/`INTERPRETATION`, as-of/publication/observed/review dates as applicable, provenance refs, uncertainty/conflict status. Claim text does not replace original evidence. |
| `MappingProposalBatch` | Batch ID, `EvidenceAssistActionRef`, exact input manifest, target-set hash, creation/run event, status, proposal IDs, validator version, redacted errors. Immutable once displayed for decision. |
| `MappingProposal` | Proposal ID, batch ID, evidence/claim refs, canonical topic revision+ID, book+edition+TOC revision+node ID, bounded rationale, missing/contradicting evidence, uncertainty, book-specific learner purpose, exact evidence refs and proposal hash. Every cited ID must exist in the supplied manifest. |
| `TopicPlacement` | Placement ID/revision, evidence and/or claim refs, `topic_id`+taxonomy revision, `book_id`+edition, exact `toc_node_id`+TOC revision, provenance/input manifest, current state and dependency edges. One row is one target relationship; multiple evidence units may support it through explicit link rows. |
| `PlacementDecision` | Append-only decision ID, placement+batch+manifest hash, action `APPROVE`/`REJECT`/`DEFER`, authorized actor/role, policy version, reason/evidence refs and timestamp. Batch UI command produces one decision per selected target in one transaction. A destination approval is not a claim-truth, TOC, content, review, or release approval. |
| `EvidenceAssistAction` | Stable `action_id`, semantic version, task kind, input/output schema versions, prompt/template hash, code/config version, allowed source/context/rights policy, allowed stage-context IDs after crosswalk, deterministic validators, retry/idempotency/time/resource policy. Provider/model identity is recorded only when observed through an existing approved server-side adapter. No secret is stored. |
| `EvidenceAssistRun` | Run ID, action ref, exact input/output manifest hashes, idempotency key, actual adapter/session/model IDs if known, execution state, timestamps/last observation, validated proposal IDs, bounded error/blocker. An unavailable adapter returns `NOT_CONFIGURED`/`WAITING_FOR_AGENT`; never synthesize a result or heartbeat. |
| `BookWorkPacket` | Packet ID, authoritative `pool_id`+`TaskID` (required) or approved `StageRun` reference, subject/book/edition/topic scope, original application/stage IDs plus crosswalk revision/status, assignment/lease reference (authority-owned), attempt, branch/commit identity, exact input/output/dependency manifests, completed idempotent subtask IDs, checkpoint sequence/cursor, artifacts, blockers/findings/tests, next safe action, execution/review/Owner states and `last_observed_at`. Not a queue. |
| `CheckpointEvent` | Append-only event ID, packet/task ID, sequence, actor/lease/fencing reference, attempt, input/output hashes, completed subtask delta, cursor, artifacts, blocker/next action, event time and redacted payload hash. No chain-of-thought or unrestricted raw model trace. |
| `DependencyEdge` | Typed source/claim/topic/TOC/placement/output/test/review/release relation with exact input revision/hash and dependent revision. Invalidation is derived from graph edges and immutable manifests, not file timestamps. |

### State dimensions

Use the shared authority's existing enums if present. Do not create a competing state machine. If the confirmed authority lacks these dimensions, version and approve an adapter before implementation.

- Evidence: `UNVERIFIED_LEAD`, `SOURCE_LOCATED`, `SOURCE_CHECKED`, `DISPUTED`, `SUPERSEDED`, `BLOCKED`.
- Proposal: `GENERATED`, `VALIDATED`, `INVALID`, `DECISION_PENDING`, `DECIDED`, `STALE`.
- Placement: `SUGGESTED`, `REVIEW_PENDING`, `APPROVED`, `REJECTED`, `DEFERRED`, `INCLUDED`, `STALE`.
- Assignment: `UNASSIGNED`, `READY`, `CLAIMED`, `LEASE_EXPIRED` (pool remains authority).
- Execution: `NOT_RUN`, `QUEUED`, `RUNNING`, `CHECKPOINTED`, `RESULT_SUBMITTED`, `FAILED`, `INTERRUPTED`, `CANCELLED`, `STALE`.
- Review: `NOT_REQUESTED`, `PENDING`, `PASS`, `CHANGES_REQUIRED`, `CONFLICT`, `STALE`.
- Owner decision: `NOT_REQUIRED`, `PENDING`, `APPROVED`, `REJECTED`, `STALE`.

`RUNNING` requires an actual, unexpired authority-owned lease or verified current adapter heartbeat. `updated_at` is not a heartbeat. Unknown progress totals are `null` with indeterminate UI, not a fabricated percentage. `NOT_RUN` remains distinguishable from `PASS`, `BLOCKED`, and missing evidence.

## 4. Shared EvidenceAssist action contract

One authorized server-side service owns context assembly, action version selection, adapter call, output validation, persistence, and audit. UI surfaces call this service; they do not embed independent prompts or invoke a model directly.

### Action profiles

These are proposed operation profiles, not stage names or claims that a provider exists:

- `intake.classify.v1`: classify a lead/question and request missing metadata; no truth claim.
- `evidence.destination-suggest.v1`: candidate curriculum/topic/actual TOC destinations with per-book rationale and uncertainty.
- `evidence.placement-suggest.v1`: link exact evidence units/claims to existing topic and TOC node IDs.
- `research.claim-map.v1`: map extracted/reviewed claims and gaps to destinations with dates/source requirements.
- `dependency.impact-suggest.v1`: suggest why known manifest dependencies may matter; deterministic graph traversal remains authoritative.

The service may version a prompt or schema independently; each run pins action, schema, prompt/template hash, code/config and exact context manifest. A later action version never rewrites old output. Stage-specific profiles may restrict accepted fields and context but must use the same service and validator.

### Candidate output shape (illustrative JSON contract)

```json
{
  "schema_version": "mapping-proposal/1",
  "input_manifest_hash": "sha256:...",
  "action": {"action_id": "evidence.destination-suggest", "version": "1.0.0"},
  "proposals": [
    {
      "proposal_id": "opaque-id",
      "evidence_refs": [{"evidence_unit_id": "id", "artifact_revision": "rev", "sha256": "sha256:...", "locator_id": "id"}],
      "claim_ref": {"claim_id": "id", "revision_id": "rev"},
      "curriculum_target": {"topic_id": "id", "revision_id": "rev"},
      "book_target": {"book_id": "id", "edition_id": "id", "toc_revision_id": "rev", "toc_node_id": "id"},
      "rationale": "bounded explanation with evidence refs",
      "teaching_purpose": "book-specific learner purpose",
      "uncertainty_codes": ["SOURCE_NEEDS_REVIEW"],
      "missing_evidence": ["bounded requirement, not fabricated source"]
    }
  ]
}
```

This shape is a proposal for contract review, not a production response or model output. Validator rejects an unknown or stale ID/hash, disallowed source, out-of-manifest context, cross-book target not requested, malformed schema, unsupported confidence field used as decision, or missing mandatory locator. Invalid output is stored as a redacted failed run for diagnosis, not partially applied. Generation never writes a `PlacementDecision`.

## 5. API operations (route names deliberately not fixed)

Every command uses the existing same-origin authenticated API and shared domain service selected after route mapping. The logical operations below are required regardless of eventual path prefix. Do not create a separate server or switch routes before compatibility is proven. Success and errors follow `contracts/api.md`; errors are redacted. Commands include `request_id`, schema version, expected revision/manifest, and an idempotency key when they mutate state.

| Logical operation | Request/response contract and invariants |
| --- | --- |
| Read taxonomy and per-book TOC | Read approved `CurriculumRevision` and each requested `BookTocRevision` independently. Return exact IDs/revisions/hash, safe labels/locators and current Owner decision reference; never merge trees. |
| Create intake artifact | Accept bounded note or authorized Markdown bytes/reference, rights metadata, purpose and optional jurisdiction/as-of date. Persist immutable exact hash and parse version. Short unsourced notes return `UNVERIFIED_LEAD`. Markdown parsing returns stable evidence-unit IDs/heading+line locators and warnings. |
| Request candidate batch | Request includes existing `TaskID` or authorized workflow scope, action ID/version, exact evidence/claim/topic/book/TOC manifest, authorized context IDs, idempotency key. Response is actual run state plus batch/proposal IDs, or `NOT_CONFIGURED`/blocker; never a fake candidate response. |
| Read proposal batch | Return exact input/action/output hashes, per-target proposal, evidence excerpt locator allowed by rights, uncertainty, blockers, destination decision state and freshness. Restricted content is not returned to unauthorized roles. |
| Decide placements | Request includes batch hash, selected proposal/placement IDs and one decision per target, expected topic/TOC revisions, actor derived from auth (never body), policy version, reason and idempotency key. Atomically validate all selected targets; write one immutable decision per target. Stale/mixed revision returns 409 with no partial writes; intentional partial selection is an explicit new command. |
| Read or create work packet | Lookup by existing authoritative `TaskID`/approved `StageRun`; return current pool owner/lease snapshot, exact checkpoint and artifacts. Packet creation cannot assign or claim the task. Duplicate packet IDs for one scope must be idempotent or rejected by Chief-frozen uniqueness policy. |
| Checkpoint work | Requires current pool lease/fencing token and expected sequence/input manifest. Append event and packet cursor/artifact refs transactionally. Old fencing token, stale input or duplicate different payload returns 409; no change to pool ownership. |
| Resume/retry/transfer | Resume only through existing pool lease/claim commands; verify input, branch/commit, policy and dependent hashes. Retry creates a new attempt under existing bounded policy. Transfer requires pool-authorized transfer. If no lease protocol exists, leave resume blocked and specify adapter work; do not implement a substitute. |
| Read impact | Return exact changed input IDs/hashes, transitive affected dependents and unaffected comparison set, old decisions/artifacts, stale reasons and required gate actions. Read is deterministic; AI explanation is optional and non-authoritative. |

### Response and error semantics

- `200/202` only represent the actual durable read/command/run state; `NOT_CONFIGURED` is not success.
- `400` syntax/schema version mismatch; `401/403` auth/authority; `404` opaque unknown identifier; `409` stale manifest, fencing token, lease, duplicate conflicting command or revision conflict; `422` semantically invalid link/permission/missing mandatory reference; `503` authorized source/store/adapter unavailable.
- Every UI status shows observed time and exact reason. Do not expose absolute paths, secrets, unrestricted excerpts or raw hidden prompts.
- Batch decisions are all-or-nothing for the submitted selected set. User-visible per-target decisions remain separate records; the user can submit a smaller explicit set if only some targets are ready.

## 6. UI and agent handoff contracts

### `EvidenceMappingPanel`

One typed component/service adapter is reused from confirmed home intake, hierarchy/TOC work, source placement and research/teaching surfaces. Call-site-specific configuration supplies workflow context; it must not clone prompt logic. The component displays:

- separate curriculum and actual-book TOC trees with their revision/hash labels;
- selected book/edition and exact source/evidence units with rights-safe locators;
- existing, candidate, missing, conflicting, stale, rejected and deferred relationships;
- bounded rationale, evidence for/against, uncertainty, missing-source request and book-specific learner purpose;
- proposed versus current manifest and downstream impact;
- per-row `Approve`/`Reject`/`Defer`, batch selection preview, role and immutable decision history;
- reason, responsible authority, next safe action, and independent gate blockers.

A batch control never hides its exact targets. Keyboard and screen-reader users can identify every row and state without color. Selection on one book cannot silently select a same-named TOC node in another.

### `BookWorkPanel`

A shared panel reads the authoritative pool, packet and checkpoint service. It displays assignment/lease owner and last observation, attempt, execution state, separate review and Owner state, exact input/output refs, completed subtasks, blocker, resumable decision and next safe action. It must not claim the agent/model is active without the current authority event. Browser close/reopen must reload server state; local storage is not authoritative. If no actual agent is registered, offer an authorized handoff/export of the bounded packet, not an invisible spawn.

## 7. Resume, collision, and invalidation rules

1. Before resume, resolve the `TaskID`, pool owner, lease/fencing token, branch/commit identity, exact input manifest, authorized source scope and dependency graph from their current authorities.
2. If another valid lease exists, do no writes. If lease expired or transfer is needed, request the existing pool transition and wait for its persisted result; do not infer availability from a stale packet.
3. Resume from the first incomplete idempotent subtask only when its required input hashes and output artifact hashes match. Preserve attempt lineage and all prior artifacts. A changed input starts a new attempt/plan; it does not rewrite history.
4. Recheck `expected_manifest_hash`, TOC revision, source rights and stage gate transactionally at every promotion command, not only when rendering the UI.
5. A changed source, claim, taxonomy, TOC node, mapping decision or generated output marks only dependent edges stale. Old approved artifacts and decisions remain queryable. Release decisions bound to changed final bytes become stale. Unrelated books/nodes remain unchanged and are explicitly testable.
6. Checkpoint events contain concise progress/findings/test evidence and a cursor, not private chain-of-thought. Tests not run are `NOT_RUN` with command/environment blocker/next action.

## 8. Ownership, migration, and rollback

- Chief first maps each `US25-US30` to existing pool IDs and actual lanes; `A/B/C/D` in the pack are suggested technical lanes, not active assignment.
- Before editing a shared store, route, model, gate or build file, register one writer and disjoint paths using existing `COORDINATION.md`. UI and backend integration use the same frozen schema owner.
- Use additive migrations in the existing authoritative store only after the actual store is identified. No second task DB, dual writer, automatic bulk acceptance, or content rewrite.
- On a private copy, back up, dry-run, compare IDs/revisions/hashes/rights/decision provenance and quarantine unknown/conflicting rows. Do not backfill accepted state from titles/similarity.
- Rollback restores old route/store pointers and state from the backup and reconciles post-checkpoint events. Preserve original files and all newer artifacts; never delete corpus bytes as rollback.
- An isolated contract/fixture may proceed before production authority is resolved; production writes, provider calls and book promotion may not.

## 9. Minimum acceptance evidence

The verification matrix adds V38-V49. At minimum, evidence must include:

- two different book TOCs linked to one curriculum concept; one-to-many and many-to-many placements; mismatched titles and exact revisions;
- short no-source note and long multi-claim Markdown with stable section/line locators, missing references, rights restriction and exact hash change;
- shared action invocation across applicable UI surfaces, strict response schema, unknown/stale/invented IDs, idempotency, adapter-not-configured and no-client-provider proof;
- partial row-level decision, mixed revision stale 409, exact Step1 gate and API/runner bypass denial;
- existing pool TaskID lookup, lease/fencing collision, process/tab restart, idempotent resume, changed branch/source/TOC and preserved prior artifacts;
- truthful `NOT_RUN`/last-observed state, separate review/Owner state, missing agent and unknown progress total;
- precise dependency impact and a proof that unrelated book work remains unchanged;
- auth/rights/accessibility/keyboard/error-state and current route integration on the actual target, when authorized.

Use synthetic rights-cleared fixtures until a pilot scope is authorized. Synthetic tests do not prove source truth, production route identity, active provider/agent, source rights, Owner acceptance, independent review or release. Record those as `NOT_RUN`/pending with exact blocker and next action.
