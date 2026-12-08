# Data model v1: normative semantics

Feature 006 mapping, proposal, and checkpoint record shapes are proposed separately in `contracts/mapping-workbench-resume.md`. That file is **not frozen** and does not authorize a second DB, event log, task pool, or store. The current authority must be identified before applying it.
Reuse existing SQLAlchemy/Alembic rather than creating a second independent DB. SQLite transactions on one local host; WAL and busy timeout configured and tested. Never sync a live SQLite file across hosts. A target module path is not permission to overwrite old data.

## Records
- Subject: stable id/slug + labels/aliases; unknown alias returns ambiguity, never chooses a subject by substring.
- BookEdition: stable book_id, subject_id, title, edition/language, required_in_scope, identity_status. A source path is an alias, not identity.
- SourceArtifact: artifact_id, book_id, SHA256 of exact bytes, size, detected format, rights status, private storage key, observed availability AVAILABLE/OFFLINE/UNKNOWN/MISSING_CONFIRMED. Distinguish local observation from global absence.
- TranscriptVersion: id, source_hash, md_hash, page_ledger_hash, extractor/config/code versions, extraction_mode NATIVE/OCR/MIXED, fidelity_status UNREVIEWED/PARTIAL/VERIFIED/REJECTED, parent_version, created_at.
- PageLedger: immutable rows with pdf_sheet_index (1-based), observed printed label or null, method, status, text hash, warning codes. Never infer printed page number from another edition. Blank pages can be legitimate with explicit disposition.
- Job: UUID, operation, book_id, input_manifest_hash, idempotency_key, state, created/updated, attempt_count, max_attempts, lease_owner/expires, cancellation_requested. Unique idempotency key scoped to actor/operation, rejects different payload reuse.
- Attempt: UUID, job_id, number, worker_session, started/finished, heartbeat, error_code, retry_class, output_manifest_hash. Unique active lease through DB transaction; attempt logs private/redacted.
- StageRun: UUID, subject_id, application_step (numeric value only where confirmed by the actual app authority), source_system_stage_id/label, crosswalk_status, manifest_hash, execution_state, code/config/policy identifiers, approved_stage_crosswalk_hash, linked_original_phase_ids/077_contract_ids. A 0..5 value from a separate/factory snapshot is not a canonical stage map; do not synthesize a mapping before Chief/Owner confirms it. Application navigation steps never rename or complete original P0-P16/K0-K3/077 acceptance records. Input/output manifests immutable.
- Manifest: schema_version, sorted canonical dependency list (logical role, id, byte hash), output list, version metadata. Hash UTF-8 canonical JSON with sorted keys and explicit schema version. Do not embed absolute host paths in public responses.
- EvidenceReport: id, run_id, kind, check rows, manifest_hash, evaluator_kind AUTOMATED/SESSION, actual actor/session when applicable, created_at, policy_version. Immutable after submission.
- ReviewReturn: id, task_id, reviewer_session_id, conflict declaration, role, artifact_manifest_hash, verdict, defects and disposition links. Identity verification from Chief/session transport; request body cannot self-grant trust.
- Approval: id, subject/application_step, decision_type (`TOC_ACCEPT`, `BOOK_RELEASE`, or other Owner-frozen action), artifact_manifest_hash, stage_crosswalk_hash, action, authorized Owner actor, issued_at, reason; append-only revocation event. Client cannot set approver identity arbitrarily. A TOC accept and a final book release are different decisions.
- Event/outbox: id, entity/type/version, redacted payload, created_at, delivery/consumption status. Commit state and outbox atomically.

## Typed checks and defect lifecycle
Check: check_id, applicability REQUIRED/NOT_APPLICABLE, evidence_refs, numerator/denominator or null, comparator/threshold or null, outcome PASS/FAIL/NOT_RUN, severity and reason. Numeric ranges and arithmetic validated. N/A requires approved policy reason. A text summary is never a metric.
Defect: id, severity, essential flag, affected hashes, actual owner, disposition OPEN/FIXED/AUTHORIZED_EXCEPTION/REJECTED_WITH_REASON, repair_manifest and non-author retest. Essential source/rights/approval defects cannot be averaged away.

## Transaction and publication invariants
Artifact publish: private temporary file -> verify hash/size -> atomic rename within storage filesystem -> DB references + outbox transaction. Crash before DB commit leaves identifiable orphan for non-destructive reconciliation, not success. Never DB-success with missing output bytes; reads verify availability and mark integrity failure.
Concurrent artifact publish uses unique hash key; same bytes deduplicate, same-size different bytes create new version. Relative storage keys only. Preserve prior revisions. Rollback restores pointers/state from backup and keeps newer orphan outputs quarantined for reconciliation, never deletes originals.
