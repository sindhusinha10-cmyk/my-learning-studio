# Plan 002
Read ../../constitution.md, ../../contracts/* and ../../COORDINATION.md first.
Approach: Call existing converter/worker through a small service interface. Do not rewrite extraction engines first. A wires shared routes. Worker process has explicit lifecycle/lease; no startup/admin persistence.

## Preparation
Refresh authorized baseline and status, inspect existing implementation/tests, identify already-fixed findings, register actual ownership and path map with Chief. Do not copy old audit assumptions into new code. Confirm shared contracts and installed tooling before implementation.

## Implementation sequence
0. T002-00 first: exercise the current real Step0 on one Owner-authorized book using the existing route and converter. Open exact existing MD if valid; otherwise run the real one-click job. Observe progress, preview, download and restart. Fix only a verified gap in the owned component. Do not wait for API/DB consolidation. If the actual host/book is inaccessible, record NOT_RUN and keep advancing synthetic/isolated work.
1. Inventory native/OCR entrypoints, private roots and existing output manifests without disk-wide scan.
2. After A freezes compatible fields, implement hash-addressed artifact publication, page ledger and exact-version reuse.
3. Implement transactional claim/lease/attempt/idempotency service behind the agreed adapter; do not replace existing working state until parity and rollback are proven.
4. Connect the existing converter with cooperative cancellation, errors and progress based on actual observed pages.
5. Repair mirror/materialize root and same-size-skip behavior with dry-run and conflict-safe version preservation.
6. Run the real authorized pilot/recovery retest; capture hashes/locators/redacted evidence and request an independent C/D review.

## Test strategy
Write failing minimal regression before fix where behavior is defective. Unit contracts, boundary/property tests and isolated integration tests first; then actual service/browser/host evidence. Never use real source bytes in public test fixtures. Run from repo and documented project cwd where entrypoints support both; document unsupported invocation rather than ambiguous failure.

## Compatibility and rollback
Additive schemas and adapters first; no blanket delete/move. Keep an explicit consumer mapping and rollback pointers. Verify backup, dry-run on copy, promote only after parity. New writes may make older code incompatible: rollback must either maintain backward-compatible schema or restore checkpoint and reconcile post-checkpoint events; never discard committed work silently.

## Independent return
Ask assigned non-author reviewer using exact commit/manifest/test commands, not a general 'looks good'. Fix defects under original writer ownership and require new retest. Report blocked capabilities as NOT_RUN with next actual action.
