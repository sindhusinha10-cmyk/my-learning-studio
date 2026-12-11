# 06. QA Blueprint, User Stories, 8-Layer Testing & Per-Book Verification (Spec-Kit 003)

**Date:** 2026-12-11
**Scope:** Master QA standard shared across all agents (Aniket, Mak, Claude, Kilo): inline substep gates, Given/When/Then user stories, positive + negative test matrices, 8 post-build webapp testing layers, and 4-domain per-book lifecycle validation.

## 1. Substep-by-Substep Inline Gate & End-of-Step Validation Matrix

Every step runs a deterministic substep chain. Each substep enforces a fast inline gate (`< 2s`, recorded in `job_events`) before passing data forward, and each completed step emits a SHA-256-bound 3-report bundle (`implementation`, `testing`, `validation`).

| Step & Substeps | What Happens Inside | Inline Substep Gate (Fail Fast, `< 2s`) | End-of-Step Validation Gate (SHA-256 Bound) |
| --- | --- | --- | --- |
| **Step 0: Ingest & Link** (`0A Scan -> 0B Extract -> 0C Index/Hash -> 0D Cross-Link -> 0E Quarantine -> 0F Bundle`) | Detect PDFs/MDs; OCR/extract (`worker.py`); hash & index; map `linked_subjects`; isolate broken files; emit 3 reports. | `0B`: non-empty text & readable pages. `0C`: relative POSIX paths only, SHA-256 present, ghost entries pruned. `0D`: valid target slugs & `nodash` exit `0`. | 100% active books indexed, `0` absolute OS paths, `0` bad dashes in `.md`, quarantined PDFs surfaced in `0E`, linked subjects flagged `NEEDS_DELTA_REBUILD`. |
| **Step 1: TOC & Coverage** (`1A Extract -> 1B Filter -> 1C Skeleton -> 1D Coverage -> 1E Gap Research -> 1F Bundle -> 1G Owner Accept`) | Parse headings; strip body-heading noise; build hierarchy; map syllabus/topic coverage; non-blocking gap prompt/research; manual Owner accept. | `1B`: `0` promoted body headings, `0` garbled titles. `1C`: valid depth, `0` orphan nodes, `0` duplicate slugs. `1D`: stamped with `syllabus_sha256` (if `exam_psc`). | `17/17` TOC guards pass, `>= 90%` coverage (`exam_psc`) or valid spine (`technical`/`general`/`current_affairs`), `is_accepted_toc` strictly `false` until Owner clicks Accept (`1G`). |
| **Step 2: Claim Placement** (`2A Frozen Gate -> 2B Extract -> 2C Boilerplate Filter -> 2D Node Place -> 2E Orphan Triage -> 2F CA Binding -> 2G Bundle`) | Verify frozen TOC SHA; extract atomic claims; strip index/TOC/copyright pages; place claims onto nodes; triage orphans; bind `ca_01..06` chunks. | `2A`: HTTP `409` if TOC unaccepted or drifted. `2C`: front-matter/index noise stripped. `2D/2F`: `0` dangling `toc_node_id`, per-subject path `work/subjects/<slug>/step2/`. | Merged subject `our_data.json` achieves `>= 90%` placement, every claim has verifiable `book_id` + page, orphan rate below threshold, linked CA chunks bound to exact chapters. |
| **Step 3: Teacher Writer** (`3A Context Packet -> 3B 8-Dim Draft -> 3C Grounding/Dash -> 3D Visual Plan -> 3E Curation -> 3F Checkpoint -> 3G Bundle`) | Pack claims + linked CA + domain extras; write chapter; verify citations & zero dashes; plan 4-tier visuals; curate proposals; checkpoint per chapter. | `3A`: non-empty packet matching frozen TOC SHA before any LLM call. `3B`: chapter checkpoint written. `3C`: `0` forbidden dashes, `0` uncited factual claims. | Domain-aware depth checks pass (`exam_psc` vs `technical` vs `general`), independent non-author critique logged, failed chapters isolated into `dirty_chapters` only. |
| **Step 4: Visuals & Proof** (`4A SVG Sanitize -> 4B Visual Pick -> 4C Critic/Evaluator -> 4D Targeted Repair -> 4E HTML+PDF Preflight -> 4F Bundle`) | Sanitize SVGs & `.twin.html`; Owner selects visuals; run `quality_evaluator`; auto-repair failed chapters only; assemble `book.html` & `book_proof.pdf`. | `4A/4B`: every chosen asset exists on disk, passes SVG sanitizer, `0` broken `<img>` refs. `4E`: print CSS overflow & non-zero page check before final render. | Quality score `>=` threshold, `0` broken visual references, clean page breaks & margins, `book.html` + `book_proof.pdf` hashes stored under `work/subjects/<slug>/step4/`. |
| **Step 5: Release Gate** (`5A Manifest Freeze -> 5B Freshness Gate -> 5C Owner Sign-Off -> 5D Release Export -> 5E Bundle`) | Hash final bundle; verify full Step `0 -> 4` SHA chain; pause for manual Owner sign-off; export versioned archive (`v1.0`, `v1.1`). | `5B`: hard block if any upstream book, TOC, chapter, or visual SHA drifted or any chapter is `PENDING_RE_SIGNOFF`. | 100% SHA-256 lineage verified from Step 0 source to Step 4 PDF, `5C` manually signed by Owner, versioned release archive verified readable. |

## 2. User Story Derivation Framework & Core Acceptance Criteria

Every new feature or substep must answer **5 product question groups** before coding:
1. **Persona, Role & Authority:** Who triggers it (Owner UI, background worker, CLI agent)? Is it autonomous or a hard Owner gate (`1G`, `4B`, `5C`)? Which `domain_profile` (`exam_psc`, `technical`, `general`, `current_affairs`) applies?
2. **Input, Precondition & Scope:** Exact upstream artifact + SHA-256 required? Incremental delta or full rebuild? Which `linked_subjects` must be flagged `NEEDS_DELTA_REBUILD`?
3. **Core Behavior & Output Contract:** Exact DB rows, POSIX relative paths, JSON schemas, measurable quality bar, and idempotency/409 lock behavior?
4. **Failure, Partial Progress & Recovery:** What happens on 429/timeout at chapter 47 of 120, encrypted/0-text PDF, mid-job Cancel, or server restart?
5. **Live UI & Human Visibility:** Exact SSE `job_events` fields shown in `<SubstepPipelineTrack />` and `<LiveAgentDock />`, plus the exact 1-click Owner recovery action?

### Core Testable User Stories (Given / When / Then)

- **US-01 (Step 0 Quarantine & Incremental Index):**
  - *Given* 140 indexed books and 1 newly dropped password-locked PDF plus 1 valid `.md` research book, *when* Step 0 Amend runs, *then* the 140 unchanged books are skipped, the `.md` book indexes with repo-relative POSIX path and `0` bad dashes, the locked PDF moves to `0E` Quarantine (`SKIPPED_ENCRYPTED`) without crashing the batch, and `step0` emits all 3 reports (`implementation`, `testing`, `validation`).
- **US-02 (Step 1 Manual Owner Gate & Diff Preview):**
  - *Given* Step 1 finishes with `17/17` guards passing, *when* the Owner opens `Step1View`, *then* `is_accepted_toc` remains `false`, a TOC Diff Preview shows added/removed nodes, `<LiveAgentDock />` displays a pulsing amber **Review & Decide** button, and only an explicit Owner click freezes `toc_sha256`.
- **US-03 (Step 2 Front-Matter Filter & Hard 409 Gate):**
  - *Given* an unaccepted or drifted TOC, *when* any client calls Step 2, *then* the backend returns HTTP `409 STEP1_NOT_ACCEPTED`. *Given* an accepted TOC with books containing prefaces/indexes, *when* Step 2 runs, *then* `2C` strips boilerplate before scoring so `our_data.json` is saved under `work/subjects/<slug>/step2/` with `>= 90%` placement and bound `ca_01..06` chunks.
- **US-04 (Step 3 Checkpointing, 429 Circuit Breaker & Crash Resume):**
  - *Given* chapters 1 to 46 passed `3C` and are checkpointed in `db_store`, *when* the active free-model provider returns `429` on chapter 47, *then* the router cools down that provider, switches to the next healthy provider, streams the fallback live to `<LiveAgentDock />`, and continues at chapter 47. *Given* the server restarts mid-chapter 47, *when* it boots, *then* `recover_interrupted_jobs()` marks the job `INTERRUPTED` and **Resume** restarts at chapter 47.
- **US-05 (Step 4 Asset Completeness Gate & Targeted Repair):**
  - *Given* 1 selected SVG is missing or contains `<script>`, *when* Step 4 attempts proof PDF generation, *then* `4A/4B -> 4E` blocks the build before rendering with the exact broken/unsafe asset path, and `4D` allows repairing only failed `dirty_chapters`.
- **US-06 (Step 5 SHA-256 Lineage & Global Live SSE Discovery):**
  - *Given* a CLI script starts a job outside the browser or the Owner refreshes the tab, *when* `App.jsx` connects to `GET /api/v2/events/stream`, *then* `<LiveAgentDock />` auto-discovers the running job and animates live substeps at `<= 4 renders/sec`. *Given* 1 chapter was edited after Step 4 PDF, *when* Step 5 evaluates, *then* `5B` hard-blocks `5C` Owner Sign-Off with `STALE_CHAPTER`.

## 3. Positive + Negative / Adversarial Test Case Matrix

Run every substep through 6 QA dimensions: **(1) Boundary & Scale** (`0`, `1`, `150+` items), **(2) Invalid/Malformed Input**, **(3) Gate Bypass Attempt**, **(4) Stale/Tampered Data**, **(5) Concurrency & Interruption**, **(6) Cross-Domain & Cross-Platform**.

| Step | Positive Test Cases (Must PASS) | Negative / Adversarial Test Cases (Must FAIL / BLOCK Safely) |
| --- | --- | --- |
| **Step 0** | Add 1 new `.md` book -> only that book hashes/indexes, unchanged 140 skipped, linked subjects flagged `NEEDS_DELTA_REBUILD`, `0` bad dashes. | Drop encrypted PDF (`Vision_2021_Modern_History.pdf`) -> quarantined in `0E` (never crashes batch); inject `C:\...` or `/working_dir/...` -> blocked at `0C`; bad slug `../etc` -> HTTP `400`. |
| **Step 1** | Build TOC for `economy` (`exam_psc`) and `programming` (`technical`) -> `17/17` pass, `is_accepted_toc: false`, non-blocking gap prompt shown. | Feed noisy OCR headings -> `1B` strips body headings; attempt auto-accept via build route -> `PermissionError`; call accept with mismatched `toc_sha256` -> HTTP `409`. |
| **Step 2** | Frozen TOC + clean books + `ca_01..06` -> `2C` strips front-matter, `>= 90%` placed, CA chunks bound in `2F`, saved under `work/subjects/<slug>/step2/`. | Call Step 2 before `1G` Owner Accept -> HTTP `409 STEP1_NOT_ACCEPTED`; feed 100% index/TOC pages -> `2C` drops them instead of inflating fake placement. |
| **Step 3** | Valid `3A` packet -> passes `3C` (`0` dashes, grounded citations), checkpoints in `3F`, resumes cleanly after simulated `429`. | Empty `3A` packet -> blocked before LLM call; inject em-dash or fake citation ID -> `3C` fails chapter and adds to `dirty_chapters` only. |
| **Step 4** | Valid SVGs + Owner visual picks -> `4A` sanitizes, `4E` builds `work/subjects/<slug>/step4/book_proof.pdf` with `0` broken images and `0` print overflow. | Delete 1 referenced SVG or inject `<script>` inside SVG -> `4A/4E` blocks PDF build with exact missing/unsafe asset error. |
| **Step 5** | Intact Step `0 -> 4` SHA chain + manual Owner `5C` sign-off -> `5D` exports versioned release bundle (`v1.0`). | Edit 1 Step 3 chapter after Step 4 PDF -> `5B` blocks sign-off (`STALE_CHAPTER`); attempt release without Owner signature -> HTTP `403`/`409`. |

## 4. Eight Post-Build Webapp Testing Layers

1. **Unit Testing (`pytest` + `Vitest`):** Pure logic in `db_store`, `book_index_loader`, `toc_extractor`, `coverage_map`, `gap_notifications`, `nodash`, `front_matter`, `quality_evaluator`, and React helpers.
2. **API-to-UI Contract Testing (`test_api_ui_contract.py`):** Scans every `/api/*` call in `frontend/src/` and asserts exact HTTP method, path, and schema exist in FastAPI OpenAPI (prevents 404 drift).
3. **Step-to-Step Integration & Handoff Testing:** Runs 4 golden fixtures (`exam_psc`, `technical`, `general`, `current_affairs`) end-to-end from Step 0 to Step 5 verifying Step `N` output is valid Step `N+1` input.
4. **End-to-End Browser UI Testing (`Playwright`):** Headless Chromium clicking Step 0 to Step 5, verifying `<SubstepPipelineTrack />` animates live, `<LiveAgentDock />` updates via SSE without page reload, and Owner gates require explicit clicks.
5. **Concurrency & Resilience (Chaos) Testing:** Simultaneous jobs on different subjects (PASS), duplicate jobs on same `(subject, step)` (HTTP `409` lock), mid-job Cancel, browser refresh + SSE `Last-Event-ID` replay, and simulated restart recovery (`RUNNING -> INTERRUPTED -> Resume`).
6. **Performance & Load Testing:** `< 50 ms` `/api/subjects`, `< 200 ms` paginated TOC tree (replacing 5.7 MB full-file loads), Vite code-split initial bundle `< 250 KB` (`< 200 KB` gzipped), 60fps React rendering under throttled SSE bursts (477 books), and memory stability during 30 MB PDF generation.
7. **Security, Vault & Isolation Testing:** Slug path-traversal (`../../secrets.enc`), SVG/HTML XSS sanitization in `4A` and rendered chapters, vault (`secrets.enc`) zero-leak of API keys into logs or `job_events`, and strict per-subject directory isolation.
8. **Cross-Platform & Print/Visual Regression Testing:** Identical Windows and Linux behavior (POSIX relative paths), desktop/laptop layout + `prefers-reduced-motion`, and PDF print regression (margins, fonts, tables, SVG charts, page breaks).

## 5. Per-Book Validation Pipeline by `domain_profile`

- **`exam_psc`** (`economy`, `polity`, `modern-history`, `geography`, `science`): Provenance-verified syllabus (`exam_id`, `exam_date`, `content_sha256`), `>= 90%` coverage, `>= 90%` claim placement, dated `current_affairs` absorption boxes, PYQ alignment, and 8-dimension teaching depth.
- **`technical`** (`programming`, system design, cloud): Syllabus coverage optional (non-blocking); adds Code & Technical Accuracy Validation in `3C` (valid syntax/fenced blocks, version tags, diagram sanitization in `4A`); skips PYQ/exam boxes.
- **`general`** (literature, philosophy, self-help): Syllabus and PYQ gates disabled; validates narrative flow, conceptual clarity, zero-dash typography, citation fidelity, and clean print layout.
- **`current_affairs`** (`ca_01..ca_06`): Validated in Step 0/1 for date stamps (`2024` to `2026`), authoritative source URLs, zero dashes, and valid `linked_subjects` slugs; validated in target subjects during Step 2 (`2F` binding) and Step 3 (`3A`/`3C` absorption).
