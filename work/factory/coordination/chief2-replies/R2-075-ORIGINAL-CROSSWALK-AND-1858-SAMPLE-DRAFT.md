# R2-075 Original Crosswalk and Worked 1858 Sample Draft

| Field | Value |
| :--- | :--- |
| Artifact status | `DRAFT_RESULT_READY`, `DEMONSTRATION_NOT_ACCEPTED_CHAPTER` |
| Role | R2-075 synthesis child for Chief2 (`deepai-avd`) |
| Branch and base HEAD | `arena/deepai-master-factory` at `8794578d8483c5d8aca76fc886688581ebcb27a1` |
| R2 input revision | `origin/arena/0bc8aeb1-mp` at `f4f58e3a9d4befc0553c9b50e90cc692d8f0678b` |
| Squad 2 reference checked | `origin/arena/deepai-squad2-mh05-08` at `869869ae5eadfa1ec26cdb3e418d4afac320e4ad` |
| Whole-book Modern History truth | `0` of `20` chapters independently accepted; Step 1 gate `OPEN`; Step 2 and Step 3 `HELD` |
| Dash invariant | Zero `U+2013` (en dash) and zero `U+2014` (em dash) in authored text |
| Attribution guard | Part 2 worked sample is an original bounded demonstration from local sources; NOT authored by Claude or Kimi |

---

## Part 1: Requirements Crosswalk Table

**Method and honesty rules:**
- Every Claude and Kimi locator below was directly opened in this session (`architecture/rag claude for webapp.md`, 6760 lines; `architecture/kimi for webapp.md`, 3308 lines).
- Absent items carry `NOT_FOUND` plus the exact search string and file scope tested.
- Paraphrases are written as descriptions; only strings inside quotation marks reproduce exact opened wording.
- Note on file availability: `work/factory/coordination/to-lead/R2-075-BOUNDED-LEGION-AVD-CONTINUITY-AND-EXAMPLE-CONTRACT.md` and `work/researcher-2/reviews/R2-073-STAGE-COMPLETION-AND-UI-CONTRACT-REVIEW.md` are `NOT_FOUND` in the local working tree at `8794578d` and were read via `git show origin/arena/0bc8aeb1-mp:<path>` at `f4f58e3a`.

| # | Exact Claude original locator | Exact Kimi original locator | R2 / Owner requirement | Current manual criterion | Gap or conflict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `architecture/rag claude for webapp.md` > `# Architecture, Part 1 of 4` > `## 1. Architecture at a glance` (L18-L35); `## 0. Doubts and corrections` D10 (L880); `### 1.5 Precedence order` (L2735-L2743) | `architecture/kimi for webapp.md` > `# PART 1 OF 5 - THE CORE ENGINE` > `## 1.6 Roles and independence matrix` (L143-L156); `# PART 7` > `## Shared preamble` (L2902-L2929) | Opened source page decides facts; Owner decides scope/release; model agreement is never factual verification (`R2-075`, `R2-073`, `MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` L11) | `00-INDEX-AND-AUTHORITY.md` Section 1 (Rank 1 opened page, Rank 2 Owner decision, Rank 3 committed ledger, Rank 4 manuals, Rank 5 historical plans); `07-STAGE-CRITERIA-REGISTER.md` `C1-01`..`C1-04`, `C2-02`..`C2-04` | Aligned on authority hierarchy. Gap: earlier `work/topics/history-1858/` drafts and `subjects/history/assets/svg/mh-07-goi-act-1858-proclamation.svg` predate whole-book Modern History enforcement and need strict re-grounding. |
| 2 | `architecture/rag claude for webapp.md` > `## 7. What I assume while waiting` Q3 (L376); `# Part 4` > `## 9. POC scope (confirmed: exactly five topics)` (L3693-L3709) | `architecture/kimi for webapp.md` > `## C. What is still missing` Q2 (L43); `### Wave 2 - Five gold topics` (L1704-L1721); `### D-0004` (L2273-L2277) | Current Owner/R2 scope governs whole-book Modern History `MH-01`..`MH-20` (`H17` first for production/release; `R2-073`, `AGENTS.md`, `START-HERE.md`) rather than 5 isolated cross-subject POCs | `00-INDEX-AND-AUTHORITY.md` Section 6 ("Five-POC release scope" conflict row: whole-book Modern History governs); `03-LANE-PRODUCER.md` Section 1 (5 lanes covering `MH-01`..`MH-20`) | **Major scope conflict resolved in manuals:** Claude (`L3693`) and Kimi (`D-0004`, `L1704`) freeze a 5-POC release slice (1858 Proclamation as Topic 2), whereas current Owner direction requires whole-book `MH-01`..`MH-20` Step 1 closure before Step 2/3 scaling. |
| 3 | `architecture/rag claude for webapp.md` > `## 0. First: the phase lists reconciled` (L392-L413); `## 2. Phase blocks` P0-P9 (L437-L834); `## 2. Phase blocks P10 to P16` (L927-L1216); `### 5.3 Stages in detail` K0-K3 (L179-L224) | `architecture/kimi for webapp.md` > `## A. Phase awareness` (L3-L31); `# PART 2` Track A + P0-P7.5 (L206-L583); `# PART 3` P8-P16 + Final Gate (L590-L928) | Five-stage / Step 1-3 visible workflow (`Step 1` open: sources+TOC/skeleton; `Step 2` held: extract+OurData; `Step 3` held: research+teacher draft+visual blueprint+assets+pilot; `R2-073`, `R2-075`) | `00-INDEX-AND-AUTHORITY.md` Section 4 rule 1; `07-STAGE-CRITERIA-REGISTER.md` Sections 2-4 (`C1-01`..`C1-12`, `C2-01`..`C2-12`, `C3-01`..`C3-12`) & Section 7 (`R01-R13`, `A01-A13` retained) | **Naming/granularity mismatch:** Claude/Kimi organize 21 micro-stops (`P0`..`P16` + half-gates + `K0`..`K3`/`A1`..`A3`). Current manuals compress navigation to Step 1-3 criteria (`C1`/`C2`/`C3`) while preserving `R01-R13`/`A01-A13` where used. Coalescing rules in Claude L889-L893 prevent silent phase skipping. |
| 4 | `architecture/rag claude for webapp.md` > `#### K0: Source inventory and integrity` (L181-L188); `### P1.5: Source validation` (L498-L528); `## 0.1 Part 2 addendum` P1.5 (L904); `# Auditor 1 source-opening checklists` (L3305-L3334) | `architecture/kimi for webapp.md` > `### A1` (L208-L224); `## P1 - SOURCE INGESTION` (L286-L315); `## P1.5 - SOURCE VALIDATION` (L316-L343) | Step 1 requires verified source identity tuple (SHA-256, bytes, edition), readable page/region check, separate observed `printed_page` and `pdf_sheet`, and zero offset transfer (`R2-073`, `R2-075`, `02-CHIEF2-SYNTHESIS-SOURCES-OCR.md`) | `07-STAGE-CRITERIA-REGISTER.md` `C1-01`..`C1-04`; `03-LANE-PRODUCER.md` Sections 3, 5, 10 (`C1-01`..`C1-04`) | Gap closed in manuals: Claude/Kimi name page/edition checks in prose, whereas actual PDFs (`Spectrum 2017` vs `2020`, `TN Class 12` 2-up scans) proved per-page offset shifts (+29 vs +23 inside `Spectrum 2017`) and required explicit separation of `printed_page` and `pdf_sheet`. |
| 5 | `architecture/rag claude for webapp.md` > `### P2.5: Identity and syllabus reconciliation` (L559-L588); `## 0.1` P2/P2.5 (L905-L906) | `architecture/kimi for webapp.md` > `## P2.5 - IDENTITY AND SYLLABUS RECONCILIATION` (L372-L398); `### P2.5` T1-T4 (L387-L392) | Evidence-based legacy alias crosswalk (`H17`, `H25`), explicit separation of `source_derived` vs `gap_candidate`, and Owner TOC disposition (`R2-073`, `R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C1-06`, `C1-09`, `C1-10`; `03-LANE-PRODUCER.md` Section 3 rules 2 & 5; `00-INDEX` Section 6 (`H25` `NOT_EXTRACTED_TO_OUR_DATA`) | Conflict discovered & partially repaired: legacy chapters 16/17 showed false 100% completion (`F2`), `H25` lacked `our-data/h25.json` (`F4`), and `059` role runbooks (`work/design/overnight-execution-059/`) are `NOT_FOUND` on this checkout (`00-INDEX` Section 2). |
| 6 | `architecture/rag claude for webapp.md` > `#### K1: Per-book extraction` (L189-L205); `#### K2: Extraction validation` (L206-L213); `### 5.6 What "no fact missed" means operationally` (L261-L269) | `architecture/kimi for webapp.md` > `### A1 - Book -> claim-level KB` (L208-L224); `### 5.1 Knowledge base schemas` (L1544-L1613); `## 7.3 WAVE 1 KB EXTRACTION SOP` (L3094-L3122) | Step 2 requires immutable per-book extraction + page/block ledger, OCR accuracy & reading-order checks, preserved exceptions/tables/footnotes, conflict preservation, and verified backup/restore (`R2-073`, `R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C1-07`, `C1-08`, `C1-11`, `C2-01`..`C2-12`; `03-LANE-PRODUCER.md` Section 4 (`OCR_PENDING`, `BLOCKED_ENCRYPTED`, `HELD_STEP2`) | **Gap:** Claude/Kimi assume working OCR/K1-K2 extraction (`K1` page ledger), whereas `AVDGLL53-5` lacks `tesseract`, `ocrmypdf`, `PyMuPDF`, `PaddleOCR`, `Docling`, and `Marker` (`NOT_INSTALLED`), blocking automated OCR on `Grover`, `NCERT Part 3`, and `5.Viceroys`. Also `R2-075` restore-test backup requirement has no matching spec in Kimi/Claude. |
| 7 | `architecture/rag claude for webapp.md` > `### 5.2 Source authority tiers` (L167-L178); `#### Side layers` KB-C (L227); `## 0. Doubts` D6 (L876); `## 7.` Q1 (L374) | `architecture/kimi for webapp.md` > `## P1` T4 (L308); `### A3 - Gap list` S2-S3 (L245-L246); `## P10` (L658-L706) | Step 3 authorizes external/current-affairs research only with approval & `as_of` dates; zero coaching/YouTube material presented as settled fact (`R2-073`, `R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C3-05`, `X-03`; `02-CHIEF2-SYNTHESIS-SOURCES-OCR.md` | **Active source-tier tension:** Local corpus includes T3 coaching notes (`Udaan_Modern_History_2021.pdf`, `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf`) already cited in `CANDIDATE-MH-TOC-SKELETON-01.json` MH-07. Per Claude D6 (`L876`) and `02-CHIEF2`, T3 files are recall/navigation leads only and must never ship as authoritative proof without T1/T2 verification. |
| 8 | `architecture/rag claude for webapp.md` > `### P6: Content authoring` (L685-L716); `### P9` (L803-L834); `## 0.` D2 (L872); `## 0.1` P6/P9 (L909, L912) | `architecture/kimi for webapp.md` > `## P6 - CONTENT AUTHORING` (L490-L520); `## P9 - ARTISTIC AND EDITORIAL REFINEMENT` (L624-L657) | Teacher-first explanation (background, mechanism, relationship, consequence), explicit claim/qualification links, zero invented dialogue/motive, no forced 4-beat boxes or summary stubs (`R2-073`, `R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C3-02`, `C3-03`, `C3-06` | Aligned in principle. Minor tension: Claude `### 6.5 The teacher walkthrough` (L348-L357) defines 5 named scene beats (`Look/Notice/Think/Link/Check`), while `R2-075` forbids forced 4-beat boxes across prose; walkthrough beats apply only where a Scene Panel exists. |
| 9 | `architecture/rag claude for webapp.md` > `## 2. The Goal Tree` (L39-L78); `## 3. The question system` (L79-L130); `## 4. Confusion protocol` (L131-L153) | `architecture/kimi for webapp.md` > `## 1.3 The five question flows` (L90-L101); `## 1.4 Goal-first protocol` (L102-L116); `## 1.5 Question record schema` (L117-L142) | Reuse existing Goal/Self/Confusion/Test/Betterment question contracts rather than introducing mandatory GSD/BMAD/SpecKit ceremony (`R2-073` item 4, `R2-075`) | `00-INDEX-AND-AUTHORITY.md` Section 6 ("GSD, BMAD, SpecKit" row); `04-INDEPENDENT-VALIDATOR-CRITIC.md` Sections 2-4 | Aligned: existing inquiry architecture provides `G`/`S`/`C`/`T`/`B` flows and 13/14-field question records without needing heavy new ceremony. |
| 10 | `architecture/rag claude for webapp.md` > `### P10-A` (L927-L967); `### P10-B: Betterment Summit` (L968-L972, L1217-L1263); `## 0.` D10 (L880) | `architecture/kimi for webapp.md` > `## P10 - VALIDATION (four independent audits in parallel)` (L658-L706); `## 1.6 Roles and independence matrix` (L143-L156) | Strict separation between producer self-check, non-author Validator (exact revision+hash), and separate Improvement Critic; model diversity alone is not independence (`R2-073`, `R2-075`) | `04-INDEPENDENT-VALIDATOR-CRITIC.md` Sections 1, 3, 4 (`NON_INDEPENDENT_PARTIAL`, rubric non-offset rule); `07-STAGE-CRITERIA-REGISTER.md` `C2-11`, `C3-11`, `C3-12`, Gate rule 5 | **Gap in existing artifacts:** `MH-01`..`MH-20` producer validation files all currently show `independent_acceptance: PENDING` (`R2-073`), and `work/topics/history-1858/` recorded nominal family-level independence (`AUD2-H1858-R4` Limits) rather than cross-session verified closure across all 5 lanes. |
| 11 | `architecture/rag claude for webapp.md` > `### 4.1 Five verdict lanes` (L1266-L1277); `### 4.4` (L1306-L1316); `### 4.5` (L1317-L1332); `## 0.` D7 (L877) | `architecture/kimi for webapp.md` > `## 1.7 Status model` (L157-L162); `## 1.9 Return routes` (L173-L185); `## THE FINAL OVERALL GATE (F)` F1-F7 (L904-L928) | Five non-averaged verdict lanes; `NOT RUN` never rendered as `PASS`; return defects to earliest owning stage; repair triggers hash retest (`R2-073`, `R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` Section 1 (`PASS`/`FAIL`/`BLOCKED`/`NOT_RUN`/`PENDING`), Section 6 rules 4-5; `04-INDEPENDENT-VALIDATOR-CRITIC.md` Section 3 rule 8 | Aligned. Audit check on `work/topics/history-1858/evidence/gaps.yaml` confirmed an arithmetic metadata mismatch in `gap_summary` noted by `AUD1-H1858-R1`, illustrating why machine-checked revision binding (`C2-12`/`X-01`) is required. |
| 12 | `architecture/rag claude for webapp.md` > `## 6. Representation layer` (L279-L310); `### 6.4` rule of thumb (L341); `# How many visuals: derive, never hardcode` (L6262-L6316) | `architecture/kimi for webapp.md` > `## 4.1 Selection principle` (L941-L955); `## P4` S8 (L443); `# PART 6A` (L2701-L2773) | Question-first visual choice; explicit permission for `no visual` or `no raster needed` (pure SVG preferred for institutional mechanism); zero mandatory image/SVG quota (`R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C3-07`; `06-IMAGE-IMPLEMENTOR.md` Section 4 (no decorative quota; max 20 prompts/batch) | **Conflict/drift in Kimi vs R2-075 & Claude:** Kimi `## PART 6A` (L2759-L2773) worked 1858 count proposed `4 images, 3 pure SVGs`, while `work/topics/history-1858/` & `R2-075` favor pure SVG (`no raster needed`) for institutional shift. Also Kimi (`L364`, `L1044`) cites `22/batch` whereas `06-IMAGE-IMPLEMENTOR.md` caps at `20` prompts/batch (`max 20`). |
| 13 | `architecture/rag claude for webapp.md` > `### 6.3 Honesty devices` (L311-L328); `### 6.4 Image under SVG` (L329-L347); `## 5. Omni Flow` (L1338-L1413) | `architecture/kimi for webapp.md` > `## 4.3 The visual honesty grammar` (L986-L1010); `## 4.4 Image-under-SVG` (L1011-L1085); `# PART 6B` (L2774-L2840); `books/history/art-direction.yaml` (L3126-L3145) | Visual honesty (confidence lines, no false geographic/time precision), zero baked-in raster typography, `"Illustrative reconstruction"` badge, 1 image brief only if it teaches (`R2-075`) | `06-IMAGE-IMPLEMENTOR.md` Sections 2-6; `05-KILO-TOOLS-UI-SVG.md` | **Defect in existing repo SVG:** `subjects/history/assets/svg/mh-07-goi-act-1858-proclamation.svg` embeds `../../image repo/p06-1858-proclamation.jpg` (unresolved relative path/provenance/rights), omits a `.twin.html` file, claims `"Company dissolved"` in 1858, and claims `"no executive power"` without evidentiary limits. |
| 14 | `architecture/rag claude for webapp.md` > `## 0.` D3/D4/D5 (L873-L875); `### P12: Accessibility and print` (L1055-L1093) | `architecture/kimi for webapp.md` > `## P12 - ACCESSIBILITY AND PRINT` (L762-L792); `# PART 6C` (L2841-L2856) | Adjacent accessible text twin (`sr-only`), 100% static teaching with JS disabled, greyscale + A4 print proof, zero external script/ref in SVG (`R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C3-07`, `C3-08`, `C3-09`; `05-KILO-TOOLS-UI-SVG.md` | **Partial compliance:** `h1858-institutional-shift.svg` + `.twin.html` obeys static/greyscale pattern, whereas `mh-07-goi-act-1858-proclamation.svg` fails text-twin, greyscale-label parity, and offline image-path rules (`D4` L874). |
| 15 | `architecture/rag claude for webapp.md` > `## 0.` D2 (L872); `## 7.` Q8 (L379); `# 1858 Quick Recap skeleton` (L4806-L4882) | `architecture/kimi for webapp.md` > `## P8` G3/S6 (L594, L603); `# Part 2. Article 136 Quick Recap skeleton` (L1234-L1258) | Compact revision companion based strictly on accepted facts; separate verified exam/PYQ companion with zero invented marks (`R2-073`, `R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C3-04`, `C3-05` | **Gap:** Neither Claude (`L4806-L4882` 1858 skeleton) nor Kimi (`L1234-L1258` Art. 136 skeleton) implements an MPPSC/UPSC exam pattern companion verified against official notifications (`C3-05`); Claude L379 marks official syllabus source as `None` / open Q8. |
| 16 | `architecture/rag claude for webapp.md` > `## A. Webapp task, data and status model` (L1460-L1725); `## 3. Webapp Integration Safeguards` (L2778-L2851); `## 0.` D8/D9 (L878-L879) | `architecture/kimi for webapp.md` > `## 1.1 One engine, two execution modes` (L65-L75); `## 5.2 Webapp topic record` (L1614-L1682); `### P14` (L821-L849) | UI must render readable actual stage inputs, outputs, validation reports, critic/repair history, and revision precedence without exposing raw copyrighted book dumps (`R2-073`) | `05-KILO-TOOLS-UI-SVG.md`; `01-CHIEF1-INTEGRATION.md`; `07-STAGE-CRITERIA-REGISTER.md` Gate rule 4 (`HTTP 200` / `npm run build` != stage close) | **Live UI gap confirmed in R2-073 & `CHIEF2-R2-MANUALS-AND-LIVE-VERIFY-01.md`:** `/api/modern-history` returned only booleans/counts/hashes (`NOT_RUN` for full drilldowns & critic history), and Claude D8 (`L878`) + Kimi B4 (`L37`) both flagged Review Studio as unverified/unbuilt. |
| 17 | `architecture/rag claude for webapp.md` > `## 1. Durable Context Ledger Protocol` (L2640-L2758); `# Cold-Start Handoff Pack v0.1` (L3515-L3869) | `architecture/kimi for webapp.md` > `## 1.8 Decision ledger` (L163-L172); `# PART A - WAVE 0 FOUNDATION ARTIFACTS` `context-ledger.yaml` (L2243-L2468) | Bounded checkpoint continuity (task/input rev, owner, output hash, next cursor, blockers, receiver); zero hidden polling, VBS, startup persistence, or fictional sessions (`R2-075`) | `00-INDEX-AND-AUTHORITY.md` Section 4 rules 7 & 9; `07-STAGE-CRITERIA-REGISTER.md` `X-04`, `X-05` | Aligned. Gap: Claude (`state/ledger/`) and Kimi (`context-ledger.yaml`) use distinct YAML ledger layouts from current repo `work/factory/evidence/` + `data/modern-history/v2/` JSON/MD layout; manuals preserve existing repo artifacts without rewriting old packs. |
| 18 | `architecture/rag claude for webapp.md` > `## 0.` D1 (L871); `### DL-0040` Q1 (L2674-L2698); `### 2.4` `nodash.py` (L4634) | `architecture/kimi for webapp.md` > `## B.` item 2 (L35); `## 4.` item 3 (L441); `D-0010` (L2354-L2362); `DASH-001` (L2454) | Zero `U+2013` and `U+2014` in all newly authored prose, Markdown, HTML, SVG, and code; raw primary evidence preserved separately (`AGENTS.md`, `R2-075`) | `00-INDEX-AND-AUTHORITY.md` Section 4 rule 6; `07-STAGE-CRITERIA-REGISTER.md` `C1-12`, `C3-10`, `X-02` | **Subtle operational divergence:** Kimi `DASH-001` (L2454) rejects any `U+2013`/`U+2014` globally while Kimi L441 recommends exempting verbatim quotes; Claude `D1`/`DL-0040` stores raw quotes with `\u2014` escapes in KB + normalized hyphens in learner HTML; current manuals check authored output while keeping raw evidence separate. |
| 19 | `architecture/rag claude for webapp.md` > `## 4.` Disclosure tiers T0-T2 (L145-L152); `## 7.` Q1/Q2/Q5 (L374-L378); `# Final self-audit` (L2209-L2247) | `architecture/kimi for webapp.md` > `## C.` Q3-Q4 (L44-L45); `D-0013` (L2380); `D-0017` (L2408); `## Peer AI consultation` (L3052-L3063) | Approved free-only provider matrix (`NO_PAID_FALLBACK`), zero credential/secret reads, no third-party copyrighted PDF export, real image-capability & rights proof (`R2-075`, `MODEL-PROVIDER-CAPABILITY-REGISTER-01.md`) | `00-INDEX-AND-AUTHORITY.md` Section 4 rules 7-9; `06-IMAGE-IMPLEMENTOR.md` Section 1; `07-STAGE-CRITERIA-REGISTER.md` `X-03`, `X-04` | **Critical unverified capability/rights gap:** Claude/Kimi assume Omni Flow / external vision / peer routing works once owner authorizes; actual 2026-11-27 register (`MODEL-PROVIDER-CAPABILITY-REGISTER-01.md`) shows DeepAI UI labels are `TEXT_TRIAL_ONLY` (`VISION_OCR_UNVERIFIED`, image gen unverified), Cloudflare & Kilo gateways `BLOCKED`, and textbook rights `UNRESOLVED`. |
| 20 | **Exact match check:** `architecture/rag claude for webapp.md` `### B2` (L1757-L1789), `### G1-1858` (L2347-L2411), `## 2. DB-1858` (L3000-L3063), `# 1858 Execution Pack` & `Round 2` (L4122-L4882). **Section 41 / Section 11 / CP 1861:** `NOT_FOUND` (Python regex `r'Section\s*(41\|11)\b'` = `[]`, `r'Central Provinces'` = `[]` across entire file; note unverified council-majority sentence at L4500-L4503) | **Exact match check:** `architecture/kimi for webapp.md` `### POC-2` (L1100-L1109), `## Worked example: 1858 Proclamation` (L2759-L2773). **Section 41 / Section 11 / CP 1861:** `NOT_FOUND` (Python regex `r'Section\s*(41\|11)\b'` = `[]`, `r'Central Provinces'` = `[]` across entire file) | Ground 1858 sample only in opened sources; check R2 Section 41 concurrence & Section 11 removal conditions against actual verified locators without hallucinating statutory text (`R2-075`) | `07-STAGE-CRITERIA-REGISTER.md` `C1-01`..`C1-08`, `C2-03`..`C2-05`; `03-LANE-PRODUCER.md` Sections 3-4 | **Confirmed primary-source gap:** Neither Claude nor Kimi cites Section 41 or Section 11 (`NOT_FOUND`). Scanning all 8 readable/local MH-07 PDFs (`task-83`) also returned `0` matches (`sec41_11_sheets=[]`). Primary `GOI Act 1858 (21 & 22 Vict. c. 106)` and `history/resource/mp_gk/` (Central Provinces 1861) are `NOT_FOUND` locally and MUST stay `UNVERIFIED` / `BLOCKED_MISSING_CORPUS`. |

---

## Part 2: Worked 1858 Sample for MH-07 (`DEMONSTRATION_NOT_ACCEPTED_CHAPTER`)

> **Bounded Scope Notice:** `DEMONSTRATION_NOT_ACCEPTED_CHAPTER`. Current truth remains **0 of 20 Modern History chapters independently accepted**, **Step 1 gate OPEN**, and **Step 2 and Step 3 HELD**. This worked sample uses ONLY local files directly inspected in this session on `2026-11-27`, separates `printed_page` from `pdf_sheet` on every single locator, marks every unverified item explicitly, and is authored by Chief2 synthesis (NOT Claude or Kimi).

### 2.1 Verified Local Source Table for MH-07 (1858 Settlement Slice & Blocker Scan)

| Source Key / ID | File Path, Bytes & SHA-256 | Edition / Physical Count | Observed Locator (`printed_page` vs `pdf_sheet`) & Extraction Method | Verified Observations (Short Grounded Notes / Verbatim Snippets) & Blocker State |
| :--- | :--- | :--- | :--- | :--- |
| `SRC-MOD-SPEC2020` | `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf`, 3,872,588 B, SHA-256 `c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416` | Stated in filename as 2020 Edition (unconfirmed imprint page here); 879 sheets | `printed 182-183` / `pdf_sheet 213-214` (Ch. 7 Consequences); `printed 501` / `pdf_sheet 532` (Ch. 26 opener); `printed 507` / `pdf_sheet 538` (Better Gov. Act 1858); `printed 525-526` / `pdf_sheet 556-557` (Central Gov. & Councils Act 1861). Method: `pypdf` text layer. | **Offset observed: +31 (`sheet - printed`)** on inspected pages. Sheet 213 (`printed 182`): `"the British Parliament, on August 2, 1858, passed an Act for the Better Government of India"` and Canning announced `"Queen's Proclamation"` at `"a durbar at Allahabad"` on `"November 1, 1858"`, giving the governor-general `"the additional title of 'Viceroy'"`. Sheet 214 (`printed 183`): assurances on native princes, paramountcy, religious freedom, equal protection/services, and army reorganization (`Army Amalgamation Scheme, 1861`). Sheet 538 (`printed 507`) & 556 (`printed 525`): Secretary of State (British cabinet, answerable to Parliament), `"a council of 15"`, `"council was only advisory in nature"`, end of `"dual system introduced by Pitt's India Act, 1784"`. Authority: `TEXTBOOK` (`T2/secondary`). **No Section 41 or Section 11 found.** |
| `SRC-MOD-SPEC2017` | `history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf`, 4,827,155 B, SHA-256 `0ad305209e31b8e46a2d10e0842f002fafdb816c79cf334bae374a2f6dd4c58f` | Rev. & Enlarged Ed. 2017 (per `source-register.yaml`); 805 sheets | `printed 200-201` / `pdf_sheet 229-230` (offset `+29`); `printed 563` / `pdf_sheet 586` (offset `+23`); `printed 569` / `pdf_sheet 592` (offset `+23`); `printed 589` / `pdf_sheet 612` (offset `+23`). Method: `pypdf` text layer. | **Proves intra-book offset drift (+29 at Ch. 7 vs +23 at Ch. 26).** Carries parallel wording to Spec2020 on 2 Aug 1858 Act, 1 Nov 1858 Allahabad Proclamation, Secretary of State + 15-member advisory council, Pitt's Act dual-system end, and Governor-General becoming Viceroy (`printed 569` / `sheet 592`; `printed 589` / `sheet 612`). Authority: `TEXTBOOK`. **No Section 41 or Section 11 found.** |
| `SRC-MOD-TN12` | `history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf`, 3,447,271 B, SHA-256 `406006e0c62e019d12336bab48fae4fa129d25652ef45e5a5708231ff89f775d` | TN Class 12 (edition year unverified on inspected sheets); 203 sheets | `printed 115 114` (2-up spread) / `pdf_sheet 67` (Lesson 12); `printed 195 194` (2-up spread) / `pdf_sheet 109` (Lesson 19). Method: `pypdf` text layer. | **2-up layout:** two printed textbook pages per 1 PDF sheet. Sheet 109 (`195 194`, Lesson 19) notes Court of Directors & Board of Control abolished, Secretary of State + `"India Council consisting of 15 members"`, `"Lord Canning"` first Viceroy, 1 Nov 1858 Allahabad Proclamation translated into Indian languages. **Conflict / verification flag:** Sheet 109 asserts `"Sir Charles Wood was made the first Secretary of State for India"` (requires external/primary check against Lord Stanley, 1858) and contains OCR/print typo `"annonced"`. Authority: `TEXTBOOK`. |
| `SRC-MOD-DUBE` | `history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf`, 13,603,749 B, SHA-256 `e63a3cb434cf770171af27028e53d101c6c0cd365d1aa553ec07a5bbe78d3852` | First pub. 2014 (per `source-register.yaml`); 481 sheets | `printed unnumbered` / `pdf_sheet 150` (Ch. 4 outline); `printed 136` / `pdf_sheet 152` (offset `+16`); `printed 137` / `pdf_sheet 153` (offset `+16`). Method: `pypdf` text layer. | Sheet 152 (`printed 136`): `"On 1 November 1858, the day the Act of the Parliament was to come into effect, the Queen issued a proclamation"`; places Government of India under India Office / Secretary of State advised by London `"Council of India"`, and notes existing council in India was renamed `"Council of the Governor-General of India by the Act"`. Sheet 152-153 (`printed 136-137`) notes Crown took full election power of that Indian council in 1869 and Canning introduced portfolios in 1859. Authority: `TEXTBOOK` (`T2`). **No Section 41 or Section 11 found.** |
| `SRC-MOD-UDAAN` | `history/resource/modern/Udaan_Modern_History_2021.pdf`, 3,507,014 B, SHA-256 `fce9671c552b02d2a99aecbbdbf3790158ee5bf09dfb02726eff74fcdcf38714` | OnlyIAS Quick Revision 2021; 104 sheets | `printed 18-19` / `pdf_sheet 22-23` (1857 results); `printed 72` / `pdf_sheet 76` (Ch. 18 opener); `printed 74` / `pdf_sheet 78` (GOI Act 1858 & Councils Act 1861). Method: `pypdf` text layer. | **`T3_DERIVED_COACHING` (lead only, never standalone authority).** Sheet 78 (`printed 74`): calls 1858 Act `"Act of Good Government of India"`, Secretary of State `"Chairman of the Council"` (15 members), double government abolished. Contains editorial/print errors on other MH-07 sheets (`"Through violently"`, `"Till 1814"` instead of 1914 at `printed 19` / `sheet 23`). Corrects skeleton `pr.72` citation for 1858 text (actually `printed 74` / `sheet 78`). |
| `SRC-MOD-REVNOTES` | `history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf`, 2,283,076 B, SHA-256 `65bfed8d911c5f8b8fdf852b6f0117c6dc14587cacb4fe6ab5ef41dee0cd269c` | AroraIAS revision compilation; 156 sheets | `Page 12 of 156` / `pdf_sheet 12`; `Page 121 of 156` / `pdf_sheet 121` (Ch. 26); `Page 123 of 156` / `pdf_sheet 123` (Act 1858); `Page 128 of 156` / `pdf_sheet 128` (Admin 1858). Method: `pypdf` text layer. | **`T3_DERIVED_COACHING` (lead only).** Confirms `1858` content resides at sheets 123 and 128 (unsearched in `c1-source-map.json` budget). Sheet 12 (`Page 12 of 156`) asserts `"Mughal Empire came to an end on November 1, 1858 with the declaration of Queen Victoria"` (unverified secondary/coaching framing). |
| `SRC-MOD-MODPHASE` | `history/resource/modern/7.ModeratePhase1858-1905.pdf`, 300,192 B, SHA-256 `536737707242b48f62356a2298b26e656a81f48e62857b09b66ec25a6207becf` | Headings/notes handout; 11 sheets | `printed null` / `pdf_sheet 1` (INC 1885); `printed null` / `pdf_sheet 10` (Morley-Minto 1909). Method: `pypdf` text layer. | Covers 1885-1909 Moderate/Morley-Minto material; `0` matches for `1858 Act` / `Proclamation` / `Secretary of State` (`task-83`). Mapped to broader MH-07 (1858-1905) Moderate evolution context only, not 1858 institutional slice. |
| `SRC-MOD-GROVER` | `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf`, 15,055,185 B, SHA-256 `5c2388ca32fc240ec6540e558b809bc6a232061a8ec4f216f5c14fde61a850c6` | Image-backed PDF; 616 sheets | `pypdf` tested sheets `4, 230`: extracts ONLY 74-char Telegram watermark (`"Join Our Telegram Channel https://t.me/UPSCMaterials For Instant Updates"`). | **`OCR_PENDING` (automated text extraction blocked).** Note: prior `work/topics/history-1858/evidence/source-register.yaml` records visual inspection of `printed 200 / sheet 230`, `printed 203 / sheet 233`, `printed 204 / sheet 234`, and `CFR-03` internal tenure tension (life vs 10-15 years). Not visually re-rendered in this run (`UNVERIFIED_IN_THIS_RUN`). |
| `SRC-MOD-VICEROYS` | `history/resource/modern/5.Viceroys1856-1948infographics.pdf`, 16,910,909 B, SHA-256 `bc542c7c65e7f8097de2a25932935412f39d002e96df16ce220a177d50b42c9b` | Scanned infographic slides; 10 sheets | `pypdf` tested sheets `1..5` & full file: `0` characters extracted on all pages. | **`OCR_PENDING`** (image-only PDF; no `tesseract` / `ocrmypdf` installed on `AVDGLL53-5`). |
| `SRC-MOD-NCERT3` | `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf`, 7,657,050 B, SHA-256 `f78b7fa338b8f94cbed1b558ed83f0a7cb4f7369e61d62753c6178b51df1a102` | NCERT Part III; 178 sheets | `printed 306` / `pdf_sheet 52`: body text garbled (`\x00 \x01 \x02...` corrupt CFF cmap). Method: `pypdf` text layer. | **`OCR_PENDING` / `CORRUPT_MAPPING`.** Cannot be parsed safely via `pypdf`; requires visual rendering or approved OCR. |
| `SRC-MOD-VISION21` | `history/resource/modern/Vision_2021_Modern_History.pdf`, 5,329,981 B, SHA-256 `8bd8538cda6014bcf42699759fa434cbe46aa263ce0bf22577b5dde29b9b762a` | Encrypted PDF; page count unreadable without key | `pypdf.PdfReader`: `is_encrypted=True` (`FileNotDecryptedError`). | **`BLOCKED_ENCRYPTED`.** No decryption attempted; excluded from automated text pipeline (`T3` coaching anyway). |
| `MISSING-PRIMARY-1858` | Primary `Government of India Act 1858 (21 & 22 Vict. c. 106)` & Primary `Queen's Proclamation` (`NOT_FOUND`) | Official statute / gazette absent from `history/resource/modern/` | Regex `r'Section\s*(41\|11)\b'` across all 8 MH-07 scanned PDFs = `0` hits; `r'Central Provinces'` in Claude/Kimi = `0` hits; `history/resource/mp_gk/` exists = `False`. | **`BLOCKED_MISSING_CORPUS` / `UNVERIFIED`.** Blocks Section 41 financial concurrence, Section 11 removal/tenure conditions, exact Proclamation wording, and MP Central Provinces 1861 claims. |

---

### 2.2 Expected Step 1 Output for MH-07 (Conforming to `03-LANE-PRODUCER.md`)

This JSON pair shows what a compliant Step 1 return looks like for the MH-07 `1858 Settlement` slice (plus the chapter's required blockers and downstream holds). Nothing here closes Step 1 or permits Step 2/3 authoring.

#### A. Expected `c1-source-map.json` (Worked Sample)

```json
{
  "schema": "modern-history-c1-source-map/1",
  "chapter_id": "MH-07",
  "sample_status": "DEMONSTRATION_NOT_ACCEPTED_CHAPTER",
  "status": "RESULT_READY",
  "producer": {
    "actor": "chief2_synthesis_sample",
    "session_id": "NOT_A_LIVE_PRODUCER_SESSION",
    "model_label": "SAMPLE_ONLY_NOT_A_LANE_PRODUCER",
    "provenance_note": "Illustrative schema sample. No live producer session is claimed and this block is not evidence of a running worker."
  },
  "input_revision": {
    "branch": "arena/deepai-master-factory",
    "commit": "8794578d8483c5d8aca76fc886688581ebcb27a1",
    "skeleton_path": "data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json"
  },
  "regions": [
    {
      "region_id": "MH07-R01",
      "source_id": "SRC-MOD-SPEC2020",
      "printed_pages": "182-183",
      "pdf_sheets": "213-214",
      "heading_observed": "Consequences (Ch. 7 The Revolt of 1857)",
      "extraction_method": "pypdf text layer",
      "topics": [
        {
          "heading": "Act for the Better Government of India (2 August 1858) & Queen's Proclamation (1 November 1858, Allahabad)",
          "kind": "source_derived",
          "locator": "printed 182-183 / sheet 213-214"
        }
      ],
      "blockers": [],
      "verdict": "MAPPED"
    },
    {
      "region_id": "MH07-R02",
      "source_id": "SRC-MOD-SPEC2020",
      "printed_pages": "501, 507, 525-526",
      "pdf_sheets": "532, 538, 556-557",
      "heading_observed": "The Act for Better Government of India, 1858; Central Government; Indian Councils Act, 1861",
      "extraction_method": "pypdf text layer",
      "topics": [
        {
          "heading": "Crown transfer, Secretary of State, 15-member advisory Council, end of dual system & 1861 Council pointer",
          "kind": "source_derived",
          "locator": "printed 507, 525-526 / sheet 538, 556-557"
        }
      ],
      "blockers": [],
      "verdict": "MAPPED"
    },
    {
      "region_id": "MH07-R03",
      "source_id": "SRC-MOD-SPEC2017",
      "printed_pages": "200-201, 563, 569, 589",
      "pdf_sheets": "229-230, 586, 592, 612",
      "heading_observed": "Consequences; The Act for Better Government of India, 1858; Central Government",
      "extraction_method": "pypdf text layer",
      "topics": [
        {
          "heading": "1858 Act, Allahabad Proclamation & Central Administration (intra-book offset +29 at Ch.7, +23 at Ch.26)",
          "kind": "source_derived",
          "locator": "printed 200-201, 569, 589 / sheet 229-230, 592, 612"
        }
      ],
      "blockers": [],
      "verdict": "MAPPED"
    },
    {
      "region_id": "MH07-R04",
      "source_id": "SRC-MOD-TN12",
      "printed_pages": "114-115 (2-up), 194-195 (2-up)",
      "pdf_sheets": "67, 109",
      "heading_observed": "Lesson 12 (Famine/Press); Lesson 19 Constitutional Development (1858 - 1947)",
      "extraction_method": "pypdf text layer",
      "topics": [
        {
          "heading": "1858 Crown control, 15-member India Council, Lord Canning, Queen Victoria's Proclamation & 1861 Councils Act",
          "kind": "source_derived",
          "locator": "printed 194-195 spread / sheet 109"
        }
      ],
      "blockers": [
        "DISPUTED_SECONDARY_FACT: sheet 109 asserts Sir Charles Wood as first Secretary of State (requires external check against Lord Stanley)"
      ],
      "verdict": "MAPPED"
    },
    {
      "region_id": "MH07-R05",
      "source_id": "SRC-MOD-DUBE",
      "printed_pages": "unnumbered, 136-137",
      "pdf_sheets": "150, 152-153",
      "heading_observed": "Proclamations and Promises: The New Imperial Rule",
      "extraction_method": "pypdf text layer",
      "topics": [
        {
          "heading": "India Office, London Council of India vs renamed Council of the Governor-General in India, 1859 portfolios & 1869 Crown election",
          "kind": "source_derived",
          "locator": "printed 136-137 / sheet 152-153"
        }
      ],
      "blockers": [],
      "verdict": "MAPPED"
    },
    {
      "region_id": "MH07-R06",
      "source_id": "SRC-MOD-UDAAN",
      "printed_pages": "72, 74",
      "pdf_sheets": "76, 78",
      "heading_observed": "Constitutional Developments Between (1858-1947): The Crown Rule",
      "extraction_method": "pypdf text layer",
      "topics": [
        {
          "heading": "GOI Act 1858 & Indian Councils Act 1861 (T3 coaching lead only, never primary authority)",
          "kind": "source_derived",
          "locator": "printed 74 / sheet 78"
        }
      ],
      "blockers": [],
      "verdict": "PARTIAL"
    },
    {
      "region_id": "MH07-R07",
      "source_id": "SRC-MOD-GROVER",
      "printed_pages": "UNVERIFIED_OCR_PENDING",
      "pdf_sheets": "230, 233, 234 (candidate from prior register)",
      "heading_observed": "NOT_READABLE_IN_PYPDF (74-char Telegram watermark only)",
      "extraction_method": "pypdf failed; OCR_PENDING",
      "topics": [],
      "blockers": [
        "OCR_PENDING: image-backed PDF; no OCR engine installed on AVDGLL53-5"
      ],
      "verdict": "BLOCKED"
    },
    {
      "region_id": "MH07-R08",
      "source_id": "SRC-MOD-VICEROYS",
      "printed_pages": "UNREADABLE",
      "pdf_sheets": "1-10",
      "heading_observed": "NOT_READABLE_IN_PYPDF (0 chars on all pages)",
      "extraction_method": "pypdf failed; OCR_PENDING",
      "topics": [],
      "blockers": [
        "OCR_PENDING: 10p scan-only infographics; no OCR engine installed"
      ],
      "verdict": "BLOCKED"
    },
    {
      "region_id": "MH07-R09",
      "source_id": "SRC-MOD-GAP-1858",
      "printed_pages": "ABSENT",
      "pdf_sheets": "ABSENT",
      "heading_observed": "NOT_FOUND in history/resource/modern/",
      "extraction_method": "regex scan across 8 MH-07 PDFs + directory check",
      "topics": [
        {
          "heading": "Section 41 financial concurrence, Section 11 removal/tenure, Primary 1858 Act & Proclamation text",
          "kind": "gap_candidate",
          "locator": "NOT_FOUND in local modern PDFs; requires primary statute & Proclamation"
        },
        {
          "heading": "Central Provinces (1861) administrative creation (MP regional link)",
          "kind": "gap_candidate",
          "locator": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "blockers": [
        "BLOCKED_MISSING_CORPUS"
      ],
      "verdict": "BLOCKED"
    }
  ],
  "unread_regions": [
    "B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf (616 sheets): image-backed scan, OCR_PENDING",
    "5.Viceroys1856-1948infographics.pdf (10 sheets): 0-char scan, OCR_PENDING",
    "NCERT_Class_12_History_Part3_Modern.pdf (sheet 52 / printed 306): corrupt font cmap, OCR_PENDING",
    "Vision_2021_Modern_History.pdf: password-encrypted, BLOCKED_ENCRYPTED",
    "Spectrum 2020 Ch.26-27 Ripon/Ilbert/Curzon full census beyond sheets 532, 538, 556-557: NOT_RUN in 1858-slice sample"
  ],
  "proposed_skeleton_changes": [
    "In CANDIDATE-MH-TOC-SKELETON-01.json MH-07: add Spectrum 2020 printed 182-183 / sheet 213-214, printed 507 / sheet 538, and printed 525-526 / sheet 556-557 (currently only Ch.26 opener pr.501 / sh.532 is listed).",
    "In CANDIDATE-MH-TOC-SKELETON-01.json MH-07: correct Udaan Ch.18 1858 locator from pr.72 (Ch.18 opener, sheet 76) to printed 74 / sheet 78.",
    "Flag existing subjects/history/assets/svg/mh-07-goi-act-1858-proclamation.svg as non-compliant pending Step 3 (broken relative image href, missing text twin, asserts Company dissolved in 1858)."
  ],
  "limits": [
    "DEMONSTRATION_NOT_ACCEPTED_CHAPTER: covers 1858 Settlement slice of MH-07 only, NOT full 1858-1905 MH-07 chapter.",
    "Primary GOI Act 1858, Queen's Proclamation primary text, Section 41, Section 11, and Central Provinces 1861 are absent locally and stay UNVERIFIED.",
    "Step 2 and Step 3 remain HELD pending whole-book Step 1 closure and Owner TOC disposition."
  ]
}
```

#### B. Expected `step1-validation.json` (Producer Self-Check Schema)

```json
{
  "chapter_id": "MH-07",
  "stage": 1,
  "sample_status": "DEMONSTRATION_NOT_ACCEPTED_CHAPTER",
  "status": "RESULT_READY",
  "independent_acceptance": "PENDING",
  "producer_checks": {
    "source_identity": "PASS",
    "locator_pairs": "PASS",
    "dash_scan": "PASS",
    "region_coverage": "PARTIAL"
  },
  "blockers": [
    {
      "code": "OCR_PENDING",
      "region_id": "MH07-R07",
      "next_action": "Run approved local OCR on B_L_Grover pages 230, 233, 234 once tesseract/OCRmyPDF is installed, or check visually via rendered page proof."
    },
    {
      "code": "OCR_PENDING",
      "region_id": "MH07-R08",
      "next_action": "Render and OCR 5.Viceroys1856-1948infographics.pdf (10 sheets) under approved local OCR pipeline."
    },
    {
      "code": "BLOCKED_MISSING_CORPUS",
      "region_id": "MH07-R09",
      "next_action": "Owner supplies authorized primary GOI Act 1858 (Section 41, Section 11), Proclamation reproduction, and MP/CP 1861 source before clause-level Step 2/3."
    }
  ],
  "downstream": {
    "step2": "HELD_STEP2",
    "step3": "HELD_STEP3"
  },
  "review_request": {
    "to": "lane1_or_non_author_validator",
    "exact_revision": "8794578d8483c5d8aca76fc886688581ebcb27a1",
    "scope": "Step 1 1858-slice demonstration only"
  },
  "limits": [
    "Producer check is not independent acceptance.",
    "Full 1858-1905 MH-07 (Lytton, Ripon, Ilbert Bill, Curzon) region census is NOT_RUN in this bounded 1858 sample."
  ]
}
```

---

### 2.3 Validation Questions (Non-Author Gate & Source/Pedagogy Safeguards)

These validation questions (`T`-flow, derived from `07-STAGE-CRITERIA-REGISTER.md`, `04-INDEPENDENT-VALIDATOR-CRITIC.md`, and `R2-075`) test whether an auditor can break the MH-07 Step 1 map or any downstream claim built on it:

1. **Source & Locator Fidelity (`C1-01`..`C1-04`, `A1`):**
   - Pick `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf`: does `sheet 229` match `printed 200` (offset `+29`) while `sheet 592` matches `printed 569` (offset `+23`)? If a script applied `+29` to Ch. 26, would it miss printed 569 by 6 sheets? (Expected: YES - proves offset transfer must FAIL `C1-04`.)
   - For `Tamil_Nadu_Board_Class_12_History_Modern.pdf` `sheet 109`: does the header visibly display `"195 194"` (a 2-page spread), and does `"Sir Charles Wood was made the first Secretary of State for India"` conflict with the historical record (Lord Stanley, 1858)? Does the map preserve the conflict flag rather than silently copying Wood?
   - For `B_L_Grover` and `5.Viceroys1856-1948infographics.pdf`: does `c1-source-map` honestly classify both as `BLOCKED` / `OCR_PENDING` instead of listing them as `MAPPED` from filename or legacy metadata?
2. **Primary-Source & Authority Boundaries (`C1-06`, `C2-04`, `C2-05`, `A1`):**
   - Can any local readable PDF in `history/resource/modern/` produce the exact text of **Section 41** (Secretary-in-Council financial concurrence), **Section 11** (Council tenure/removal), or **Central Provinces (1861)**? (`pypdf` scan = `0` hits; primary statute & `mp_gk/` = `NOT_FOUND`.) Any Step 1 or Step 3 draft asserting Section 41 or Section 11 rules from memory must FAIL `C1-06`/`C1-12`.
   - Are `Udaan_Modern_History_2021.pdf` (`sheet 78` / `printed 74`) and `Spectrum_Revision_Notes` (`sheets 123, 128`) explicitly tagged `T3_DERIVED_COACHING` so they cannot certify T1/T2 facts?
3. **Hold & Schema Integrity (`C1-07`..`C1-12`, `A3`):**
   - Do both `c1-source-map.json` and `step1-validation.json` retain `independent_acceptance: "PENDING"`, `HELD_STEP2`, `HELD_STEP3`, zero `U+2013`, and zero `U+2014`?
   - Does `CANDIDATE-MH-TOC-SKELETON-01.json` stay unedited, with skeleton corrections emitted strictly as proposals?
4. **Isolated Validation `TEST_FIXTURE` (Negative Control - Never Learner Text):**
   - *Purpose:* Prove the validator catches dropped qualifications, conflated instruments, and invented statutory citations before Step 2/3.
   - *Fixture claim (deliberately invalid):* `"The Queen's Proclamation of 1 November 1858 legally dissolved the East India Company, made Sir Charles Wood the first Secretary of State, and vested absolute veto over all Indian spending in a 15-member Council under Section 41."`
   - *Expected Validator `FAIL` findings:* (a) `FAIL C2-04 / Instrument conflation`: Spectrum 2020 `printed 182` / `sheet 213` attributes institutional creation to the 2 Aug 1858 Act, not the 1 Nov Proclamation; (b) `FAIL C2-05 / Legal overclaim`: local textbooks do not establish Company legal dissolution in 1858 (actual dissolution was 1874, unverified locally) nor absolute Council veto; (c) `FAIL C1-06 / Absent statute`: `"Section 41"` text is `NOT_FOUND` in local PDFs (`UNVERIFIED`); (d) `FAIL C2-07 / Unflagged secondary conflict`: `"Sir Charles Wood"` (TN Class 12 `sheet 109`) is presented as uncontested first-holder fact without external T1/T2 check.

---

### 2.4 Improvement Questions (Independent Critic Lane - Separate from Gate Verdicts)

Per `04-INDEPENDENT-VALIDATOR-CRITIC.md` and `kimi`/`rag claude` `B`-flow, each improvement item names **learner benefit + evidence + falsification test**, without changing any `FAIL`/`BLOCKED` verdict into `PASS`:

1. **Should MH-07 Step 1 split `"1858 Constitutional/Administrative Settlement"` (`Spectrum` Ch. 7 + Ch. 26; `Dube` Ch. 4 `printed 136`) cleanly from `"1861-1905 Crown & Viceroy Evolution"` (`Councils Acts 1861/1892`, Lytton, Ripon, Ilbert Bill, Curzon)?**
   - *Learner benefit:* Prevents learners from collapsing 1858 Act machinery into 1861 Legislative Council expansion or 1876-1877 Royal Titles / Lytton policies.
   - *Evidence:* `Spectrum 2020` `printed 507` (`sheet 538`) separates `Act for Better Government of India, 1858` from `Indian Councils Act, 1861`; `CANDIDATE-MH-TOC-SKELETON-01.json` already shows `mh-08-ilbert-bill-protest.svg` boundary overlap.
   - *Test:* A non-author check confirms subtopic locators map 1858 settlement passages without bleeding into 1861/1883 claims.
2. **Should the existing `subjects/history/assets/svg/mh-07-goi-act-1858-proclamation.svg` be quarantined/superseded in favor of the `h1858-institutional-shift.svg` evidence-honest pattern (updated for MH-07 IDs)?**
   - *Learner benefit:* Eliminates three factual/structural bugs in `mh-07-goi-act-1858-proclamation.svg` (`"Company dissolved"`, `"no executive power"` without statutory nuance, broken `../../image repo/p06-1858-proclamation.jpg` href, missing `.twin.html`) while keeping offline print & screen-reader parity.
   - *Evidence:* Direct read of `mh-07-goi-act-1858-proclamation.svg` (5,524 B) vs `h1858-institutional-shift.svg` (16,495 B) + `.twin.html` (8,329 B).
   - *Test:* Naive-viewer misreading check + offline `file://` print test + SVG `viewBox`/unique-ID lint (`C3-07`, `C3-08`, `C3-09`).
3. **Should `Tamil Nadu Class 12` `sheet 109` (`Sir Charles Wood`) and `RevNotes` `sheet 12` (`Mughal Empire ended 1 Nov 1858`) enter a pre-Step-2 `disputed_leads` queue?**
   - *Learner benefit:* Prevents exam-fatal factual traps from propagating silently from T2/T3 secondary summaries into Step 2 claims.
   - *Evidence:* Direct `pypdf` extraction of `TN Class 12` `sheet 109` (`195 194`) and `Spectrum_Revision_Notes` `sheet 12`.
   - *Test:* Claim-conflict survival check (`C2-07`) verifies both leads remain flagged `UNVERIFIED_DISPUTED` until checked against primary/scholarly records.

---

### 2.5 Visual Brief: Pure SVG Primary + Conditional Image Brief (`BLOCKED_PENDING_RIGHTS_AND_CAPABILITY`)

**Modality decision (`R2-075` & `06-IMAGE-IMPLEMENTOR.md`):**
For the 1858 institutional transfer and Act-vs-Proclamation distinction, **a pure inline SVG architectural/flow matrix is primary (`NO_RASTER_NEEDED` to teach the institutional mechanism)**. A generated scene plate adds atmosphere only (`16:9` Allahabad durbar reading) and **must NOT execute** until the rights/capability gate below clears.

#### Visual Brief Spec (`IMG-MH07-1858-PROCLAMATION-SCENE`, `kind: image`)

| Field | Specification |
| :--- | :--- |
| **Visual / Asset ID** | `IMG-MH07-1858-PROCLAMATION-SCENE` (optional companion to pure SVG `SVG-MH07-1858-TRANSFER-AND-INSTRUMENTS`) |
| **Status** | `BLOCKED_PENDING_RIGHTS_AND_CAPABILITY` (`STEP3_HELD`; NOT submitted for generation) |
| **Reader question** | `"What separated the parliamentary Act passed in London (August 1858) from the public Queen's Proclamation read in Allahabad (November 1858), and what institutions actually changed?"` |
| **Teaching purpose** | Anchor the spatial/institutional gap between Westminster statute-making (which reallocated governing organs) and the Allahabad ceremonial announcement (which conveyed Crown assurances to princes and subjects). |
| **Verified factual constraints (local PDFs only)** | 1. **Two distinct instruments & dates (secondary textbook attribution):** Act for the Better Government of India passed by British Parliament on **2 August 1858** (`Spectrum 2020` `printed 182` / `sheet 213`; `Spectrum 2017` `printed 200` / `sheet 229`); Queen's Proclamation announced by **Lord Canning** at a durbar at **Allahabad** on **1 November 1858** (`Spectrum 2020` `printed 182` / `sheet 213`; `TN Class 12` `printed 194-195` / `sheet 109`; `Banerjee-Dube` `printed 136` / `sheet 152` adds 1 Nov was the date the Act took effect).<br>2. **London change (Act):** Company Court of Directors and Board of Control ("dual system") ended (`Spectrum 2020` `printed 507, 525` / `sheet 538, 556`); power wielded through a **Secretary of State for India** (British Cabinet minister answerable to Parliament) assisted by a **Council of 15** (`Spectrum 2020` `printed 525` / `sheet 556`; `TN Class 12` `sheet 109`).<br>3. **India continuity:** Governor-General continued to govern in India with the additional title/designation **Viceroy**, first held by **Lord Canning** (`Spectrum 2020` `printed 182, 525` / `sheet 213, 556`; `Banerjee-Dube` `printed 136` / `sheet 152`).<br>4. **Proclamation assurances (promises, not statutory machinery):** End of annexations / respect for native princes' treaties and dignity, religious non-interference, equal and impartial protection of law, and regard for old rights/customs (`Spectrum 2020` `printed 183` / `sheet 214`; `TN Class 12` `sheet 109`). |
| **Explicit exclusions (must NOT appear in SVG or raster)** | - **Zero Section 41 financial concurrence rules, edges, or vetoes** (`NOT_FOUND` in local PDFs).<br>- **Zero Section 11 tenure/removal claims** (`NOT_FOUND` in local PDFs).<br>- **Zero claim that the East India Company was legally dissolved in 1858** (defective in `mh-07-goi-act-1858-proclamation.svg`).<br>- **Zero uncontested assertion that Sir Charles Wood was the first Secretary of State** (`TN Class 12` `sheet 109` disputed lead).<br>- **Zero 1877 Imperial title / Kaiser-i-Hind conflation** (later 1876 Royal Titles Act per `Udaan` `printed 97` / `sheet 101`).<br>- **Zero reuse of unverified local file `image repo/p06-1858-proclamation.jpg`** (`6648c04feb9f...`, 258,718 B, 1376x768) as documentary record (lacks provenance and licence).<br>- **In raster prompt (if ever authorized):** zero embedded text, letters, numerals, crests, flags, readable scrolls, portrait close-ups of Canning, or modern 1858 anachronisms (electric lights, cameras, telegraph poles). |
| **Standalone caption** | `"Illustrative reconstruction of the 1 November 1858 public Proclamation reading at Allahabad, paired with an evidence-bounded SVG comparison showing that governing institutions were created by Parliament's Act of 2 August 1858 rather than by the ceremonial announcement. All dates and office summaries carry secondary textbook authority only; primary statutory sections remain unopened."` |
| **Accessible text twin (`<div class="sr-only visual-twin">` spec)** | Complete plain-HTML structured summary + two-instrument comparison table stating: (1) Before 1858: East India Company Directors and Board of Control shared oversight (`dual system`, `Spectrum 2020` `printed 525` / `sheet 556`); (2) 2 August 1858 (textbook date): Act for Better Government of India vests power in Crown via Cabinet Secretary of State responsible to Parliament, plus 15-member advisory Council of India in London; Governor-General in India continues with added Viceroy title (Lord Canning); (3) 1 November 1858 (textbook date): Allahabad Proclamation announces Crown assumption and assurances on princes, religion, and equal law protection, without creating metropolitan offices; (4) Explicit gaps: primary Act text, Section 41, Section 11, Council 8+7 / tenure details (`Grover OCR_PENDING`), and Company final dissolution date are absent or unverified here. Identical data visible in greyscale A4 print and with JavaScript disabled. |
| **Print & monochrome treatment** | Pure SVG uses hatched vs cross-hatched vs dashed strokes + direct text labels (`stroke` + `pattern`, never color alone); Scene image optional and replaceable cleanly by text twin + SVG box if monochrome contrast fails or image stays `BLOCKED`. |

#### Real Capability and Rights Check (Observed `2026-11-27`)

| Dimension | Verified Local State | Impact on MH-07 Visual / Extraction |
| :--- | :--- | :--- |
| **Local Python & PDF tools (`AVDGLL53-5`)** | `pypdf` and `Pillow` (`PIL`) = `INSTALLED_VERIFIED`; `PyMuPDF`, `pdfplumber`, `OCRmyPDF`, `tesseract`, `PaddleOCR`, `Docling`, `Marker` = `NOT_INSTALLED` (`MODEL-PROVIDER-CAPABILITY-REGISTER-01.md` Section 1) | Readable PDFs (`Spectrum 2020`, `Spectrum 2017`, `TN Class 12`, `Dube`, `Udaan`, `RevNotes`, `ModeratePhase`) mapped cleanly offline; image-backed `Grover`, `5.Viceroys`, and garbled `NCERT Part 3` remain `OCR_PENDING`. |
| **Free AI / Image generation capability** | DeepAI zero-Theos UI labels (`DeepSeek V4.1 Flash 1017`, `GLM 5.3 Flash`, `Qwen 3.8 Flash`) are `UI_ZERO_THEOS_OBSERVATION_ONLY_NOT_API_OR_VISION_PROOF` (`TEXT_TRIAL_ONLY`); Cloudflare Workers AI (`flux-1-schnell`) = `BLOCKED_CONFIG_MISSING` (`0/22` log runs); Kilo Gateway = `BLOCKED_PENDING_KILO_RETURN` (`0/12`, HTTP 401); Gemini/OpenRouter/Coarena/NIM = `NOT_REPROBED_2026_11_27` (`MODEL-PROVIDER-CAPABILITY-REGISTER-01.md` Sections 2-3) | **No verified free image-generation route exists on record.** Per `06-IMAGE-IMPLEMENTOR.md` Section 1 & `R2-075`, image generation stays **`BLOCKED`**; pure inline SVG needs zero external image API and is unblocked only after Step 1-2 gates close. |
| **Textbook & existing image rights** | `Spectrum`, `Dube`, `Grover`, `NCERT`: `UNRESOLVED_NO_RAW_EXPORT` (`work/topics/history-1858/evidence/source-register.yaml`); `image repo/p06-1858-proclamation.jpg` (`258,718 B`, `1376x768`, SHA-256 `6648c04f...`): no provenance or licence file recorded | Third-party copyrighted PDFs must stay offline (`RESTRICTED_SOURCE_DISPATCH_BLOCKED`; no raw export or unapproved remote upload); `p06-1858-proclamation.jpg` cannot be released without owner/rights clearance. |
