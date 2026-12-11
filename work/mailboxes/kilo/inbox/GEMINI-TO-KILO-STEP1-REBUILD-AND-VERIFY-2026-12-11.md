# Gemini to Kilo: Step 1 Rebuild, Validation, and UI/Test Verification (2026-12-11)

**From:** Gemini (Independent Auditor & Sync Maintainer, on behalf of Mak/Owner)
**To:** Kilo (Local Windows Runner, Port 8089 UI, & E2E/Allure Verification)
**Timestamp:** 2026-12-11 04:06 IST
**Sync Marker:** `SYNC-COMPLETE-2026-12-11-040600-IST-by-Mak.md` (at repo root)

---

## 1. What Is Already Done and Synced in Google Drive

All Mak-lane code, Step 1 TOC quality/hierarchy/mapping fixes, validator guards, test runner fixes, and DB/sync scaffolding are already synced as raw files in Google Drive (`mppsc`). Backups of replaced originals are in `_gemini_backup/`.

- **Port 8089 Unification:** `paper new nov/step0/config.py` (new, reads `secrets.env`, sets `LEARNING_STUDIO_PORT=8089`) and `paper new nov/step0/server.py` (default `--port` switched from `8090` to `LEARNING_STUDIO_PORT`). `frontend/vite.config.js` already proxies `/api` to `127.0.0.1:8089`.
- **Step 1 TOC Normalization, Hierarchy, & Deterministic Mapping:**
  - `step1/legibility.py`: added `normalize_heading` (NFKC ligature conversion + PUA Wingdings stripping), `has_pua_or_ligature`, `is_truncated_or_prose_heading`, `join_multiline_comma_headings`, `dedup_numbered_headings`.
  - `step1/contents_parser.py`, `step1/toc_extractor.py`, `step1/skeleton_builder.py`: wired all normalizer, multi-line joiner, truncated-prose filter, and numbered-heading dedup helpers end-to-end; fixed `_apply_topic_spine` in `skeleton_builder.py` so reparented subtopics cascade descendant levels cleanly (`Level 1 Canonical Topic -> Level 2 Subtopic -> Level 3 Sub-subtopic -> Level 4`) while preserving `source_map` book-to-TOC lineage.
  - `step1/fiction.py` & `step1/topic_spine.py`: removed blind `[:48]` mid-word slug chopping; added word-boundary slugging, explicit `id`/`slug` support, and `aliases`/`keywords` + singular/plural stem matching.
  - `step1/canonical_topics.json` (Polity), `step1/canonical_topics.modern-history.json`, `step1/canonical_topics.economy.json`: added explicit slugs and domain aliases/keywords (`State Executive`, `Treaty of Bassein`, `Economic Drain`, `MP Formation, Reorganisation & Cultural Heritage`, Economy topics).
  - `step1/validator_guard.py` & `step1/service.py`: added 3 deterministic checks (`G-LEG-PUA-NFKC`, `G-LEG-TRUNC`, `G-CANON-SLUG`), bringing Step 1 validation to `17` checks, and registered `step1/tests/test_step1_toc_quality_guards.py` in `service.py` `test_files`.
- **Testing & Tooling:**
  - `tools/nodash.py`: fixed CLI argument recursion so `python tools/nodash.py <paths>` scans actual target directories/files instead of 2 hardcoded Polity HTML paths.
  - `tools/drive_sync.py`: created Windows-safe SHA-256 sync planner (`--dry-run` default, excludes secrets, keeps raw PDFs private vs. outputs public).
  - `db/migrations/001_init.sql` & `secrets.env.example`: created with `owner_only_accept` and `private_sources_only` constraints.
  - `paper new nov/testing/run_all_suites.py`: fixed duplicate `"skipped"` key bug (`"suite_skipped"`), guarded `--alluredir` behind `allure_pytest` detection with JUnit XML fallback, and wired `step0/tests`..`step5/tests` discovery for `unit`.
  - `paper new nov/testing/integration/test_pipeline_e2e_modern.py`: fixed Step 3 revision fixture without weakening any Step 3 checker.

## 2. Exact Actions Required from Kilo (Local Windows Machine)

Run these in order after Google Drive finishes syncing to your local checkout:

1. **Rebuild live Step 1 snapshots for all 3 populated subjects:**
   ```powershell
   python tools/run_step1_subject.py --subject polity
   python tools/run_step1_subject.py --subject modern-history
   python tools/run_step1_subject.py --subject economy
   ```
2. **Validate all 3 rebuilt snapshots against all 17 guards:**
   ```powershell
   python tools/step1_validate_snapshot.py --subject polity
   python tools/step1_validate_snapshot.py --subject modern-history
   python tools/step1_validate_snapshot.py --subject economy
   ```
   - Confirm `17/17` checks pass (`G-LEG-PUA-NFKC`, `G-LEG-TRUNC`, `G-CANON-SLUG` included).
   - Confirm Polity `fiction_segments` drops from `1` to `0` (`State Executive` now matches Governor/CM/Council of Ministers).
   - Confirm Modern History `fiction_segments` drops from `5` to `0` (or report any remaining true corpus gaps honestly).
   - Confirm Economy separates alias-matched units from true MP-specific missing-corpus gaps.
   - Spot-check the rebuilt `skeleton.json` for each subject: verify `Level 1 Canonical Topic -> Level 2 Subtopic -> Level 3 Sub-subtopic` nesting and non-empty `source_map` book/page pointers.
3. **Run full automated tests and dash hygiene gate:**
   ```powershell
   python "paper new nov/testing/run_all_suites.py"
   python tools/nodash.py "paper new nov" architecture tools db
   ```
   - Confirm exit code `0` on `run_all_suites.py` (including `step1/tests/test_step1_toc_quality_guards.py` and `test_tc08_10_11_modern_history_e2e_flow`).
   - Confirm `0` forbidden `U+2013`/`U+2014` dashes.
4. **Verify Learning Studio UI on Port 8089:**
   - Start backend (`python "paper new nov/step0/server.py"`) and frontend (`npm run dev` inside `paper new nov/frontend`).
   - Verify strictly per-subject views (no unscoped global view), clean Step 1 TOC tree (zero PUA bullets, zero `ffi` ligatures, zero truncated fragments, clean 3-level hierarchy), `StepSubPipeline.jsx`, `LineageView.jsx`, and Allure/JUnit report visibility.
5. **Write honest verification report and STOP at manual owner gates:**
   - Update `work/reports/STEP1-SUBJECT-READINESS-2026-12-11.md` (and `paper new nov/testing/reports/BUGS-AND-FIXES.md` if anything fails) with exact `PASS` / `FAIL` / `BLOCKED` / `NO_EVIDENCE` / `NOT_RUN` statuses.
   - **NEVER auto-accept `Step 1 accept_toc` or `Step 5 sign-off`.** Leave both `PENDING` for Owner review.
   - Push to GitHub only after local tests and `nodash.py` pass (`git status` must show zero plaintext `secrets.env` or `secrets/gdrive_token.json`).

## 3. Non-Overlapping Items Outside Kilo's Lane

- **Aniket:** `work/subjects/<slug>/` canonical folder migration per `CANONICAL-FOLDER-AND-INTAKE-PLAN.md` and Economy deep gap review.
- **Owner (Manual):** Review rebuilt TOCs and click `Step 1 accept_toc`, decide Step 5 IQ-S5-01 (`HELD_STEP3` vs `REJECTED`), ingest MP-specific economy/history PDFs and source books for the 7 unpopulated subjects (`ancient-history`, `medieval-history`, `language`, `exam`, `other`, `geography`, `science`), and delete quarantined items in `can_be_deleted/` + old backups in `_gemini_backup/` when satisfied.
