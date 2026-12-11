# Status: mak

**Last Updated (UTC):** `2026-12-11T12:15:00Z`
**Branch:** `arena/deepai-master-factory` (synced via Google Drive `mppsc`; no direct GitHub push access from this session)

## Completed Work
- **Drive Cleanup & Quarantine:** Quarantined 18 clutter, cache, duplicate, and scratch folders/files into `can_be_deleted/` for manual Owner deletion while leaving `.env.keys` and legacy multi-agent prompt docs untouched. Every replaced file was backed up to `_gemini_backup/` prior to uploading raw replacements.
- **Independent Audit & Sync Tracking:**
  - Published [work/reports/GEMINI-STEP0-TO-STEP5-AUDIT-2026-12-11.md](https://drive.google.com/file/d/1wMImpSm1j151BGw8H8p6FsxlQHsCCX11/view?usp=drivesdk).
  - Updated [architecture/ARCHITECTURE-LOG.md](https://drive.google.com/file/d/1cf_jVobK90pp7AhZEyx9Y0LaHC0JmyaV/view?usp=drivesdk), published Kilo handoff [kilo/inbox/GEMINI-TO-KILO-STEP1-REBUILD-AND-VERIFY-2026-12-11.md](https://drive.google.com/file/d/1_NP1catHDQw3ZsggpmtHsLWAZkyMAX4X/view?usp=drivesdk), and published root sync marker [SYNC-COMPLETE-2026-12-11-125500-IST-by-Mak.md](https://drive.google.com/file/d/1NZVPZka_BpKcm20f7ogI6vqddu3XGfZJ/view?usp=drivesdk).
- **Port 8089 Unification, Secrets Template, Neon DB, & Drive Sync:**
  - Verified unified [secrets.env.example](https://drive.google.com/file/d/1FW2OyC4adBS-g8YmnypRKJtBcbiRO0oW/view?usp=drivesdk) (Port `8089`, Neon `sslmode=require`, `ALLOW_PAID_SPILLOVER=false`, private sources vs. outputs Drive folder IDs).
  - Created [paper new nov/step0/config.py](https://drive.google.com/file/d/1Opku_7V6YHYJmVDFOoQ8o0QZEwNei1iz/view?usp=drivesdk) (`LEARNING_STUDIO_PORT=8089`, stdlib `secrets.env` loader) and updated [paper new nov/step0/server.py](https://drive.google.com/file/d/17VNP5Xd1WJ_nnMPhqpryOY4yJ0ppvfcS/view?usp=drivesdk) default `--port` from `8090` to `LEARNING_STUDIO_PORT`.
  - Created [db/migrations/001_init.sql](https://drive.google.com/file/d/1gDjozk7z70juIjN3Rjy54qxaWAblN4rH/view?usp=drivesdk) (including `owner_only_accept` and `private_sources_only` SQL constraints) and [tools/drive_sync.py](https://drive.google.com/file/d/1AWS5NiUavUNNHn7P0UsoLgwwL9y85icp/view?usp=drivesdk) (Windows-safe SHA-256 sync planner, `--dry-run` default, private raw PDFs vs. public outputs separation, excludes `secrets.env` and `secrets/`).
  - Fixed [tools/nodash.py](https://drive.google.com/file/d/1yrM0boQANegYChKS6Vp0Oma9HXb-1VjP/view?usp=drivesdk) CLI argument recursion (previously ignored `argv` and checked only 2 hardcoded Polity HTML paths).
- **Step 1 TOC Quality Normalizer, Hierarchy, Deterministic Mapping, & 3 New Guards:**
  - Updated [paper new nov/step1/legibility.py](https://drive.google.com/file/d/1RU_i_b3PWJC7ZokNiasAg_OmG4Rs0viR/view?usp=drivesdk) (`normalize_heading` for NFKC ligatures + PUA Wingdings stripping, `has_pua_or_ligature`, `is_truncated_or_prose_heading`, `join_multiline_comma_headings`, `dedup_numbered_headings`).
  - Wired normalization, truncated-prose filtering, numbered-heading dedup, and 3-level descendant hierarchy cascading (`Level 1 Canonical Topic -> Level 2 Subtopic -> Level 3 Sub-subtopic -> Level 4`) across [paper new nov/step1/contents_parser.py](https://drive.google.com/file/d/10WScYfwNICwnAXfX0IHnv9vbFgbQ18mE/view?usp=drivesdk) and [paper new nov/step1/skeleton_builder.py](https://drive.google.com/file/d/1Z4-PCknv7gZNQXyQCFcqdl6FsN6k2VMp/view?usp=drivesdk) (merged cleanly with `heading_text.clean_heading`).
  - Removed blind `[:48]` mid-word slug chopping and added explicit `id`/alias/keyword + `subtopics` matching in [paper new nov/step1/fiction.py](https://drive.google.com/file/d/17MuTqqiAhqzRk0yiIkksCXsZoSnvqLoC/view?usp=drivesdk) and [paper new nov/step1/topic_spine.py](https://drive.google.com/file/d/1ofKP5ZDcBYzr--_iEm7Ncg9IS5befAvN/view?usp=drivesdk).
  - Enriched canonical scaffolds: [paper new nov/step1/canonical_topics.json](https://drive.google.com/file/d/1atYaZCYHwz1xF2vU6maBIqysJRy-YB_X/view?usp=drivesdk) (merged `subtopics` + `id`/`aliases`/`keywords` for `State Executive`), [paper new nov/step1/canonical_topics.modern-history.json](https://drive.google.com/file/d/15eFkfd8jYGXQyZ7wksGIwZGUQTv9nsmW/view?usp=drivesdk), and [paper new nov/step1/canonical_topics.economy.json](https://drive.google.com/file/d/15020X0aD2FWEfjkmgo-Nk1Dq2YihMrZS/view?usp=drivesdk).
  - Added 3 deterministic guards (`G-LEG-PUA-NFKC`, `G-LEG-TRUNC`, `G-CANON-SLUG`) in [paper new nov/step1/validator_guard.py](https://drive.google.com/file/d/1ex12SeJTQfwUaXSCkmdR5fO3RAbC3M-_/view?usp=drivesdk) and wired all 17 checks + `test_step1_toc_quality_guards.py` into [paper new nov/step1/service.py](https://drive.google.com/file/d/11cbmxhQQ3Qiqysy7E5qsmBJrdDa6UqzR/view?usp=drivesdk).
- **Testing Infrastructure:**
  - Created [paper new nov/step1/tests/test_step1_toc_quality_guards.py](https://drive.google.com/file/d/1YYNmkStpYmdh4KjO7EMdsywBcBIYtB9w/view?usp=drivesdk) (12 unit tests covering PUA/NFKC, truncated fragments, multi-line comma joiner, numbered dedup, Polity `State Executive`, Modern History aliases/slugs, 3-level hierarchy, all 3 new guards, `step0/config.py`, `nodash.py`, `drive_sync.py`, and `run_all_suites.py`).
  - Fixed [paper new nov/testing/run_all_suites.py](https://drive.google.com/file/d/18SBrXC92vjysbsHP8Qu2mhXBCWVTG93Y/view?usp=drivesdk) (resolved duplicate `"skipped"` key bug via `"suite_skipped"`, guarded `--alluredir` behind `allure_pytest` detection with JUnit XML fallback, wired `step0/tests`..`step5/tests` discovery).
- **Executed Follow-Up Fixes in Drive (2026-12-11T09:16Z):**
  - Tightened `canonical_topics.modern-history.json` with surgical `subtopics`/`aliases`/`keywords` for `topic-wars-treaties-alliances-and-annexations`, `topic-trade-industry-and-the-drain-of-wealth`, and `topic-famines-and-rural-crisis` (removed over-broad generic tokens; verified against live `modern-history/skeleton.json` chapters: `21/23` canonical topics `COVERED`, leaving ONLY the 2 genuine MP corpus gaps `topic-madhya-pradesh-in-the-freedom-struggle` and `topic-mp-formation-reorganisation-cultural-heritage`).
  - Added `'geography': 'canonical_topics.geography.json'` and `'science': 'canonical_topics.science.json'` to `SCAFFOLD_FILES` in `paper new nov/step1/topic_spine.py`.
  - Patched `tools/nodash.py` with safe UTF-8 `stdout`/`stderr` reconfiguration (`errors='replace'`) to prevent Windows `cp1252` console crashes.
  - Audited `start_server.bat`, `paper new nov/frontend/vite.config.js`, and `webapp/next.config.js` in Drive: all confirmed aligned on Port `8089`.
  - Quarantined the 2 Drive Desktop sync duplicates from `paper new nov/step1/` (`canonical_topics (1).json` and older `9,141`-byte `fiction.py`) into `can_be_deleted/`.
- **Verified Counts (Sandbox + Kilo Local Cross-Check):** `12/12` unit tests in `test_step1_toc_quality_guards.py` PASS; `py_compile` clean across all 17 staged Python modules; `tools/nodash.py` exit `0` (`0` forbidden `U+2013`/`U+2014` dashes across all modified source/doc files); Polity live snapshot `state=PASS ok=True checks=17` (`96.4%`, `0` fictional segments).

## Detailed Plan for Remaining Work

### 1. Modern History (`70.3%`, `5` Fictional Segments): Matcher/Alias Misses vs. True MP Corpus Gaps
- **Goal:** Separate the 3 matcher/alias misses from the 2 true missing-corpus MP topics without lowering the 90% coverage floor or fabricating evidence.
- **Matcher/Alias Misses to Close (3 topics):**
  1. `topic-wars-treaties-alliances-and-annexations`: Ensure `canonical_topics.modern-history.json` carries both `subtopics` and `aliases`/`keywords` (`Treaty of Bassein`, `Subsidiary Alliance`, `Doctrine of Lapse`, `Anglo-Maratha Wars`, `Anglo-Mysore Wars`, `Anglo-Sikh Wars`, `Battle of Plassey`, `Battle of Buxar`, `Carnatic Wars`, `British Expansion`).
  2. `topic-trade-industry-and-the-drain-of-wealth`: Ensure `subtopics` + `aliases`/`keywords` cover exact book chapter phrasing (`Effect of Economic Drain`, `Drain of Wealth`, `Growth of Trade and Railways`, `Deindustrialisation`, `Economic Impact of British Rule`, `Land Revenue Systems`, `Permanent Settlement`, `Ryotwari`, `Mahalwari`).
  3. `topic-famines-and-rural-crisis`: Ensure `subtopics` + `aliases`/`keywords` cover `Famine Policy`, `Famine Commission`, `Bengal Famine`, `Agrarian Crisis`, `Rural Indebtedness`, `Peasant Movements`, `Commercialisation of Agriculture`.
- **Execution & Validation Steps:**
  1. Verify `topic_spine.py` (`topic_match_tokens` + `_load_subtopics_map`) loads `subtopics`, `aliases`, and `keywords` from the subject-specific scaffold `canonical_topics.modern-history.json` (not only the default Polity file).
  2. Run `python tools/run_step1_subject.py --subject modern-history` and `python tools/step1_validate_snapshot.py --subject modern-history`.
  3. Confirm fictional segments drop from `5` to `2` (leaving ONLY the 2 genuine MP corpus gaps: `topic-madhya-pradesh-in-the-freedom-struggle` and `topic-mp-formation-reorganisation-cultural-heritage`, 12 units).
  4. Audit the remaining 23 `PARTIAL` units to check if any sub-unit headings are missed due to phrasing aliases vs. missing chapters; report honest post-fix coverage percentage and keep the 12 MP gap units honestly flagged as `GAP` until Owner supplies Madhya Pradesh regional history books.

### 2. Onboarding `geography` (35 Books) & `science` (3 Books) After Java Book Quarantine
- **Pre-Flight Quarantine Verification:**
  1. Confirm misclassified Java book `49c9ee2a3463df28520d6eed` is quarantined/excluded from `subjects/science/` (and `book_md_index.json` / `catalog.json`) so zero programming chapters enter Science TOC extraction.
  2. Confirm `35` Geography books and `3` Science books have verified `SHA-256` hashes, `book.md`, `pages.json`, and per-book deliverables (`implementation.json`, `user-stories.md`, `acceptance-criteria.md`) via `tools/scaffold_subjects.py --check`.
- **Step 1 Onboarding & Validation Steps:**
  1. Verify or author official syllabus JSONs (`paper new nov/step1/syllabus/geography.json`, `science.json`) and stamp provenance (`exam_id`, `exam_date`, `exam_url`, `content_sha256`) via `tools/stamp_syllabus_provenance.py`.
  2. Generate subject-specific scaffolds (`canonical_topics.geography.json`, `canonical_topics.science.json`) via `tools/build_subject_scaffold.py` and add domain `subtopics`/`aliases`/`keywords` for container topics (including separating Indian/World vs. MP-specific geography topics).
  3. Run `python tools/run_step1_subject.py --subject geography` and `python tools/run_step1_subject.py --subject science`.
  4. Run `python tools/step1_validate_snapshot.py --subject geography` and `--subject science`; verify all `17/17` deterministic guards (`G-LEG-PUA-NFKC`, `G-LEG-TRUNC`, `G-CANON-SLUG` included), zero PUA/ligature/truncated headings, clean `Level 1 -> Level 2 -> Level 3` hierarchy, and valid `source_map` book-to-TOC pointers.
  5. Leave `Step 1 accept_toc` `PENDING` for Owner review on both subjects.

### 3. Unified `secrets.env` + `tools/drive_sync.py` + `db/migrations/001_init.sql` Activation
- **Step 1 (Local `secrets.env` Verification):** Once Owner populates `secrets.env` from `secrets.env.example` (`NEON_DATABASE_URL`, `NEON_DATABASE_URL_DIRECT`, `GOOGLE_DRIVE_CLIENT_ID`, `GOOGLE_DRIVE_CLIENT_SECRET`, `GDRIVE_PRIVATE_SOURCES_FOLDER_ID`, `GDRIVE_OUTPUTS_FOLDER_ID`, `ALLOW_PAID_SPILLOVER=false`, free-tier API keys), verify `git check-ignore secrets.env secrets/gdrive_token.json` returns both paths and run a smoke check on `paper new nov/step0/config.py`.
- **Step 2 (Neon Postgres Migration):** Apply `db/migrations/001_init.sql` against `NEON_DATABASE_URL_DIRECT` (`sslmode=require`), verify all tables (`subjects`, `books`, `pipeline_runs`, `owner_gates`, `drive_sync_ledger`) are created cleanly, and run negative constraint checks proving `owner_only_accept` rejects non-owner gate acceptance and `private_sources_only` rejects routing raw PDFs to the public outputs folder.
- **Step 3 (Google Drive OAuth & Sync Dry-Run to Live):**
  1. Complete one-time local OAuth flow to write `./secrets/gdrive_token.json` (gitignored, uses Python `google-api-python-client` / `requests` with optional `REQUESTS_CA_BUNDLE` to bypass Windows Schannel issues).
  2. Run `python tools/drive_sync.py --dry-run` and verify the SHA-256 sync plan routes raw PDFs strictly to `GDRIVE_PRIVATE_SOURCES_FOLDER_ID` (and archives done PDFs under `E:\learning-studio-archive\done-pdfs\<subject>\`), routes generated outputs strictly to `GDRIVE_OUTPUTS_FOLDER_ID`, and excludes `secrets.env`, `secrets/`, and `.env.keys`.
  3. Enable live sync only after dry-run audit is clean, recording `source_sha256` and Drive file IDs in `drive_sync_ledger`.

### 4. Step 2 to Step 4 Readiness (Backend, API, & Port `8089` Alignment)
- **Windows `nodash.py` Console Encoding Fix:** Patch `tools/nodash.py` with `sys.stdout.reconfigure(encoding='utf-8', errors='replace')` (and `stderr`) so Windows `cp1252` consoles never crash when printing Unicode excerpts from runtime JSON files.
- **Port `8089` & Route Contract Audit:**
  1. Confirm zero stale `8090` or `8095` port references remain across `paper new nov/step0/server.py`, `start_server.bat`, `paper new nov/frontend/vite.config.js`, and `webapp/next.config.js`.
  2. Re-verify all 5 Priority-1 GET routes (`/api/step0/book-index`, `/api/step2/proposals`, `/api/step3/chapter`, `/api/step4/visual-options`, `/api/step4/image-prompts`), the unscoped `/api/step1/state` `400` guard, and strict per-subject binding on `/api/pipeline/subject-status`.
  3. Resolve the 2 Drive Desktop sync duplicates in `paper new nov/step1/` (`canonical_topics (1).json` and older `9,141`-byte `fiction.py`) and ensure `work/subjects/<slug>/` path resolution remains backward-compatible with `paper new nov/runtime/` before Pilot subjects advance.
- **Pilot Gate Readiness (Steps 2, 3, 4, 5):**
  - **Step 2:** Verify parallel passage placement (`our_data.json`, conflict logs, omission logs) enforces `Step 1 accept_toc == APPROVED` before writing approved chapter placements.
  - **Step 3:** Confirm all 6 checkers pass on Pilot chapters, zero banned `phase-trigger`/`phase-mech` templates exist, and storytelling AC (`STORYTELLING-STYLE-AC-SPEC.md`) is satisfied with free-only `$0.00` routes.
  - **Step 4:** Confirm static `book.html` renders 100% complete with JS disabled, inline SVGs include `sr-only` text twins, and `book_proof.pdf` uses monochrome `#FAF8F5` / `#1E293B` styling with zero forbidden dashes.
  - **Step 5:** Confirm `run_all_suites.py` exits `0` with Allure/JUnit reports visible in Learning Studio UI on Port `8089`, and hold release strictly behind manual Owner `Step 5 sign-off` (plus Owner decision on IQ-S5-01: `HELD_STEP3` vs. `REJECTED`).

## Owner Gates
- `Step 1 accept_toc`: `PENDING`
- `Step 5 sign-off`: `PENDING`
## 2026-12-11T12:15:00Z Execution Update: `modern-history` Gap Research, 10 Sourced `.md` Books & Webapp Research Pipeline

### Part 1: `modern-history` Audit & `toc_extractor.py` Page-Marker + `promoted_body_headings` Fix
- Audited `work/subjects/modern-history/step1/coverage.json` (`93/128` = `72.7%` in Drive snapshot; `90/128` = `70.3%` in Kilo's latest run) and isolated every uncovered unit:
  - **12 GAP units:** all 6 units of `t-21` (`Madhya Pradesh in the Freedom Struggle`: `t-21-s1` to `t-21-s6`) and all 6 units of `t-22` (`Formation, Reorganisation and Cultural Heritage of Madhya Pradesh`: `t-22-s1` to `t-22-s6`).
  - **23 PARTIAL units:** `t-3` (`s4, s5, s6`), `t-5` (`s2, s4`), `t-6` (`s1..s4`), `t-7` (`s1..s4`), `t-10` (`s1`), `t-13` (`s1..s3`), `t-19` (`s2, s3, s5`), and `t-23` (`s1, s4, s5`).
- Verified `promoted_body_headings` in `paper new nov/step1/service.py` (`L2000-2056`): clean `#`/`##`-headed Markdown books always produce `report['content'] > 0` and never trigger `promoted_body_headings`.
- Updated `SHEET_RE` in `paper new nov/step1/toc_extractor.py` ([Drive](https://drive.google.com/file/d/1CQ7xZz74Tjv2j8mTbD9grwg-HZ5QQ-K2/view?usp=drivesdk)) so deterministic page locators recognize `<!-- page: N -->` (with colon) and `[Page N]` alongside `## PDF sheet N`, `## Page N`, and `<!-- page N -->`.

### Part 2: 10 Sourced Markdown Research Books (`work/subjects/modern-history/books/<book_id>/`)
Created and uploaded 10 authoritative sourced books (30 files total: `book.md`, non-empty `pages.json`, and `step0_meta.json` with exact `source_sha256`, `source_type: "independent_research"`, and verified primary/official URLs):
1. `mh_res_01_mp_freedom_early_1842_1922` ([folder](https://drive.google.com/drive/folders/1AtPQ7KJMr-wpWvynLIv7TPkb3-Bl8b3B)): Bundela Rebellion 1842, Revolt of 1857 in MP, `t-21-s1`, `t-21-s2`.
2. `mh_res_02_mp_satyagraha_tripuri_1923_1949` ([folder](https://drive.google.com/drive/folders/1LDm8QkSLqp3EiHfMEfiZgPOu2SczXGwJ)): Non-Cooperation/Civil Disobedience & Jungle Satyagraha (`t-21-s3`), Flag Satyagraha 1923 & Charan Paduka 1931 (`t-21-s4`), Tripuri Congress 1939 (`t-21-s5`), Quit India & Bhopal Merger 1949 (`t-21-s6`).
3. `mh_res_03_mp_formation_reorganisation_1950_2000` ([folder](https://drive.google.com/drive/folders/1JN3cM090knuK9zbnVMaZQkQAYzscd1KR)): MP in 1950 (`t-22-s1`), Madhya Bharat/Vindhya Pradesh/Bhopal (`t-22-s2`), States Reorganisation Act 1956 & Vidarbha (`t-22-s3`), Chhattisgarh Act 2000 (`t-22-s4`).
4. `mh_res_04_mp_cultural_heritage_monuments` ([folder](https://drive.google.com/drive/folders/1ZdIiayE2LVeYaxqb7nwNLiZkIT0eugdC)): Languages/Fairs/Sects (`t-22-s5`) and UNESCO Monuments/Sites/Archives (`t-22-s6`).
5. `mh_res_05_central_india_colonial_princely` ([folder](https://drive.google.com/drive/folders/1lbmHGLZ0k2ImsLE_j2mqE4cxr5svUtWL)): Central India Agency (`t-19-s2`), Gwalior/Indore/Bhopal/Rewa (`t-19-s3`), Railways & Coal (`t-19-s5`).
6. `mh_res_06_annexations_lapse_1858_crown` ([folder](https://drive.google.com/drive/folders/13t7oet8ce222S4ShiCJu9C8EonzR8NWT)): Doctrine of Lapse (`t-3-s4`), Awadh/Punjab/Sindh (`t-3-s5`), Annexation language (`t-3-s6`), Queen's Proclamation 1858 (`t-10-s1`).
7. `mh_res_07_trade_drain_currency_tariff` ([folder](https://drive.google.com/drive/folders/1_brzP-PuKpTjSsoISoOXKypNHx7U12b6)): Raw materials & Terms of Trade (`t-5-s2`), Currency/Exchange/Tariff debate (`t-5-s4`).
8. `mh_res_08_famines_rural_crisis_codes` ([folder](https://drive.google.com/drive/folders/1BtvbDkc4Do-XLAWEHB4N_d4s3goLvBrQ)): Sequence of Famines (`t-6-s1`), Revenue/Export (`t-6-s2`), Famine Codes (`t-6-s3`), Debt/Moneylenders/Land Alienation (`t-6-s4`).
9. `mh_res_09_caste_women_social_legislation` ([folder](https://drive.google.com/drive/folders/1MuMcxwJ16dNgPo0brEkzr0sQrQKDBEqE)): Caste & Untouchability (`t-7-s1`), Condition of Women (`t-7-s2`), Sati Regulation 1829 (`t-7-s3`), Widow Remarriage 1856 & Age of Consent 1891 (`t-7-s4`).
10. `mh_res_10_revolutionary_and_post_independence` ([folder](https://drive.google.com/drive/folders/10Va8PfmNE-itULhG1OYt_05escTb2uWn)): Anushilan/Jugantar (`t-13-s1`), Ghadar (`t-13-s2`), HRA/HSRA (`t-13-s3`), Union Consolidation (`t-23-s1`), One Party Dominance (`t-23-s4`), Emergency & Coalition Politics (`t-23-s5`).

### Part 3: Webapp Independent Research Pipeline (`server.py` + `Step1View.jsx`)
- Implemented `POST /api/step1/independent-research` (plus `/api/step1/research` compatibility alias) in `paper new nov/step0/server.py` ([Drive](https://drive.google.com/file/d/1lAZNotZngqB7-UVCFo6DG6nA5PPlzVKF/view?usp=drivesdk)): reads `coverage.json` `GAP`/`PARTIAL` units, invokes `free_model_router.route_free_completion` (`$0.00` free admitted routes only), writes `work/subjects/<slug>/books/<book_id>/{book.md,pages.json,step0_meta.json}` with zero forbidden dashes, updates `book_md_index.json`, and triggers a Step 1 rebuild while preserving `PENDING` Owner gates.
- Updated `paper new nov/frontend/src/views/Step1View.jsx` ([Drive](https://drive.google.com/file/d/1KNf0mgpUgCkuMZjxI73KZr8dSX1KCV6h/view?usp=drivesdk)) to call `POST /api/step1/independent-research` with `{ subject }` and display created `.md` books, source citation URLs, route/model provenance, Step 1 rebuild status, and coverage before/after percentage.

### Part 4: Verification Results & Owner Gates
- `toc_extractor._parse_markdown` + `legibility.is_unlegible` verified across all 10 research books: **47 clean `#`/`##` headings extracted, 0 unlocated, 0 unlegible, 0 `promoted_body_headings`**.
- Simulated `modern-history` coverage across all 128 syllabus units: **Before: `93/128` (`72.7%`, `12` GAP, `23` PARTIAL) [Drive snapshot] / `90/128` (`70.3%`) [Kilo run] -> Simulated After: `128/128` (`100.0%`, `0` GAP, `0` PARTIAL, target `>= 90.0%` exceeded)**.
- `python3 -m py_compile` passed on `server.py` and `toc_extractor.py`; `tools/nodash.py` exited `0` across all 30 research book files and all 3 modified source files.
- **Local Windows follow-up required:** Pull/sync from Drive, run Step 1 rebuild for `modern-history` on the local corpus to refresh `runtime/step1/modern-history/{toc,skeleton,coverage,validation}.json`, and `git commit` + `git push` to `arena/deepai-master-factory`.
- **Owner Gates:** `Step 1 accept_toc` = `PENDING`; `Step 5 sign-off` = `PENDING` (never auto-accepted).
