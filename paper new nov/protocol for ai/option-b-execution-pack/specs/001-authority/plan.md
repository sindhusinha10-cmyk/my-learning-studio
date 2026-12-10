# Plan 001
Read ../../constitution.md, ../../contracts/* and ../../COORDINATION.md first.
Approach: Extract pure GatePolicy and typed schemas first; adapt legacy consumers only after unit negatives pass. Reuse current SQLAlchemy/Alembic. A exclusively owns integration hotspots.

## Preparation
Refresh authorized baseline and status, inspect existing implementation/tests, identify already-fixed findings, register actual ownership and path map with Chief. Do not copy old audit assumptions into new code. Confirm shared contracts and installed tooling before implementation.

## Implementation sequence
1. Inventory current gate consumers and existing fixes; publish route/service map and old/new decision matrix.
2. Implement typed schemas, immutable manifest hashing and pure evaluator with deny-by-default reasons.
3. Add additive schema migration and versioned evidence/approval commands with actor authorization.
4. Wire existing GateLedger/subject report/runner through shared evaluator; eliminate missing-DB override only with regression evidence.
5. Add transactional outbox/state-change checks and compatibility translations.
6. Request B/D independent gate bypass and arithmetic retest; do not accept self.

## Test strategy
Write failing minimal regression before fix where behavior is defective. Unit contracts, boundary/property tests and isolated integration tests first; then actual service/browser/host evidence. Never use real source bytes in public test fixtures. Run from repo and documented project cwd where entrypoints support both; document unsupported invocation rather than ambiguous failure.

## Compatibility and rollback
Additive schemas and adapters first; no blanket delete/move. Keep an explicit consumer mapping and rollback pointers. Verify backup, dry-run on copy, promote only after parity. New writes may make older code incompatible: rollback must either maintain backward-compatible schema or restore checkpoint and reconcile post-checkpoint events; never discard committed work silently.

## Independent return
Ask assigned non-author reviewer using exact commit/manifest/test commands, not a general 'looks good'. Fix defects under original writer ownership and require new retest. Report blocked capabilities as NOT_RUN with next actual action.
