# Orchestrator WebApp GSD Plan 01

**Status:** Planning baseline, awaiting independent reviewer returns
**Planning method:** Goal, specification, implementation slices, tests, review, release
**Current branch:** `arena/fee670f7-mp`

## 1. Goal

Turn the current Polity Blueprint Studio prototype into a safe, local-first, multi-subject coordination app. The user should be able to select a subject, see its work and review state, copy a prompt for an AI, paste the reply, compare separate submissions, and track who approved what. Subject content must remain isolated and Git remains the durable artifact history.

## 2. Non-goals for this plan

- No automatic prompt delivery to external AI services.
- No browser execution of shell commands or Git writes.
- No automatic factual verification, approval, or production publication.
- No merge of unrelated subject workspaces into one folder.
- No rewriting of Auditor-owned reports or subject source content as part of the app planning task.

## 3. Starting evidence

Current repository checks establish that the existing `orchestrator/MASTER-ORCHESTRATOR.html` contains 34 chapter records and 64 subtopic records, stores workflow state in browser `localStorage`, includes a prompt copy action and JSON export, and renders a single-column reading view. It has no global subject selector, thread/message persistence model, network API, or backend. The earlier Auditor 2 state review describes functions that are not visible in this source file. This plan requests an evidence-based follow-up rather than treating that sign-off as proof of implemented behavior.

The subject architecture and content ACs already exist in `polity-New/00-specs/`. The application gets its own specs and ACs under `orchestrator/docs/specs/`. Do not change the meaning of the subject content ACs to accommodate the app.

## 4. Implementation slices

### Slice 0: Reconcile the specification

- Send the app spec, software ACs, and observed source baseline to Auditor 2 for an independent state and branch workflow review.
- Ask Auditor 1 to review repository safety, path boundaries, temp validation, and test design.
- Ask Kilo to review the user workflow, prompt handoff, and three-pane information design.
- Record responses in the sender and receiver communication threads. Do not edit the reviewers' report directories.
- Reconcile evidence and disagreements into a versioned decision note before app implementation expands.

**Exit evidence:** Reviewer packets cite code or spec paths; open disagreement and its owner are explicit.

### Slice 1: UI prototype with explicit limits

- Build a separate three-pane web interface without deleting or moving the existing prototype.
- Use the master inventory as read-only demo input.
- Add subject switching, work item selection, prompt copy, response draft, thread history, status display, and responsive collapse.
- Put a visible prototype badge on controls that do not yet reach a durable backend.
- Do not promise that LocalStorage is cross-user or cross-branch persistence.

**Exit evidence:** Browser tests for subject/work-item selection, prompt copy, response draft safety, accessibility, and desktop/mobile layout.

### Slice 2: Local API and durable workflow state

- Define versioned JSON schemas for subject, work item, agent, thread, message, artifact, decision, and event.
- Implement a small same-origin Python API backed by SQLite for workflow data, with migrations and append-only events.
- Keep the runtime database ignored by Git. Keep inventories, specs, blueprints, research, communication artifacts, and production files in their existing subject paths.
- Add export and restore with schema validation.
- Use subject-prefixed identifiers. Do not make `localStorage` the authoritative multi-subject store.

**Exit evidence:** Restart persistence, migration, export/import, XSS safety, unknown-subject rejection, and error recovery tests.

### Slice 3: Communication desk

- Index canonical communication files instead of copying their text into another content store.
- Add stable thread IDs, subject and work item filters, direction, participant roles, dates, status, and artifact links.
- Make prompt copy work with secure clipboard API and a keyboard-accessible fallback.
- Store pasted responses as inert drafts. Provide explicit actions to save a response packet to its canonical review or communication path.
- Never write a pasted response into production automatically.

**Exit evidence:** Thread history and handoff round trip across reload; copy and paste flows; untrusted markup tests.

### Slice 4: Parallel work and artifact handoff

- Add exact path reservations and base commit metadata to work items.
- Validate author manifests with subject ID, work item ID, branch, commit, base SHA, file list, checksums, and validation summary.
- Detect stale base commits and overlapping paths before consolidation.
- Keep anchored agents on their assigned branch. Use separate sessions or worktrees for roaming agents. The app records this topology but does not switch branches.
- Add read-only comparison and a conflict queue. The authorized operator performs integration with ordinary Git commands and records the resulting commit.

**Exit evidence:** Disjoint parallel work can be reviewed together; same-file conflict blocks silent integration; no force-push or auto-merge code path exists.

### Slice 5: Temp hygiene and subject expansion

- Extend temp isolation checking to every functional directory, with a narrowly documented rule for Auditor-owned paths.
- Verify production build inputs exclude temp directories and files.
- Pilot the system using `polity-New/` only.
- Create future subject workspaces from a checked template only after the pilot passes subject boundary and temp tests.

**Exit evidence:** Recursive temp tests, clean production bundle inventory, subject isolation tests, and a documented pilot result.

## 5. Work assignment protocol

Every work packet must say:

- `work_item_id`, `subject_id`, and exact deliverable paths.
- Owner role and reviewer role.
- Current branch and branch capability. Never assume an agent can switch branches.
- Base commit and allowed path list.
- Relevant spec version and software or subject AC IDs.
- Required tests and expected return path.
- Whether the response is planning, a proposed patch, an audit, or a user decision.

Parallel authors receive non-overlapping paths. If overlap is unavoidable, one agent owns the file and the other submits a review or patch proposal rather than editing the same file concurrently.

## 6. Review and decision policy

- AI reviews are independent evidence, not user approval.
- Reviewer requests are batch-level, not sentence-level.
- The Chief records a reconciliation note that quotes the decision and its evidence without rewriting the reviewer's original report.
- The user receives a coherent milestone bundle and may approve, request revision, or defer it.
- Implementation can continue on tasks not blocked by an unresolved decision. No system may mark an unresolved criterion as passed.

## 7. Verification commands

Commands currently available:

```text
python3 tools/check_temp_isolation.py polity-New
PYTHONPATH=tools python3 -m unittest discover -s tools -p 'test_check_temp_isolation.py' -v
python3 tools/nodash.py
```

Future application gates include schema tests, API tests, browser tests, accessibility checks, temp bundle exclusion, and a no-secret scan. A passing current temp test suite is not evidence that recursive temp rules are implemented; the checker needs a separate reviewed enhancement.

## 8. Immediate task queue

| ID | Owner | Deliverable | Status |
|---|---|---|---|
| ORCH-001 | Chief | Versioned app spec, software ACs, workspace map, GSD plan | Prepared for review |
| ORCH-002 | Auditor 2 | Re-audit actual app against prior state review and propose backend, branch, and consolidation corrections | Ready to dispatch |
| ORCH-003 | Auditor 1 | Review path safety, temp isolation coverage, Git handoff, and regression tests | Ready to dispatch |
| ORCH-004 | Kilo | Review three-pane UX, thread design, prompt copy, and multi-agent workflow | Ready to dispatch |
| ORCH-005 | Chief | Reconcile reviews into versioned decisions and identify implementation slice | Blocked only on reviewer evidence |
| ORCH-006 | Chief plus implementor | Build separate UI prototype, preserving the current prototype | Not started |

## 9. First release decision

The first release should be a single-operator local application with explicit manual AI handoff and no Git mutation endpoint. SQLite is the proposed application state store. Git-tracked subject files remain the content record. A shared multi-user deployment, direct model integrations, and controlled Git operations require a later security and deployment spec.
