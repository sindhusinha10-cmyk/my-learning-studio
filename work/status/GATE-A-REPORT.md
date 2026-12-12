# Gate A Report - economy

Date: 2026-12-12
Repo: arena/deepai-master-factory
Frontend commit: 62fa4142 (Spec 13 two-level Studio UI)

## Verdict

PASS, with one environment-limited exception (Edge headless PDF export, see below).
No code defect found. Drive sync was NOT run: this report is the stop point for
Owner inspection of localhost:5173 and sign-off.

## Checklist

| Item | Result | Evidence |
| --- | --- | --- |
| Pipeline manifest endpoint live in routers/factory_v2.py | PASS | GET /api/v2/books/{slug}/pipeline-manifest returns 7 steps for exam_psc, technical_comic, current_affairs, general (regression test) and live on 127.0.0.1:8089 |
| Manifest matches api_v2_openapi.json | PASS | Path, operationId getPipelineManifest, required fields ok/slug/profile/steps, profile enum and step status enum match |
| 409 active lock collision | PASS | Live: first claim by agent1 acquired; second claim by agent2 returned 409 with conflict true and owner_agent agent1 |
| 423 human_locked write block | PASS | Live: chapter checkpoint with human_locked=1 made lock claim return 423 HUMAN_LOCKED ("Resource is human_locked; AI overwrite blocked") |
| db_store.py Drive-sync boot refusal | PASS | FactoryDBStore(sqlite_path=<tmp>/OneDrive/Books/factory.db) raised RuntimeError (matched hint "onedrive"); booted with FACTORY_ALLOW_DRIVE_SYNC=1 |
| SQLite to Neon dialect check | PASS | 30 passed |
| test_api_ui_contract.py route parity | PASS | 2 tests OK, 100 percent parity |

## Test suites

| Suite | Result |
| --- | --- |
| step0 (tests/) | 176 passed |
| step2 + step4 + contract combined | 219 passed, 1 skipped, 1 failed |
| nodash guard (changed files) | exit 0, no forbidden dashes |
| nodash guard (full lane) | exit 0, 299 files clean |

The single failure is step4/tests/test_pdf_proof.py::test_missing_weasyprint_falls_back_to_edge_and_writes_pdf.
weasyprint is not installed in this environment, and Edge headless exits 0 without writing a PDF
(reproduced directly, including with a fresh --user-data-dir). This is an environment limitation,
not a code regression.

## Owner gates

is_accepted_toc: false (acceptance_status PENDING_M4_REVIEW) in
runtime/step1/economy/skeleton.json, unchanged. The 4 manual Owner gates were not touched.

## Open notes for Owner

- routers/factory_v2.py and studio/contracts/api_v2_openapi.json changes are uncommitted on
  arena/deepai-master-factory.
- economy is not registered in the live subjects table, so its manifest live-returns the
  general profile; profile-specific manifests are covered by the regression tests.
- tools/sync_drive.py was intentionally not run.
