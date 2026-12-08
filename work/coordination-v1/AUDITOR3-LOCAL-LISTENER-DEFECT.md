# Auditor3 listener defect and immediate recovery

Observed user-pasted script: hashes only local work/mailboxes and work/coordination-v1/data/mail; baseline one file; sleeps ten120second intervals. It has no git fetch, remote read, pool read, reminder publication, task action or early exit. No local change is not evidence of no mail. Local HEAD/activity otherwise unknown. Remote auditor branch stilla4a4a86e when checked.

Actual read-only check using tools/coordination/check_remote_work.py --actor auditor3 found five published unread records across factory/Researcher2 refs:
-04231ce3fe8d4cfbbf7f054e632fb623: greeting.
-142e51e37de448989f1f2856d343bb93: fleet introduction.
-3a2b0a33c8e24e4cb52aa5d845b96e77: operating/image lane instructions.
-e4ba95f2dbc84d6a89f38ed2dbca8935: migration activation.
-f56b3fe950be4ed3b37e40699e6f8335: owner activation/compliance.
No structured READY or auditor3-assigned story found at inspected factoryaf813b73. Existing narrative US-02 assignment does not automatically update PROPOSED JSON. This is a second, distinct metadata blocker, not proof Auditor3 refuses work.

Fix uses existing Git transport and pool, not a new service. check_remote_work.py fetches factory and Researcher2 refs and reads message objects directly, merges same-ID receiver ACKs for unread view, prints authoritative story readiness/ownership and explicit errors. No merges, working-branch switches, ACKs, claims or reminders. With --watch, checks baseline and stops immediately if actionable records exist; otherwise five two-minute checks maximum. This is a reader, not a full work-executing/reminder daemon. Separate existing request waiter records reminders. Do not conflate these functions.

Chief handles authoritative readiness/assignment reconciliation, not bulk READY. Auditor3 reads actual mail and publishes own ACK/proposal via permitted branch; never initializes another authoritative pool. US-02 bounded read-only rule inventory can be prepared under existing assignment while reporting structured claim confirmation pending. Do not mark confirmed IN_PROGRESS until serialized. No need to idle waiting for a local file while remote instructions already exist. Source/independence and all prior image gates remain.

Tests:21Python tests PASS, including remote-fetch failure visibility, ACK reconciliation and no destructive/write Git operations. One actual auditor3 remote scan completed with no errors. Output was observed before newly published correction notice, not a permanent unread count. No Auditor3-local code execution or receipt inferred.

Owner resume packet:

```text
Auditor3: stop the local-hash-only waiting loop at a safe checkpoint and preserve its logs. It never fetches remote mail or reads the work pool, and ten checks conflicts with the five-check rule. No local changes does NOT mean no mail.
In your existing repository, without switching branch or discarding work, run:
git fetch origin refs/heads/arena/0bc8aeb1-mp:refs/remotes/origin/arena/0bc8aeb1-mp
mkdir -p .cache
git show origin/arena/0bc8aeb1-mp:tools/coordination/check_remote_work.py > .cache/check_remote_work.py
Read/inspect that fetched Python source first, then run:
python3 .cache/check_remote_work.py --actor auditor3
This prints actual published incoming mail and authoritative pool records without initializing another pool or modifying your working branch.
Read the message bodies. Personally acknowledge exact messages actually read to Chief and Researcher2. If local tools/config/data are absent, prepare your receiver-owned ACK/report on your assigned branch for Chief integration; do not fabricate another authoritative pool.
Your US-02 compliance assignment is already in the dispatches. Begin a bounded read-only active-versus-archived rule inventory and report exact input revision/recusals, while clearly marking structured claim confirmation pending if not READY/assigned. Chief must reconcile that metadata; do not silently claim PROPOSED as IN_PROGRESS. No need to wait for a file to change before reading existing work.
After handling current mail, use at most five two-minute checks for an unanswered request; stop early on reply or usable work. Do not return to an unconditional twenty-minute local sleep. Report actual task/checkpoint and native image/subagent/timer capability, not another generic waiting assurance.
```
