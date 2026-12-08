# Feature 006: reusable evidence mapping and resumable book workbench
Status: DRAFT_FOR_OWNER_CHIEF_REVIEW
Owner lanes: A+B+C; D or an eligible rotated non-author reviewer verifies. Actual session ownership is UNASSIGNED until Chief confirms it.
Requirements: R19 R20 R21 R22 R23 R24.
Depends on: W0 authority/route crosswalk; 001 shared authority and manifest contract; 002 durable task/artifact primitives; 003 Studio route mapping; 004 exact Step1/Step2 criteria. No live service, agent session, source corpus, or Owner approval is implied by this specification.

## 1. Problem and outcome

A user needs to add either a short new fact/lead or a long research Markdown file, see how it may relate to the overall curriculum and to the actual TOC of one or more books, approve useful placements, and hand exact evidence forward. The same mapping operation should be reusable in home intake, Step1 topic/TOC work, Step2 source placement, and the current Owner-named Step3 research-plus-connected-teaching workflow (without assuming the historical 077 03A/03B labels are separate deployed stages). Agents also need durable book work packets so they can stop, resume, and continue from the last verified checkpoint without duplicating work or claiming that an inactive agent is running.

The feature adds one reusable, versioned evidence-assistance component and one inspectable workbench to the existing app. It does not create a second app, independent queue, provider, database, curriculum taxonomy, or book content authority. It does not replace P0-P16, K0-K3, R/A/C/X, C1/C2/C3/X, Owner decisions, existing pool stories, the 077 stage contract, or the earlier feature specifications.

### 1.1 Stage vocabularies and resumable subpipelines

The pack's vocabulary is a set of design references, not proof of a deployed stage map. The current Owner-facing 0–5 navigation in the criteria crosswalk, the 077 design-stage labels, and the Step0–5 API vocabulary in the separate factory snapshot are different systems. Feature 006 MUST preserve their source labels and IDs and use only a Chief/Owner-approved path-level crosswalk when invoking a stage-specific action. It MUST NOT renumber, silently equate, or claim an unverified mapped stage is live. Home intake is a workflow entry point, not a numbered book stage.

- Home intake subpipeline: capture -> rights/scope triage -> immutable artifact and evidence-unit registration -> candidate destinations -> strict proposal validation -> row-level user decision -> downstream handoff.
- Step0 source-readiness work: exact source/book identity -> authorized existing-artifact reuse or extraction -> page/section locator -> source-quality/fidelity evidence. This does not assert truth or topic coverage.
- Step1 hierarchy work: bind curriculum topics to each actual book/edition TOC, show source/gap candidates, complete whole-book hierarchy, and retain exact non-author/Owner gates. Mapping suggestions cannot accept the TOC.
- Step2 placement work: propose source/evidence-to-topic and exact approved TOC-node links; keep extraction, fidelity, and use/coverage separate; recheck the exact Step1 Owner gate before promotion.
- The current Owner-facing Step3 contract is research plus connected teaching. Claims/source-date checks, gap research, mapping, and teaching handoff may be separate subpipelines within it. The 077 `03A` research and `03B` teaching labels remain design-stage references and MUST NOT be treated as a deployed `Step3A`/`Step3B` split without an accepted crosswalk.
- Current Owner-facing Step4 and Step5 retain their complete-pilot/static-assembly and independent-acceptance/release distinctions. The pack MUST NOT infer a one-to-one mapping from them to 077 `04`/`05`/`06` or the factory/API Step0–5 vocabulary.

`contracts/mapping-workbench-resume.md` records this proposed crosswalk and operation-level subpipelines. Until Chief confirms the active app, route/store and exact crosswalk, stage contexts remain `UNRESOLVED`; contract and synthetic work may continue, but production routing/promotion remains pending.

## 2. Evidence and topic model

The UI and API MUST keep these identities separate:

1. `CurriculumTopic`: stable concept in an approved curriculum revision.
2. `BookTocNode`: stable node in one book edition and exact TOC revision, with the actual title and observed location.
3. `SourceArtifact`: exact PDF, `book.md`, research Markdown, user note, official document, or other permitted source revision.
4. `EvidenceUnit` and optional `Claim`: bounded source-anchored material and a claim stated with qualification, status, date, and provenance.
5. `TopicPlacement`: a proposed or approved relation from evidence/claim to a curriculum topic and a specific book TOC node, including the reason, book-specific teaching purpose, and approval state.

Relations are many-to-many. A book TOC title is never overwritten with a curriculum title. A topic title or similarity score does not prove coverage. The same claim may have distinct placement records in Polity and Economics with different learner goals and explanations. Each placement references exact hashes for its inputs and target revision.

Evidence and placement statuses are distinct. Example evidence states: `UNVERIFIED_LEAD`, `SOURCE_LOCATED`, `SOURCE_CHECKED`, `DISPUTED`, `SUPERSEDED`, `BLOCKED`. Example placement states: `SUGGESTED`, `REVIEW_PENDING`, `APPROVED`, `REJECTED`, `DEFERRED`, `INCLUDED`, `STALE`. Use the shared typed gate response for stage eligibility; do not overload either state into `accepted=true`.

## 3. Reusable EvidenceAssist component

### 3.1 Purpose and reuse points

Implement one backend service and one reusable UI component, with typed action definitions rather than copied prompt code. It is used for:

- home intake classification and research question suggestions;
- curriculum topic to actual book TOC candidate mapping in Step1;
- source block to topic/TOC mapping in Step2;
- research claim to topic/TOC mapping inside the current Owner-named Step3 research-plus-connected-teaching workflow; 077 `03A`/`03B` labels remain historical/design references unless the accepted crosswalk authorizes them;
- source or topic change impact suggestions for later stages.

The shared path is: validate input manifest -> retrieve authorized context -> run the configured action through an already approved server-side agent adapter -> parse a strict response schema -> validate every referenced ID/hash against input -> store candidate proposals -> show them for review. If no real approved agent adapter exists, return `NOT_CONFIGURED` or `WAITING_FOR_AGENT`; do not simulate a model result.

### 3.2 Action definition

Every action definition has:

- stable `action_id`, schema version, prompt/template version, allowed stage, task kind, and code/config revision;
- exact input manifest and source permission filters;
- allowed context types, bounded excerpts, retrieval method, and returned evidence IDs;
- JSON output schema with candidate IDs, proposed links, rationale, uncertainty, missing evidence, and per-target teaching purpose;
- deterministic validation rules, retry classification, timeout, and idempotency key;
- actual adapter/session/model identity when known, run ID, start/finish times, status, output hash, and error/blocker.

One action can have stage-specific settings and output schemas. It must not become one unrestricted prompt that mixes source verification, curriculum decisions, Owner approval, and publication.

### 3.3 Proposal-only behavior

AI output creates `MappingProposal` records only. The service MUST reject invented source, topic, book, TOC, or evidence IDs; require each cited ID to exist in the exact supplied manifest; and preserve unsupported suggestions as `NEEDS_SOURCE` rather than silently omitting them. Model confidence, rank, or similarity never substitutes for source support or approval. No browser-side provider key, direct client AI call, or unapproved paid/external inference is allowed.

A proposal cannot create or mutate an accepted TOC, source record, final book prose, released artifact, review return, or Owner approval. Acceptance is performed by the authorized workflow and recorded as a separate append-only decision.

## 4. Home intake and cross-book review UX

### 4.1 Capture and triage

The intake form accepts a short note, question, URL, or Markdown file. It records submitter, capture time, user purpose, optional subject/jurisdiction/as-of date, source/rights status, file hash, and whether the item is a fact claim, research lead, interpretation, or question. Missing source information is permitted for a lead but visibly marked `UNVERIFIED_LEAD`.

After triage, show candidate mappings in an inspectable workspace. For each candidate show:

- canonical curriculum path and actual book/edition/TOC path separately;
- linked existing `book.md`/research evidence and its exact source/page/heading locator;
- why the destination is suggested, what is new, what is uncertain, and what evidence is still required;
- book-specific learner purpose and proposed perspective;
- other possible books/topics and why they differ;
- current and proposed artifact hashes, research state, open conflicts, and downstream impact.

An authorized user (role and batch scope confirmed during contract freeze) can inspect the source and existing destination, then request more research, approve, reject, or defer a placement. If `Approve selected` is provided, it records a batch action plus one independent decision row per placement; a decision for one book does not silently approve another. Only explicitly approved, still-fresh destination rows can flow into their target-specific downstream production; an unresolved target blocks only its own promotion, not independent ready books. This destination decision is not source-truth verification, exact Owner TOC acceptance, independent review, or release.

### 4.2 Long research Markdown

Keep each uploaded research file immutable and hash-versioned. Parse it into stable section/evidence units with heading anchors and offsets tied to the file hash. Extracted claims link to the research unit and the underlying cited source/locator. A long Markdown document is not treated as one undifferentiated fact, and the summary file is not automatically a primary source for the underlying assertions. Missing or unverified citations remain open. Respect private-source and copyright export restrictions.

### 4.3 Mapping workspace

The reusable `EvidenceMappingPanel` displays synchronized views:

- curriculum topic tree;
- actual TOC tree for each selected book;
- evidence/source units, claims, research, and current mapping states.

Selecting any node highlights direct links, candidate links, gaps, duplicates, conflicts, and impacted artifacts. Users can compare Polity/Economics or other books without merging their topic IDs, headings, or perspectives. The panel is reusable from Step1, Step2, the current Owner-named Step3 research-plus-connected-teaching workflow, and home intake without a separate implementation of the same mapping interaction at each location; actual routes remain subject to the approved crosswalk.

## 5. Resumable BookWorkPacket and agent progress

### 5.1 One authoritative task, durable checkpoint

A `BookWorkPacket` is a versioned checkpoint linked to an existing authoritative pool `TaskID` or approved `StageRun`; it is not a new queue or replacement story database. It includes:

- existing task/story ID, subject, book edition, topic scope, application step, canonical stage IDs, and original phase/question IDs;
- assigned actual actor/session if registered, permitted owned paths, rights/tool/provider scope, lease/fencing token where supported, and idempotency key;
- exact input manifest hashes, approved TOC/map revision, prior output manifest, completed subtask IDs, artifact locations/relative keys and hashes;
- current cursor/next safe action, concise checkpoint note, open questions/findings/blockers, tests completed or NOT_RUN, reviewer state, and change dependencies;
- created/updated/observed times separately, execution status, review status, Owner decision status, and policy/code revision.

Do not store private chain-of-thought. Store artifacts, concise decisions, actual actions, test evidence, blockers, and the next actionable cursor.

### 5.2 Separate execution, review, and approval state

Use the existing domain state model. At minimum expose:

- assignment: `UNASSIGNED`, `READY`, `CLAIMED`, `LEASE_EXPIRED`;
- execution: `NOT_RUN`, `QUEUED`, `RUNNING`, `CHECKPOINTED`, `RESULT_SUBMITTED`, `FAILED`, `INTERRUPTED`, `CANCELLED`, `STALE`;
- review: `NOT_REQUESTED`, `PENDING`, `PASS`, `CHANGES_REQUIRED`, `CONFLICT`, `STALE`;
- Owner decision: `NOT_REQUIRED`, `PENDING`, `APPROVED`, `REJECTED`, `STALE`.

No single `complete` boolean collapses these states. `RUNNING` requires an actual current lease or verified heartbeat from a supported adapter. A saved record with no current observation is shown as `last observed`, not live activity.

### 5.3 Resume, retry, and change handling

On resume, the service reloads the packet and verifies the exact input manifest, owner, lease, current branch/workspace, and dependent hashes. If unchanged and the prior checkpoint is valid, continue from the first incomplete idempotent subtask. If a relevant input changed, mark the affected packet and outputs `STALE` and show a replan/review requirement; never rebase an approval silently. If another worker owns an active lease, block duplicate work. If a lease expired, reconcile with the authoritative pool before reassignment. Preserve every prior attempt and artifact. Retry only under the existing authorized bounded retry policy with a new attempt and lineage.

The web UI can reopen the book/task after tab close, worker restart, or model/session handoff and show the last durable checkpoint, artifacts, open blocker, next action, and whether the task is resumable. Browser state is not the checkpoint authority.

## 6. Minimum manual gates

Reduce repetitive clicks without weakening the existing Owner and independent-review boundary:

1. **No manual approval** for deterministic parsing, hashing, candidate retrieval, read-only AI suggestions, link validation, report rendering, and resumable status refresh.
2. **Batch review is allowed** for a versioned group of low-risk mapping proposals. Every row still records its own approve/reject/defer outcome and target. A user may approve several rows together only after seeing the exact manifest and per-row evidence. Cross-book destinations are never one implicit decision.
3. **Explicit review remains required** for a newly created or materially changed curriculum topic/TOC; unsupported, disputed, legal/current, consequential, cross-domain or rights-sensitive claims; exceptions to required source/coverage policy; and repairs that change accepted factual meaning. Policy may lower manual work for routine exact same-source remapping only after Chief/Owner define the safe rule and tests.
4. **Exact Step1 Owner TOC decision** is reserved and hash-bound before Step2 promotion. No agent, percentage, saved status, or batch button supplies it.
5. **Independent review and final Owner release** remain separate at their existing gates and exact revisions. The component cannot self-certify reviewer identity, source truth, pedagogy, or release.

### Gate display and enforcement

Show `why blocked`, required action, responsible role, exact stale input, and next eligible safe work. UI disablement is convenience only; API/runner/service must recheck transitions transactionally. AI actions can continue on independent ready scopes when another target is blocked, but cannot promote the blocked artifact.

## 7. Change impact graph

Every accepted placement links to source/evidence, topic/TOC revision, and downstream Step2/3/4 outputs. When a source file, current fact, TOC node, research claim, or teaching paragraph changes:

1. recompute exact hashes and identify changed records;
2. traverse dependencies and display impacted books, nodes, claims, paragraphs, assets, tests, manifests, reviews, and approvals;
3. stale only affected dependents, preserving unaffected accepted work and prior versions;
4. rerun the smallest relevant evidence, content, and technical tests;
5. require fresh review/Owner action where policy says the changed artifact crosses that gate.

Timestamp or filename equality is not sufficient freshness. A new law/source version does not silently overwrite history. Preserve event date, publication date, observed date, as-of/review date, and supersession/conflict links when relevant.

## 8. Scope and exclusions

In scope: reusable UI/service contracts; topic/TOC/evidence mapping; intake and research-file linking; versioned proposals and approval history; work packet checkpoints/resumption; stage-aware gate display; typed dependency invalidation; test fixtures and implementation handoff.

Out of scope: creating/replacing a book curriculum without approval; auto-authoring or publishing factual book prose; fabricating an active AI session; creating a second task/mail database; deploying a new app or worker daemon; changing source rights; mass uploading the corpus; paying for models; reclassifying stages or P0-P16; treating the `poc/learning-studio` or `webapp/src/app/book-workshop` route as the production Studio without verification.

## 9. User stories and acceptance

### US25: Many-to-many curriculum, actual TOC, and evidence mapping
Priority: P0 for Step2 promotion.
As a curriculum/editorial owner I want overall topics, each book's real TOC, and source evidence linked without merging their identities.

Acceptance: stable IDs and exact revisions are used; a placement names a real topic, book/edition, actual TOC node, and one or more source/evidence units; partial, multiple, disputed, rejected, and unmapped states are visible. Titles or similarity scores alone never pass. Step2 promotion is blocked when the TOC or mandatory placement approval is missing/stale. A changed source with unchanged size/mtime is detected by its hash.
Verification: two books with equal titles but different nodes, one topic to several actual nodes, one actual node to several topics, stale source/TOC mutations, unknown IDs, and empty/ambiguous evidence.

### US26: User intake and independently reviewable cross-book destinations
Priority: P0 for new user-submitted updates.
As a user I want to add a short note or research Markdown and see evidence-backed candidate destinations across books.

Acceptance: notes without sources remain `UNVERIFIED_LEAD`; long files are immutable and split into stable evidence units; every candidate shows curriculum topics/subtopics and each actual book TOC separately, with rationale, source, uncertainty, purpose, and book-specific perspective. Approving a batch creates separate placement decisions per target. Only approved, fresh target rows can proceed to that target's downstream production, while unrelated ready targets may continue. No direct insertion into accepted content occurs; destination approval does not replace source verification or reserved Owner/reviewer gates.
Verification: unsourced two-line note, multi-claim 500-line Markdown with missing citations, independent Polity/Economics approval, rejected cross-domain guess, file-hash change, and restricted-text export.

### US27: Reusable EvidenceAssist action
Priority: P1; required before duplicating any new mapping UI prompt path.
As an implementer I want the same versioned mapping component and action service reused at all applicable stages.

Acceptance: Step1, Step2, the current Owner-named Step3 research-plus-connected-teaching workflow, and home intake call shared typed action definitions with stage-specific schemas only through an approved crosswalk. The 077 `03A`/`03B` labels remain design references unless accepted by Owner/Chief. The service stores only validated proposal outputs, rejects invented IDs, supports idempotent retries, records exact manifests/action versions, and returns `NOT_CONFIGURED` rather than faking a model if no approved adapter exists. No model can approve or publish its own proposal.
Verification: shared component/service call count and adapter contract tests; malformed response, wrong IDs, duplicate request, out-of-scope context, rights restriction, timeout, unavailable adapter, and prompt/schema version changes.

### US28: Resumable book work
Priority: P0 for agent continuity.
As an authorized worker or Chief I want to reopen a book task and continue from a durable checkpoint without duplicating prior work.

Acceptance: work packet references an existing pool TaskID/StageRun, current input/output manifests, exact cursor, completed subtask/artifacts, blocker, next action, attempt, owner/lease, review, and approval state. Resume verifies inputs and authority, skips only completed idempotent work, and marks changed dependencies stale. Browser close does not erase state. No second work queue is introduced.
Verification: tab close/reopen, process restart, interrupted attempt, expired lease, concurrent resume, same-size changed source, stale TOC, changed branch, duplicate retry, and preserved previous artifacts.

### US29: Agent progress and minimum manual gates
Priority: P0 for safe automation.
As an Owner I want agents to advance ready work while seeing honest progress and only the necessary decisions.

Acceptance: progress uses actual task events/leases, with unknown totals indeterminate and last-observed time visible. Execution, review, and Owner approval remain separate. Batch decisions may cover several visible mappings but preserve row-level outcomes. No generated stage status, future timestamp, UI state, fake percentage, worker self-approval, or gate bypass can unlock a downstream stage.
Verification: no active agent adapter, missing heartbeat, out-of-order events, batch partial approval, reviewer conflict, Owner pending, direct API/CLI bypass, keyboard-accessible gate display, and independent source/Owner gate tests.

### US30: Targeted change impact and freshness
Priority: P0 for maintaining completed books.
As a book owner I want a new or corrected fact to identify only its dependent placements and outputs.

Acceptance: dependency hashes identify affected nodes and downstream artifacts; affected items become stale, unaffected accepted work remains valid when dependencies are unchanged; changes to exact book output invalidate its release approval. Previous versions and findings remain inspectable.
Verification: change one research claim, one source block, one TOC node, and one unrelated file; assert exact affected dependents and unchanged unrelated books.

## 10. Security, accessibility, and privacy

- Authenticate/authorize submission, mapping approval, task claim/resume, review, and Owner action. Client-provided actor IDs are not authority.
- Store source files privately with relative storage keys, realpath containment, rights/export controls, no-store responses, and redacted errors. Do not expose absolute paths or raw restricted material to unrelated agents.
- Use existing same-origin API adapters. The browser never calls `localhost` or a provider endpoint directly. No wildcard credentialed CORS or new public listener without approved deployment policy.
- The mapping graph, candidate list, task controls, stale/blocked reasons, and progress are keyboard-operable and announced to assistive technologies. Do not rely on color alone.
- Cite as-of and source status visibly. Search/ranking scores are navigation aids, not truth/confidence. Never label a saved checkpoint as a live agent transcript.

## 11. Exit and integration criteria

Feature is ready for non-author review only when its schema/API/route crosswalk is frozen; all US25-US30 acceptance tests are implemented; positive and negative test matrix is evidenced on exact code and data manifests; migration and rollback are non-destructive; no live agent capability is claimed unless observed. A Chief integration decision and actual non-author review are separate evidence.

Feature completion does not mean book content or app deployment is accepted. Book work resumes only against the authoritative pool task, correct current book revision, rights, and stage gates. Final Owner TOC acceptance and book release remain separate exact-hash decisions.

## 12. Open questions for contract freeze

1. Which exact active app and route set is authorized for the production mapping UI? The assigned checkout has a small `webapp` route and a read-only Learning Studio POC; the factory frontend in `CURRENT-SYSTEM-MAP.md` is a different snapshot.
2. Which current pool/task record is the authoritative work identity for each book resume packet, and who confirms lease transfer?
3. What initial curriculum taxonomy revision, book editions, source roots, rights scope, and pilot book/topic are authorized?
4. Which existing server-side AI adapter, if any, is approved for this task and what source content can it receive?
5. Which role can batch-approve routine mappings, and which source/current/legal claims require a specialist or Owner review?

Until these are answered from actual authoritative records, the spec and synthetic test plan may proceed; source/corpus promotion, provider calls, live agent work, and production integration remain blocked.
