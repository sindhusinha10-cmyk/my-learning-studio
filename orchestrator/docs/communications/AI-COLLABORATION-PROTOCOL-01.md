# AI Collaboration and Handoff Protocol 01

**Status:** Proposed operating protocol
**Purpose:** Keep multiple AI conversations traceable without giving any AI implicit repository authority

## 1. Thread identity

Every durable thread has:

- A unique thread ID.
- One subject ID and, when applicable, one work item ID.
- A sender role and recipient role.
- A canonical communication file path.
- A current state: `PREPARED`, `DISPATCHED`, `RESPONSE_RECEIVED`, `IN_REVIEW`, `RETURNED`, or `CLOSED`.
- Links to the relevant spec version, source files, and expected response location.

A thread may contain multiple messages. Do not create a new file for every sentence or minor correction. Use a new thread only when the topic, work item, or authorization scope changes.

## 2. Directions and return paths

Use explicit directional folders so the user can see who owes the next response:

```text
threads/
├── chief-to-auditor1/
├── auditor1-to-chief/
├── chief-to-auditor2/
├── auditor2-to-chief/
├── chief-to-kilo/
└── kilo-to-auditor2/
```

For subject-specific curriculum work, place the durable thread under that subject's `05-communication/threads/`. For application-wide work, place it under `orchestrator/docs/communications/threads/`. The central index links to the canonical copy and does not duplicate the transcript.

## 3. Copy and response workflow

1. Chief drafts a bounded prompt packet that names scope, branch, allowed paths, source spec, output path, and tests.
2. The web app shows the packet with a copy button. If the app is unavailable, the user can copy the fenced block in the Markdown file.
3. The user pastes the prompt into the selected AI product. This workflow is manual. No hidden model API call is assumed.
4. The user pastes the complete response into the response box. The app stores it as an untrusted draft message and displays its destination.
5. A human checks that the response is complete, untruncated, belongs to the requested work item, and respects the owner's output path.
6. The response is saved to the canonical recipient-to-sender thread or to the named Auditor return path. The prompt itself is not treated as proof that the work ran.
7. Chief records disposition and next action. A reviewer does not edit another reviewer's report.

## 4. Branch and artifact envelope

Every branch-specific handoff includes:

```text
Packet ID:
Subject ID:
Work item ID:
From role:
To role:
Source branch:
Source commit:
Base commit:
Allowed paths:
Deliverables:
Checks run:
Return path:
Branch mobility: ANCHORED or ROAMING
Requested disposition:
```

An anchored agent remains on its assigned Arena branch. It returns a commit ID and path manifest. Chief performs any approved cross-branch import. A roaming agent still uses a separate clean worktree or session for concurrent work. The browser must not ask an anchored agent to switch branches.

## 5. Parallel AI work

- Allocate file paths before dispatch.
- One active writer per file. Two agents can work on the same chapter only when their file scopes do not overlap.
- Shared inventories are read-only during authoring. Chief merges inventory updates after independent review.
- Reviewers inspect submitted artifacts without overwriting the author branch.
- Any stale base commit, overlapping file list, subject mismatch, missing manifest, or failed check blocks automatic consolidation.
- The user reviews a coherent milestone bundle. Individual sentence approval is not required.

## 6. No authority by conversation

A copied prompt does not authorize a branch change, Git push, production edit, fact claim, or user approval. A pasted AI response remains a proposal until verified under the relevant subject ACs. Do not put credentials, private keys, or access tokens in any prompt or response packet.
