# Feature 005: migration-acceptance
Status: DRAFT_REVIEW_REQUESTED
Owner lane: D (A migration code). Requirements: R10 R11 R12 R14.

## Scope and architecture
D authors black-box verification and defects, not production semantic fixes. A authors migration runner; D tests it independently. Three-AI mode assigns reviewers per COORDINATION without self-review. Do not install infrastructure or destructively remediate Git history.

## User stories and acceptance

### US17: Safe reconciled migration
Priority: P0 unless requirement register marks P1.
As integrator I want dry-run comparison and rollback before authority cutover.

Acceptance: Migration reports old/new counts, stable IDs, hash mappings, unknowns, conflicts and approval provenance. Ambiguous records quarantine without guessing. A real rehearsal proves backup restoration; one writer at cutover; old bytes preserved.
Verification: Injected duplicate/conflict/stale report cases, failed migration and restore drill against isolated copy.

### US18: Independent negative acceptance
Priority: P0 unless requirement register marks P1.
As Owner I want a real non-author tester to try bypass and restart cases.

Acceptance: Test plan covers all acceptance criteria and records PASS/FAIL/NOT_RUN with exact code/config/manifests. Essential failure blocks acceptance. Reviewer session distinct from implementation contributors; no self-written approval.
Verification: Run matrix in VERIFICATION-MATRIX.md with logs/redacted artifacts and actual signed transport return.

### US19: Actual target-host demonstration
Priority: P0 unless requirement register marks P1.
As Owner I want the real application running where I use it, not only a claimed URL.

Acceptance: Record host/OS/command/process/port, authorized book source and actual browser route. Demonstrate convert/reuse/progress/preview/download/restart. Sandbox preview explicitly labeled sandbox, Windows launch NOT_RUN unless observed there.
Verification: Actual-host scripted/manual E2E with hashes and screenshots safe of source/secret disclosures.

### US20: Safe deployment and release
Priority: P0 unless requirement register marks P1.
As Owner I want authentication, source privacy and reproducible rollback before exposing book data.

Acceptance: Unauthorized transcript/path endpoints denied; same-origin client no localhost backend calls. No secret values/corpus bytes added. Prior reported credential exposure has Owner disposition without touching/testing keys. Remaining critical/high essential findings block release.
Verification: Auth/containment/CSRF where cookie auth/network exposure/approved-origin/redaction tests plus scoped Git review.

## Edge/failure policy
Malformed input, wrong subject, unavailable storage, stale hashes, concurrency, unauthorized actors and interrupted jobs stay explicit non-success states. Preserve old outputs. Error details redact private paths. No fixture result proves real corpus fidelity.

## Exit
All story acceptance assertions evidenced and independently reviewed on exact revision. Use checklist.md; an unchecked essential item blocks feature acceptance.
