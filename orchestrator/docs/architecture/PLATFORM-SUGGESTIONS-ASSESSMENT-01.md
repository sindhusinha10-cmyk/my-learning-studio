# Assessment of Proposed Book Platform Designs

**Status:** Chief working assessment, not an Auditor report and not an implementation approval. The supplied proposals are evaluated against the repository at commit `4c316c5`.

## Summary

The second proposal is the strongest starting point: stable IDs, explicit source and edition records, evidence mapping, manual AI handoffs and careful preservation of existing work address the actual problem. Reuse these ideas within the existing `orchestrator/` and subject workspaces instead of creating a competing repository or relocating the book. A database and richer interface are useful when implemented with a clear authority model, but they do not make factual coverage or AI review automatic.

## What to reuse

- A source catalog with editions, permitted use, hashes, precise page locators and subject ownership. Distinguish reference books from book editions produced by this project. Do not assume uploaded PDFs can be sent to third-party providers.
- A coverage matrix linking stable subject, chapter, topic, source and output IDs to evidence, gaps and reviewed dispositions. A checked box or a file count is not proof that a claim is verified.
- Separate independently submitted candidate artifacts, precise base commits, allowed paths, reviewer evidence and conflict decisions. Support both branch-capable and branchless agents via manual copy and paste.
- Per-message copy actions, durable thread IDs, handoff metadata, status history and searchable relationships. Add structured decisions and a versioned contract incrementally.
- Edition manifests and compatibility-aware import as later requirements. Begin by indexing and preserving `polity/book/` and `polity/src/`; do not migrate or overwrite them without an explicit, reversible, tested migration.
- Source rights, privacy, untrusted input rendering, SVG sanitization, path and symlink boundaries, tests for subject isolation, recovery, idempotency, audit history and stale reviews.

## What not to adopt as written

1. **Do not recreate or move the workspace.** `orchestrator/docs/` already has an architecture, app spec, AC, GSD plan and three prepared review packets. `polity-New/` already uses the eight-pillar layout. `polity/book/` and `polity/src/` are canonical existing paths. The proposed `subjects/polity/` and `.system/` trees must not become competing copies.
2. **Do not clone a subject from Polity.** That would copy content, agent assignments and potentially private sources into another subject. Generate from an empty, reviewed template instead. The existing template is a skeleton, not yet an automated generator.
3. **Do not equate a folder with a security boundary.** Subject IDs, authorization and filesystem path and symlink checks are required; a folder name alone cannot guarantee isolation. Shared sources require explicit read-only grants and provenance.
4. **Do not automatically create, change or merge branches.** This Arena session is anchored to its current branch; independent sessions can only use their own permitted branches and paths. Preserve base revisions, conflict checks and explicit operator integration. Per-agent directories alone are not Git branches.
5. **Do not silently edit specs or auditor-owned files.** Blueprints and existing SpecKits are read-only where the subject rules say so. Agent roles and subject ownership come from actual task assignments, not invented role labels. Implementor 1 is Polity-only; Auditor 1 disposes new Polity content findings.
6. **Do not force unrelated examples or cases.** The proposed NJAC connection for the 1773 Act is not automatically relevant. It needs a sourced and explained relation; missing sources or required review mean blocked, not not applicable.
7. **Do not require blanket approval pauses.** Continue independent unblocked work under the user's standing instruction. Preserve explicit review and production gates where required, without inventing a user approval step for every draft.
8. **Do not run destructive temp cleanup.** Preserve durable evidence, review and communication outside `temp/`. Preview and constrain any cleanup to known scratch paths. Every working subfolder needs its direct `temp/`; `_temp/` only in numbered folders does not meet the current rule. The existing checker is not yet recursive.
9. **Do not choose conflicting state authorities.** The proposal that makes the database authoritative while silently mirroring Git needs transactional and conflict semantics. The current proposed contract instead keeps subject documents in versioned files and transactional workflow state in SQLite, with explicit backup, recovery and reconciliation. Either model needs one authority per entity and a tested crash and concurrent-edit policy; two writable mirrors are unsafe.
10. **Do not promise AI integrations or progress percentages.** A registry entry or webhook does not create a provider integration, send a prompt, prove task completion or verify content. The present prototype is single-column with localStorage, prompt copy and JSON export, not the proposed backend or threaded studio.
11. **Do not mandate premature infrastructure.** Next.js, Postgres, Redis, Supabase and workers are possible later options, not requirements or a guarantee of speed. Evaluate a small local-first API and SQLite first against measured needs, privacy and operational costs. Avoid multiple backends until a requirement justifies them.
12. **Do not bulk-copy source books.** Keep citations, rights information and short paraphrases; avoid unnecessary copyrighted extracts or new large files in Git. Keep the existing uploaded resources in place and do not assume their licenses or primary-reference selection.

## Recommended incremental sequence

1. Continue Polity blueprints and source verification; do not block content work on a full platform rebuild.
2. Reconcile the three prepared manual reviewer packets in `orchestrator/docs/communications/THREAD-INDEX.md`. They are prepared, not dispatched or answered.
3. Extend existing product contracts with source and edition catalogs, coverage records and single-authority synchronization rules. Explicitly distinguish planned features from current behavior.
4. Implement a vertical slice using one Polity chapter: registered workspace, durable task and thread records, manual prompt and response, citations, scoped paths and export. Test restart recovery, isolation, concurrent updates and unauthorized writes.
5. Add comparison and consolidation only after artifact identity and revisions are reliable. Add provider adapters or shared infrastructure only when capabilities, permissions and real load justify them.

Do not treat this assessment as an Auditor's report. Send review requests through the existing communication protocol and record real responses before attributing conclusions to another agent.
