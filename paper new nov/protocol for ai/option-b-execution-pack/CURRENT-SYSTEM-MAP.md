# Current-system map and safe baseline

This is a read-only source map for implementation planning, not a live-host audit, test result, task claim, or confirmation that any AI session is active.

## Snapshot inspected

- Factory ref observed: `refs/remotes/origin/arena/deepai-master-factory` at `e2eab09768d02621cff88ebad2b014f3cf5b02c1`.
- The project subtree `mppsc new nov/` had no diff between that mail-tip and `bef2c22ff7b5894157deaba7e321d9e65a7f23aa`; source snippets/path inventory below therefore refer to the latter code state, with `e2eab...` as the fetched factory snapshot containing later mailbox state.
- Git commit and incoming-mail timestamps in that snapshot say 2026-12-07, later than the controlling session date 2026-11-16 UTC. A sandbox shell clock also returned `2026-12-07T12:11:18Z`, which conflicts with the controlling date and is not used to revise it. The chronology mismatch is unresolved; treat all such timestamps and claims of current liveness as unverified and ask Chief to reconcile against the actual host/pool. Do not treat a future-dated record as an observed running session.
- No server/browser/Windows host was launched or tested by this specification-writing work. No implementation tests were run on the new tree.

## Application layout actually present in the fetched factory tree

Repo project root is `mppsc new nov/` (spaces are part of the path).

| Area | Fetched paths and observed role | Safe integration rule |
| --- | --- | --- |
| Existing Studio UI | `frontend/src/App.jsx`, `frontend/src/views/Step0View.jsx`, `Step1View.jsx` through `Step5View.jsx`, `frontend/src/lib/api.js`, `frontend/src/lib/subjects.js` | Preserve the existing app and its subject/stage navigation. The client uses relative API paths and a CSRF header. C owns UI files. |
| Existing local service | `step0/server.py`, `step0/worker.py`, `step0/orchestration.py`, `step0/README.md`, `step0/test_step0.py`, `step0/test_server_routes.py`, `step0/test_subject_pipeline.py`, `step0/test_subject_api.py`, `step0/test_story_acceptance_s0.py` | This is the described private deterministic converter and a large stdlib HTTP handler. Its current code binds loopback. Do not replace the converter or open it to an Arena preview until an approved auth/origin/storage plan is tested. A README description is not a live-host demonstration. |
| Current stage/report layer | `step0/subject_pipeline.py`, `step0/subject_reports.py`, `step0/validation_runner.py`, `step0/step0_status_store.py`, `step1/service.py`, `step5/acceptance_gate.py`, `pipeline_runner.py` | These are current integration hotspots. A is sole editor of gate/runner integrations; isolated adapter work must not mutate them concurrently. Preserve C1/C2/C3/X and original question/KB structures. |
| FastAPI milestone | `backend/README.md`, `backend/step0_backend/{app.py,models.py,config.py,inventory.py,book_state.py}`, Alembic migrations, `backend/tests/` | This is a separate Step0 FastAPI milestone, not proven to be the active Studio server. Its README says the catalog, existing-transcript registration, preview and download exist and other planned operations return 501. Do not switch the UI to it until live conversion/job/compatibility parity is proven. |
| UI development proxy | `frontend/vite.config.js` proxies `/api` to `127.0.0.1:8089`; Step0 README describes a private run on port 8088, tests mention 8089, and `step0/server.py` defaults to 8090 | These different development/test defaults need Chief reconciliation. They are not an accepted production URL. Browser-facing preview code must not call a browser-local backend. |
| Existing validation tests | `step1/tests/test_subject_scoping_and_gate_staleness.py`, `step0/tests` listed above, `testing/test_api_contract.py`, `testing/test_ui_e2e.py`, `step5/tests/test_acceptance_gate.py`, `step5/tests/test_gate_canonical_reports.py` | These paths were seen in the fetched tree, not executed here. Inspect each current test before changing it. A live-server test that skips is NOT_RUN, not PASS. |

## Two implementations are not two authorities

The currently described factory UI talks to the stdlib `step0/server.py` routes. The additional FastAPI package has its own SQLite/Alembic model and local token configuration. The code inventory found `step0/subject_pipeline.py` and `step0/subject_reports.py`; a literal `gate_service` module/name was not found in the fetched `mppsc new nov/` subtree. An incoming Option B mail proposes a `gate_service` single authority and an incremental `/api/gates` then `/api/step0` then `/api/step1` route sequence. Treat that as a proposal/report to reconcile, not an existing code fact.

**Required order:** map actual running UI, process, host, roots, auth, data stores and route consumers; identify the real single current authority; prove one real existing Step0 conversion/reuse path; then extract/share the gate domain behind legacy adapters. No third competing server, no destructive migration, and no fast cutover just to match a proposed framework.

`/api/v1` in `contracts/api.md` is a candidate *versioned target contract*, not permission to immediately rename or replace current `/api/...` routes. Chief must decide whether to adopt that prefix or keep compatible current routes, and publish one route-to-service mapping before parallel implementation. The reported `/api/gates -> /api/step0 -> /api/step1` can be used only after its implementation, auth and backward-compatibility are inspected.

## Current Step0 and active work claims

The fetched `step0/README.md` describes an existing private, deterministic one-action flow: inventory authorized roots; open an existing version or inspect/generate Markdown; local native/OCR/MIXED routing; inspect real page/job state; preview/download output and ledger; keep prior versions; reconcile interrupted jobs. It explicitly limits fidelity claims and says Windows process-tree cleanup needs actual host verification. These are implementation-document claims, not proof the tool is currently running or that any corpus-wide acceptance passed.

An unread mail record `c75e2a4f938c4de4ab4abc1fc0e61cde` reports an earlier S0 staleness fix and says Modern History was 26/27 with the Grover source still absent from extracted Markdown at that time. A second record `27154a04e4e84dfeb1abb9143596dca5` reports an Antigravity task to resolve that source and rebuild Step1 TOC, with other production lanes assigned to Legion/Kilo/AGNT. Their record timestamps are future-dated relative to this session date. **Do not redo, reset, scan destructively, overwrite, or mark these tasks done.** Chief must inspect the live pool, exact report hashes and actual source authorization, reconcile ownership, and tell the engineering lanes which parts are already fixed or actively owned.

The pack's A/B/C/D lanes concern bounded software integration and independent verification; they do not replace existing authoring squads or claim their work. Do not assign Step2/3 book production or raster generation as a duplicate engineering task. Preserve actual pool stories and their owner/status; Chief maps these feature/story IDs into the existing pool only after overlap review.

## Baseline commands for actual owners (not run here)

1. Refresh the authorized runtime/checkout and inspect `git status`; do not reset/clean or overwrite dirty content. Confirm the actual branch/session and current pool record.
2. Read `step0/README.md`, `step0/test_step0.py` instructions, backend README, current `frontend/package.json`, root/step manuals and `EXISTING-CRITERIA-CROSSWALK.md` before choosing commands.
3. The Step0 README documents a private server invocation with explicit `--source-root` and `--storage` options and describes `PYTHONPATH=<approved dependency directory> python "mppsc new nov/step0/test_step0.py"`; use actual private configured roots, never copy a host-specific path into mail or code. A documented nine-test report is not this session's result.
4. The FastAPI README documents, from `mppsc new nov/backend/`, `python -m pytest -q tests`. This tests that milestone only; it does not prove the active Studio uses it or conversion is implemented.
5. `npm run build` from `mppsc new nov/frontend/` is the package script. Run only with already available authorized dependencies; do not install or update dependencies without Chief/Owner authorization. It proves buildability, not browser workflow.
6. Run current Step1/Step5 contract and negative tests using their repository instructions. Record exact commit, environment, command, skip reasons and exit. Do not infer live E2E from skipped tests.

For each command first inspect the actual current branch's README and dependency setup; paths or tests may have changed since this read-only snapshot. New acceptance tests live beside existing module tests or in the agreed isolated `tests/option_b/` namespace. No private transcripts, credentials, live runtime files or original books belong in test output or Git.

## Direct source references at the read-only factory snapshot

- [Factory repository](https://github.com/sindhusinha10-cmyk/mp/tree/arena/deepai-master-factory/mppsc%20new%20nov)
- [Step0 current README](https://github.com/sindhusinha10-cmyk/mp/blob/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/step0/README.md)
- [Step0 HTTP server](https://github.com/sindhusinha10-cmyk/mp/blob/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/step0/server.py)
- [Studio Step0 view](https://github.com/sindhusinha10-cmyk/mp/blob/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/frontend/src/views/Step0View.jsx)
- [Gate/report service](https://github.com/sindhusinha10-cmyk/mp/blob/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/step0/subject_pipeline.py)
- [FastAPI milestone README](https://github.com/sindhusinha10-cmyk/mp/blob/bef2c22ff7b5894157deaba7e321d9e65a7f23aa/mppsc%20new%20nov/backend/README.md)
