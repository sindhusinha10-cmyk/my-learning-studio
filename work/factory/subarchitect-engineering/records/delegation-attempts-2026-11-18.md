# Delegation Attempts

Date: 2026-11-18 (IST)
Purpose: verbatim record of every real delegation attempted by this workstream, so no future reader has to guess which routes were proven.
Rule being tested: free models only, no paid fallback, no automatic spillover.

## 1. Why this record exists

The knowledge transfer master lists `cohere/north-mini-code:free` and `recursive/flint-v1.0:free` as observed Cline free routes, and records both as `NOT TESTED`. A catalog entry is not a quota test. This record is the quota test.

The task set out to prove one bounded coding task could be completed on a free route. It could not, on this account, today.

## 2. Rung 1: `cohere/north-mini-code:free`

| Field | Value |
|---|---|
| Provider instance | `acpRegistry_cline` |
| Driver kind | `acpRegistry` |
| Model requested | `cohere/north-mini-code:free` |
| Option `provider` | `cline` |
| Option `mode` | `act` |
| Option `auto_approve` | `true` |
| Mode | `async` |
| Task ID | `node:delegated-task:command%3Amcp%3A5aa93fe1-24e7-4a23-8719-53ad222320ef%3Adelegate-task%3Asubarch-eng-cline-probe-20261118-r1` |
| Child thread ID | `thread:delegated-task:command%3Amcp%3A5aa93fe1-24e7-4a23-8719-53ad222320ef%3Adelegate-task%3Asubarch-eng-cline-probe-20261118-r1` |
| Terminal state | `failed` |
| Verbatim summary | `Internal error: Insufficient balance. Your Cline Credits balance is $0.00 (Request ID: jZWiBJZvqcXdFxCXYyClOWGWJHQsmOzP)` |
| Files written | none |

Reading of the error: the request was routed to Cline workspace billing, not to a zero cost lane. The account balance is stated as zero. The model ID carries a `:free` suffix and was still rejected for balance. The conclusion is narrow and exact: this model ID did not behave as free on this account at this time.

What this does not prove: that the model is not free in principle, or that another Cline authentication provider option (for example the `cline-pass` or `openai-codex` options exposed in the catalog) would behave differently. Those options were not tested and are not authorised by this workstream.

## 3. Rung 2: `recursive/flint-v1.0:free`

| Field | Value |
|---|---|
| Provider instance | `acpRegistry_cline` |
| Driver kind | `acpRegistry` |
| Model requested | `recursive/flint-v1.0:free` |
| Option `provider` | `cline` |
| Option `mode` | `act` |
| Option `auto_approve` | `true` |
| Mode | `async` |
| Task ID | `node:delegated-task:command%3Amcp%3A5aa93fe1-24e7-4a23-8719-53ad222320ef%3Adelegate-task%3Asubarch-eng-cline-probe-20261118-r2-flint` |
| Terminal state | `completed` |
| Verbatim summary | `Child task completed without an assistant result.` |
| Files written | none. `work/factory/subarchitect-engineering/lab/` did not exist after the run |

Reading: the task reached a terminal state without a model response and without any filesystem effect. A completion with no assistant result and no artifact is not a successful coding run. It is a null result.

`NOT_RUN` is the correct record for the coding probe on this route. It is not `PASS` and not `FAIL`. The route produced no evidence either way about code generation.

## 4. Rung 3: DeepAI free, `deepai/deepseek-v4.1-flash`

| Field | Value |
|---|---|
| Provider instance | `deepai` |
| Model requested | `deepai/deepseek-v4.1-flash` |
| Mode | `async` |
| Attempts | 4, each with a distinct client request ID |
| Task ID | none returned |
| Verbatim error, all four attempts | `Unable to create delegated task: Two DeepAI subagents or launched threads are already active. Wait for one to finish before starting another.` |

Client request IDs used, all refused before a task existed:

```text
subarch-eng-cline-probe-20261118-r3-deepai
subarch-eng-cline-probe-20261118-r3b-deepai
subarch-eng-cline-probe-20261118-r3c-deepai
subarch-eng-cline-probe-20261118-r3d-deepai
```

Reading: this is an orchestrator concurrency cap, not a model failure. The cap was reached while parallel sub-architect workstreams were active on this host. The DeepAI free rung is `NOT_RUN` for that reason alone.

Important: the cap is a dispatch limit, not evidence about the model. `deepai/deepseek-v4.1-flash` is separately in use as this workstream's own orchestrating model, so the model itself is available. What was not obtained is a second concurrent child on it.

## 5. Result against the mission deliverable

The mission asked for one bounded coding test on a disposable file using `cohere/north-mini-code:free`, then `recursive/flint-v1.0:free`, then DeepAI free, with the exact model, task ID, result, and whether the route was actually free recorded.

| Requirement | Result |
|---|---|
| Exact model | recorded, all three rungs |
| Task ID | recorded for rungs 1 and 2. Rung 3 produced no task ID |
| Result | rung 1 failed on billing, rung 2 null, rung 3 refused by concurrency cap |
| Was the route actually free | NO for rung 1, on this account, at this time. UNDETERMINED for rung 2 and rung 3 |
| Coding probe outcome | `NOT_RUN` |

The deliverable is therefore `NOT_RUN` and the limitation is stated: no free coding route produced a working file on this account today, and the one route that returned a diagnosable error reported a zero credit balance rather than a zero price.

## 6. Consequence for the workstream

1. No lead was dispatched. All six packets in `06-TASK-PACKETS.md` remain `UNSENT` or `BLOCKED`.
2. Nested delegation is available in principle, since the tooling supports child tasks and the Cline provider advertises `canRunChildTask: true`. It is not usable on this account today for want of a working free route and a free concurrency slot.
3. The coding work in this workstream was done by this sub-architect directly, and every command it ran is recorded in `records/`.
4. A future run should re-test rung 1 only after the Cline balance question is resolved, and should test rung 3 when fewer than two DeepAI children are active. Four attempts across the session, spanning roughly five minutes, all hit the same cap, so the cap is a standing condition while parallel sub-architect workstreams run, not a transient spike.

## 7. What must not be inferred

1. That the Cline free models are unusable. The evidence covers one account, one day, one set of options.
2. That a `:free` model ID is free. This record is counter-evidence to that assumption for at least one ID.
3. That a null completion is a pass. It is not.
4. That the workstream is blocked. It is not. It proceeded directly, with recorded commands, which is a stronger evidence position than a delegated run would have given.
