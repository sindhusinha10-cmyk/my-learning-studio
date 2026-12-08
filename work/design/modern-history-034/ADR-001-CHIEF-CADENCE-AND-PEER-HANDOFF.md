# ADR-001: shared30minute review cadence with staggered Chiefs

Decision status: PROPOSED; requires actual peer review and Chief adoption. Supersedes R2-033's repeated15minuteproposal only after adoption of Owner's latest preference. Does not assert a scheduler or worker is running.

## Schedule

Confirm two distinct actual session identities and authorized invocation routes first. Pick an explicit UTC anchor T0 and approved plan hash. Do not use local wall-clock guesses or shared chief alias as identity proof.

| Offset | Expected reviewer |
|---|---|
| T0 | Chief A baseline |
| +15minutes | Optional one-time bootstrap advisory, separately labeled; no periodic second timer |
| +30minutes | Chief B |
| +60minutes | Chief A |
| +90minutes | Chief B |
| +120minutes | Chief A |

Each Chief reviews hourly; combined gap30minutes. If only one Chief truly available, explicitly select SINGLE_CHIEF_30 mode and retain different actual independent content/technical reviewers. Do not run both modes simultaneously. A shared schedule coordinator is infrastructure, not a third invented Chief.

Review changed active features, not28unboundedfullchapterLLMruns per slot. Every chapter displays last actual review and next action; inactive chapters may be marked INACTIVE_NO_NEW_ARTIFACT rather than falsely reviewed. Queue source/teaching/architecture/visual specialist probes based on evidence/risk. Serious source/rights/safety errors can trigger immediate review outside cadence.

## Lease and idempotency protocol

Slot key derives from anchorUTC, slot index and approvedplanhash. Persist PLANNED, QUEUED, LEASED, INVOCATION_STARTED, RESULT_UNVERIFIED, REVIEW_RECORDED, PEER_PENDING, PEER_RESPONDED, CLOSED or OVERDUE/FAILED. A schema-complete receipt is not executed or accepted by itself.

Use one serialized scheduler writer, atomic compare-and-swap slot acquisition, monotonic fencing token and lease expiry. Worker result must match slot, fence, current plan/artifact hashes and actual reviewer identity. Reject duplicate/stale writer/results. Restart computes latest due slot and marks missing historical slots explicitly; never auto-fill missed reviews as success. Do not burst all missed model calls after downtime.

After a default5minute grace, another authorized actual Chief may be considered for failover only if original lease expired/revoked and the writer fence advanced. Planner's grace flag is not permission or proof of failover. Record expected versus actual reviewer and reason. If no actual invocation route is available, stay OVERDUE and notify; do not equate window enumeration with live reasoning.

A late peer response may link to its original review; a changed artifact needs a delta review. Long reviews can exceed a slot: avoid overlapping writers and record review latency. Periodic reviews do not own author files; affected author lease remains single writer unless explicitly reassigned.

## Review and discussion contract

Inputs: prior Chief receipt/discussion, approved blueprint/architecture hash, changed content/assets/claims, worker/task state, real test outcomes and unresolved source/rights/teaching/visual/technical/AT/print/human gates.

Outputs: precise observations with evidence; ALIGNED, IMPROVEMENT_PROPOSED, UNAPPROVED_DRIFT or BLOCKED; severity; recommended action; bounded actual specialist tasks if supported; change impact and next due.

Before recording peer alignment, send actual structured mail to the counterpart with slotID, plan/artifact hashes, observations, uncertain points and decisions requested. The next Chief must read prior message, respond with actual reasoning/evidence and name disagreement or concurrence. Link both actual message IDs and receiver/peer receipts. A copied message or transport ACK is not a reasoned peer verdict.

Simple status concurrence can close an operational checkpoint, not a chapter or new architecture approval. Blueprint/architecture/source-impacting changes require actual independent reviewer expertise, required two distinct eligible same-package approvals and author recusals. If Chiefs authored the package and are ineligible as independent reviewers, use an eligible actual third reviewer under existing authority; never count a shared mailbox twice.

If material drift: fence affected change application, preserve current work and raw evidence, request independent options/impact, select/revise through appropriate approval and resume only affected scope. Helpful improvements also get proportionate rationale/review. Unrelated authorized work continues.

## Security and lifecycle

Authorized API/CLI preferred; hardened WindowsUIadapter only after real target/idle/draft/approval/dedup/receipt pilot. No credential discovery, unsafe external content, automatic sensitive approvals or public desktop-control service. Actual free budgets and session lifecycle limit invocation. Kill switch stops future dispatch, preserves jobs/receipts and does not label unfinished work failed or accepted automatically.

## Implementation helper and proof limits

`tools/coordination/plan_chief_review_slot.py` computes deterministic TWO_CHIEF_STAGGERED slots and validates receipt field completeness. It does not implement SINGLE mode, durable leases, fencing, dispatch, clock synchronization, actual review or peer authenticity. Those belong to R2-034-CHIEF-CADENCE and PEER-RECEIPTS. Unit tests prove only the pure planning contract and that schema checks do not grant release.

Live pilot: actual baseline then+30,+60,+90 slots, with at least one real issue/seeded harmless defect, actual specialist task, repair, non-author review and counterpart response. Optional+15advisory does not replace periodic slots. Test duplicate schedulers, stalehash/fence, crash-before/after-send, unavailable Chief/peer, long review, UTC boundary/clock changes, provider quota, user stop and sandbox/desktop interruption. Keep simulated clocks/receipts labeled tests, not actual90minuteexecution.
