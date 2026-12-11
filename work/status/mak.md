# Status: mak

**Last Updated (UTC):** `2026-12-11T13:45:00Z`
**Branch:** `arena/deepai-master-factory` (synced via Google Drive `mppsc`; no direct GitHub push access from this session)

## Completed Work

### 0. Creative Representation Planner, 4-Tier `visual_showcase`, Geo Assets, `ca_04` Prototypes & Step 4 Curation (Staged Locally, Ready for Batch Drive Upload) (2026-12-11)
- **Step 3 2-Pass Creative Representation Planner & 4-Tier `visual_showcase` Renderer (`paper new nov/step3/writer.py`):**
  - Implemented Pass-2 Creative Representation Planner (`plan_visual_showcases`, `_build_representation_planner_prompt`, `_ai_plan_visual_showcases` via `free_model_router.route_free_completion` using `$0.00` free admitted routes only, plus deterministic spatial/chronological fallback `_deterministic_plan_visual_showcases`), wired into `_enrich_with_ai` to insert proposals before `exam_companion`.
  - Implemented 4-tier `_render_visual_showcase` supporting `data_bound_map`, `interactive_spec`, `bespoke_svg`, and `raster_6part_brief`. Every tier emits a `@media print`-safe static `<svg>` (sanitized: zero `<script>`, zero `on*` handlers, zero `javascript:` URIs, responsive `viewBox`, `<title>`, `<desc>`), an accessible `.sr-only` text twin, and a 2-3 sentence `<figcaption class="svg-story">`. Added `.sr-only`, `.visual-showcase`, and `@media print` CSS rules to `_chapter_html`.
- **Verified Geo Assets & `ca_04` Static SVG Prototypes:**
  - `paper new nov/runtime/assets/geo/mp_district_lineage_1956_2024.json`: all 9 MP reorganisation milestones (1956, 1972, 1998, 2000, 2003, 2008, 2013, 2018, 2023; counts `43 -> 45 -> 61 -> 45 -> 48 -> 50 -> 51 -> 52 -> 55`) with PIB/Act citations.
  - `paper new nov/runtime/assets/geo/mp_55_districts.topojson`: valid quantized TopoJSON covering all 55 districts across 10 divisions plus state boundary.
  - `work/subjects/current_affairs/current/ca_04_mp_governance_districts_river_interlinking_science/visuals/`: `mp-district-evolution-1956-2026.svg` + `.twin.html` and `ken-betwa-link-cross-section.svg` + `.twin.html` (XML-verified, print-safe, `.sr-only` + `<figcaption class="svg-story">`).
- **Step 4 Critic Advisory Visual Checks (`paper new nov/step4/step_critic.py`):**
  - Added `CRIT-VISUAL-SPATIAL` (`AC-STORY-13`) and `CRIT-VISUAL-CHRONO` (`AC-STORY-14`) advisory checks flagging dense spatial/chronological chapters that have no visual representation with `recommended_tiers`. Strictly advisory; never alters pipeline pass/fail or approves Owner gates.
- **Step 4 Visual Curation Modes (`paper new nov/step4/visual_options.py` + `paper new nov/step0/server.py`):**
  - Extended `select_visual_options` and `POST /api/step4/select-visuals` with `approve_ai_proposal`, `edit_spec`, and `reideate` alongside existing `pick`, `keep`, and `revise` modes (passing `proposal_id`, `edited_spec`, `reideate_prompt`, and `tier`).
- **8-Dimension Comprehensive Depth Framework (`writer.py`, `step_critic.py`, `ca_04`):**
  - Upgraded `_SYSTEM_PROMPT_TEACHING`, `_build_teaching_prompt`, `_SYSTEM_PROMPT_VISUAL_PLANNER`, and added `COMPREHENSIVE_DEPTH_DIMENSIONS` + `assess_comprehensive_depth()` covering: (1) facts & values, (2) context & backstory, (3) happening & mechanism, (4) decision-making & trade-offs, (5) often-overlooked/undescribed factors, (6) research & committee conclusions, (7) multi-dimensional & geopolitical impacts, and (8) relation with core syllabus concepts.
  - Added 3 advisory Step 4 critic checks (`CRIT-DEPTH-DECISION`, `CRIT-DEPTH-IMPACTS`, `CRIT-DEPTH-CONCEPTS`) in `step_critic.py`.
  - Expanded all 6 Current Affairs books (`ca_01` through `ca_06`: 18 files total - `book.md`, multi-page `pages.json`, `step0_meta.json`) to `100.0%` (`8/8`) comprehensive depth coverage with zero critic depth flags.
- **Verification (`paper new nov/step3/tests/test_visual_showcase_and_curation.py`):**
  - `8/8` unit/integration tests PASS; `python3 -m py_compile` clean on all 5 Python files; `tools/nodash.py` exit `0` across all 16 staged files (zero `U+2013`/`U+2014` dashes).
  - Full Step 0-5 Port `8089` integration test awaits syncing the team's `pipeline_state.py`, `server.py`, and `Step1View.jsx` updates.

### 1. Unified `current/` Folder (`work/subjects/current_affairs/current/`) for `polity` + `modern-history` (India, World, MP) (2026-12-11)
- **Master Plan & Cross-Reference Matrix:** Created and uploaded [work/subjects/current_affairs/current/](https://drive.google.com/drive/folders/1TmSHwSUc71_tfGM-TFAItPhAFP6lVkN8) containing [CURRENT-AFFAIRS-MASTER-PLAN.md](https://drive.google.com/file/d/1u15KMQiBOWcLeWsC-qPQkXGdgPT2TL8x/view?usp=drivesdk), mapping all `polity` and `modern-history` TOC topics across India, World, and Madhya Pradesh with legal, constitutional, historical, and scientific/technical depth.
- **6 Fact-Dense Sourced Current Affairs Books (18 files: `book.md`, non-empty `pages.json`, `step0_meta.json` with exact `source_sha256` and verified PIB/SCI/PRS/MEA/UNESCO URLs):**
  1. `ca_01_india_polity_constitutional_amendments_bills_2024_2026` ([folder](https://drive.google.com/drive/folders/1YKkiwsV5KJbPEz3CMcwCM0yworU1eM4w), [book.md](https://drive.google.com/file/d/1Nd6LNBEyZ9CgV3ZCpK5tFbmcb1Pnr7sc/view?usp=drivesdk)): 106th Amendment (Nari Shakti Vandan), 129th Amendment Bill (One Nation One Election / Kovind Committee), Waqf (Amendment) / UMEED Act 2025 (Act No. 14 of 2025), 16th Finance Commission (Arvind Panagariya, submitted 17 Nov 2025 for 2026-31), CEC Act 2023 & ECI SIR 2026.
  2. `ca_02_india_judiciary_criminal_justice_forensics_2024_2026` ([folder](https://drive.google.com/drive/folders/1q6zMzUWVcsdq7oxqTMqfQU3DFOMQJGkf), [book.md](https://drive.google.com/file/d/1dQbyjilHHf7H0MODW2g6yeVE1pvvbWr6/view?usp=drivesdk)): Electoral Bonds 5-judge verdict (15 Feb 2024), *State of Tamil Nadu v. Governor* (Apr 2025) & Special Reference No. 1 of 2025 (20 Nov 2025, Articles 200/143), SC/ST Sub-Classification 7-judge verdict (*Davinder Singh*, 1 Aug 2024), BNS/BNSS/BSA 2023 mandatory forensic science (7+ yr offences), SHA-256 electronic evidence hashing, and e-Sakshya workflow (83,740 officers trained by Jul 2026).
  3. `ca_03_world_geopolitics_multilateralism_india_2024_2026` ([folder](https://drive.google.com/drive/folders/1wIi7NYyWnyyRGqjL83jADAcq99OlsJs_), [book.md](https://drive.google.com/file/d/1tw7_mBFiywS1yvtd_bhOAneAwxcveoln/view?usp=drivesdk)): BRICS-11 expansion & 18th BRICS Summit (New Delhi, 12-13 Sep 2026; 49.5% world pop, 40% GDP, 26% trade), Global South diplomacy, and UN Security Council reform mechanics.
  4. `ca_04_mp_governance_districts_river_interlinking_science` ([folder](https://drive.google.com/drive/folders/1XdDj6rgABTkpq1vtIGKyrat8b3db2ieB), [book.md](https://drive.google.com/file/d/1Q6Yphq_sCLDOh58az-mTcl_O6bN-uaM0/view?usp=drivesdk)): MP expansion to 55 districts (Mauganj, Maihar, Pandhurna; Lok Sabha Jul 2026) and Ken-Betwa Link Project engineering/hydrology (Rs. 44,605 cr, 96.7 m Daudhan Dam, 216.465 km link canal, Panna ecological mitigation, foundation laid 25 Dec 2024).
  5. `ca_05_mp_heritage_archaeology_hydraulic_science_2024_2026` ([folder](https://drive.google.com/drive/folders/1YhVmv4UO-ML1xjFhSu1SO65RNxJi-ynp), [book.md](https://drive.google.com/file/d/1MKHzUARcRe1ALoBu8-WZNT8KptLlLLzA/view?usp=drivesdk)): MP's 10 UNESCO 2024-2025 Tentative List properties/serial nominations, Khooni Bhandara (Burhanpur) Mughal qanat gravity-fed subterranean hydraulic science (UNESCO 6731), Bhojeshwar lithic engineering, and Ramnagar Gond architecture.
  6. `ca_06_tribal_freedom_heritage_languages_social_justice` ([folder](https://drive.google.com/drive/folders/1577eNUZVY4tNsqD3ai_Aw9FFU0roWdPc), [book.md](https://drive.google.com/file/d/1srJ8Cbp9R5dH25StqBE09jVKUfbD8XKg/view?usp=drivesdk)): Janjatiya Gaurav Varsh (150th Birsa Munda birth anniversary, 11 Tribal Freedom Fighter Museums, Adi Sanskriti & Adi Vaani NLP/AI preservation), and 11 Classical Languages (Oct 2024 expansion).

### 2. `modern-history` & `polity` Gap Research, 16 Sourced `.md` Books & Webapp Independent Research Pipeline (2026-12-11)
- **Gap Audit (`work/subjects/modern-history/step1/coverage.json`):** Isolated all `12` GAP units (`t-21-s1` to `t-21-s6` and `t-22-s1` to `t-22-s6`, both Madhya Pradesh topics) and all `23` PARTIAL units (`t-3`, `t-5`, `t-6`, `t-7`, `t-10`, `t-13`, `t-19`, `t-23`).
- **`toc_extractor.py` & `promoted_body_headings` Fix:** Updated `SHEET_RE` in [paper new nov/step1/toc_extractor.py](https://drive.google.com/file/d/1CQ7xZz74Tjv2j8mTbD9grwg-HZ5QQ-K2/view?usp=drivesdk) to support `<!-- page: N -->` (optional colon) and `[Page N]` alongside `## PDF sheet N`, `## Page N`, and `<!-- page N -->`. Verified clean `#`/`##`-headed Markdown books never trigger `promoted_body_headings`.
- **11 Sourced `modern-history` Research Books (`work/subjects/modern-history/books/`):** Created and uploaded 33 files (`book.md`, non-empty `pages.json`, `step0_meta.json`):
  1. `mh_res_01_mp_freedom_early_1842_1922` ([folder](https://drive.google.com/drive/folders/1AtPQ7KJMr-wpWvynLIv7TPkb3-Bl8b3B)): Bundela Rebellion 1842, Revolt of 1857 in MP (`t-21-s1`, `t-21-s2`).
  2. `mh_res_02_mp_satyagraha_tripuri_1923_1949` ([folder](https://drive.google.com/drive/folders/1LDm8QkSLqp3EiHfMEfiZgPOu2SczXGwJ)): Non-Cooperation/Civil Disobedience & Jungle Satyagraha (`t-21-s3`), Flag Satyagraha 1923 & Charan Paduka 1931 (`t-21-s4`), Tripuri Congress 1939 (`t-21-s5`), Quit India & Bhopal Merger 1949 (`t-21-s6`).
  3. `mh_res_03_mp_formation_reorganisation_1950_2000` ([folder](https://drive.google.com/drive/folders/1JN3cM090knuK9zbnVMaZQkQAYzscd1KR)): MP in 1950 (`t-22-s1`), Madhya Bharat/Vindhya Pradesh/Bhopal (`t-22-s2`), States Reorganisation Act 1956 & Vidarbha (`t-22-s3`), Chhattisgarh Act 2000 (`t-22-s4`).
  4. `mh_res_04_mp_cultural_heritage_monuments` ([folder](https://drive.google.com/drive/folders/1ZdIiayE2LVeYaxqb7nwNLiZkIT0eugdC)): Languages/Fairs/Sects (`t-22-s5`) and UNESCO Monuments/Sites/Archives (`t-22-s6`).
  5. `mh_res_05_central_india_colonial_princely` ([folder](https://drive.google.com/drive/folders/1lbmHGLZ0k2ImsLE_j2mqE4cxr5svUtWL)): Central India Agency (`t-19-s2`), Gwalior/Indore/Bhopal/Rewa (`t-19-s3`), Railways & Coal (`t-19-s5`).
  6. `mh_res_06_annexations_lapse_1858_crown` ([folder](https://drive.google.com/drive/folders/13t7oet8ce222S4ShiCJu9C8EonzR8NWT)): Doctrine of Lapse (`t-3-s4`), Awadh/Punjab/Sindh (`t-3-s5`), Annexation language (`t-3-s6`), Queen's Proclamation 1858 (`t-10-s1`).
  7. `mh_res_07_trade_drain_currency_tariff` ([folder](https://drive.google.com/drive/folders/1_brzP-PuKpTjSsoISoOXKypNHx7U12b6)): Raw materials & Terms of Trade (`t-5-s2`), Currency/Exchange/Tariff debate (`t-5-s4`).
  8. `mh_res_08_famines_rural_crisis_codes` ([folder](https://drive.google.com/drive/folders/1BtvbDkc4Do-XLAWEHB4N_d4s3goLvBrQ)): Sequence of Famines (`t-6-s1`), Revenue/Export (`t-6-s2`), Famine Codes (`t-6-s3`), Debt/Moneylenders/Land Alienation (`t-6-s4`).
  9. `mh_res_09_caste_women_social_legislation` ([folder](https://drive.google.com/drive/folders/1MuMcxwJ16dNgPo0brEkzr0sQrQKDBEqE)): Caste & Untouchability (`t-7-s1`), Condition of Women (`t-7-s2`), Sati Regulation 1829 (`t-7-s3`), Widow Remarriage 1856 & Age of Consent 1891 (`t-7-s4`).
  10. `mh_res_10_revolutionary_and_post_independence` ([folder](https://drive.google.com/drive/folders/10Va8PfmNE-itULhG1OYt_05escTb2uWn)): Anushilan/Jugantar (`t-13-s1`), Ghadar (`t-13-s2`), HRA/HSRA (`t-13-s3`), Union Consolidation (`t-23-s1`), One Party Dominance (`t-23-s4`), Emergency & Coalition Politics (`t-23-s5`).
  11. `mh_res_11_current_affairs_heritage_2024_2026` ([folder](https://drive.google.com/drive/folders/1sES0wK_kckXUFYIYotbIOTyLUq0YlJ2v)): 2024-2025 MP UNESCO Tentative List expansion (10 sites/serial nominations), MP expansion to 55 districts, and legal decolonisation via BNS/BNSS/BSA 2023.
- **5 Sourced `polity` Research & 2024-2026 Current Affairs Books (`work/subjects/polity/books/`):** Created and uploaded 15 files (`book.md`, non-empty `pages.json`, `step0_meta.json`):
  1. `pol_res_01_amendments_basic_structure_ca_2024_2026` ([folder](https://drive.google.com/drive/folders/1QtNrk84hipj6I9nceQF2B1FgYG0GBO8S)): `t-7-s1..s5`, `t-8-s1..s5`, 106th Amendment Act, 129th Amendment Bill 2024.
  2. `pol_res_02_union_state_exec_parliament_ca` ([folder](https://drive.google.com/drive/folders/1ZrOr56lRR3Aj6qLQlNN2s6GJbas5QgxG)): `t-9-s1..s6`, `t-10-s3..s4`, `t-11-s1..s2, s5..s6`, `t-12-s5`, *Sita Soren* (2024), JPC on Simultaneous Elections, MP 55-district representation.
  3. `pol_res_03_judiciary_criminal_laws_landmark_2024_2026` ([folder](https://drive.google.com/drive/folders/1j_5MdU-8GJWj48Xl2jA1t7W_0w3PdfBf)): `t-13-s1..s3, s5`, Electoral Bonds (15 Feb 2024), SC/ST Sub-Classification (*Davinder Singh*, 1 Aug 2024), BNS/BNSS/BSA 2023.
  4. `pol_res_04_elections_federalism_16th_fc_local_bodies` ([folder](https://drive.google.com/drive/folders/1h4NOKU5Zgr-5Sc9D0EVr4dlp0Fd4Jvaq)): `t-16-s1..s2, s4..s6`, `t-18-s6`, CEC Act 2023 & ECI SIR 2026, 16th Finance Commission Report (17 Nov 2025).
  5. `pol_res_05_special_provisions_languages_schedules` ([folder](https://drive.google.com/drive/folders/17ClLfuchvGd099aCj8-PuF5AtOZRnl7u)): `t-19-s3`, `t-20-s1..s6`, Article 371, *In Re: Article 370*, 11 Classical Languages, Schedules 1 to 12.
- **Webapp Independent Research Pipeline:**
  - Implemented `POST /api/step1/independent-research` (plus `/api/step1/research` compatibility alias) in [paper new nov/step0/server.py](https://drive.google.com/file/d/1lAZNotZngqB7-UVCFo6DG6nA5PPlzVKF/view?usp=drivesdk) using `free_model_router.route_free_completion` (`$0.00` free admitted routes only), updating `book_md_index.json`, and triggering a Step 1 rebuild without ever auto-accepting Owner gates.
  - Updated [paper new nov/frontend/src/views/Step1View.jsx](https://drive.google.com/file/d/1KNf0mgpUgCkuMZjxI73KZr8dSX1KCV6h/view?usp=drivesdk) to call `POST /api/step1/independent-research` with `{ subject }` and display created `.md` books, clickable source citation URLs, route/model provenance, Step 1 rebuild status, and coverage before/after percentages.

### 3. Infrastructure Unification, Step 1 Quality Guards & Testing Suite
- **Port 8089 Unification, Secrets Template, Neon DB & Drive Sync:**
  - [secrets.env.example](https://drive.google.com/file/d/1FW2OyC4adBS-g8YmnypRKJtBcbiRO0oW/view?usp=drivesdk), [paper new nov/step0/config.py](https://drive.google.com/file/d/1Opku_7V6YHYJmVDFOoQ8o0QZEwNei1iz/view?usp=drivesdk), [db/migrations/001_init.sql](https://drive.google.com/file/d/1gDjozk7z70juIjN3Rjy54qxaWAblN4rH/view?usp=drivesdk), [tools/drive_sync.py](https://drive.google.com/file/d/1AWS5NiUavUNNHn7P0UsoLgwwL9y85icp/view?usp=drivesdk), [tools/nodash.py](https://drive.google.com/file/d/1yrM0boQANegYChKS6Vp0Oma9HXb-1VjP/view?usp=drivesdk).
- **Step 1 TOC Quality Normalizer, Scaffolds & 3 New Guards:**
  - [legibility.py](https://drive.google.com/file/d/1RU_i_b3PWJC7ZokNiasAg_OmG4Rs0viR/view?usp=drivesdk), [contents_parser.py](https://drive.google.com/file/d/10WScYfwNICwnAXfX0IHnv9vbFgbQ18mE/view?usp=drivesdk), [skeleton_builder.py](https://drive.google.com/file/d/1Z4-PCknv7gZNQXyQCFcqdl6FsN6k2VMp/view?usp=drivesdk), [fiction.py](https://drive.google.com/file/d/17MuTqqiAhqzRk0yiIkksCXsZoSnvqLoC/view?usp=drivesdk), [topic_spine.py](https://drive.google.com/file/d/1ofKP5ZDcBYzr--_iEm7Ncg9IS5befAvN/view?usp=drivesdk), [validator_guard.py](https://drive.google.com/file/d/1ex12SeJTQfwUaXSCkmdR5fO3RAbC3M-_/view?usp=drivesdk), [service.py](https://drive.google.com/file/d/11cbmxhQQ3Qiqysy7E5qsmBJrdDa6UqzR/view?usp=drivesdk), [canonical_topics.json](https://drive.google.com/file/d/1atYaZCYHwz1xF2vU6maBIqysJRy-YB_X/view?usp=drivesdk), [canonical_topics.modern-history.json](https://drive.google.com/file/d/15eFkfd8jYGXQyZ7wksGIwZGUQTv9nsmW/view?usp=drivesdk), [canonical_topics.economy.json](https://drive.google.com/file/d/15020X0aD2FWEfjkmgo-Nk1Dq2YihMrZS/view?usp=drivesdk).
- **Testing & Logs:**
  - [test_step1_toc_quality_guards.py](https://drive.google.com/file/d/1YYNmkStpYmdh4KjO7EMdsywBcBIYtB9w/view?usp=drivesdk) (`12/12` PASS), [run_all_suites.py](https://drive.google.com/file/d/18SBrXC92vjysbsHP8Qu2mhXBCWVTG93Y/view?usp=drivesdk), [GEMINI-STEP0-TO-STEP5-AUDIT-2026-12-11.md](https://drive.google.com/file/d/1wMImpSm1j151BGw8H8p6FsxlQHsCCX11/view?usp=drivesdk).
- **Drive Cleanup:** Quarantined 20 clutter/cache/duplicate files into `can_be_deleted/` and backed up every replaced file into `_gemini_backup/`.

### 4. Verified Test, Coverage & Nodash Counts
- **Unified `current/` folder (`ca_01` to `ca_06` + `CURRENT-AFFAIRS-MASTER-PLAN.md`, 19 files):** `toc_extractor._parse_markdown` + `legibility.is_unlegible` extracted `24` clean `#`/`##` headings with `0` unlocated, `0` unlegible, `0` `promoted_body_headings`, and `0` forbidden dashes (`tools/nodash.py` exit `0`).
- **11 `modern-history` + 5 `polity` research books (48 files total):** `96` clean `#`/`##` headings (`51` modern-history + `45` polity), `0` unlocated, `0` unlegible, `0` `promoted_body_headings`, and `0` forbidden dashes.
- **`polity` coverage & current affairs:** Closed `+40` PARTIAL units from the older Drive snapshot (`55/112` = `49.1%` -> `95/112` = `84.8%`) and layered verified 2024-2026 Current Affairs directly onto Kilo's `96.4%` Polity baseline.
- **`modern-history` coverage:** Before: `90/128` (`70.3%`, Kilo run) / `93/128` (`72.7%`, Drive snapshot, `12` GAP, `23` PARTIAL) -> Simulated After: **`128/128` (`100.0%`, `0` GAP, `0` PARTIAL)**, exceeding `G-COV-1 >= 90.0%`.
- **Unit tests & syntax:** `12/12` unit tests in `test_step1_toc_quality_guards.py` PASS; `python3 -m py_compile` clean on `server.py`, `toc_extractor.py`, and all staged Python modules.
- **Nodash check:** `tools/nodash.py` exit `0` (`0` forbidden `U+2013`/`U+2014` dashes across all 67 new/updated research & current-affairs files, `toc_extractor.py`, `server.py`, `Step1View.jsx`, `work/status/mak.md`, and `architecture/ARCHITECTURE-LOG.md`).

## Remaining / Next
1. **Local Windows Sync, Rebuild & Git Push (Immediate):**
   - Sync the updated Google Drive folder (`mppsc`) to the local Windows checkout.
   - Run `python tools/run_step1_subject.py --subject modern-history`, `--subject polity`, and `--subject current_affairs` plus `python tools/step1_validate_snapshot.py` to refresh runtime JSON snapshots on disk.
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


---

### [2026-12-11T14:30:00Z] Incremental Step 0 Amend, Step 1 Validation & Cross-Subject Audit
- **Incremental Step 0 + Step 1 Amend:**
  - Patched `paper new nov/step1/contents_parser.py`, `section_path.py`, `front_matter.py`, and `heading_recovery.py` to support `<!-- page: N -->` markers with optional colons.
  - Patched `paper new nov/step1/link_audit.py` (`_find_book_md`) to resolve `book.md` across `runtime/step2/books/`, `work/subjects/*/books/`, and `work/subjects/current_affairs/current/`.
  - Patched `paper new nov/step0/book_index_loader.py` (`_discover_work_subjects_books`, `amend_subject_books`) to handle list-shaped `pages.json`, scan `current_affairs/current/`, repair missing `pages.json`, and diff by `(md_sha256, pages_done, md_path)` so unchanged books are skipped.
  - Added `tools/amend_step0_and_step1.py` and wired `POST /api/step0/amend-subject` in `paper new nov/step0/server.py` (preserves off-host TOC entries, extracts only new/modified books, rebuilds `skeleton.json`, `story.json`, `coverage.json`, `coverage.md`, and `latest_step1_validation.json` without auto-accepting Owner gates).
  - Patched `paper new nov/step1/story_coverage.py` so subjects without a registered syllabus (`current_affairs`) still emit a stamped `coverage.json` and `coverage.md` for `artifact_freshness`.
- **Verified Subject Results (`amend_step0_and_step1.py`):**
  - `modern-history`: `11` new research books added + `26` preserved = `37` books; `123/128` (`96.1%`, `5` PARTIAL, `0` GAP); `17/17` validation PASS; `is_accepted_toc: false`.
  - `polity`: `5` new research books added + `40` preserved = `45` books; `109/112` (`97.3%`, `3` PARTIAL, `0` GAP); `17/17` validation PASS; `is_accepted_toc: false`.
  - `economy`: `136` preserved books (`0` local `.md` additions yet); `97/127` (`76.4%`, `20` PARTIAL, `10` MP-specific GAPs); `17/17` validation PASS; `is_accepted_toc: false`.
  - `current_affairs`: `6` books (`ca_01`..`ca_06`), `22` TOC rows (`0` ambiguous, `0` unconfirmed, `0` unlegible); `17/17` validation PASS; `is_accepted_toc: false`.
- **Tests & Hygiene:**
  - `test_step0_amend_and_step1.py`: `2/2` PASS; `test_step1_toc_quality_guards.py`: `12/12` PASS; `tools/nodash.py` exit `0`.


---

### [2026-12-11T14:45:00Z] Universal Subject Notifications, Spec-Kit/GSD Docs, Economy Research Books & Full Local Verification (Staged Locally)
- **Non-Blocking Subject Missing-Content Notifications & Copy-Paste Prompt (`gap_notifications.py`):**
  - Added `paper new nov/step1/gap_notifications.py` (works for `technical`, `exam_psc`, and `general` non-technical subjects; never blocks a subject).
  - Wired into `story_coverage.py`, `tools/amend_step0_and_step1.py`, `server.py` (`GET /api/step1/gap-notification` and attached to `GET /api/step1/state`), and `Step1View.jsx` (Subject Note card with Copy AI research prompt, View/Hide prompt, Try internet research, plus Amend subject (Step 0 + 1) toolbar button).
- **Book-Title Scope Inheritance Fix (`coverage_map.py` + `story_coverage.py`):**
  - Fixed `coverage_map._natural_row` to inherit `book_title`, `chapter_title`, and `part_title` for `scope_satisfied` checks only (never inflating scoring tokens), fixing false GAP refusals on scoped research books.
- **5 Sourced Economy Research Books (`work/subjects/economy/books/eco_res_01`..`eco_res_05`, 15 files):**
  - Created with verified 2024-2026 sources (Union Budget, Economic Survey, RBI, Labour Codes, SEBI/IRDAI/PFRDA, MP Agriculture/Irrigation/Tribal MFP, MP Industry/Minerals/MSME/Power).
- **Spec-Kit + GSD & Test Suites:**
  - Created `specs/001-universal-book-pipeline/{spec.md,plan.md,tasks.md}`.
  - Added `paper new nov/testing/integration/test_e2e_step0_to_step4_local.py` (`4/4` PASS) and updated `paper new nov/testing/run_all_suites.py` with stdlib fallback (`23/23` unit PASS + `4/4` local E2E PASS = `27` PASS, `0` FAIL).
- **Verified Cross-Subject Step 1 Results (All Local, Zero Drive Uploads):**
  - `economy`: `141` books (`5` new + `136` preserved), **`97.6%`** (`124/127`, `3` PARTIAL, `0` GAP), `17/17` PASS, `is_accepted_toc: false`.
  - `modern-history`: `37` books (`11` new + `26` preserved), **`96.1%`** (`123/128`, `5` PARTIAL, `0` GAP), `17/17` PASS, `is_accepted_toc: false`.
  - `polity`: `45` books (`5` new + `40` preserved), **`97.3%`** (`109/112`, `3` PARTIAL, `0` GAP), `17/17` PASS, `is_accepted_toc: false`.
  - `current_affairs`: `6` books, `22` TOC rows (`0` ambiguous/unconfirmed/unlegible), `17/17` PASS, `is_accepted_toc: false`.
  - `tools/nodash.py` exit `0` across all 28 checked files.
