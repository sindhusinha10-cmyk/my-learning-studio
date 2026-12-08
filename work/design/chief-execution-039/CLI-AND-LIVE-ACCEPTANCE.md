# Existing CLI usage and live acceptance R2-039

## Verified parser, not verified deployment

Inspected local `tools/coordination/coordination.py`. The tool is a local serialized-record service: Git transport, actual AI invocation and cross-machine locking are external. Commands below describe existing syntax; placeholders must be resolved to actual eligible records. Do not run on a stale R2proposalcopyandcallitcanonicalassignment.

Read-only triage in the authorized actual checkout:

```text
python tools/coordination/coordination.py --actor chief inbox
python tools/coordination/coordination.py --actor chief features
python tools/coordination/coordination.py --actor chief status
python tools/coordination/coordination.py --actor chief check
```

Actual legitimate receiver ACK, only after reading the message:

```text
python tools/coordination/coordination.py --actor chief ack ACTUAL_MESSAGE_ID --evidence "actual read artifact/version and resulting action"
```

Triage can promote a PROPOSED record only after required gates. It is NOT assignment or blanket acceptance:

```text
python tools/coordination/coordination.py --actor chief ready ACTUAL_ELIGIBLE_PROPOSED_STORY --evidence "actual authority, scope and required approval receipts"
```

Mak claims only a current READY record with no assignee, accepted dependencies and no incompatible active execution claim. Actual claim must be coordinated through the authoritative writer to avoid branch races:

```text
python tools/coordination/coordination.py --actor deepai-avd claim ACTUAL_READY_SOURCE_STORY --evidence "actual canonical claim reservation, capability, scope and input version"
```

Publish evidence without declaring acceptance:

```text
python tools/coordination/coordination.py --actor deepai-avd comment ACTUAL_OWNED_STORY --text "actual checkpoint/output hash, source/topic cursor, blockers and next action"
python tools/coordination/coordination.py --actor deepai-avd state ACTUAL_OWNED_STORY --state RESULT_SUBMITTED --evidence "actual output refs, tests and NOT_RUN limits"
```

A real eligible different reviewer reserves review, inspects actual bytes and follows the permitted state machine; merely running review-claim does not accept work:

```text
python tools/coordination/coordination.py --actor ACTUAL_REGISTERED_ELIGIBLE_REVIEWER review-claim ACTUAL_SUBMITTED_STORY --evidence "actual independence, eligibility and review scope"
```

Send actual task/handoff using UTF8bodyfilecreatedwithanexplicitUTF8writer, not PowerShell legacy redirection:

```text
python tools/coordination/coordination.py --actor chief send --to deepai-avd --subject "actual scoped task and chapter" --body-file ACTUAL_UTF8_TASK_PACKET_PATH
```

Existing local AGENTSchoicesexclude deepai-aniket and deepai-rakesh. Chief must use verified parent relay or adopt reviewed receiver-compatible registration migration; do not claim direct CLI dispatch to unsupported names. A fictional actor argument will fail and is not a new session registration.

An actual human/authorized local process supplies runtime authority. `--actor chief` string itself is not authentication. Do not expose this unrestricted CLI as an unauthenticated network API. Current config authority/reviewer restrictions and single-worker execution checks remain in force.

Never run init over an existing canonical store to repair a parse failure. Preserve malformed bytes and handle a serialized targeted UTF8JSONmigrationwithbefore/afterhashes. Commit/push actual receiver work when authorized, then verify origin publication; local mail send/ACK is not remote delivery or a model wake.

## Live acceptance scenarios

All scenarios below are **NOT_RUN by R2**; they specify real evidence required, not fabricated test results.

| Scenario | Exercise | Required observation |
|---|---|---|
| New source slice | Real authorized worker reads relevant book pages for one actual topic | Exact book/edition/hash/locators, current topic/block comparison, meaningful support/missing/conflict rows and cursor |
| Existing content reuse | Same relevant fact already adequately present | KEEP with source/current block refs, no duplicate paragraph, independent source sample |
| Missing fact | Relevant supported fact absent | Source-backed proposed delta and teaching reason, authorized patch only, different critic reviews resulting bytes |
| Contradictory evidence | Different books/editions disagree | Preserve both locators/scopes, reasoned qualified disposition or unresolved blocker, no invented consensus |
| OCR/page error | Material digit/name corrupted or printed/PDFpageoffsetwrong | Actual page-image verification/correct locator; affected claim reopened and independent retest |
| Topic omission | Required syllabus/question concept has no existing heading | Source/curriculum gap captured and scoped proposal added; heading register not treated as exhaustive |
| Real child | Native/free available or unavailable | Actual child session/runID and return artifact OR CHILD_UNAVAILABLE with genuine authorized fallback, no role-play child |
| H18 state conflict | stateRESULT_SUBMITTEDbutstatusREADY | No re-claim/reset; Chief serialized correction and receiver-compatible tests preserve submission history |
| Competing writers | Two machines try assigning same READY task | One authoritative winning claim, loser stops before writes; no reliance on isolated local Git success |
| Critic recusal | Author offers own PASS | Rejected as acceptance; actual different eligible reviewer and exact current input hash required |
| Late feedback | Owner note refers to old block revision | Stale update detected, history retained, explicit reconciliation, no silent overwrite |
| Wrong visual | Figure date disagrees with prose/source | Current rendered figure/text/twin/answer corrected together and independently reviewed |
| Material drift | Unapproved source/teaching/architecture shift actually detected | Affected writer/release fenced immediately on detection, durable notice/alternatives/approval/correction and independent retest |
| Chief missed slot | Actual selected reviewer not invoked | Due/overdue state and real recovery action, not fake review or daemon-generated reasoning |
| Common alert | Actual new session has3qualifyingunassignedrequests | One durable common event, all current verified active routes accounted, real per-recipient states and eligible single winning claim |
| Final output | Current chapter assembled and exposed to Owner | Real source/teaching/visual/technical/AT/print checks and authorized human receipt or explicit release blocker |

## Analysis return format

Chief returns its own reasoned document with exact package/manuscript/source/story versions, what was inspected, agreements/disagreements, real alternative approaches, adopted revisions, rejected options and reasons, current assignments and actual unavailable capacity, gate/incident dispositions, next review due and next actual task cursor. Distinguish recommendations from orders, actual dispatch from prepared text and actual reviewer acceptance from receipt.
