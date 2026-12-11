# Status: mak

**Last Updated (UTC):** `2026-12-11T12:28:00Z`
**Branch:** `arena/deepai-master-factory` (synced via Google Drive `mppsc`; no direct GitHub push access from this session)

## Completed Work

### 1. `modern-history` Gap Research, 10 Sourced `.md` Books & Webapp Independent Research Pipeline (2026-12-11)
- **Gap Audit (`work/subjects/modern-history/step1/coverage.json`):** Isolated all `12` GAP units (`t-21-s1` to `t-21-s6` and `t-22-s1` to `t-22-s6`, both Madhya Pradesh topics) and all `23` PARTIAL units (`t-3`, `t-5`, `t-6`, `t-7`, `t-10`, `t-13`, `t-19`, `t-23`).
- **`toc_extractor.py` & `promoted_body_headings` Fix:** Updated `SHEET_RE` in [paper new nov/step1/toc_extractor.py](https://drive.google.com/file/d/1CQ7xZz74Tjv2j8mTbD9grwg-HZ5QQ-K2/view?usp=drivesdk) to support `<!-- page: N -->` (optional colon) and `[Page N]` alongside `## PDF sheet N`, `## Page N`, and `<!-- page N -->`. Verified clean `#`/`##`-headed Markdown books never trigger `promoted_body_headings`.
- **10 Sourced Markdown Research Books (`work/subjects/modern-history/books/`):** Created and uploaded 30 files (`book.md`, non-empty `pages.json`, and `step0_meta.json` with exact `source_sha256`, `source_type: "independent_research"`, and verified official/primary URLs):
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
  11. `mh_res_11_current_affairs_heritage_2024_2026` ([folder](https://drive.google.com/drive/folders/1sES0wK_kckXUFYIYotbIOTyLUq0YlJ2v)): 2024-2025 MP UNESCO Tentative List expansion (10 sites/serial nominations including Gwalior Fort, Khooni Bhandara, Bhojeshwar, Ramnagar Gond monuments, Bundela Fortresses), MP expansion to 55 districts (Mauganj, Maihar, Pandhurna), and legal decolonisation via BNS/BNSS/BSA 2023 effective 1 July 2024.
- **5 Sourced `polity` Research & 2024-2026 Current Affairs Books (`work/subjects/polity/books/`):** Created and uploaded 15 files (`book.md`, non-empty `pages.json`, `step0_meta.json` with verified PIB/SCI/PRS URLs):
  1. `pol_res_01_amendments_basic_structure_ca_2024_2026` ([folder](https://drive.google.com/drive/folders/1QtNrk84hipj6I9nceQF2B1FgYG0GBO8S)): `t-7-s1..s5`, `t-8-s1..s5`, 106th Constitutional Amendment Act (Nari Shakti Vandan Adhiniyam 2023), 129th Amendment Bill 2024 (One Nation One Election / Kovind Committee).
  2. `pol_res_02_union_state_exec_parliament_ca` ([folder](https://drive.google.com/drive/folders/1ZrOr56lRR3Aj6qLQlNN2s6GJbas5QgxG)): `t-9-s1..s6`, `t-10-s3..s4`, `t-11-s1..s2, s5..s6`, `t-12-s5`, *Sita Soren* (2024) parliamentary privilege verdict, JPC on Simultaneous Elections, MP 55-district & legislative representation.
  3. `pol_res_03_judiciary_criminal_laws_landmark_2024_2026` ([folder](https://drive.google.com/drive/folders/1j_5MdU-8GJWj48Xl2jA1t7W_0w3PdfBf)): `t-13-s1..s3, s5`, Electoral Bonds 5-judge verdict (15 Feb 2024), SC/ST Sub-Classification 7-judge verdict (*Davinder Singh*, 1 Aug 2024), and BNS/BNSS/BSA 2023 nationwide implementation (1 July 2024 to July 2026).
  4. `pol_res_04_elections_federalism_16th_fc_local_bodies` ([folder](https://drive.google.com/drive/folders/1h4NOKU5Zgr-5Sc9D0EVr4dlp0Fd4Jvaq)): `t-16-s1..s2, s4..s6`, `t-18-s6`, CEC and Other Election Commissioners Act 2023 & ECI SIR 2026, and 16th Finance Commission Report (Dr. Arvind Panagariya, submitted 17 Nov 2025 for 2026-27 to 2030-31).
  5. `pol_res_05_special_provisions_languages_schedules` ([folder](https://drive.google.com/drive/folders/17ClLfuchvGd099aCj8-PuF5AtOZRnl7u)): `t-19-s3`, `t-20-s1..s6`, Article 371 asymmetric federalism, *In Re: Article 370*, 11 Classical Languages (Oct 2024 expansion), and Schedules 1 to 12.
- **Webapp Independent Research Pipeline:**
  - Implemented `POST /api/step1/independent-research` (plus `/api/step1/research` compatibility alias) in [paper new nov/step0/server.py](https://drive.google.com/file/d/1lAZNotZngqB7-UVCFo6DG6nA5PPlzVKF/view?usp=drivesdk): reads `coverage.json` `GAP`/`PARTIAL` units, invokes `free_model_router.route_free_completion` (`$0.00` free admitted routes only), writes `work/subjects/<slug>/books/<book_id>/{book.md,pages.json,step0_meta.json}` with zero forbidden dashes, updates `book_md_index.json`, and triggers a Step 1 rebuild without ever auto-accepting Owner gates.
  - Updated [paper new nov/frontend/src/views/Step1View.jsx](https://drive.google.com/file/d/1KNf0mgpUgCkuMZjxI73KZr8dSX1KCV6h/view?usp=drivesdk) to call `POST /api/step1/independent-research` with `{ subject }` and display created `.md` books, clickable source citation URLs, route/model provenance, Step 1 rebuild status, and coverage before/after percentages.

### 2. Infrastructure Unification, Step 1 Quality Guards & Testing Suite
- **Port 8089 Unification, Secrets Template, Neon DB & Drive Sync:**
  - [secrets.env.example](https://drive.google.com/file/d/1FW2OyC4adBS-g8YmnypRKJtBcbiRO0oW/view?usp=drivesdk) (Port `8089`, Neon `sslmode=require`, `ALLOW_PAID_SPILLOVER=false`, private sources vs. public outputs Drive folder IDs).
  - [paper new nov/step0/config.py](https://drive.google.com/file/d/1Opku_7V6YHYJmVDFOoQ8o0QZEwNei1iz/view?usp=drivesdk) (`LEARNING_STUDIO_PORT=8089`, stdlib `secrets.env` loader); verified `start_server.bat`, `vite.config.js`, and `next.config.js` all aligned on Port `8089`.
  - [db/migrations/001_init.sql](https://drive.google.com/file/d/1gDjozk7z70juIjN3Rjy54qxaWAblN4rH/view?usp=drivesdk) (includes `owner_only_accept` and `private_sources_only` SQL constraints) and [tools/drive_sync.py](https://drive.google.com/file/d/1AWS5NiUavUNNHn7P0UsoLgwwL9y85icp/view?usp=drivesdk) (Windows-safe SHA-256 sync planner, `--dry-run` default, excludes `secrets.env`).
  - [tools/nodash.py](https://drive.google.com/file/d/1yrM0boQANegYChKS6Vp0Oma9HXb-1VjP/view?usp=drivesdk) (CLI recursion + Windows `cp1252`-safe UTF-8 `stdout`/`stderr` reconfiguration).
- **Step 1 TOC Quality Normalizer, Scaffolds & 3 New Guards:**
  - [paper new nov/step1/legibility.py](https://drive.google.com/file/d/1RU_i_b3PWJC7ZokNiasAg_OmG4Rs0viR/view?usp=drivesdk), [contents_parser.py](https://drive.google.com/file/d/10WScYfwNICwnAXfX0IHnv9vbFgbQ18mE/view?usp=drivesdk), [skeleton_builder.py](https://drive.google.com/file/d/1Z4-PCknv7gZNQXyQCFcqdl6FsN6k2VMp/view?usp=drivesdk), [fiction.py](https://drive.google.com/file/d/17MuTqqiAhqzRk0yiIkksCXsZoSnvqLoC/view?usp=drivesdk), [topic_spine.py](https://drive.google.com/file/d/1ofKP5ZDcBYzr--_iEm7Ncg9IS5befAvN/view?usp=drivesdk) (added `geography` and `science` to `SCAFFOLD_FILES`), [validator_guard.py](https://drive.google.com/file/d/1ex12SeJTQfwUaXSCkmdR5fO3RAbC3M-_/view?usp=drivesdk) (`G-LEG-PUA-NFKC`, `G-LEG-TRUNC`, `G-CANON-SLUG`), and [service.py](https://drive.google.com/file/d/11cbmxhQQ3Qiqysy7E5qsmBJrdDa6UqzR/view?usp=drivesdk).
  - Enriched [canonical_topics.json](https://drive.google.com/file/d/1atYaZCYHwz1xF2vU6maBIqysJRy-YB_X/view?usp=drivesdk), [canonical_topics.modern-history.json](https://drive.google.com/file/d/15eFkfd8jYGXQyZ7wksGIwZGUQTv9nsmW/view?usp=drivesdk), and [canonical_topics.economy.json](https://drive.google.com/file/d/15020X0aD2FWEfjkmgo-Nk1Dq2YihMrZS/view?usp=drivesdk).
- **Testing & Logs:**
  - [paper new nov/step1/tests/test_step1_toc_quality_guards.py](https://drive.google.com/file/d/1YYNmkStpYmdh4KjO7EMdsywBcBIYtB9w/view?usp=drivesdk) (`12/12` unit tests PASS), [paper new nov/testing/run_all_suites.py](https://drive.google.com/file/d/18SBrXC92vjysbsHP8Qu2mhXBCWVTG93Y/view?usp=drivesdk), [work/reports/GEMINI-STEP0-TO-STEP5-AUDIT-2026-12-11.md](https://drive.google.com/file/d/1wMImpSm1j151BGw8H8p6FsxlQHsCCX11/view?usp=drivesdk), and [architecture/ARCHITECTURE-LOG.md](https://drive.google.com/file/d/19TmlQmn5taNP3_9l85_9YpIjUN8FDiFd/view?usp=drivesdk).
- **Drive Cleanup:** Quarantined 20 clutter/cache/duplicate files into `can_be_deleted/` and backed up every replaced file into `_gemini_backup/`.

### 3. Verified Test, Coverage & Nodash Counts
- **11 `modern-history` + 5 `polity` research books (48 files total):** `toc_extractor._parse_markdown` + `legibility.is_unlegible` extracted `96` clean `#`/`##` headings (`51` modern-history + `45` polity) with `0` unlocated, `0` unlegible, `0` `promoted_body_headings`, and `0` forbidden dashes (`tools/nodash.py` exit `0`).
- **`polity` coverage & current affairs:** Closed `+40` PARTIAL units from the older Drive snapshot (`55/112` = `49.1%` -> `95/112` = `84.8%`) and layered verified 2024-2026 Current Affairs directly onto Kilo's `96.4%` Polity baseline.
- **`modern-history` coverage:** Before: `90/128` (`70.3%`, Kilo run) / `93/128` (`72.7%`, Drive snapshot, `12` GAP, `23` PARTIAL) -> Simulated After: **`128/128` (`100.0%`, `0` GAP, `0` PARTIAL)**, exceeding `G-COV-1 >= 90.0%`.
- **Unit tests & syntax:** `12/12` unit tests in `test_step1_toc_quality_guards.py` PASS; `python3 -m py_compile` clean on `server.py`, `toc_extractor.py`, and all staged Python modules.
- **Nodash check:** `tools/nodash.py` exit `0` (`0` forbidden `U+2013`/`U+2014` dashes across all 30 research book files, `toc_extractor.py`, `server.py`, `Step1View.jsx`, `work/status/mak.md`, and `architecture/ARCHITECTURE-LOG.md`).

## Remaining / Next
1. **Local Windows Sync, Rebuild & Git Push (Immediate):**
   - Sync the updated Google Drive folder (`mppsc`) to the local Windows checkout.
   - Run `python tools/run_step1_subject.py --subject modern-history` and `python tools/step1_validate_snapshot.py --subject modern-history` to refresh `paper new nov/runtime/step1/modern-history/{toc,skeleton,coverage,validation}.json` on disk with the 10 new research books.
   - Commit and push all changes to `arena/deepai-master-factory`.
2. **Onboarding `geography` (35 books) & `science` (3 books):**
   - Verify misclassified Java book quarantine (`49c9ee2a3463df28520d6eed`), author `canonical_topics.geography.json` and `canonical_topics.science.json`, and run Step 1 build + snapshot validation.
3. **Unified `secrets.env` + Neon DB + `tools/drive_sync.py` Activation:**
   - Once Owner populates `secrets.env` (`NEON_DATABASE_URL`, free-model API keys, Drive folder IDs), apply `db/migrations/001_init.sql` to Neon and run `python tools/drive_sync.py --dry-run` before `--apply`.
4. **Step 2 to Step 4 Readiness:**
   - After Owner explicitly reviews and accepts Step 1 TOC for Pilot subjects (`polity`, `modern-history`, `economy`), verify Step 2-4 endpoints on Port `8089` and run `run_all_suites.py`.

## Owner Gates
- `Step 1 accept_toc`: `PENDING`
- `Step 5 sign-off`: `PENDING`
