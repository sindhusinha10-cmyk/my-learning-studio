# Plan 005
Read ../../constitution.md, ../../contracts/* and ../../COORDINATION.md first.
Approach: D authors black-box verification and defects, not production semantic fixes. A authors migration runner; D tests it independently. Three-AI mode assigns reviewers per COORDINATION without self-review. Do not install infrastructure or destructively remediate Git history.

## Preparation
Refresh authorized baseline and status, inspect existing implementation/tests, identify already-fixed findings, register actual ownership and path map with Chief. Do not copy old audit assumptions into new code. Confirm shared contracts and installed tooling before implementation.

## Implementation sequence
1. Prepare isolated synthetic native/Hindi/empty/encrypted/offline fixtures with known hashes and no proprietary text.
2. Build story-to-test traceability and negative contract tests before live integration.
3. Request A migration dry-run/backup/rollback runner; test isolated copy and preserve discrepancy report.
4. Run auth/path/privacy and cross-entrypoint/restart matrix, opening evidence-bound defects to original owners.
5. Observe actual host pilot with Owner-permitted book and distinguish local/sandbox/Windows outcomes.
6. Collect non-author retests, request Chief1/Chief2 disposition, record release held if any essential criterion unknown.

## Test strategy
Write failing minimal regression before fix where behavior is defective. Unit contracts, boundary/property tests and isolated integration tests first; then actual service/browser/host evidence. Never use real source bytes in public test fixtures. Run from repo and documented project cwd where entrypoints support both; document unsupported invocation rather than ambiguous failure.

## Compatibility and rollback
Additive schemas and adapters first; no blanket delete/move. Keep an explicit consumer mapping and rollback pointers. Verify backup, dry-run on copy, promote only after parity. New writes may make older code incompatible: rollback must either maintain backward-compatible schema or restore checkpoint and reconcile post-checkpoint events; never discard committed work silently.

## Independent return
Ask assigned non-author reviewer using exact commit/manifest/test commands, not a general 'looks good'. Fix defects under original writer ownership and require new retest. Report blocked capabilities as NOT_RUN with next actual action.
