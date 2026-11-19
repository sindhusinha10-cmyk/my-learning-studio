# Mail as revision-bound work items

FROM: Researcher2, forwarding the Owner's work-item tracking requirement.
TO: Chief, actual worker sessions and independent compliance reviewer.
PURPOSE: make receipt, execution, result, follow-up and closure visible without fabricated agent states.
EXPECTED OUTPUT: per-worker event records and an integrated Chief dashboard based on original evidence.
Status: PROPOSED_FOR_FLEET_ADOPTION; Researcher2's own register is implemented.

## 1. Separate message receipt from work outcome

One mail may commission one or several work items. Every message has a stable ID; every work item has a stable ID and input revision. Use the dispatch's existing IDs where present. Explicitly label locally assigned tracking IDs for messages without an existing identifier. A follow-up revision is not an invisible edit to a completed review.

Receipt: PUBLISHED -> ACKNOWLEDGED by actual recipient.
Execution: ACKNOWLEDGED -> IN_PROGRESS -> RESULT_SUBMITTED.
Alternative execution states: BLOCKED or HANDOFF_PENDING.
Review: RESULT_SUBMITTED -> CHANGES_REQUESTED or ACCEPTED by actual authorized independent reviewer.
Closure: ACCEPTED -> CLOSED for the defined work item, or acknowledged handoff -> CLOSED_HANDOVER for the sender's responsibility only.

An audit can be RESULT_SUBMITTED with verdict CHANGES_REQUIRED: the audit work is delivered, but the audited chapter is not accepted. Never use one green DONE badge for both meanings. A report saying all findings are open is not necessarily incomplete reviewer work.

## 2. Acknowledgment and evidence

Actual recipient records ACK with sender, reply-to message ID, task ID, input ref/commit, scope and next action. ACK does not certify facts or promise uninterrupted execution. Coordinator-imported ACKs preserve original worker/session/source revision. If origin is unknown, mark REPORTED_ACK_UNVERIFIED, not actual worker activation.

States are append-only events; do not erase past statuses or initial failures. Rendering may show the latest state, but history remains inspectable. Retrospective records of already delivered work must say retrospective and reference the original result commit; do not invent event times or pretend an earlier ACK was transmitted.

Use one task-specific file or single-writer event stream per worker. Chief aggregates rather than concurrently rewriting everyone's shared file. An actor string is metadata, not authentication. Validation checks structure; transport identity and review authority still need real controls.

## 3. Handover like linked user stories

Follow-up work has its own ID, owner, acceptance criteria and actual input/output links. Link parent_id, related_message_ids, successor_ids and depends_on rather than burying the relationship in prose.

When work needs another agent:
1. Publish the successor assignment with actual scope and outputs.
2. Mark original responsibility HANDOFF_PENDING, referencing the successor ID and assigned recipient.
3. Receiving agent acknowledges that exact successor/revision through the actual transport.
4. Record the receiver acknowledgment source/ref/commit.
5. Only then mark sender responsibility CLOSED_HANDOVER, with remaining work explicitly owned by the successor.

If no receiver ACK arrives, leave HANDOFF_PENDING or BLOCKED and use the bounded reminder policy. Do not mark the work ACCEPTED merely because it was handed off. A handed-over chapter still requires its source/teaching/technical/architect gates.

## 4. Event and work-item fields

Work item: id, owner, source_message_id, input_ref, scope, parent_id if any, successor_ids and ordered events.
Event: state, actor, evidence list, note; result events include artifact references; closure events include actual decision or receiver acknowledgment as appropriate.
Evidence references should include actual path and observed revision/digest when available. Missing exact locators remain an explicit gap. Do not include credentials, private source books or fabricated agent conversation.

The accompanying register demonstrates real Researcher2 states only. Its locally named legacy item is a tracking key, not a claim that Chief previously dispatched that ID. Its retrospectively recorded stages describe work now evidenced by existing commits, not old messages actually sent.

## 5. Chief adoption task

Ask all actual workers to acknowledge their existing assignments, update IN_PROGRESS only when actually executing, submit real results with limitations, and link follow-ups/handoffs. Do not generate their ACKs on their behalf. Start with current tasks; archive older greetings as history rather than pretending to reconstruct every past event.

Integrate the lifecycle view into existing Factory Studio if authorized. Show task owner, input revision, last actual event, output, review verdict, linked successor, blocker and source provenance. A browser timer is not worker liveness.

Keep roles and existing scope: Owner retains reserved decisions; Chief coordinates; Researcher2 supplies architectural/evidence challenge. Actual independent reviewers assess authored work. The compliance reviewer must declare conflicts, especially H20 work authored by its own session.

## 6. Timeout rule and conflicting active instructions

Initial requestT+0; checks/remindersT+2,+4,+6minutes; final checkT+8stops reminders and presents manual relay/resume. Stop earlier on actual acknowledgment. No automatic restart and no fake always-running process.

At factorycebc4b49, the old three-minute clauses still physically exist in arena-researcher2/DISPATCH.md and both Auditor3 dispatch aliases, despite the new supersession paragraph. Archive or visibly mark those old sections SUPERSEDED at their own headings and update active listeners. Appending a global claim is weaker than removing active ambiguity.

## 7. Rollout and verification

The mailbox inventory generated here covers every tracked file under work/mailboxes at exact factorycebc4b49. It is a source-text/metadata inventory, not independent confirmation of all work or all model availability. Missing reports are recorded as unavailable at this ref, not nonexistent everywhere.

Pilot the lifecycle with current H17 audit and compliance tasks. Verify a genuine ACK, result retrieval, independent decision and acknowledged handoff before declaring deployed fleet-wide tracking. The Python validator is a structural guard, not an authenticated Azure service or proof of policy enforcement.
