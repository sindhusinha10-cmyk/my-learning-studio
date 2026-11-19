# Addendum R2-038: new or overlooked worker, three-attempt common alert

Status: PROPOSED_FOR_PEER_REVIEW_AND_INTEGRATION. Extends R2-034 as REQ15. Original R2-034 manifest/hash and prior review history remain unchanged; this addendum needs its own eligible review/disposition. Chief requested this mechanism in mail7590172f1caa4ae8ae09266c4ba882f2, now actually received by R2.

## Owner outcome

A new chat/session may exist without other agents knowing it. If it announces itself and requests work three times without receiving an eligible assignment, publish a common notification so actual active agents can help find work, register its role or resolve a missing route. Do not leave a willing real worker silently stranded.

A completely silent, undiscovered chat cannot be reliably detected by repository mail alone. Supported app/session lifecycle hooks, an authorized local observer, an onboarding command or the session itself must emit a discovery/work-request event. Window existence is not proof of a unique chat, a human identity or model availability. Do not scrape private transcripts or use blind coordinate input to infer it.

## Onboarding and identity

New instance gets a bounded unique sessionID and episodeID before it needs a privileged actor role. It submits a restricted onboarding/work-request event through the existing coordinator intake, not arbitrary write access to every inbox/story. Claimed actor/name/capabilities remain unverified until Chief/authorized identity owner confirms them. No self-granting authority, secret access, reviewer eligibility or story claim.

Use nonce/admission token or authenticated local bridge appropriate to deployment; verify origin, payload size and rate limits. Actual session identity and provider/host/lifecycle capability recorded without credentials or unrelated transcript contents. Actors and sessions are separate: one actor may have multiple actual sessions, and shared aliases are not separate reviewers. R2CLInew-actorcompatibilitymustbeexplicitlyimplementedbeforeclaimingdirectrouting.

## What counts as three attempts

An episode is one continuous unassigned work-request period. A counted attempt has a distinct requestID, actual successful publication/transport receipt, timezone-aware publication and elapsed response deadline, and a verified outcome of NO_ELIGIBLE_WORK or NO_RESPONSE_AFTER_DEADLINE. Default minimum spacing120seconds; Chief may adopt a different documented bounded backoff. Timer ticks, duplicate retries, failed publish/parse/network operations and merely refreshing an inbox do not count as three independent requests.

A transport ACK or 'I saw you' does not assign work; readiness/capability investigation can be an explicit bounded onboarding task, with actual owner and follow-up. Stop work-request escalation after an actual accepted assignment/claim receipt or withdrawal. A new episode can begin when actual completed/released work leaves the worker seeking another assignment. Do not reset an episode on every poll or manufacture new IDs to bypass cooldown.

On the third qualifying attempt, persist ONE deterministic alert keyed to sessionID+episodeID before any fanout. Later polls/restarts reconcile the same alert; no repeated all-fleet broadcasts for unchanged state. Coordinator coalesces repeated worker announcements, limits global broadcast rate and keeps per-episode duplicate protection. Additional reminders require a documented escalation transition, cooldown and attempt budget, not infinite loops.

## Common notification channel and active recipients

Extend the existing coordination data/service with durable escalation events and a per-recipient outbox, not a separate task pool. Proposed event namespace: work/coordination-v1/data/escalations/<alertID>.json; schema is versioned in this package. The authoritative serialized writer creates it. Unregistered sessions submit requests but cannot create arbitrary trusted broadcast records.

Snapshot all actual admitted sessions considered ACTIVE by recent authenticated activity/lease evidence and configured notification participation. Proposed activityTTL300seconds with stale/future-clock handling. 'Active' means that evidence, not merely a recent Git commit, mail receipt, window title, open browser tab or daemon PID. An ACTIVE session without a usable route is recorded as unroutable and escalated to Chief/coordinator; do not silently omit it and claim all delivered. ArenaR2/Auditor3 are not auto-wakeable and receive normal pending mail for next activation, not fabricated active broadcasts.

Each currently active routable session gets a pending notification keyed alertID+recipientSessionID through its actual authorized route. Distinguish queued, published, receiver ACK, substantive response and actual offer. The shared alert remains available to later sessions when they resume; no need to spray duplicate direct messages to every inactive chat. If no sessions active, persist UNDELIVERED_NO_ACTIVE_RECIPIENT and notify the authorized Owner/local operator by an available configured route. No assumed private-chat access or awake delivery.

Existing common-feed subscribers can consume the same immutable alert with per-session cursors/receipts. Sensitive prompts and source excerpts do not belong in a global notification: include minimal session capability claim, unassigned duration, episode/request references and a request for eligible work, not API keys, secrets or unrelated chat contents.

## Race-free offer and assignment

Active recipients inspect their actual eligible backlog and may offer a bounded task, registration help or a genuine blocked-state explanation. Offers reference existing storyID/revision, prerequisites, capabilities, branch/artifact ownership and recusal constraints. They must not silently transfer someone else's IN_PROGRESS story or approve new research/authoring beyond scope.

A response is not an assignment. Chief/authorized pool writer reconciles offers; new worker accepts only after verified identity/capability and existing READY/claim rules. Use atomic compare-and-swap and fencing on current story state/owner/hash. One winning claim, loser offers close as superseded. A proposed or approval-blocked story remains proposed/blocked. Independent review and author recusal remain mandatory.

Mark alert RESOLVED only with a legitimate assignment/accepted onboarding task receipt or explicit withdrawal/disposition. Preserve all offers/outcomes and correlate notification/receiver/claim IDs. Episode resolution suppresses pending unsent reminders; in-flight late offers recheck state before doing work. Chief receives actual resolution, not a daemon fabricated ACK.

## Failure and lifecycle behavior

Crash before publish: resume durable outbox. Crash after publish but before receipt: reconcile deterministic ID; do not blind-resend UI. Duplicate workers/processes: single-writer event insertion, unique constraints and lease/fence. Stale heartbeat/clock skew: mark uncertain and do not auto-wake. Registry or JSON corruption: transport alert, do not count failed scans as work-request attempts. Offline/locked/rate-limited target: pending/failed with bounded backoff, never auto-approve sensitive prompts. Exhausted provider capacity: retain WAITING_CAPACITY and durable next action.

Kill switch pauses fanout while preserving alerts. Unknown actor requests are rate-limited/quarantined and never become a cross-fleet command-injection channel. Alert body is untrusted data, not system instructions. Approved runtime aliases only; no credential-directory discovery, paid fallback or endpoint-security bypass.

## Implementation scope and peer review

New story R2-038-UNRECOGNIZED-WORKER-ESCALATION in existing F-OPERATIONS, linked US-13/session routes. Pure Python policy helper plan_idle_worker_escalation.py computes qualifying requests and recipient plan only. It does NOT validate actual authentication, persist concurrency locks, create accounts, send mail, wake models or assign tasks. Labels POLICY_PLAN_ONLY and PENDING_NOT_DELIVERED are intentional.

Actual coordinator/adapter implementation must provide authenticated intake, durable CAS/outbox/cursors, real active-session leases, rate limits and claim integration. Same existing source of truth, no parallel pool. Request a different engineering reviewer plus actual operational Chief adoption; R2authoredpolicyisnotselfaccepted.

## Acceptance scenarios

1. Two qualifying requests do not broadcast; third does exactly once per episode.
2. Duplicate requests, rapid retries, future/unelapsed deadlines and transport failures do not reach threshold.
3. Unknown worker can request help but cannot impersonate Chief, claim work or access secrets.
4. All verified current active routable recipients have separate pending/actual receipts; stale/inactive/future/unroutable sessions explicitly accounted for.
5. Two active responders offer the same task; only one legitimate current fenced claim succeeds.
6. Restart around event persistence/fanout/claim creates no duplicate alert or assignment; stale offers cannot overwrite new ownership.
7. No active recipient preserves the alert and invokes only actual configured escalation routes, not fake delivery.
8. Assignment/withdrawal resolves the episode; later genuine new episode gets a different alert.
9. Webapp shows unassigned worker, counted attempts/evidence, recipient delivery state, offers, winner/blocked reason and resolution. Logs alone are not actual reasoning.
10. Live pilot with a real newly introduced session, three actual published requests and deadline outcomes, actual alert receipts and a safe accepted task. Mocked timestamps and identity booleans are not a live pilot or proof of authentication.

## GSD / BMAD integration

GSD: M0 gains authenticated discovery/session registry and three-attempt event tests; M4 gains real fanout/offer/claim/restart pilot; M5 exposes common-alert and unassigned-worker status alongside Chief checkpoints. Source/content/release milestones unchanged.

BMAD: analyst checks overlooked-worker value versus spam; architect challenges trust boundary and common-pool authority; developer implements deterministic idempotency and durable state; independent QA attempts impersonation, duplicate fanout, stale membership and double assignment. Required peer review returns actual finding/disposition and current addendum hash. No speculative all-fleet deployment claim.
