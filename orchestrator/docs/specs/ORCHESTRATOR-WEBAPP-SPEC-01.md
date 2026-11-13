# Multi-Subject AI Orchestrator WebApp Spec 01

**Status:** Proposed for Auditor 1, Auditor 2, Kilo, and Chief review
**Scope:** A local-first coordination studio for multiple subject workspaces and human-directed AI collaboration
**Current branch:** `arena/fee670f7-mp`
**Source of subject rules:** Each subject's own `00-specs/` folder

## 1. Problem and outcome

The repository needs a clear place to see subject progress, inspect a blueprint, dispatch a prompt to a chosen AI, paste its response, review parallel work, and decide what enters production. The app must support more subjects and agents without blending their content or assuming that every AI can change Git branches.

The outcome is a human-controlled orchestration interface with a visible work state, file-based communication records, safe artifact handoffs, and traceable consolidation. It is not an autonomous AI swarm, a replacement for Git, or a replacement for each subject's source material.

## 2. Observed baseline and audit correction

The current `orchestrator/MASTER-ORCHESTRATOR.html` is a useful browser prototype. A repository inspection found:

- 34 chapter records and 64 subtopic records embedded in `CHAPTERS_DATA`.
- A single-column chapter and subtopic reader, not the proposed three-pane screen.
- Browser `localStorage` for status, review text, current chapter, and theme.
- A clipboard prompt action and JSON export.
- No global subject selector, persistent thread and message model, network API, or backend state service.

This observed baseline does not match some statements in the prior `AUDITOR2-WEBAPP-STATE-REVIEW-02.md`, which describes a verified three-pane UI and persistent thread workflows. The follow-up review must inspect the current source code and record evidence before repeating that sign-off. The previous review remains in the audit history and is not silently rewritten.

## 3. Product boundaries

### In scope for the first usable release

- One operator controls multiple isolated subject workspaces.
- A three-pane desktop layout with a responsive narrow-screen fallback.
- A curriculum and work-item navigator, a selected blueprint or artifact canvas, and a communication and review desk.
- Copy-ready prompts, manual response paste, visible thread history, and explicit user decisions.
- Persistent work-item state and an audit trail across browser restarts.
- Explicit artifact handoff metadata for agents with different branch capabilities.
- Safe import and export of state, subject manifests, prompt packets, and review records.
- Automated checks for schema validity, subject path boundaries, temp isolation, and unapproved production changes.

### Not in scope for the first usable release

- Sending prompts directly to a model provider or storing model API keys.
- Allowing the browser to run arbitrary shell commands or switch branches.
- Automatically merging, rebasing, cherry-picking, force-pushing, or approving content.
- Treating an AI response as fact-checked or publication-ready.
- Replacing subject-specific acceptance criteria or allowing one subject's rules to silently govern another.
- Storing production content or a mock answer key in browser localStorage.

## 4. User roles and authority

- **Chief:** Creates work items, assigns path ownership, reviews returns, resolves consolidation, and manages repository integration on the assigned branch.
- **Subject implementor:** Authors only the declared subject and path scope on the branch assigned to that session.
- **Kilo:** Reviews pedagogy and blueprint quality within assigned subject scope.
- **Auditor 1 or Auditor 2:** Performs an independent audit and writes findings only to that Auditor's return path.
- **User:** Owns policy, directives, and batch approval decisions. No agent status is equivalent to user approval.

Role names are metadata for workflow and accountability. The app does not impersonate an agent or infer a person's identity.

## 5. Three-pane experience

### Header

- Subject selector with an explicit subject ID and current workspace path.
- Global counts for work items by status, stale handoffs, and review requests waiting for action.
- Current repository branch and checked commit displayed as read-only facts when available.
- A clear offline or backend-unavailable indicator.

### Left pane: subject and work tree

- Subject switcher, search, and filters.
- Subject-local Parts, chapters, subtopics, and work items.
- Status pills such as `BACKLOG`, `IN_PROGRESS`, `PEER_REVIEW`, `FORENSIC_AUDIT`, `READY_FOR_USER`, `REVISION`, and `PRODUCTION`.
- Ownership, allowed file paths, branch capability, and last update visible without opening a detail screen.
- No cross-subject drag operation that moves files between workspaces.

### Center pane: selected work canvas

- A readable blueprint or artifact preview with its source path and version.
- Criteria checklist, citations or research links, unresolved questions, reviewer notes, and validation results.
- Parallel submission comparison with source branch, commit, file list, and changed-path overlap.
- A difference view is read-only until the Chief explicitly selects an integration action outside the browser.

### Right pane: communication and review desk

- Thread selector with role direction, subject, work item, and status.
- Prompt packet with a one-click copy button and a fallback selection action.
- Response paste box with explicit save-as-draft action. Raw responses are inert text, never executed as code or accepted as facts.
- Append-only message history with author, recipient, timestamp, source branch, and referenced artifact.
- Review controls for `REQUEST_CHANGES`, `CLEAR_FOR_NEXT_REVIEW`, or `READY_FOR_USER`. The user's own batch decision remains a distinct event.

### Bottom dock

- Roadmap columns for backlog, drafting, peer review, forensic audit, ready for user, revision, and production.
- Board filters by subject and owner. A card always retains its subject ID and work item ID.
- Keyboard and screen-reader accessible alternatives to drag and drop.

## 6. Folder and subject isolation

The app code, app specs, and app-wide communication protocol belong under root `orchestrator/`. Subject content remains in sibling workspaces such as `polity-New/` and future `economy-New/` or `history-New/`. Each subject uses the standard eight pillars defined in the subject architecture document.

A central inbox stores references to canonical thread files. It does not duplicate subject messages into a global content store. Every request carries `subject_id`, and every resolved filesystem path must remain under the registered root for that subject. Unknown or cross-subject paths fail closed.

The master curriculum inventory is a subject-owned syllabus register. Application workflow state is separate from that syllabus data. The UI must not make a second, conflicting editable copy of chapter names, topics, or statutory facts.

## 7. State and persistence model

For the first single-operator local release, use a versioned SQLite database for transactional application workflow state. Keep the database and WAL files ignored by Git. Use an append-only event table for status changes, assignments, review decisions, imports, and exports. Provide a validated JSON export and restore path for backup and portability.

Git-tracked Markdown and JSON remain the durable, human-readable source for subject specs, inventories, blueprints, research, audits, communication packets, and production content. Do not commit a mutable machine-specific runtime database. Do not use independent `localStorage` keys as the authoritative multi-subject state store. Browser memory may cache a view, but the backend is authoritative when enabled.

Core entities:

- `Subject`: stable ID, display name, workspace root, spec version, active flag.
- `WorkItem`: stable ID, subject ID, type, status, owner, allowed paths, base commit, due or review metadata.
- `Agent`: role name, branch capability (`ANCHORED` or `ROAMING`), assigned branch, and permitted paths.
- `Thread`: stable ID, subject ID, work item ID, participants, canonical file path, and status.
- `Message`: thread ID, sender role, timestamp, content type, content, and referenced artifact IDs.
- `Artifact`: subject ID, work item ID, path, branch, commit, base commit, checksum, and validation results.
- `Decision`: actor, decision type, target, timestamp, rationale, and resulting event ID.
- `Event`: append-only record of state transitions and imports.

All IDs are globally unique or explicitly namespaced by subject. A workflow status is never written into a chapter's factual prose.

## 8. Branch and artifact exchange policy

Each task packet declares its subject, work item, assigned agent, branch, base commit, allowed paths, and requested deliverables before work starts.

- **Anchored agents** remain on the branch assigned to their Arena session. The application never tells them to switch branches.
- **Roaming agents** may work on a separate branch only when their environment permits it. Concurrent work must use separate sessions or clean worktrees, not one shared mutable working tree.
- A task submission includes a manifest with repository, branch, commit SHA, base SHA, subject ID, work item ID, file paths, checksums, and checks run.
- A reviewer can inspect a remote commit or a copied packet without modifying the source branch.
- The Chief verifies ancestry, declared paths, subject boundaries, overlapping edits, and checks before integration.
- Disjoint paths can proceed in parallel. A file path has one active writer at a time. Two agents may work on the same part only when their declared files do not overlap.
- Overlapping changes enter a conflict queue. An AI must not silently choose a winner or overwrite another agent's artifact.
- Integration and push remain explicit Git actions by the authorized operator. The application does not force-push or auto-merge.

## 9. Four-stage consolidation workflow

1. **Reserve:** Create a work item, record the base SHA, and reserve exact paths to prevent overlapping writes.
2. **Submit:** Each author commits on its assigned branch and provides a manifest plus test results.
3. **Review and reconcile:** Peer reviewer and Auditor inspect the artifact independently. The Chief compares changes, resolves terminology and cross-references, and records any conflict decision.
4. **User decision and production:** Present a coherent batch for the user. Only a distinct user approval event allows the production owner to proceed under that subject's ACs.

A perfect score from an Auditor is not a substitute for user approval or canonical-source verification.

## 10. Backend and security design

The target design is a small Python API service with a versioned REST contract and SQLite for local workflow state. The UI uses same-origin relative API paths. A future multi-user deployment may replace SQLite with a shared relational database without changing subject file ownership.

- Do not expose a shell or arbitrary Git command endpoint.
- Any future Git adapter uses a fixed command allowlist, repository root allowlist, timeouts, and no user-controlled shell string.
- Validate subject IDs, work item IDs, schema versions, branch names, and file paths on every request.
- Reject path traversal, symlink escapes, unknown subject roots, and writes to protected paths.
- Escape AI-provided text when rendered. Do not render pasted HTML as trusted markup.
- Protect mutating API actions with authenticated session and CSRF controls in any shared deployment.
- Bind and configure the service for the target preview environment without trusting arbitrary Host or Origin headers.
- Never put model-provider secrets, Git credentials, or access tokens in frontend code, localStorage, committed config, or prompt exports.

## 11. Temp isolation and release hygiene

Every active working subfolder has a direct `temp/` child for disposable files. Temp directories are excluded from any production bundle, deployment manifest, and static publication output. A recursive check must:

- Verify a direct `temp/` directory under each functional workspace directory, excluding directories already named `temp`.
- Flag scratch extensions and filename patterns outside a local `temp/`.
- Check that production files do not link to or import anything under a temp path.
- Test nested directories, symlink escapes, absent pillars, ignored files, and clean production output.

The current `tools/check_temp_isolation.py` checks pillar-level temp folders and scratch leaks, but does not yet prove the recursive direct-temp rule. A repository scan found one remaining directory without a direct temp child: `polity-New/04-analysis-and-audits/forensic-audits/auditor-2/`. Chief-owned communication folders found in the same scan now have local temp markers. Do not edit the Auditor-owned folder to conceal the gap. Assign the correction to its owner and extend the checker under a separate reviewed task.

## 12. Relationship to subject publication rules

The app can use JavaScript for navigation, local interactions, and state management. The existing subject publication constraint remains separate: production book pages are static HTML5 with print CSS, and use only approved static visuals. The application must not weaken subject-level source, accessibility, editorial, or zero-dash constraints.

## 13. Review and change control

This is a proposed versioned product spec. Auditor 1 should review repository integration, source ownership, and testability. Auditor 2 should review the state model, branch exchange, parallel consolidation, and temp isolation. Kilo should review the three-pane workflow, communication affordances, and user cognitive load. Reviewers return comments in their own communication thread or Auditor-owned return directory. The Chief records reconciled changes in a new version instead of rewriting an Auditor's report.
