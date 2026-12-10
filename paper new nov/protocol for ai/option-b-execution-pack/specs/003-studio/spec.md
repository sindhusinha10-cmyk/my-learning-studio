# Feature 003: studio
Status: DRAFT_REVIEW_REQUESTED
Owner lane: C. Requirements: R03 R06 R13.

## Scope and architecture
Preserve existing frontend components and design; identify current Step0 entry path first. Use relative /api/v1 client adapter, no production test data fallback. A owns server routes; C owns frontend only.

## User stories and acceptance

### US09: Discover real books
Priority: P0 unless requirement register marks P1.
As Owner I want a subject-filtered catalog with current conversion state so I can work on the intended edition.

Acceptance: Selected subject displays actual API books with distinct AVAILABLE/OFFLINE/UNKNOWN states, no hardcoded example list. Empty/error states offer retry and reason, not fake books.
Verification: Contract fixture component tests and real backend subject/catalog reconciliation.

### US10: Convert and observe
Priority: P0 unless requirement register marks P1.
As Owner I want one prominent convert/open action and truthful job progress.

Acceptance: Double click dispatches one idempotent job. Unknown page total shows indeterminate progress. Terminal failures stop polling and show actionable blocker. Navigation aborts stale requests; reopening recovers actual job.
Verification: Keyboard-only flow, duplicate click, delayed/out-of-order responses, disconnect/reconnect and tab-reopen tests.

### US11: Read and download result
Priority: P0 unless requirement register marks P1.
As Owner I want usable MD preview/download with source/page/fidelity context.

Acceptance: Actual transcript displays non-ASCII/Hindi without corruption, version/hash/status visible; download bytes hash equals referenced MD. Long book uses bounded paging, not unbounded DOM or whole-file fetch requirement.
Verification: Unicode, huge fixture bounded preview, streaming cancellation, older-version read and actual native result comparison.

### US12: Understand gates and approve exact version
Priority: P0 unless requirement register marks P1.
As Owner I want checks/reviews/approval shown separately so conversion complete is not book accepted.

Acceptance: UI displays structural, independent review and Owner state with reasons. Approval action identifies exact manifest, requires actual authorized Owner and refreshes stale versions. Missing/blocked gate keeps downstream action disabled AND backend enforces it.
Verification: Accessible labels/focus/error announcements, 403/409 states, mocked PASS with OWNER_PENDING and live gate parity.

## Edge/failure policy
Malformed input, wrong subject, unavailable storage, stale hashes, concurrency, unauthorized actors and interrupted jobs stay explicit non-success states. Preserve old outputs. Error details redact private paths. No fixture result proves real corpus fidelity.

## Exit
All story acceptance assertions evidenced and independently reviewed on exact revision. Use checklist.md; an unchecked essential item blocks feature acceptance.
