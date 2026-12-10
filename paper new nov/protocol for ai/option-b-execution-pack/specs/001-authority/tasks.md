# Tasks 001
All initially unchecked. [P] means safe parallel only within owned files after contracts freeze.

- [ ] T001-01: Inventory current gate consumers and existing fixes; publish route/service map and old/new decision matrix.
  - Depends: W0 contract freeze
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T001-02: Implement typed schemas, immutable manifest hashing and pure evaluator with deny-by-default reasons.
  - Depends: T001-01
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T001-03: Add additive schema migration and versioned evidence/approval commands with actor authorization.
  - Depends: T001-02
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T001-04: Wire existing GateLedger/subject report/runner through shared evaluator; eliminate missing-DB override only with regression evidence.
  - Depends: T001-03
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T001-05: Add transactional outbox/state-change checks and compatibility translations.
  - Depends: T001-04
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T001-06: Request B/D independent gate bypass and arithmetic retest; do not accept self.
  - Depends: T001-05
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.

- [ ] T001-07: Author self-check (not independent acceptance), update completion template.
- [ ] T001-08: Actual non-author review, defect repair/disposition and non-author retest.
- [ ] T001-09: Chief integration decision with migration/rollback and remaining risks.
