# Plan 004
Read ../../constitution.md, ../../contracts/* and ../../COORDINATION.md first.
Approach: A owns gate/runner/Step1 acceptance integration. B owns evidence identity/placement/repair adapters in separate modules. Chief serializes any Step1 service.py edits. Read EXISTING-CRITERIA-CROSSWALK.md and CURRENT-SYSTEM-MAP.md; reconcile current `mppsc new nov` Stage/route map to the actual R01-R13/A01-A13 and C1/C2/C3/X registers plus K0-K3/P0-P16 before changing labels. The software implements and protects stage eligibility, not the book prose itself.

## Preparation
Refresh authorized baseline and status, inspect existing implementation/tests, identify already-fixed findings, register actual ownership and path map with Chief. Do not copy old audit assumptions into new code. Confirm shared contracts and installed tooling before implementation.

## Implementation sequence
1. T004-01: map current routes, source paths, app store, 077/step boundaries, Owner handover and full C1/C2/C3/X + R/A + K0-K3/P0-P16 inputs. Mark missing or future-dated sources uncertain; freeze denoms with Chief.
2. T004-02: reconcile each required book/edition and unresolved linked output using safe ID/hash manifests; no fuzzy joins or guessed source locators.
3. T004-03: implement immutable source block/page/printed-label/topic placement and differentiate extraction, fidelity and utilization. Keep Step2 promotion blocked without exact approved Step1 TOC.
4. T004-04: implement the full empty Step1 hierarchy, draft/reject/revoke exact-hash Owner TOC, and enforce the same policy on browser, API, CLI and runner.
5. T004-05: preserve real independent repair/retest. Enforce Step3 dated research/connected-teaching policy, Step4 meaningful visuals/static reader/complete Owner-defined pilot before scale, and Step5 exact-version independent plus Owner release state. Do not author the chapter as an engineering test fixture.
6. T004-06: use V21-V26 and V33-V37 to prove downstream invalidation, final review, original question/KB crosswalk and no bypass. Require a non-author return; content acceptance itself remains pending.

## Test strategy
Write failing minimal regression before fix where behavior is defective. Unit contracts, boundary/property tests and isolated integration tests first; then actual service/browser/host evidence. Never use real source bytes in public test fixtures. Run from repo and documented project cwd where entrypoints support both; document unsupported invocation rather than ambiguous failure.

## Compatibility and rollback
Additive schemas and adapters first; no blanket delete/move. Keep an explicit consumer mapping and rollback pointers. Verify backup, dry-run on copy, promote only after parity. New writes may make older code incompatible: rollback must either maintain backward-compatible schema or restore checkpoint and reconcile post-checkpoint events; never discard committed work silently.

## Independent return
Ask assigned non-author reviewer using exact commit/manifest/test commands, not a general 'looks good'. Fix defects under original writer ownership and require new retest. Report blocked capabilities as NOT_RUN with next actual action.
