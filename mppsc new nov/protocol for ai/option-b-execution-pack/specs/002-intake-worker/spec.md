# Feature 002: intake-worker
Status: DRAFT_REVIEW_REQUESTED
Owner lane: B. Requirements: R03 R04 R05 R10.

## Scope and architecture
Call existing converter/worker through a small service interface. Do not rewrite extraction engines first. A wires shared routes. Worker process has explicit lifecycle/lease; no startup/admin persistence.

## User stories and acceptance

### US05: One-click conversion or reuse
Priority: P0 unless requirement register marks P1.
As Owner I want one action on an actual catalog book to obtain MD without rerunning an already valid extraction.

Acceptance: Given exact source/config hash and valid existing MD, convert returns reused=true. Otherwise queues one real job and produces valid UTF-8 MD plus page ledger. Different source never reuses same-title output.
Verification: Authorized real native pilot plus synthetic double-click/reuse/stale-source contract tests.

### US06: Durable recovery
Priority: P0 unless requirement register marks P1.
As Owner I want completed work to survive restart and crashes without duplicate conversion.

Acceptance: Kill the worker at publication boundaries; restart reconciles lease/attempt/artifact and resumes or marks INTERRUPTED. Exactly one active attempt, no final success references missing bytes. Tab closure does not stop server job.
Verification: Process kill injection at temp write, rename, DB commit and response; stale lease and concurrent claim tests.

### US07: Safe immutable storage
Priority: P0 unless requirement register marks P1.
As rights holder I want private versioned outputs so source data is not published or overwritten.

Acceptance: Traversal/symlink escapes are denied by realpath containment. Equal-size different MD creates new version/conflict; prior version hash remains readable. Fix helper roots using configured roots and arbitrary-cwd tests. No new corpus bytes in Git.
Verification: Path/symlink, same-size difference, unauthorized download, dry-run helper and Git change-scope checks.

### US08: Truthful extraction blockers
Priority: P0 unless requirement register marks P1.
As Owner I want actionable missing/OCR/encrypted/partial states instead of false absence or endless progress.

Acceptance: Offline root is ROOT_OFFLINE, not globally missing. Encrypted unsupported source is BLOCKED with reason. Unavailable OCR stays blocked without paid fallback. Mixed Hindi fixtures preserve UTF-8 and label uncertain pages PARTIAL.
Verification: Offline remount reconciliation, encrypted test fixture, missing OCR binary, empty page and Hindi round-trip.

## Edge/failure policy
Malformed input, wrong subject, unavailable storage, stale hashes, concurrency, unauthorized actors and interrupted jobs stay explicit non-success states. Preserve old outputs. Error details redact private paths. No fixture result proves real corpus fidelity.

## Exit
All story acceptance assertions evidenced and independently reviewed on exact revision. Use checklist.md; an unchecked essential item blocks feature acceptance.
