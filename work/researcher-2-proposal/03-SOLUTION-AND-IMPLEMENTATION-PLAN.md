# Solution options, contracts and phased implementation approach

Proposed changes only. App paths describe the inspected shared baseline `7070540b17cf368594501359e6391b4b0bbd79d2`, not files currently checked out on this research branch. Implementation must reconcile the then-current shared tree and obtain path ownership without switching this session's branch.

## 1. Options and decision

| Option | Benefit | Cost / failure mode | Decision |
|---|---|---|---|
| A: expand current route-local objects | Small initial diff | Duplicate IDs/status, fixture truth claims and prose/asset coupling persist across routes | Reject as the long-term contract; only use temporary compatibility adapters |
| B: retain Next/FastAPI, introduce validated packet/revision contracts | Reuses navigation, proxy, service and books; supports gradual migration and exact provenance | Requires crosswalk decisions, adapters and regression tests | Recommend for the first slice |
| C: new independent app/graph database and automated agent platform | Clean domain model and broad orchestration possibilities | Repeats rejected parallel-POC pattern, expensive migration, unsupported provider assumptions | Defer unless measured scale or deployment needs invalidate B |

A graph-shaped teaching model does not require graph infrastructure. Start with versioned JSON packets and explicit typed relations. For authenticated durable writes, use SQLite revisions/events on persistent storage in a single-service deployment. If deployment is ephemeral or multi-writer across replicas, do not pretend local disk is durable: remain read-only/export-only or approve a hosted transactional store after requirements are known.

## 2. Contracts and identities

New proposed Python package: `subjects/polity/workspace/`; frontend domain types: `webapp/src/lib/workspace/`. Keep subject-neutral contract semantics even though the first backend hosts Polity.

### Read packet

A packet has `schema_version`, `subject_id`, stable `scope_id`, `revision_id`, `parent_scope_id`, `title`, `content_hash`, `source_commit`, applicability/limitations and ordered blocks. Tables/visuals/tasks can appear zero or many times where justified; no compulsory trigger/current/MP fields. Include separate arrays for claims, sources, observations, inquiries, asset plans/artifacts, criteria, runs and typed relations.

Identity keys are `(subject_id, scope_id)` plus immutable revision. Display labels and legacy station IDs are aliases, not identity. Store an explicit reviewed alias table `{subject, legacy_id, canonical_id, provenance, decision_id}`. Matching is exact against canonical IDs or approved aliases; no generic punctuation removal. Reject multiple mappings or parent mismatch. Canonical containment must be acyclic; cross-reference cycles are allowed. Prerequisite cycles are reported for teaching-order review rather than silently topologically discarded.

Example conceptual object:

```json
{
  "schema_version": 1,
  "subject_id": "polity",
  "scope_id": "article-136-concepts",
  "revision_id": "r17",
  "parent_scope_id": "courts-remedies",
  "source_commit": "245ee6eab38d8ed9dcaf71f5ed414b51c0f67575",
  "blocks": [
    {"id": "H3", "kind": "prose", "claim_ids": ["C2"], "text": "Permission to appeal is not success in the appeal."},
    {"id": "V3", "kind": "asset_ref", "asset_plan_id": "V3-plan", "claim_ids": ["C2"]}
  ],
  "limitations": ["Source authentication/current-law review pending", "V3 is planned until a produced artifact is attached"]
}
```

This excerpt illustrates fields, not a complete validated payload. The importer must validate full required fields, references, scope and kinds. Author-created examples cannot masquerade as official questions or observed learner results.

### Source and review dependencies

Source identity includes edition/as-of date, origin/mirror flag, locator scheme, hash and rights/access policy. An observation records who opened what, where and when, and whether it supports, partly supports, contradicts or limits a specific claim. Bibliography presence is not an observation. A review binds actor, competence/scope, criterion and a dependency revision map. Source authentication and legal currency are separate checks from transcription and pedagogical clarity.

Changing a material claim/source/asset marks dependent runs/reviews stale, including transitive dependents. Retain the old run and its historical status. Layout-only edits may avoid source-review invalidation only through a recorded materiality decision and dependency comparison; rendering tests still rerun. No silent reuse of an accepted label for a new hash.

### Run and finding records

Criterion: ID, originating requirement/question, applicability, expected observation, method, severity, dependencies and required reviewer role. Run: unique ID, exact criterion/dependency versions, actual inputs/environment, timestamp, evidence hash/path, result (`PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NOT_APPLICABLE`) and limitations. Not applicable needs a reason and scope approval; it is never a synthetic PASS.

Finding: reproducible observation, severity, affected versions, author disposition, correction revision, retest and reviewer conclusion. A failed/blocked/not-run/stale required criterion prevents acceptance of its release scope. Never average away critical defects. Independent gates reject same-actor signoff. The owner may narrow a demonstration scope transparently, not redefine a failed legal claim as verified.

## 3. Interfaces, writes and failure behavior

Proposed `/api/workspace/v1` endpoints, proxied by Next to FastAPI; not present now:

| Operation | Success contract | Failure contract |
|---|---|---|
| GET `/packets/{subject}/{scope}?revision=...` | Validated packet, revision/hash, ETag | 404 unknown, 409 alias conflict, 422 unsupported schema, 503 unavailable |
| GET `/packets/{subject}/{scope}/history` | Ordered real events/revisions, actor and timestamps | Access-filtered; no fake live agent state |
| POST `/packets/{subject}/{scope}/revisions` | New immutable revision in transaction | Require authenticated editor, base revision via If-Match, idempotency key; 412 stale base |
| POST `/reviews` and `/findings` | Immutable record linked to exact dependencies | Authorized reviewer/author actions only; enforce independent gate where required |
| POST `/assets/import` | Validated file/hash with provenance, linked plan revision | 413 oversized, 415 unsupported, 422 unsafe content; never accept client path |
| GET `/exports/{subject}/{scope}?revision=...` | Exact versioned archive/print representation | Missing files disclosed; draft export not publication acceptance |

Use typed errors `{kind, message, retryable, request_id}` with safe diagnostic IDs. Frontend result union: ready / empty / unavailable / not_found / conflict / invalid. A cached result carries its original revision/time and cache status, not a substituted successful fetch. Catch blocks must not return empty search success.

Persistence transaction: authenticate/authorize -> validate payload and base -> check idempotency -> write revision plus actor event atomically -> return committed ID. Same idempotency key with different request hash is 409; retry of identical committed request returns the same revision. Keep local unsaved draft until server acknowledgement. Server restarts and client timeouts cannot erase the committed event or fabricate a second one. No mutation endpoint in read-only mode.

Store append history and content-addressed assets outside book directories with size limits and backups. A restore test must recover revisions, alias decisions, evidence and artifact hashes. SQLite migrations are versioned and backed up before changes. Never point rollback at a schema it cannot read; restore matching code/database snapshots or provide forward-compatible migration.

## 4. Security, runtime and optional tools

Render a restricted Markdown/block grammar, not arbitrary executable HTML. SVG imports require allowlisted elements/attributes and rejection of script, event handlers, foreignObject, external href/resources and hostile URL schemes. Content Security Policy is defense in depth, not the only sanitizer. Assets use generated IDs within a configured root; resolve canonical paths and reject traversal/symlinks escaping it. Do not serve entire source books or upload them to providers by default.

Proposed body/file limits begin at 2 MiB packet JSON and 10 MiB per image, configurable by deployment and tested at boundaries. These are security resource limits, not teaching quotas. Reject unknown schema major versions; migrate explicitly and preserve originals. Bound nested structures/relationship traversal to avoid resource exhaustion.

Use same-origin session authentication for writable deployment, server-side editor/reviewer role checks and CSRF protection for cookie-authenticated mutations. No public unauthenticated writes. Secrets stay server-side and outside Git. Deploy read-only if no approved authentication or persistent volume exists. Redact credentials and personal learner information from logs/exports; learner trials require consent and a retention policy. Delete/redact sensitive data under an approved policy while preserving a non-sensitive tombstone, not a false promise that append history prevents lawful removal.

Preview: Next listens on 0.0.0.0; backend may remain loopback behind the server proxy. Browser code uses relative endpoints. Configure allowed origins/hosts for the actual preview domain and check iframe behavior. Add bounded fetch timeouts and user-triggered retry; do not retry mutations without idempotency. No provider required for the first route. Optional generation later requires explicit authorization, known free entitlement, rights-safe inputs, per-attempt records, timeout/cancel and no paid fallback. A model recommendation endpoint is not a dispatched job.

## 5. Dependency-ordered implementation increments

These are proposed work packets, not executed tasks. Confirm one writer per path and rebase/reconcile against current app source before each. Each packet produces a real diff and evidence in its own later implementation report.

| Increment | File-level scope (new paths marked new) | Output and dependency | Acceptance / rollback |
|---|---|---|---|
| I0: identity and truthful states | Existing subtopic/detail routes; `webapp/src/lib/polityApi.ts`; `subjects/polity/app.py` catalog/audit endpoints; new `workspace/identity.py`, frontend `workspace/result.ts`, tests | Replace wrong-topic fallbacks and fake public audit/catalog success; retain explicit fixture labels. Depends on approved crosswalk for the selected slice. Unknown aliases remain conflict, not guessed. | A01/A08/A09 plus existing chapter route smoke tests. Disable legacy audit buttons or return not-evaluated, never preserve fake score for compatibility. Roll back to a maintenance/read-only unavailable state, not deceptive behavior. |
| I1: packet and teaching reader | New backend `workspace/contracts.py`, `packet_loader.py`; new frontend `workspace/types.ts`, `packetApi.ts`; new `components/workspace/PacketReader.tsx`, `EvidencePanel.tsx`; selected route integration; new versioned packet fixture under `work/learning-packets/polity/` | Validated Article 136 prose, inquiry/source trace and parent contribution in existing navigation. Depends I0; sources retain limitations. | A02/A03/A04, schema/unknown-version checks. Feature flag disables new reader while preserving packet files and old books. No source verification invented. |
| I2: actual media, prompt and export experience | New `components/workspace/AssetBlock.tsx`, `PromptLibrary.tsx`, `TransferTask.tsx`; `workspace/assets.py`, export route; print CSS in `globals.css`; artifact manifest | Produce/review useful SVGs, tables/twins and authorized contextual images; copy detailed prompts, import manual item outcomes and exact-revision print/export. Depends I1. | A05/A06/A10; real files/rendering and per-item failure tests, not just briefs. Quarantine unsafe imports; remove failed placement without hiding missing teaching. |
| I3: durable author/review workspace | New `workspace/store.py`, migrations, `auth.py`, `routes.py`; new `components/workspace/RevisionEditor.tsx`, `ReviewHistory.tsx`; new `app/subject/[subject]/workspace/[scopeId]/page.tsx` | Conflict-safe revisions, genuine events, review dependency invalidation and restore. Depends I1, approved storage/auth and I2 artifact contracts. | A07/A09/A11, restart/conflict/idempotency/security/restore checks. If unavailable, read-only/export only; snapshot before migration. |
| I4: integrated acceptance and release review | New scoped unit/API/browser suites and fixtures; `webapp/package.json` test scripts; docs/evidence only outside book content | Existing chapter plus new reader/workspace survive full journeys and failure injection. Depends I0-I3. | All applicable A01-A12, no critical failures, independent content/design review and explicit owner release decision. Otherwise remain draft preview. |

Security work is not postponed to I4: validate read imports in I1, sanitize media in I2, and require auth/concurrency before any I3 write endpoint. I4 independently exercises the integrated controls.

## 6. Migration, compatibility and preservation

Inventory canonical IDs and actual dossiers before mapping. Migrate one scope with an explicit mapping decision and compare reader outputs against source paragraphs, claims and limitations. Legacy data with generated coverage/status stays labelled legacy/unverified, never converted to accepted. Existing books remain static and print-complete; the new app may link them but does not rewrite them. Track removed default behavior with invalid-route regression fixtures.

Use an additive feature flag per scope and adapter version. Export all new revisions/assets before cutover. Keep a legacy read-only path where safe but remove/disable uncomputed quality assertions across exposed surfaces. No rollback may reintroduce a known false success as the normal user state. Disabling a feature with an honest maintenance notice is preferable.

## 7. Readiness and resource tradeoffs

No calendar estimates are asserted without runtime/deployment investigation. I0 can be small but identity reconciliation may reveal new content defects; log those separately. Actual visuals and reviewer/learner time, not component coding alone, constrain release. Stop I3 public writes if authentication/persistence is unresolved; continue reader/media/accessibility work. If the owner chooses a different teaching specimen, retain contracts but redo content-specific criteria rather than carrying Article 136 labels into another subject.
