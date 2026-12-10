# Auto-Run Pipeline Prompt (Subject, Book, Path, or Raw Notes)

Use this prompt whenever the Owner provides a short target such as:
`Follow mppsc new nov/prompts/auto-run-subject-or-book.md for: <SUBJECT | BOOK_NAME | FILE_PATH | RAW_TEXT>`

## 1. Operating Rules & Live Server
- Workspace: `C:\Users\AkshatSinha\Documents\avd\mppsc avd` (branch `arena/deepai-master-factory`).
- Live Factory Studio API: `http://127.0.0.1:8089` (if not running, start `mppsc new nov/step0/server.py --port 8089`).
- Fetch CSRF token from `GET http://127.0.0.1:8089/` (`csrf-token` meta tag) and send `X-Step0-Token` on every `POST`.
- Enforce zero `U+2013` / `U+2014` dashes (`python tools/nodash.py`) and never bypass encrypted PDFs or Owner acceptance gates.

## 2. Step-by-Step Autonomous Execution (Hybrid: API-First + File Verification)

### Phase A: Discovery & Intake
1. Query `GET /api/state` and `GET /api/step0/book-index` (plus `mppsc new nov/runtime/step0/book_md_index.json`).
2. If the target is a **new subject, PDF path, or raw notes** not yet in the catalog:
   - Ask the Owner 2-3 quick clarifying questions first (exam depth, MP-specific focus, preferred visual/storytelling format for final notes).
   - Ingest via `POST /api/step0/ingest` (PDF) or `POST /api/step0/note` (raw text/notes, which skips Step 0) or `POST /api/scan`.

### Phase B: Step 0 + Validation
1. If any readable target book lacks `md_ready: true`, run conversion (`POST /api/start` or `/api/batch-start`).
2. Run deterministic + R2-097 5-question validation (`mppsc new nov/step0/validation_runner.py`). Verify score >= 85 (`READY`).

### Phase C: Step 1 (TOC) + C1 Validation + Owner Gate
1. Run `POST /api/step1/build` and `POST /api/step1/toc/merge`.
2. Verify `C1-01..C1-12` checklist and `GAPS.md` (encrypted books remain explicit blockers).
3. Pause for Owner TOC review/acceptance (`POST /api/step1/toc/accept`) before Step 2.

### Phase D: Step 2 (Source Placement) + C2 Validation
1. Run `POST /api/step2/run-build` (and `POST /api/step2/ai-place` / `apply-ai` or `step2/amend.py` for new notes).
2. Verify `C2-01..C2-12`, conflicts/omissions, and full HTML preview (`GET /api/step2/html?book_id=...`).

### Phase E: Step 3 (Teacher Writing, Research & Rounds 1-4) + Checkers
1. Generate teaching HTML (`POST /api/step3/generate`) following `HISTORY-TEACHING-STYLE-MASTER-SPEC.md` Section 10.1 (curiosity opening, 2-3 line story under every inline SVG, `2020-2024` basic + `post-2024` comprehensive current affairs, MP history/current affairs, separate `.exam-companion-boundary`).
2. Run `POST /api/step3/check` (`missing_facts`, `current_facts`, `mp_coverage`, `image_provenance`, `section_10`) and iterate through Rounds `1..4` via `POST /api/step3/revise` as needed.

### Phase F: Step 4 (Multi-Option Visuals + Assembly + PDF) + Step 5 (Owner Sign-Off)
1. Present `GET /api/step4/visual-options` so the Owner can pick 1, keep all, or comment (`POST /api/step4/select-visuals`).
2. Run `POST /api/step4/assemble` and `POST /api/step4/pdf-proof`.
3. Run `POST /api/step5/manifest` and `POST /api/step5/evaluate`. Stop at `HELD_STEP3` and present the final HTML/PDF + verification report for explicit Owner sign-off (`POST /api/step5/sign-off`).
