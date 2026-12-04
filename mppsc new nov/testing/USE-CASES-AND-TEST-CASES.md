# Use Cases & Positive / Negative Test Cases (`mppsc new nov/testing/`)

## 1. Use Cases

| ID | Use Case | Actor | Scope |
| :--- | :--- | :--- | :--- |
| **UC-01** | Step 0 Catalog & Book-to-MD Discovery | Owner / AI | `book_md_index.json`, `/api/state`, `/api/catalog`, `/api/step0/book-index` |
| **UC-02** | Step 0 Security & Access Control | Owner | `127.0.0.1` binding, `X-Step0-Token` CSRF protection, encrypted PDF non-bypass |
| **UC-03** | Step 1 Consolidated TOC & `C1-01..C1-12` Gate | Owner / AI | `/api/step1/state`, `/api/step1/build`, `/api/step1/toc/merge`, `/api/step1/toc/accept` |
| **UC-04** | Step 2 Source Placement & `C2-01..C2-12` + Full HTML | Owner / AI | `/api/step2/state`, `/api/step2/html`, `_require_gate()` |
| **UC-05** | Step 3 Teacher Writing, Rounds 1-4 & Section 10 Checkers | Owner / AI | `writer.py`, `revisions.py`, `run_all.py`, `/api/step3/revise` |
| **UC-06** | Step 4 Multi-Option Visual Approval, Assembly & PDF Proof | Owner | `visual_options.py`, `assemble.py`, `pdf_proof.py`, `/api/step4/*` |
| **UC-07** | Step 5 Fail-Closed Acceptance Gate | Owner / Auditor | `acceptance_gate.py`, `/api/step5/manifest`, `/api/step5/sign-off` |
| **UC-08** | Modern History End-to-End Book Production | Owner / AI | Full pipeline `Step 0 -> Step 1 -> Step 2 -> Step 3 -> Step 4 -> Step 5` |

---

## 2. Positive & Negative Test Cases

| TC ID | Type | Scenario | Expected Result | Automated Script |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Positive | Load `book_md_index.json` | `229` books, `227` with verified `book.md` on disk | `test_api_contract.py` |
| **TC-02** | Negative | Encrypted PDFs (`Vision_2021_Ancient_History`, `Vision_2021_Modern_History`) | Marked `FAILED`/`ERROR` encrypted, never `md_ready=true` | `test_api_contract.py` |
| **TC-03** | Positive | Live `GET` endpoints (`/`, `/api/state`, `/api/step0..5/*`) | All return `HTTP 200` with valid JSON / React HTML | `test_api_contract.py` |
| **TC-04** | Negative | `POST /api/step1/toc/merge` without `X-Step0-Token` | Fails closed with `HTTP 403` | `test_api_contract.py` |
| **TC-05** | Negative | `GET /api/step2/html?book_id=../bad` (invalid/traversal `book_id`) | Rejected with `HTTP 400` | `test_api_contract.py` |
| **TC-06** | Positive | Step 1 `C1-01..C1-12` & Step 2 `C2-01..C2-12` definitions | Both contain 12 structured criteria items | `test_api_contract.py` |
| **TC-07** | Negative | Step 2 placement before Step 1 Owner acceptance | Raises `GateError` (`STEP1_NOT_ACCEPTED`) | `test_pipeline_e2e_modern.py` |
| **TC-08** | Positive | Modern History E2E `Step 3 -> Step 4 -> Step 5` in isolated `tmp_path` | Generates static HTML, checks Section 10, selects visuals, assembles `book.html`, renders PDF (if engine available) | `test_pipeline_e2e_modern.py` |
| **TC-09** | Negative | Step 3 chapter with em-dash (`U+2014`) or missing MP context | Section 10 / `mp_coverage` checker flags failure | `test_pipeline_e2e_modern.py` |
| **TC-10** | Negative | Step 5 `acceptance_gate.py` without `owner_acceptance.json` | Fails closed with `HELD_STEP3` (never auto-accepts) | `test_pipeline_e2e_modern.py` |
| **TC-11** | Positive | Step 5 `acceptance_gate.py` with valid manifest, checkers, and Owner sign-off | Returns `ACCEPTED` | `test_pipeline_e2e_modern.py` |
| **TC-12** | Positive | React UI bundle & Matte Light/Dark CSS variables | Serves `index.html` with `csrf-token`, `[data-theme="light"]`, `[data-theme="dark"]` | `test_ui_e2e.py` |
| **TC-13** | Negative | Non-existent API route `GET /api/does-not-exist` | Returns `404` JSON error | `test_ui_e2e.py` |
