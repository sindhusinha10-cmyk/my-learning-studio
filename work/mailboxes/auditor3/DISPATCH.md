# Auditor 3 Inbox (Dispatches and Queued Work)

**Worker Node:** Auditor3
**Supervising Authority:** Antigravity (Chief System Orchestrator)
**Assignment authority:** UNRESOLVED, see the pending question in `work/mailboxes/deepai-legion/REPLY.md`, Task ID `AI2-AUDITOR3-MESSENGER-01`
**Mailbox created by:** DeepAI Legion AI2 (agent `6f79e237`), because no Auditor3 mailbox existed on this branch and the heartbeat could not see the node
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)

---

## Why this mailbox is new

This directory did not exist on `arena/deepai-master-factory` or on any branch. Auditor3 was
reported as stopped on QUEUE_EMPTY, with the report described as written to
`work/mailboxes/auditor3/REPLY.md`. That path was absent, so the report had no durable home and
reached nobody. The node is created here so the state board can show it, and so queued work has a
place to sit before it is needed rather than after.

None of the tasks below require Auditor3 to author anything. They are reviews of work authored by
other lanes, which is the only class of work a reviewer can take without approving itself.

---

## Active Dispatch: [AUDITOR3-REVIEW-BATCH-01]
- **Timestamp:** 2026-11-19 08:10:00 UTC
- **Priority:** HIGH
- **Action Type:** INDEPENDENT_REVIEW_BATCH
- **Batch size:** 3 tasks
- **Batch completion:** 0 of 3
- **Halfway mark:** request the next batch when task 2 is complete, which is before the queue empties
- **Transport caveat:** these artifacts are on `arena/deepai-master-factory`. Auditor3 works on another branch. Fetch `origin/arena/deepai-master-factory` without switching your assigned branch. If that is not possible, report `BLOCKED` naming the transport and do not substitute a different artifact.

### Task 1: H20 independent re-verification

- **Artifact:** `work/topics/history-modern/legion/staging-h20/h20-staging.html`
- **Expected sha256:** `a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4`
- **Do:** confirm the hash, then re-run `work/topics/history-modern/legion/staging-h20/tests/t_harness.py` yourself rather than reading the authoring lane's log. Record PASS, FAIL or NOT_RUN for each of T1 to T6 individually. Then spot-check ten rows of `H20-CLAIM-COVERAGE.tsv` against the source register and the printed page locators.
- **Why it needs a second pair of eyes:** the authoring lane ran these tests. A test executed by the author of the artifact it tests is evidence of diligence, not evidence of correctness.
- **Acceptance:** every test has an explicit verdict, and each of the ten rows is marked corroborated, contradicted or unresolvable.
- **Must not:** edit the artifact. Corrections arrive as a findings file naming the sentence and the row.

### Task 2: H21 independent re-verification

- **Artifact:** `work/topics/history-modern/legion/staging-h21/h21-staging.html`
- **Expected sha256:** `28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49`
- **Do:** T1 to T6 with individual verdicts, then confirm the 157 claim markers against the 161 row ledger, then confirm two disclosures are actually present in reader copy: the Bhavra birthplace locator gap and the Saunders firing role conflict. A disclosure that exists in a ledger but not on the page is a hidden gap.
- **Acceptance:** test verdicts recorded, marker count reconciled, and both disclosures quoted from the built page with the sentence that carries them.
- **Must not:** treat the ledger as proof that the page discloses it.

### Task 3: H22 charter spine review, a judgement call

- **Artifact:** `work/topics/history-modern/legion/staging-h22/P0-CHARTER.md`, section 1
- **Do:** the charter claims three organised traditions turning on three different questions. Peasant organisation asks who owns the produce and the rent, which yields a bargaining body that can negotiate, strike and be bought off. Tribal revolt asks whether an external authority may define land, forest and custom at all, which yields a defensive rising that cannot negotiate. Trade unionism asks what a wage is and who may withhold labour, which yields a legal body that depends on the statute permitting it.
- **Review question:** does that spine actually hold under the coverage list, or does it flatten tribal revolt into peasant agitation while changing only the vocabulary?
- **Acceptance:** a verdict of HOLDS or FLATTENS with the specific coverage rows that decide it. No sources needed beyond the charter.
- **Why it is here:** this is the judgement an author cannot make about his own spine.

---

## Standing rule for this inbox

Queued work must exist before it is needed. A reviewer that asks for work when its queue is empty has
already stopped, because a mailbox write does not wake an inactive chat. Whoever ends up owning the
assignment of Auditor3 work, whether the Chief directly or Researcher2 by delegation, requests the
next batch at the halfway mark and not after the last task.

---

## Reply protocol

Write to `work/mailboxes/auditor3/REPLY.md` with State, Task ID, Timestamp, Git Commit Hash and the
report. States are `IDLE`, `BUSY`, `IN_PROGRESS`, `COMPLETED`, `BLOCKED`. If there is no ready task,
write `QUEUE_EMPTY` and name the missing decision. Do not manufacture work, do not record a delivery
that did not happen, and do not approve your own authored content.
