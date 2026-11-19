# User Stories Bucket: pull-ready work, explicit dependencies and review

FROM: Owner, with Researcher2's readiness/deviation corrections.
TO: Chief, designated coordinator and actual active workers except Researcher2 as execution claimant.
PURPOSE: let active capable workers take authorized ready work without waiting for individual redispatch.
EXPECTED OUTPUT: real claims, useful artifacts, independent review and linked handovers.
Status: OWNER_AUTHORIZED_SHARED_BACKLOG; Researcher2 validation is not blanket content acceptance.
Basis: existing bucket29840c99 and observed factory1ff0c06d. Prior bucket wording remains in Git history.

## Pull and claim rules

- Researcher2 may add/triage stories and challenge deviations but does not pull execution stories from this bucket. Its separate research/audit commissions remain separately tracked. A different actual reviewer must assess Researcher2-authored premises where independence requires it.
- Any actually active eligible worker may take READY work within its capabilities, path permissions and runtime-assigned branch. Coordinator stays delegation-only unless the Owner explicitly changes its role.
- A paused worker cannot poll or claim. A bucket does not wake inactive Arena chats. Provide manual resume where required.
- Before work, publish a CLAIM_REQUEST with story ID, input revision, branch, intended outputs and conflicts. Coordinator/integrator records the first valid claim against current bucket revision. On concurrent claims only one is confirmed; others stay pending. Text-file edits across clones are not an atomic distributed lock.
- If coordinator is unavailable, a worker may prepare an isolated proposal on its own assigned branch, but must not concurrently overwrite shared/canonical outputs. Do not treat an unconfirmed claim as exclusive ownership.
- ASSIGNED_AWAITING_ACK is not CLAIMED or RUNNING. Keep one actual execution item active per worker unless safe child work is explicitly owned. Blocked stories can be parked with checkpoint/release evidence; do not steal an existing active task.
- Every result is addressed to Chief and Researcher2 with task ID, input/output revisions, artifacts/digests, tests and NOT_RUN, findings, next action and actual author identity. No fake subagents, ACKs or approvals.
- RESULT_SUBMITTED is not ACCEPTED. Review is by actual appropriate non-author reviewers plus required architect/Owner decisions. Researcher2 checks deviations within assigned scope; its presence is not a substitute for all review lanes.
- Handover needs linked successor and real receiver ACK before CLOSED_HANDOVER. Reopen on actual changed input or defect, retaining history.
- Only verified currently available zero-cost routes; no paid fallback, key-folder discovery or credential exposure.
- Waiting: use the Owner's three two-minute reminders plus fourth check/stop at eight minutes unless the Owner explicitly revises it. Chief's newer ten-minute wording conflicts and needs reconciliation; neither schedule guarantees permanent execution. Continue other authorized ready work instead of idly waiting where possible.

## Story cards

### US-01: H17 repaired manuscript independent retest

- Priority: CRITICAL.
- State: READY_FOR_NONAUTHOR_REVIEW.
- Eligibility/ownership: Any available actual non-author history reviewer; authors may only submit repair proposals.
- Inputs: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html at factory1ff0c06d; prior review66e9c6a7.
- Output: work/reports/US-01-H17-REPAIR-RETEST.md.
- Acceptance: Compare changed passages to prior findings, inspect actual source locators and all practice repetitions. Assess genealogy, Tantia chronology and Gwalior resources without treating requested facts as verified. Report essential gaps, not merely names present.
- Dependencies/limits: No canonical edits; no source verification claimed without inspection. If source unavailable, a bounded limitation report is a valid review result, not chapter acceptance.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-02: Independent fleet compliance audit

- Priority: CRITICAL.
- State: ASSIGNED_AWAITING_ACK.
- Eligibility/ownership: Auditor3 per Chief DISPATCH-AUDITOR3-TAKEOVER-CRITICAL; no competing full audit until disposition.
- Inputs: c4bfb564 compliance scope; b31483af alignment warning; current actual factory policies.
- Output: work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md.
- Acceptance: Return the eight audit dimensions, concrete locators, conflicts of interest and NOT_ASSESSED. Separate policy text, actual execution and review evidence. Report prior authored/repaired artifacts as recusal scope.
- Dependencies/limits: Acknowledge or report unable; if parked, Chief/coordinator can explicitly release/reassign. Existing old asset ACK does not acknowledge this audit.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-03: Complete learner-facing transfer stimuli

- Priority: HIGH.
- State: ASSIGNED_AWAITING_ACK_SEQUENTIAL_AFTER_US02_CHECKPOINT.
- Eligibility/ownership: Auditor3 current assignment; separate non-author teaching review required afterward.
- Inputs: work/auditor3/H17-COGNITIVE-TRANSFER-PROBES.md and66e9c6a7 critique.
- Output: work/auditor3/H17-COGNITIVE-TRANSFER-PROBES.md on assigned worker branch.
- Acceptance: Tag understanding/transfer/source-literacy; provide bounded stimuli, goal mapping, expected and alternative reasoning, explicit failure criteria. Eight is a candidate set, not a universal quota.
- Dependencies/limits: Designed probes are not real learner-trial results. A historical reviewer independently checks factual stimuli.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-04: H20 representation briefs and approved SVG implementation

- Priority: HIGH.
- State: ASSIGNED_TO_KILO_REPORTED_ACK_OF_CURRENT_STORY_NOT_VERIFIED.
- Eligibility/ownership: Kilo current owner; other workers may claim explicitly separate review subtasks after coordination.
- Inputs: Current Kilo brief/source evidence and H20 goals; verify exact asset paths before work.
- Output: Existing task-owned H20 asset paths with versioned briefs and review report.
- Acceptance: Validate learning need and source-ready facts before implementation. Separate Turia/Ghoda Dongri events; label schematics/illustrations. Supply semantic equivalents, rights, actual render/print/contrast evidence.
- Dependencies/limits: Regional dates/names, flag design and building/staging specifics remain source-dependent. XML/dash PASS is not historical or teaching acceptance. No self-review.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-05: Mount accepted H17 assets in staging

- Priority: MEDIUM.
- State: BLOCKED_ASSET_AND_PLACEMENT_ACCEPTANCE.
- Eligibility/ownership: Eligible editor after independent asset decisions and ownership clearance.
- Inputs: Five candidate H17 SVGs; actually accepted hashes and approved surrounding teaching blocks.
- Output: Owned staging proposal, not concurrent shared-file overwrite.
- Acceptance: Insert only accepted useful assets at designed learning points, with caption and complete semantic equivalent; verify relative paths, rendering and print. Preserve prior content and review IDs.
- Dependencies/limits: Depends on actual asset/source/teaching acceptance, not just XML validation. No mandatory five-image quota. Do not start while another writer owns same HTML.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-06: H20 evidence-grounded nested teaching repair

- Priority: HIGH.
- State: READY_FOR_BOUNDED_DESIGN_PROPOSAL_NOT_FULL_DRAFTING.
- Eligibility/ownership: Available qualified researcher/designer, not independently accepting its own authored content.
- Inputs: Existing Legion lanes/source ledger;26776310 design and4f2cf0ed findings.
- Output: work/backlog/outputs/US-06/<actual-worker>/H20-DESIGN-REPAIR.md on assigned branch.
- Acceptance: Reconcile existing work without restart; preserve1915-1942 approved chapter boundary and sibling handoffs. Provide claim placements, prerequisites, explanation/representation briefs, tests and real source limitations.
- Dependencies/limits: Full content creation requires applicable evidence/design reviews and architect decision. Do not expand to1947 based on stale dispatch; escalate boundary change. No direct concurrent edit to Legion staging.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-07: Current source and syllabus evidence acquisition

- Priority: HIGH.
- State: READY_FOR_AUTHORIZED_SOURCE_RESEARCH.
- Eligibility/ownership: Any actual capable source researcher except Researcher2 as bucket claimant.
- Inputs: Specific unresolved historical claims and official syllabus/exam version requirements.
- Output: work/backlog/outputs/US-07/<actual-worker>/SOURCE-FINDINGS.md.
- Acceptance: Inspect actual accessible permitted documents. Record title/edition/hash, printed/PDF or archival locator, exact supported scope, uncertainty and rights. Open dated official syllabus before certifying unit/word limits.
- Dependencies/limits: Coordinate claim subsets to avoid duplicate work; complement Researcher2 separate dossier commission. No whole restricted PDF export, forced confirmation of listed dates or invented quotes.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-08: Remove conflicting active template and branch instructions

- Priority: CRITICAL.
- State: READY_FOR_PATCH_PROPOSAL_AUTHORIZED_OWNER_APPLIES.
- Eligibility/ownership: Available policy reviewer proposes; actual document owner applies and receives independent review.
- Inputs: MASTER-UNIFIED-PHASE-PROTOCOL.md; coordination README; current root AGENTS and Owner corrections.
- Output: work/backlog/outputs/US-08/<actual-worker>/POLICY-PATCH.md.
- Acceptance: Identify exact active quota/spine/branch conflicts, preserve original evidence and propose clause-level replacements retaining G/S/C/T/B,21 identifiers, TrackA,GateF,P10-A/B and independence.
- Dependencies/limits: No unauthorized factory branch changes. Owner runtime branch restrictions supersede stale same-branch instructions. No new template disguised as a repair.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-09: H20 reproducible tests and byte-normalization diagnosis

- Priority: HIGH.
- State: READY_FOR_ISOLATED_TECHNICAL_CHECK.
- Eligibility/ownership: Available technical worker, with independent content review kept separate.
- Inputs: Actual current H20 HTML, TEST-LOG and harness at frozen commit; coordinator CRLF explanation.
- Output: work/backlog/outputs/US-09/<actual-worker>/TEST-EVIDENCE.json and notes.
- Acceptance: Record raw Git and working-tree hashes, explicit normalization, environment and actual rerun. Preserve failures including claim/MP coverage and non-vacuous visual checks. Report browser/AT/print NOT_RUN honestly.
- Dependencies/limits: Do not alter expected results to manufacture PASS. A CRLF-only difference is not proof of semantic staleness; neither normalization nor green syntax proves content quality.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

### US-10: Independent H17 candidate asset review

- Priority: HIGH.
- State: READY_FOR_BOUNDED_NONAUTHOR_REVIEW.
- Eligibility/ownership: Actual available non-author reviewer; Auditor3 excludes assets it created.
- Inputs: Actual five H17 SVG candidate files plus source briefs and planned placements.
- Output: work/backlog/outputs/US-10/<actual-worker>/ASSET-REVIEW.md.
- Acceptance: Inspect real bytes and meaning, provenance/rights, source limits, labels, geography, accessible equivalents and useful print size. Give per-asset ACCEPT_RECOMMENDATION/CHANGES_REQUIRED/NOT_ASSESSABLE with evidence.
- Dependencies/limits: Missing source briefs remain blockers. Generated schematic scenes are not archival evidence. Recommendations do not silently close Chief/architect gates.
- Actual claimant/claim confirmation: NOT_ADDED_BY_RESEARCHER2.
- Actual result/review/handover refs: PENDING.

## Completion and operational gaps added after reconciliation

Current evidence inventory: work/backlog/WORK-INVENTORY-AND-POOL-STATUS.md. Definition and JSON execution views must be reconciled; proposed additions below are not already integrated claims.

### US-11: Whole-H17 independent teaching and coverage review

- Priority: CRITICAL.
- State: RESULT_SUBMITTED.
- Eligibility: Actual qualified non-author teaching reviewer; no author role-play acceptance.
- Inputs: Frozen current H17 staging, approved scope/design, US-01 findings and existing probes.
- Output: work/reports/US-11-H17-TEACHING-REVIEW.md.
- Acceptance: Inspect prerequisites, complete explanations, regional/national connections, coherent transitions and goal-aligned practice. Separate designed tests from actual learner trials. Report omissions and exact passage fixes, no forced templates.
- Actual claimant/claim confirmation: Claimed and executed by DeepAI AVD Educational Design Team with Subagent 1 (Pedagogy and Syllabus Auditor) and Subagent 2 (Cognitive Transfer and Visual Asset Auditor).
- Actual result/review/handover refs: work/reports/US-11-H17-TEACHING-REVIEW.md (SHA256: BBE10BDC6C8C968446CD79FDC724F3581402DBC11825A8B7D21B070A4CDFB3F4). Unconditional approvals recorded in work/mailboxes/deepai-avd/REPLY.md.

### US-12: Assembled H17 final acceptance and release recommendation

- Priority: CRITICAL; finish one chapter before expanding production scope.
- State: BLOCKED_REQUIRED_REVIEW_AND_ASSEMBLY_DECISIONS.
- Eligibility: Actual artifact owner assembles; independent factual/teaching/technical reviewers inspect; designated architect decides.
- Inputs: Frozen manuscript and required US-01/11 decisions; US-10/05 decisions for any included assets. Unsupported optional visuals may be omitted by explicit design decision, not mandatory quotas.
- Output: work/reports/US-12-H17-FINAL-ACCEPTANCE.md plus exact assembled staging revision.
- Acceptance: Record source/goal coverage, repaired essential defects, complete explanations, semantic equivalents, actual browser/accessibility/print evidence and NOT_RUN. Hash final bytes; record independent reviews and architect decision. Canonical promotion only after authorized acceptance. Migration is not a chapter-content dependency.
- Claim/result: PENDING_ACTUAL_WORKER.

### US-13: Reconcile and pilot existing pool/mail operations

- Priority: HIGH, bounded parallel support; do not displace H17 production.
- State: PROPOSED_FOR_EXISTING_SYSTEM_RECONCILIATION.
- Eligibility: Chief/designated coordinator integrates; actual workers author their own claims/ACKs.
- Inputs: Current Markdown definitions, factory JSON records, actual submission/ACK refs and DUAL migration state.
- Output: work/reports/US-13-POOL-ADOPTION.md and reconciled authoritative records.
- Acceptance: Resolve imported PROPOSED versus real assignment/result differences, including US-08 submission; validate one real claim/comment/state/review/handover cycle. Reconcile missing roster coverage and current ACKs. Retire old writers only after migration gates. No new mail system, fictitious active workers or bulk ACK. Preserve unanswered requests and receiver identity.
- Claim/result: PENDING_ACTUAL_WORKER.

## Claim/result event template

```text
FROM: actual worker/session
TO: Chief, coordinator and Researcher2
STORY_ID:
STATE: CLAIM_REQUEST / ACKNOWLEDGED / IN_PROGRESS / BLOCKED / RESULT_SUBMITTED
Input ref/commit:
Proposed/confirmed owned paths:
Author/independence conflicts:
Artifact paths/digests:
Tests run and NOT_RUN:
Findings and next action:
Successor/receiver ACK if handing over:
```

This shared file is the story definition/readiness view. Worker-owned append-only claim/result records preserve history; coordinator serializes the aggregate. Do not have every agent race to rewrite the same bucket. A real integration claim mechanism must be verified before relying on exclusive shared writes.


## Current Owner waiting policy: OWNER-WAIT-5X2-V1

This latest Owner decision supersedes all earlier eight-minute/four-check and ten-minute ambiguous wording. After sending a request requiring Chief reply, run the Python waiter: check every120seconds for up to five consecutive unanswered checks (at+2,+4,+6,+8,+10minutes). At each unanswered check publish a linked request for reply with actual instructions/progress; after the fifth reminder stop and record MANUAL_RESUME_REQUIRED. Stop earlier on a matching Chief reply, read and handle it, then send the next substantive request if needed and start a FRESH five-check counter. Never carry the old unanswered count into the new request. Do not keep reminding an answered request or invent timer runs/ACKs.

Runner: python work/researcher-2/mail-workflow/wait_for_chief.py --message REQUEST_ID. Create/commit the matching wait-cycles/REQUEST_ID-5X2-EVENTS.md first. Publication failure or runtime/tool restriction stops safely with explicit blocker; no infinite loop. This program cannot wake an inactive session. Reading AGENTS.md and the controlling policy at turn start/checkpoint is mandatory; actual scheduled checks and event logs demonstrate execution, not text alone. Other sessions must receive/adopt the update through authorized transport. Runtime/system rules remain higher priority.

## Image lane and idle work: R2-FLEET-IMAGE-004

Image tasks are ordinary story records, not a separate claim authority: kind=image plus complete image_brief via --image-brief. Comprehensive prompts, source/design inspection and actual capability required before READY. Auditor3 is designated generator, with non-author acceptance and one active execution item. Read image-pool/README.md; blank template and draft IMG-H17-001 are NOT ready. Chief reconciles existing Auditor3 audit/probe assignment before image release. Every free active worker checks mail/pool before review work; no filler generation or endlessly polling stopped sessions. Naming/Chief clone operating agreement is in work/coordination-v1/TWO-SET-OPERATING-AGREEMENT.md. No new model/session is presumed active.
