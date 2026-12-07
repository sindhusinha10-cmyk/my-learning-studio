# Plan 003
Read ../../constitution.md, ../../contracts/* and ../../COORDINATION.md first.
Approach: Preserve existing frontend components and design; identify current Step0 entry path first. Use relative /api/v1 client adapter, no production test data fallback. A owns server routes; C owns frontend only.

## Preparation
Refresh authorized baseline and status, inspect existing implementation/tests, identify already-fixed findings, register actual ownership and path map with Chief. Do not copy old audit assumptions into new code. Confirm shared contracts and installed tooling before implementation.

## Implementation sequence
1. Map existing Studio routes/components and choose the current real book view; report host path to Chief.
2. Implement shared typed client adapter/error handling from frozen API.
3. Build catalog and one-action convert/reuse flow with idempotency and persisted job identity.
4. Build bounded preview/download, truthful status and keyboard/error/focus behavior.
5. Connect real shared gate display/approval and remove production mocks; restrict preview embedding to approved host config.
6. Run build, component/contract/browser evidence and request A/D non-author usability/gate retest.

## Test strategy
Write failing minimal regression before fix where behavior is defective. Unit contracts, boundary/property tests and isolated integration tests first; then actual service/browser/host evidence. Never use real source bytes in public test fixtures. Run from repo and documented project cwd where entrypoints support both; document unsupported invocation rather than ambiguous failure.

## Compatibility and rollback
Additive schemas and adapters first; no blanket delete/move. Keep an explicit consumer mapping and rollback pointers. Verify backup, dry-run on copy, promote only after parity. New writes may make older code incompatible: rollback must either maintain backward-compatible schema or restore checkpoint and reconcile post-checkpoint events; never discard committed work silently.

## Independent return
Ask assigned non-author reviewer using exact commit/manifest/test commands, not a general 'looks good'. Fix defects under original writer ownership and require new retest. Report blocked capabilities as NOT_RUN with next actual action.
