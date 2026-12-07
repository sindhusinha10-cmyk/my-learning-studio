# Tasks 004
All initially unchecked. [P] means safe parallel only within owned files after contracts freeze. Exact user-story, dependency, test-ID and evidence mapping is in ../../TASK-MAP.md; no mapped acceptance is implicit.

- [ ] T004-01: [US13, US14, US21-US24] Publish current stage/criteria/phase crosswalk and immutable metric definitions; no old phase is silently dropped.
  - Depends: W0 contract freeze
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T004-02: Reconcile required book identities and unresolved linked outputs with safe manifest, no guessed mapping.
  - Depends: T004-01
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T004-03: Bind TOC/source/page/coverage/research artifacts and actual returns to StageRun manifests.
  - Depends: T004-02
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T004-04: Implement exact Owner TOC approve/reject/revoke and enforce same policy for direct Step2 calls.
  - Depends: T004-03
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T004-05: Replace fake semantic repair loop with durable task/blocker lifecycle and supported actual adapter returns.
  - Depends: T004-04
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T004-06: Prove controlled dependency invalidation/final review distinction with independent D or rotation review; production content acceptance remains pending.
  - Depends: T004-05
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.

- [ ] T004-07: Author self-check (not independent acceptance), update completion template.
- [ ] T004-08: Actual non-author review, defect repair/disposition and non-author retest.
- [ ] T004-09: Chief integration decision with migration/rollback and remaining risks.
