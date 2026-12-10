# Feature 001: authority
Status: DRAFT_REVIEW_REQUESTED
Owner lane: A. Requirements: R01 R02 R08.

## Scope and architecture
Extract pure GatePolicy and typed schemas first; adapt legacy consumers only after unit negatives pass. Reuse current SQLAlchemy/Alembic. A exclusively owns integration hotspots.

## User stories and acceptance

### US01: Consistent gate decision
Priority: P0 unless requirement register marks P1.
As Owner I want every interface to explain the same stage eligibility so a green card cannot conceal a blocked run.

Acceptance: Given the same subject/stage/manifest and evidence, when UI, API, CLI and runner evaluate, then fields and reason codes agree. Missing report returns REPORT_MISSING; empty JSON never passes.
Verification: Parity matrix plus malformed, unknown stage and conflicting legacy records.

### US02: Artifact-bound review and approvals
Priority: P0 unless requirement register marks P1.
As Owner I want approval tied to the exact version I saw so later changes cannot inherit acceptance.

Acceptance: Given a valid approval, when one dependent byte changes with mtime preserved, then APPROVAL_STALE blocks transition. Touching a queue log leaves the same manifest eligible. Old approval remains retrievable.
Verification: Hash mutation, irrelevant touch, transaction race, reviewer conflict and unauthorized Owner endpoint tests.

### US03: One transactional authority
Priority: P0 unless requirement register marks P1.
As integrator I want one state writer so JSON/BookState disagreements cannot change policy.

Acceptance: Given migrated state, when either legacy or new route commands a transition, then it calls the same domain service and commits state+outbox once. Missing legacy DB returns blocker or migration need, never disables policy.
Verification: Same operation through both facades; forced rollback; no_book_state.db bypass removal assertion.

### US04: Typed evidence not prose scores
Priority: P0 unless requirement register marks P1.
As reviewer I want numeric evidence enforced so a summary cannot manufacture coverage.

Acceptance: Given ok=true and numerator=1 denominator=100 threshold=90, then check fails. id/check/name legacy aliases normalize at adapter only; missing typed facts stay NOT_RUN. books catalog summary alone cannot pass.
Verification: Property/boundary tests for zero denominator, contradictory ratios, duplicate checks, N/A and unknown schema.

## Edge/failure policy
Malformed input, wrong subject, unavailable storage, stale hashes, concurrency, unauthorized actors and interrupted jobs stay explicit non-success states. Preserve old outputs. Error details redact private paths. No fixture result proves real corpus fidelity.

## Exit
All story acceptance assertions evidenced and independently reviewed on exact revision. Use checklist.md; an unchecked essential item blocks feature acceptance.
