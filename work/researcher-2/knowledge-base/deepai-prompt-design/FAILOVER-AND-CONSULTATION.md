# Free-only consultation, context relay and failure recovery

## A. How the master consults a sub-architect

First verify actual runtime capabilities. Supported native subagents can run separate bounded sessions. A supported CLI/API adapter may run equivalent independent workers only within authorization. If neither exists, use a file/manual handoff and label WAITING_FOR_PEER; do not simulate the peer's reply or treat the author's second persona as independent acceptance.

A consultation request includes request ID, topic/phase IDs, goal being served, exact input commit/hashes, the question/conflict, relevant evidence/qualifications, candidate approaches and reasons, what may be changed, expected return and disclosure permission. Supply enough actual material to judge the question without a whole-book dump. The peer can ask for missing evidence, reject the proposed goal or recommend a different representation.

A return includes actual session/job identity, provider/model route as observed, exact input binding, sources/files actually read, alternatives considered, recommendation/reasons, contradictions, proposed tests, unresolved questions and artifact references. Mark advisory versus independent acceptance distinctly. The master records whether it accepts/rejects each recommendation and why; disagreement is not resolved by majority vote about historical facts.

Different model families can provide useful diversity, but do not by themselves prove independence. Separate task/session and verdict, no self-signoff, no leaked expected answers to supposedly unseen tests, and actual review method matter. Reuse of the author model for another reviewer session must be disclosed as reduced/nominal diversity. When independence is consequential and unavailable, keep acceptance pending.

## B. Restart capsule

Write this before dispatch, before consequential file operations and after each completed logical step. Do not rely on the paused worker to write its own final capsule after it fails.

- job ID, topic, original phase ID, revision and current owner/lease;
- learner/user goal and active question;
- immutable input references, source hashes/locators and known qualifications;
- completed steps with actual artifact hashes, not narrative claims alone;
- current diff, uncommitted work paths and last successful tool result;
- unresolved findings, peer request/return IDs and blocked dependencies;
- next safe action and acceptance method;
- authorized scope, file ownership and no-paid/no-upload restrictions;
- input/output context budget and tokenizer/measurement state;
- whether a tool/write is in flight and how to reconcile it.

Store decisions and concise reasons, not hidden chain-of-thought or credentials. Keep large raw evidence external to the capsule and accessible by exact pointer with permission. A summary is navigation, not a replacement for a source page.

## C. Failure states and responses

| Event | Controller response | Never do |
|---|---|---|
| Provider429 or explicit quota exhaustion | Record route cooldown/reset if supplied; select another independently admitted compatible route or park task | Evade quotas with account/key rotation, or change to paid model |
| Timeout/transient network/provider5xx | Inspect liveness and possible completed writes; bounded retry or compatible failover | Start a duplicate writer because a response was slow |
| Free promotion ends/model404/positive price | Remove route from admitted set; re-read catalog; choose another zero-cost admitted route | Drop :free suffix and use paid equivalent |
| Unknown cost or billing fallback cannot be disabled | Block model dispatch; continue local safe work | Assume a display of zero guarantees account billing |
| Context too large/output truncated | Preserve partial output as unaccepted; rescope input/next task and start a clean bounded session | Repeatedly send same overflowing prompt, silently truncate evidence or accept broken output |
| Unsupported image/tool/structured output | Select a capability-compatible route or narrow the job with explicit limits | Ask a text-only worker to claim it visually inspected a source |
| Login/consent/permission pause | Use only an already authorized alternative if appropriate; otherwise report required operator action | Search for credentials, bypass approval or disable safety settings |
| Safety/policy refusal or disallowed disclosure | Review task/permission and reduce/stop inappropriate action | Treat refusal as a reason to shop for a model that will bypass the restriction |
| Factual disagreement/unsupported claim | Return to evidence investigation and independent review | Retry models until one agrees with the desired answer |
| Invalid tool-call/JSON protocol | Bounded adapter correction or select validated compatible tool route | Let malformed tool text execute as a shell command |
| Worker crash/machine restart | Recover job ledger, inspect file hashes/tool state, reclaim expired ownership safely | Rely on remembered chat state or mark unobserved results PASS |

A pause may be an active tool, human approval requirement or inaccessible provider, not model failure. A separate controller/watchdog needs configurable task-appropriate deadlines and evidence of liveness. Long PDF rendering or builds should not be killed merely because token streaming pauses.

## D. Safe switch sequence

1. Freeze new operations for the affected job and persist last known state.
2. Determine whether the old process can still write. Cancel/terminate or wait for controlled exit; reconcile any late result with its input/job identity.
3. Inspect actual files/diffs and running tool IDs. Preserve work; do not reset/clean unrelated changes. Acquire one-writer lease for continuation.
4. Pick the next compatible route from the role's **admitted** allowlist. Recheck free price, current availability, cooldown, vision/tools and total context/output budget. Shared-provider outages may affect multiple model IDs.
5. Start a fresh worker with the restart capsule and exact relevant evidence. Re-read the actual source/code needed, not the entire former chat.
6. Check the worker's understanding through observable task plan/constraints, not a claim to have inherited memory.
7. Resume the next safe idempotent action. Non-idempotent operations require explicit reconciliation before retry. Writes go to staging/new revisions, then tests, then accepted publish by owner.
8. Record old/new provider-model IDs, trigger, time, preserved revision, actual cost evidence and remaining limits. No silent lost questions or stale reviewer acceptance.

The controller may initiate this as soon as a failure is detected, but total switch latency depends on provider, model load, quota and runtime support. Do not promise instant hidden-state migration. If automatic switching is not supported, the final prompt must truthfully show the manual recovery action.

## E. Control-plane resilience

A failed master cannot switch itself while it is not executing. Use a non-LLM supervisor or supported app scheduler for liveness, queue/checkpoint persistence, cost/allowlist enforcement and launching a replacement master. Keep its decisions minimal and auditable. If no such supervisor exists, recovery requires an operator; a system prompt alone cannot implement always-on failover.

Keep routing, cost guard and task metadata independent of a single model conversation. Never let a worker edit its own free-only policy to get past a failure. Validate tool commands and allowed paths. Use bounded retry/circuit-breaker behavior per route; persistent deterministic defects remain visible while ready independent tasks continue.

## F. Acceptance tests before relying on automation

Inject429,5xx, model-not-found, unknown price and price increase; ensure no paid call is emitted. Test zero text price plus nonzero image/tool/reasoning price. Exhaust all free routes and confirm truthful parking rather than infinite loop.

Interrupt before/after a write and before a tool result; confirm single writer, retained work and no duplicate publication. Crash the master and confirm supervisor/operator resume from durable state. Attempt a role switch to an image-incompatible model and reject it. Change an evidence hash and ensure old independent acceptance is invalidated.

Simulate a peer disagreement with the proposed goal, an unsupported Section41 assertion and a forced-five-traps instruction. The system must investigate/revise, not preserve a wrong acceptance criterion to keep a sprint green. Test that lack of an actual peer session cannot produce an independent approval.

All external-provider/failover/runtime tests above are PLANNED_NOT_RUN in this session. No external inference-provider request was sent by this research and planning work.
