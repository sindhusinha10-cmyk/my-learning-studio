# Tasks 002
All initially unchecked. [P] means safe parallel only within owned files after contracts freeze. Exact user-story, dependency, test-ID and evidence mapping is in ../../TASK-MAP.md.

- [ ] T002-00: [US05, US06, US10, US11] First demonstrate or close only the verified gap in the existing real Step0 one-action/reuse, progress, read/download and restart path before new API/DB work.
  - Depends: W0 current route/host/source authorization only; no new schema or migration prerequisite.
  - Evidence: actual host/OS/process/route, authorized book edition/source hash, reuse/job ID, observed page progress, preview/download hashes and restart result; if unavailable, exact blocker and NOT_RUN.
- [ ] T002-01: Inventory native/OCR entrypoints, private roots and existing output manifests without disk-wide scan.
  - Depends: W0 contract freeze
  - Evidence: exact current paths/engines/safe roots, output manifest hashes, allowed data scope and explicit unknowns; no host-specific paths in public logs.
- [ ] T002-02: Implement hash-addressed artifact publication, page ledger and exact-version reuse.
  - Depends: T002-01
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T002-03: Implement transactional claim/lease/attempt/idempotency service against A schema.
  - Depends: T002-02 and T001-02 frozen schema/contract
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T002-04: Connect converter with cooperative cancellation, errors and progress based on actual observed pages.
  - Depends: T002-03
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T002-05: Repair mirror/materialize root and same-size-skip behavior with dry-run and conflict-safe version preservation.
  - Depends: T002-04
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T002-06: Run real authorized local pilot, capture hashes/locators/redacted evidence and ask C/D for independent recovery retest.
  - Depends: T002-05
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.

- [ ] T002-07: Author self-check (not independent acceptance), update completion template.
- [ ] T002-08: Actual non-author review, defect repair/disposition and non-author retest.
- [ ] T002-09: Chief integration decision with migration/rollback and remaining risks.
