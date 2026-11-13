# Orchestrator WebApp Acceptance Criteria 01

**Status:** Proposed for review
**Applies to:** Orchestrator application and integration tooling only
**Does not replace:** `polity-New/00-specs/ACCEPTANCE-CRITERIA-MASTER.md` or the AC register of any future subject

A release is eligible for user review only when every criterion in its declared release slice passes. A partial prototype must identify the slice it satisfies and must not claim the whole app is complete.

## AC-WEB-01: Subject boundary

Every work item, thread, message, artifact, decision, and event has a valid `subject_id`. Subject files resolve only below the registered workspace root. A cross-subject path, traversal path, or symlink escape is rejected and logged.

**Evidence:** API tests for valid Polity path, unknown subject, `..` traversal, symlink escape, and a path that belongs to a different subject.

## AC-WEB-02: Explicit workflow state

Work item state uses the documented state machine and records actor, time, prior state, next state, and reason. An Auditor decision and a user approval are different event types. No AI response or audit score automatically approves production.

**Evidence:** State transition tests, event-log inspection, and UI test proving AI return does not trigger user approval.

## AC-WEB-03: Three-pane review workflow

Desktop UI shows the subject and work tree, selected artifact canvas, and communication/review desk concurrently. Narrow screens provide a usable stacked or tabbed equivalent. Search, keyboard navigation, focus, labels, and status contrast are tested.

**Evidence:** Browser tests at desktop and mobile viewport widths, accessibility checks, and screenshot review.

## AC-WEB-04: Copy-ready manual dispatch

A selected thread displays its exact prompt packet with a copy button and a fallback selection method. Copy feedback is visible. No provider request is sent by the copy action.

**Evidence:** Clipboard interaction test, fallback test, and network assertion that copy does not call an AI provider.

## AC-WEB-05: Safe response intake

A pasted AI response is stored as an untrusted draft message. It is never evaluated as code, inserted as trusted HTML, written to production, or marked verified without a separate review action.

**Evidence:** XSS payload rendering test, response save and reload test, and production path write denial test.

## AC-WEB-06: Durable and versioned state

Workflow state persists across restart. Database schema changes are versioned and migration tested. An explicit JSON export validates against a published schema and can be restored without losing event history. Runtime database files are excluded from Git.

**Evidence:** Restart persistence test, migration tests, export/import round trip, and repository ignore check.

## AC-WEB-07: Subject inventory is not duplicated

The selected subject inventory is read from its registered canonical file. The app does not create a second independently editable syllabus register or mutate subject facts while saving workflow state.

**Evidence:** Inventory read test, state save test, and clean diff of the canonical inventory after UI status changes.

## AC-WEB-08: Path ownership and parallel authoring

Every active work item declares exact allowed paths and a base commit. A path with an active writer cannot be allocated to another writer unless the current reservation is explicitly released. Disjoint path work can be parallel. Overlap is surfaced as a conflict and never silently overwritten.

**Evidence:** Reservation tests for disjoint files, same-file collision, released reservation, and stale base commit.

## AC-WEB-09: Branch capability is explicit

Agent records distinguish `ANCHORED` from `ROAMING`, and show assigned branch and permitted path scope. The app never instructs an anchored agent to switch branches. The first release has no arbitrary shell, checkout, merge, rebase, cherry-pick, or push action.

**Evidence:** Role policy tests and UI/API tests confirming branch mutations are unavailable in the first release.

## AC-WEB-10: Artifact handoff manifest

A submission records repository, subject, work item, branch, commit SHA, base SHA, paths, checksums, and test results. Import rejects missing identity fields, unknown subject roots, paths outside the allowlist, and stale or unrelated commits.

**Evidence:** Schema validation and rejected-import test fixtures.

## AC-WEB-11: Consolidation is reviewable

The integration queue compares changed paths and identifies overlaps. Each integration decision records reviewer, selected source commit, conflicts, validation results, and rationale. No application action force-pushes or auto-merges a branch.

**Evidence:** Fixture with two disjoint commits, fixture with one conflicting file, event history inspection, and command allowlist test.

## AC-WEB-12: Temp isolation

All functional workspace folders have a direct local `temp/` directory, excluding `temp/` itself. Scratch files outside temp are reported. Production output has no dependency or link to a temp path, and temp files are not included in release packaging.

**Evidence:** Recursive isolation tests, nested temp test, production bundle inventory, and temp path link tests. Auditor-owned missing markers are returned to the owner for repair.

## AC-WEB-13: Prompt and response traceability

Each message is linked to a stable thread, subject, work item, sender role, recipient role, timestamp, and referenced artifact. The app can show the full sequence from dispatch through return and audit.

**Evidence:** Multi-message thread persistence test and subject filter test.

## AC-WEB-14: Error recovery and backup

The app clearly reports offline backend, invalid import, permission failure, stale branch, and save error states. A failed write does not show a success state and does not lose the prior persisted value.

**Evidence:** Failure injection for each listed state and manual recovery walkthrough.

## AC-WEB-15: No credential leakage

No Git credential, provider key, token, or database secret is stored in browser code, browser storage, prompt payloads, committed settings, or test snapshots. Shared deployment mutating endpoints require authenticated session and CSRF protection.

**Evidence:** Secret scan, frontend bundle scan, API security tests, and reviewer checklist.

## Release slices

- **Slice A, reviewable UI prototype:** AC-WEB-01 visual boundary mock, AC-WEB-03, and AC-WEB-04 may be represented with demo data. Clearly label local-only persistence and unavailable backend functions.
- **Slice B, local single-operator app:** AC-WEB-01 through AC-WEB-08 and AC-WEB-12 through AC-WEB-15 must pass.
- **Slice C, branch artifact exchange:** AC-WEB-09 through AC-WEB-11 must pass before describing Git artifact exchange as operational.

A slice does not inherit a passing claim from a mock screen. Each acceptance claim requires evidence from the corresponding implementation.
