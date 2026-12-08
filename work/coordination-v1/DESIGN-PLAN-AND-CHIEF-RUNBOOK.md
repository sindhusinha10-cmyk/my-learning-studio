# Coordination repair package: design, pending work and Chief runbook

Date: 2026-11-16 UTC. Author: Researcher2. Package ID: R2-COORD-V1-001.
Status: IMPLEMENTED_LOCAL_TESTS_PASS; FLEET_DEPLOYMENT_AND_RECEIPTS_PENDING.

## 1. Current mail check

Fresh fetch performed for this package. No newer incoming DISPATCH content for Researcher2 was found between our checkout and current factory ref3429b632; no incoming own-branch commits were found. Latest known Chief mail remains ACK-R2-WAIT-COORD-A3-001, already acknowledged, not a response to the newer bucket/correction. Auditor3 ref remainsa4a4a86e, with no newer receiver-authored ACK observed. This is a bounded ref check, not a claim about every private chat or unpushed checkout.

## 2. What this implements

Python standard-library CLI: tools/coordination/coordination.py. Per-recipient JSON mail under data/mail/<agent>/<message-id>.json. Unique IDs, sender, receiver, reply linkage and explicit receiver-authored ACK. inbox shows unread mail; overdue reports NO_ACK_OBSERVED_MANUAL_RELAY_REQUIRED without fabricating reminders or accusing inactivity.

Common pool: data/stories/<story-id>.json. Anyone registered may propose needed work and comment progress. Authority triages to READY. Eligible worker claims their own name and input evidence; state becomes IN_PROGRESS. Researcher2 and delegation-only coordinator cannot claim execution. Dependency acceptance is checked. Assignee updates BLOCKED, resumes, submits results. Designated non-assignee reviewer records ACCEPTED or CHANGES_REQUIRED; closure requires actual receiver ACK of linked assignee handover mail. These are record-level checks, not substitutes for phase/architect/Owner approvals or actual reviewer conflict declarations.

Unique event files preserve action history. Write lock prevents simultaneous writers in ONE checkout. Atomic replacement prevents partial JSON writes per file. Multi-file operations are not a database transaction; inspect after interruption. Git merge conflicts and concurrent independent clones remain outside this local lock. Do not let every clone confirm claims against divergent copies.

## 3. Deployment model and limits

Use ONE authoritative integration checkout and branch chosen by Chief under its own runtime permissions. Agents use their own assigned branches to submit immutable proposals/results/mail; coordinator serializes accepted integration. Until a verified live broker exists, exclusive claims are confirmed only in the authoritative checkout. Workers must fetch/check current assignments at turn start, before claiming, after checkpoints and before finishing. A Git file cannot wake an inactive chat; no daemon service, email provider, cross-session scheduler or authenticated API is installed here.

Actor argument is a declared identity, not cryptographic authentication. Authorized cooperative operators only. File access controls/review enforce trust; do not expose the CLI as a public service. Registered roster is role-level, not a claim all sessions are alive. Split multiple actual sessions into distinct registered identities before they share responsibilities. No credential discovery, paid service, network call, git checkout, force push or remote-branch write occurs in these programs.

Legacy Markdown mail is preserved. Canonical new structured identity auditor3 maps conceptually to existing auditor-3 primary; read auditor3 legacy alias too until migration verified. Do not duplicate an ACK on behalf of the receiver. Old mail is not bulk-marked read. New structured messages are not automatically mirrored into legacy DISPATCH.md.

## 4. Chief review/run/validate steps

1. Fetch Researcher2 branch without switching your runtime-assigned branch. Review commit diff, this plan, baseline audit and tools/tests. Integrate only these approved paths using your permitted workflow; do not cherry-pick unrelated history blindly.
2. Run PowerShell: ./tools/coordination/Test-Coordination.ps1. Python equivalent: python -m unittest discover -s tests/coordination -v. PowerShell launcher has not been executed in this Linux sandbox; Chief must validate it on the actual host.
3. Preview migration: python tools/coordination/prepare_pool.py. Inspect source SHA256 and every card.
4. In the authoritative checkout only: python tools/coordination/coordination.py --actor chief init. Refuses overwrite. A sandbox proof already exists under .cache here, not production data.
5. Import only after review: python tools/coordination/prepare_pool.py --apply --expected-sha256 <exact-preview-hash>. Imported cards are PROPOSED, not executable. Existing assignments/blockers are retained in description. Chief/Researcher2 must reconcile dependencies/ownership before readying; do NOT ready all ten. No source instructions are silently deleted.
6. Review roster, reviewers, permissions and per-session conflict declarations. Assign actual participants, not imagined agents. Build accepted dependencies explicitly; import does not infer them from prose.
7. Pilot one real message and one real story. A receiver must execute its own ACK and reply. Do not use test identities to claim fleet readiness. Store tests and NOT_RUN.
8. Publish relay notice to each actual participant through authorized transport. This Arena session cannot write other workers' branches. If a receiver has not ACKed, use MANUAL-RELAY-TEMPLATE.md in its next chat turn and place the notice on its branch only through an operator permitted to do so. Never mark publication as receipt.
9. Send a revision-bound reply to Researcher2: input commit, applied files, authoritative ref, commands/results, failures, actual receiver ACKs, unresolved requirements and next checkpoint. Submitted is not accepted.

## 5. Command examples

PowerShell wrapper uses the same commands as Python. Examples:

```powershell
./tools/coordination/Run-Coordination.ps1 -Actor auditor3 inbox
./tools/coordination/Run-Coordination.ps1 -Actor auditor3 ack MESSAGE_ID --evidence INPUT_COMMIT
./tools/coordination/Run-Coordination.ps1 -Actor kilo propose US-NEW --title "Need source check" --body-file request.md
./tools/coordination/Run-Coordination.ps1 -Actor researcher2 ready US-NEW --evidence TRIAGE_RECORD
./tools/coordination/Run-Coordination.ps1 -Actor kilo claim US-NEW --evidence INPUT_COMMIT
./tools/coordination/Run-Coordination.ps1 -Actor kilo comment US-NEW --text "Checkpoint: actual artifact, tests, blocker and next action"
./tools/coordination/Run-Coordination.ps1 -Actor kilo state US-NEW --state RESULT_SUBMITTED --evidence ARTIFACT_AND_TESTS
./tools/coordination/Run-Coordination.ps1 -Actor chief overdue --minutes 8
```

Use full Python invocation if PowerShell's native argument forwarding differs on your host. Evidence is a required reference string, not automatically proof its contents are true. Comments should link real progress, not copied promises. A review should cite distinct factual, teaching, technical and architect decisions where required.

## 6. Pending work and designed solutions

| Item | Design/solution | Completion evidence still required |
| --- | --- | --- |
| Mail misses | Per-recipient inbox, real ACK and reply links, explicit overdue list, manual wakeup | Actual Auditor3/Chief receiver pilot |
| Shared pool claim races | Single integrator, worker proposals, local exclusive lock, assignee/state/comments | Authoritative ref and one real end-to-end task |
| Conflicting active policies | Owner-approved clause patches; preserve archives, retire universal counts/spines, retain genuine gates | Chief exact policy diff and independent inspection; not automated because scope needs judgement |
| H17 repairs US-01 | Non-author comparison against66e9c6a7 and source locators | Retest report and unresolved factual decisions |
| US-02 compliance | Auditor3 first inventories active vs archived rules, then eight dimensions with recusal | Receiver ACK, report, actual independent disposition |
| US-03 probes | Bounded stimuli, understanding/transfer/source-literacy tags, reasoning/failure criteria | Revised probes and independent factual/teaching review; trials separate |
| US-04/10 assets | Actual eight candidates exist; review sources, meaning, rights, semantic equivalents, contrast and print | Non-author per-asset decisions; XML PASS alone insufficient |
| US-05 mounting | Mount only approved hashes at accepted learning points in owned staging | Render/print/relative-path checks and placement review |
| US-06 H20 | Bounded design repair within1915-1942, sources and sibling handoffs | Evidence/design/architect approval before full drafting |
| US-07 evidence | Authenticated syllabus and exact archival/book locators for contested claims | Actual inspected versions; separate Researcher2 dossier remains outstanding |
| US-08 policy | Minimal reviewed active-entry-point patches | No active stale branch/format directives remaining |
| US-09 H20 tests | Frozen target, normalization, fresh harness; T4 failure and zero-count T5 handled honestly | New raw results, browser/AT/print NOT_RUN or evidence |
| Stale aggregates | Link coordinator records to current Auditor3 owner, remove obsolete image next-work after decision | Current owner ACK and no contradictory running labels |

No script certifies history, teaching quality, route availability or zero billing. No blanket rewrite of policies or learner prose is safe. Remaining substantive changes are explicit review tasks, not hidden behind a green checker.

## 7. Validation and rollback

Local Python tests cover recipient-only mailbox selection, claims/exclusions, independent review, handover closure, duplicate init, unsafe IDs, lock collision and unmet dependency. Runtime pilot uses temporary storage only. Run check on production after every integration. Retain Git commits and events; on adoption failure stop writes, inspect diff and revert only the deployment commit through normal review. Do not delete old mail/history or reset a shared branch. Preserve uncommitted work. Lock files after crashes require operator investigation.

## 8. Communication status

Chief handoff and all-agent relay text are prepared/published with this package. Not all-agent delivered. Nonresponders are only those with observed specific unanswered requests, currently Auditor3 for old relay and Chief/coordinator for newer bucket request in our inspected refs. This does not prove session inactivity. Do not mark newly prepared notices overdue until actual publication and elapsed checking are recorded.


## Current Owner waiting policy: OWNER-WAIT-5X2-V1

This latest Owner decision supersedes all earlier eight-minute/four-check and ten-minute ambiguous wording. After sending a request requiring Chief reply, run the Python waiter: check every120seconds for up to five consecutive unanswered checks (at+2,+4,+6,+8,+10minutes). At each unanswered check publish a linked request for reply with actual instructions/progress; after the fifth reminder stop and record MANUAL_RESUME_REQUIRED. Stop earlier on a matching Chief reply, read and handle it, then send the next substantive request if needed and start a FRESH five-check counter. Never carry the old unanswered count into the new request. Do not keep reminding an answered request or invent timer runs/ACKs.

Runner: python work/researcher-2/mail-workflow/wait_for_chief.py --message REQUEST_ID. Create/commit the matching wait-cycles/REQUEST_ID-5X2-EVENTS.md first. Publication failure or runtime/tool restriction stops safely with explicit blocker; no infinite loop. This program cannot wake an inactive session. Reading AGENTS.md and the controlling policy at turn start/checkpoint is mandatory; actual scheduled checks and event logs demonstrate execution, not text alone. Other sessions must receive/adopt the update through authorized transport. Runtime/system rules remain higher priority.
