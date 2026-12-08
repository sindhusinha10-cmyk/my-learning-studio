# GatePolicy v1
Single domain decision function evaluate(subject_id, stage, manifest_hash, policy_version, caller_context). Same exact call used by API, CLI, runner and legacy adapters. Pure evaluation reads a consistent snapshot; transition commands recheck in transaction to avoid time-of-check/time-of-use approval races.

Return separate fields:
execution_state NOT_RUN/QUEUED/RUNNING/SUCCEEDED/FAILED/INTERRUPTED/CANCELLED;
structural_status NOT_RUN/PASS/FAIL/STALE;
independent_review_status NOT_REQUESTED/PENDING/PASS/CHANGES_REQUIRED/STALE;
owner_approval_status NOT_REQUIRED/PENDING/APPROVED/REJECTED/STALE;
eligibility BLOCKED/ELIGIBLE; reason_codes[], evidence_refs[], manifest_hash, policy_version.
No overloaded accepted boolean. Legacy accepted field may exist only as deprecated explicit release decision with provenance, never three green reports.

Order: reject malformed/unauthorized request; resolve exact subject+stage+manifest; verify required inputs/bytes; validate typed reports and hash dependencies; check reviewer identity/conflicts/exact version and essential defect closure; check reserved Owner approval; enforce upstream requirements. Collect all blockers deterministically sorted, not only the last one.

Stage0: preserve the existing deterministic local converter; exact-version MD may open or be reused while fidelity/review remains pending. Conversion SUCCEEDED is not fidelity VERIFIED. Stage1 requires the full empty TOC/chapter/topic/subtopic hierarchy and whole-book source/syllabus accounting, explicit gaps/exclusions, non-author review/repair, then the Owner decision bound to that exact TOC hash. Stage2 is original-source placement beneath those exact headings with block/page/edition locators, unchanged backups and separately measured extraction/fidelity/utilization; no summaries replace required source passages. Stage2 promotion is blocked until exact Step1 closure and Owner TOC approval; no missing-DB override. Stage3 retains independent research and dated current affairs inside connected teacher explanation, with no forced reader-facing data stage or four-beat template. Stage4 retains meaningful justified visuals, accessible alternatives, static reading/print and one complete Owner-defined end-to-end pilot before scale. Stage5 requires actual independent reviews on the assembled hash, repair/retest of essential defects and a separate Owner release decision. Existing six validation domains, R/A/C/X registers, the K-track, P0-P16 plus four intermediate stops and F1-F7 gate remain linked; no default score threshold can waive a required criterion. Automation can continue on independent ready drafts without promotion.

Essential reason codes: INPUT_MISSING, ROOT_OFFLINE, HASH_MISMATCH, REPORT_MISSING, CHECK_FAILED, REVIEW_PENDING, REVIEW_CONFLICT, REVIEW_UNTRUSTED, REVIEW_STALE, ESSENTIAL_DEFECT_OPEN, OWNER_PENDING, OWNER_REJECTED, APPROVAL_STALE, POLICY_MISMATCH, UPSTREAM_BLOCKED, STORAGE_INTEGRITY_ERROR.
Code/config differences invalidate only according to frozen dependency policy, never arbitrary timestamp changes. Updating a log/queue does not invalidate artifact reviews. Changed relevant bytes with preserved mtime do invalidate them. New approval never mutates old approval; old revision remains recoverable.

Do not simplify six quality domains into keyword scores. Automated SVG/XML/feature checks label themselves diagnostics. A genuine non-author content return is separate. Never assert all content truth from citation marker counts.
