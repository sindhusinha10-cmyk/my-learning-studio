# Multi-Subject Orchestrator

This folder owns the shared coordination application and its product documents. Subject curriculum and evidence remain in the matching `<subject>-New/` workspace.

## Current application

[`MASTER-ORCHESTRATOR.html`](MASTER-ORCHESTRATOR.html) is the existing browser prototype. It presents one subject's blueprint reader, persists review state in browser `localStorage`, supports prompt copying, and exports JSON. It does not yet provide a three-pane multi-subject interface, a backend API, durable AI threads, or cross-branch artifact exchange.

Do not treat prototype behavior as evidence that a backend workflow is operational. The current app must remain available until a separately implemented replacement passes its acceptance criteria.

## Product documents

Start with [`docs/README.md`](docs/README.md). It links to:

- The future-proof workspace and folder architecture.
- The versioned app spec and software acceptance criteria.
- The GSD plan with implementation slices and test evidence.
- The AI communication protocol and copy-ready reviewer packets.

## Proposed target architecture

- Global product and app code: `orchestrator/`.
- Subject-specific files: sibling workspaces such as `polity-New/`, `economy-New/`, and `history-New/`.
- Subject-local rules: each workspace's own `00-specs/`.
- A structural, empty subject skeleton exists at `templates/subject-workspace/`; no automatic generator exists yet.
- Subject-local communication: each workspace's `05-communication/`.
- App runtime state: local database, ignored by Git, when implemented.
- Durable content and handoff records: versioned files in the owning subject workspace and Git commits.
- AI exchange: manual prompt copy and response paste in the first release. The app does not call external models.

## Readiness

The app docs are proposals prepared for review by Auditor 1, Auditor 2, and Kilo. Review requests are Markdown packets. This session cannot send messages to other AI sessions. A reviewer must return an evidence-based report before the implementation plan is treated as reviewed.

## GSD and Spec Kit

See [GSD and Spec Kit in this project](GSD-SPEC-KIT.md) for the installed integrations, safe branch rules, bounded workflow and local setup. The framework files are not evidence of independent fact review or automatic agent dispatch.
