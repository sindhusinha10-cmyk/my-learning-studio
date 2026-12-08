# Architecture decision note for cold-start sessions

## Decision state

Option B is the recommended *direction* for this software work: incrementally extract a single domain/state authority behind adapters while preserving the current Studio, converter and local workflow. The earlier Option A (stabilize the current custom server without service extraction) and Option C (distributed workflow) remain alternatives, not permission to rewrite or expand infrastructure. A bounded prior architecture review recommended B; an incoming mail also reports Owner/Chief adoption. Neither is an independently accepted code implementation. Chief must confirm the current route map and record contract v1 before implementation.

## Why incremental modular monolith

- The currently described product is a single local factory serving an existing React Studio and deterministic PDF-to-Markdown worker. Start with the smallest useful real Step0 path.
- Gate logic is distributed across file-backed reports, runner/UI paths, and a separate FastAPI milestone. Reconcile actual code and runtime before choosing an authority.
- A shared pure domain decision with adapters reduces policy drift while retaining the current app and converters. Add routes/schema incrementally and preserve compatibility until actual consumer parity and rollback are proven.
- Distributed queues, cross-host SQLite, paid APIs, browser-session automation, a second UI/server and broad code replacement increase risk without proving the required value. They are out of scope.

## Three options and guardrails

| Option | Summary | Use / constraint |
| --- | --- | --- |
| A: stabilize current server | Keep the existing stdlib HTTP service, file-backed jobs and reports; close only evidenced defects. | Valid containment/fallback and the required first Step0 vertical slice. It does not by itself meet the long-term one-authority goal. |
| B: incremental modular monolith | Extract typed GatePolicy, artifact/job interfaces and one state transaction; keep legacy HTTP routes as adapters while the current UI migrates. FastAPI is a candidate boundary, not a mandate to run a second service. | Recommended only after Chief confirms current paths, ownership, auth, data store and rollback. One authority at a time, no dual write. |
| C: distributed workflow | Multiple services/queues/cross-host workers or agent invocation plane. | Deferred. Requires separate explicit Owner approval, real capability/cost/rights/security evidence and a new migration/recovery plan. |

## Proposed migration sequence

1. Read `CURRENT-SYSTEM-MAP.md`, refresh the actual host/pool and verify existing Step0. One authorized book: reuse exact valid MD or run the existing converter; show progress, read, download and restart. Do not delay this for a new API/database.
2. Freeze typed gate/data fields and route/service mapping. Specify errors, source hashes, stage-crosswalk hash and trusted reviewer/Owner identity. Treat `/api/v1` and the mail-reported `gate_service` as target proposals until verified.
3. Build a pure evaluator with fail-closed tests beside current code. Existing routes call it through one adapter; no legacy entry point may make a second independent decision.
4. Add additive schema/report storage and run dry-run comparison against a backup copy. Record ambiguous legacy rows; quarantine rather than infer.
5. Migrate one consumer at a time with old/new parity checks. Keep the old path until users and tests confirm parity. Cut over only after rollback and post-checkpoint reconciliation are demonstrated.
6. Enforce exact Step1 hierarchy/Owner TOC before Step2 placement; retain original C1/C2/C3/X, R/A and P/KB gates. Book release remains separate from conversion and software deployment.

The incoming plan proposes `/api/gates -> /api/step0 -> /api/step1`; the fetched source inventory did not find a literal `gate_service`. Do not implement that sequence by assumption. Chief reconciles it with the existing `/api/...` route consumers and the separate `backend/step0_backend/` milestone.

## Evidence and limits

- Earlier local review was bounded at factory source snapshot f5e7355b. It inventoried a large repository and ran targeted/Step1 test selections, but did not manually inspect every historical diff. Its reported 24 PASS / 2 FAIL targeted results and 121 PASS / 1 SKIP Step1 result are historical and must be reproduced on the actual current baseline before repair decisions.
- The refreshed read-only project subtree at `bef2c22ff7b5894157deaba7e321d9e65a7f23aa` was not executed in the earlier snapshot review. `e2eab09768d02621cff88ebad2b014f3cf5b02c1` contains mailbox records with 2026-12-07 timestamps, which are future-dated relative to the current Arena date 2026-11-16. Treat them as a chronology conflict, not evidence of current session activity or completed events. The earlier snapshot did not verify current implementation status or host behavior.
- No software-framework preference overrides the user instruction to deliver usable Step0, preserve raw originals and previous work, protect private corpus data, respect actual owner permissions, avoid no-op fake progress, and require real non-author review.

## Direct repository references

- [Factory source tree](https://github.com/sindhusinha10-cmyk/mp/tree/arena/deepai-master-factory/mppsc%20new%20nov)
- [Existing Step0 documentation](https://github.com/sindhusinha10-cmyk/mp/blob/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/step0/README.md)
- [Current gate/pipeline implementation](https://github.com/sindhusinha10-cmyk/mp/blob/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/step0/subject_pipeline.py)
- [Current separate FastAPI milestone](https://github.com/sindhusinha10-cmyk/mp/tree/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/backend)
