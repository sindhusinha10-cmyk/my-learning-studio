# Tasks 003
All initially unchecked. [P] means safe parallel only within owned files after contracts freeze.

- [ ] T003-01: Map existing Studio routes/components and choose the current real book view; report host path to Chief.
  - Depends: W0 contract freeze
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T003-02: Implement shared typed client adapter/error handling from frozen API.
  - Depends: T003-01
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T003-03: Build catalog and one-action convert/reuse flow with idempotency and persisted job identity.
  - Depends: T003-02
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T003-04: Build bounded preview/download, truthful status and keyboard/error/focus behavior.
  - Depends: T003-03
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T003-05: Connect real shared gate display/approval and remove production mocks; restrict preview embedding to approved host config.
  - Depends: T003-04
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.
- [ ] T003-06: Run build, component/contract/browser evidence and request A/D non-author usability/gate retest.
  - Depends: T003-05
  - Evidence: exact changed paths/commit, commands and results; story mapping in TRACEABILITY.csv.

- [ ] T003-07: Author self-check (not independent acceptance), update completion template.
- [ ] T003-08: Actual non-author review, defect repair/disposition and non-author retest.
- [ ] T003-09: Chief integration decision with migration/rollback and remaining risks.
