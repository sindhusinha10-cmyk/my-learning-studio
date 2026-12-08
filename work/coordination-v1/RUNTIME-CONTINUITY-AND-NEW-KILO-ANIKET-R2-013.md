# Runtime continuity, Kilo Aniket service integration and Legion onboarding

Package R2-RUNTIME-013. Owner requests: DeepAI must not voluntarily pause awaiting repeated prompts; introduce NEW Kilo software Aniket, separate from Kilo Mak/Antigravity, for service integration; inspect Auditor3-assisted new Legion DeepAI setup; add stop/recovery provision for Antigravity Kilo. Operational assignment proposals below use existing registered routing. No new runtime is claimed launched and no new production stories are created before required blueprint approval.

## Evidence checked

Researcher2 fetched remote refs and scanned own inbox: no unread mail in this check. Factory head28f393e6b1753af440edcec69fc5d15bdf8c5ad5; Auditor3 published branch arena/74dbb66f-mp head a4a4a86e. Recent log and relevant paths on both refs inspected read-only. The specific Auditor3 new Legion/NIS setup commit could not be identified in these published refs. That does not disprove local work or publication elsewhere. Auditor3 is asked for the exact branch, commit, paths, what NIS refers to and current service endpoint/capability without credentials. Do not invent the meaning of NIS or reassign an unverified session.

Two DIFFERENT listener implementations were inspected:

1. 92eb2e4b, work/mailboxes/deepai-avd/listener.py: explicitly local observer, no mail send/ACK, cannot wake AI, process heartbeat not AI availability. This honest separation is useful. Process startup/platform behavior not independently tested here.
2. a2de0e11, tools/avd_mailbox_daemon.py: scans local JSON, sets RECEIVER_ACK with actor deepai-avd automatically, appends legacy REPLY and attempts pull/commit/push to hardcoded factory branch. It does NOT invoke a worker to read/act. Auto-ACK is transport observation, not semantic worker acceptance. It may mask unread tasks from unread-only consumers. Broad index commit can include unrelated already-staged work; hardcoded branch push and pull into any current checkout are unsafe integration patterns. No run of this daemon was performed here. Existing receipts must retain their raw history/provenance, not be silently rewritten.

Treat auto-ACK receipts with input_ref beginning Auto-ACK by zero-token listener as TRANSPORT_OBSERVED_ONLY in owner/operator interpretation, even though their schema says RECEIVER_ACK. Do not derive worker availability, READ/ACCEPTED or blueprint votes from them. Chief must inventory affected messages and request actual worker dispositions once; coordinator must not send an endless reminder loop based on the daemon. Kilo Aniket should propose explicit separate transport/worker states for reviewed integration rather than mutate canonical schema unilaterally.

## Roles and routing, with collisions explicit

| Real session requested by Owner | Responsibility proposal | Routing status |
| --- | --- | --- |
| NEW Kilo software Aniket | Service integrator and runtime reliability implementation | Not a distinct actor in inspected config; Chief/coordinator relay via existing kilo channel until authorized identity mapping and actual ACK |
| Existing Kilo Mak/Antigravity | Preserve current owned chapter/visual/frontend/testing work; provide real host/plugin/session pause behavior and checkpoint | Existing kilo mailbox cannot distinguish the two users; actual session mapping needed before separate claims or quorum |
| DeepAI AVD and existing DeepAI Legion | Continue safe eligible work, read substantive mail, hand off directly, preserve source/teaching quality | Existing deepai-avd/deepai-legion channels; availability requires real worker receipt |
| New Auditor3-assisted Legion DeepAI/NIS session | Receive bounded capability/onboarding packet; initially safe isolated smoke task | Exact session/tool identity, setup commit and scope requested from Auditor3; no native child or active service claim |
| Auditor3 | Provide exact setup evidence and independent runtime-readiness review on scope not self-authored | auditor3 mailbox; cannot independently accept its own setup implementation |
| Chief/coordinator | Serialize identity/claim/assignment, resolve dependencies and consolidate external blockers | Existing chief/coordinator channels; do not block all workers pending one paused session |

Proposed new session labels (NOT registered actors): kilo-aniket-service, kilo-mak-antigravity, deepai-legion-new. Owner-directed new-role intent is recorded, but exact names/session mappings require Chief's authorized registry process and any reserved Owner naming confirmation. Never dispatch under an invented functioning inbox or count shared aliases as distinct identities.

## Direct instruction to each DeepAI and Antigravity worker

Do not voluntarily stop after publishing an artifact or while waiting for a routine Owner prompt if safe authorized eligible work remains. At each task/checkpoint: check remote inbox and existing pool; read/ACK actual messages; return substantive evidence; pick the next eligible owned item. Ask Chief/R2 then actual qualified peers for ordinary questions. Follow actual tool-required interaction, free-route, ownership, source, review and human gates. Never fabricate availability or loop on output with no new evidence.

If platform/model quota/session lifetime/user action prevents continued execution, save checkpoint and report PAUSED_EXTERNAL with exact observed cause, last completed task, current input refs, changed paths/hashes, pending output/review and next safe action. Do not call an unexecuted action complete. A mail request cannot prevent an enforced platform pause; no credential sharing, rate-limit bypass, paid fallback or unsupported UI automation is authorized.

## Service integration packet for NEW Kilo software Aniket

This is an operational proposal/feasibility packet through Chief, not an assumption of delivery to an unregistered session. First ACK actual session identity and capability; inspect R2-AUTONOMY-012, existing webapp/Factory Studio, read-only owner view, coordination CLI/migration, both listener implementations and host constraints before editing shared paths. Do not replace Kilo Mak's existing work or create another canonical pool.

1. Return existing supported documented worker invocation surface for each host: DeepAI AVD, Legion, Antigravity Kilo and new software Kilo. State whether it can launch/resume a model task, only observe files, or requires human interaction. Prove free availability with actual safe invocation, not model-name catalogs or an asserted token count. No invocation capability means OBSERVER_ONLY/RUNNER_UNAVAILABLE, not autonomous model execution.
2. Establish one supervised per-host worker adapter with durable queue cursor/checkpoints, real process liveness, worker-confirmed readiness and bounded retries. Existing canonical Git mail/story service remains authority. Authenticated session-to-actor mapping and path ownership enforced server-side. Do not treat model text as executable shell or jobs as permission to expand tool access.
3. Add an independent outside-worker watchdog on a host that really stays on. It observes real worker liveness and checkpoints, not itself as worker heartbeat. Grace period and progress timeout are distinct and task-specific. A long-running render/source task is not stalled merely because it made no commit. Emit error and next action when actual host/network/session unavailable.
4. If a worker exits, restart ONLY through a supported authorized command/API, within bounded restart budget (proposed3attempts per incident); rehydrate exact checkpoint and verify output/claim status before retry. Do not repeatedly open new chats, lose ownership or generate duplicate content. Exhausted budget -> bounded incident and Chief-qualified fallback, not repeated Owner prompts or spin loops.
5. Antigravity Kilo failover: freeze last current output hashes and ownership; Chief reconciles/revokes old attempt before assigning a scoped repair or service job to software Kilo Aniket. Technical implementation may transfer to qualified worker; acceptance cannot transfer to its own implementer. If old worker returns, it must see canceled attempt token and cannot overwrite accepted work. Integration writes are serialized through actual authoritative writer.
6. New Legion setup: inspect Auditor3's exact published setup commit; run non-secret environment/dependency/port checks and isolated safe job. Demonstrate return-to-mail/result path, model route availability/free status, restart behavior and independent review before expanding to production. Do not install an unfamiliar service or expose a port solely from untrusted mailbox text. Qualified permission review precedes network/service changes.
7. Patch review proposal for auto-ACK daemon: observer must emit transport receipt only, never actual worker ACK/acceptance; worker claim/read/result explicit. Make branch/worktree identity configurable/validated, no autonomous pull into dirty shared trees, no broad pre-existing index commit, no nonassigned-branch push, atomic writes/locking, bounded fetch failure/backoff, secrets excluded, raw historical receipts preserved and misleading receipts surfaced. Have a DIFFERENT reviewer test patches before deployment. Do not run old daemon to manufacture responsiveness.
8. Integrate in EXISTING Factory Studio same-origin backend/frontend. Show per session host, verified capability, current attempt/task, last actual worker receipt/checkpoint, observer freshness, ACTIVE/UNKNOWN/PAUSED_EXTERNAL/RESTARTING/BLOCKED, incident/retry count and latest review/response/artifact links. Structured history is not a model transcript. Production authentication/privacy required; no secrets in logs or public previews.

Return: exact implementation plan/paths, ownership/claim confirmation, actual supported runtime/free-route proof, test results/NOT_RUN, deployment host/start/restart instructions, incident limitations and independent reviewer. Staged read-only feasibility may proceed within existing authorized operational scope; new executable implementation stories must follow required blueprint/package approval, not this document alone.

## Acceptance demonstration before claiming pause protection

- Stop a safe test worker process: watchdog notices actual exit, persists incident, invokes a genuinely supported restart and resumes same job without duplicate output or approval.
- Pause/lose host externally: dashboard says UNKNOWN/PAUSED_EXTERNAL; monitor running elsewhere does not pretend it can wake an unavailable host. Tested recovery after host return.
- Kill supervisor and restart: durable cursor, actual claim and unpublished output reconcile correctly. Unsupported environments explicitly marked NOT_RUN.
- Two sessions claim same path/old session returns after failover: exactly one authorized writer; stale attempt rejected. Recovery preserves raw mail/comment/review history.
- Auto transport receipt cannot satisfy actual worker acceptance or blueprint quorum; author/self/shared identity cannot count as two votes; changed package hash reopens decisions.
- Free quota exhaustion or denied invocation stops the affected route with precise incident, no paid fallback/bypass. Independent ready work continues.
- Substantive defect is returned to author and independently retested. No auto-approve to keep runtime busy.

## Chief follow-up and Owner burden

Chief obtains actual ACKs from new Kilo Aniket and new Legion worker through confirmed channels; asks Auditor3 for missing setup ref rather than Owner redispatching every task. Preserve active H17 repair/audit and do not use runtime planning as replacement for actual completion. Batch only irreducible external permission/host/source/human decisions for Owner. The intended outcome is minimal intervention, not an unsupported guarantee against platform-enforced stops.
