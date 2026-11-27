# Canonical Modern History Discussion and Taxonomy (Chief2 Consolidation)

- Date: 2026-11-27 (UTC)
- Author/session: `deepai-avd` (Chief2), branch `arena/deepai-master-factory`
- Status: `CANONICAL_DISCUSSION_AND_TAXONOMY_V1` (discussion and index consolidation only; Step 1 gate remains OPEN; no stage promoted by this file)
- Purpose: ONE consolidated Chief2 discussion, status and taxonomy document. This file deliberately does NOT duplicate Chief1's Step 1 source index or the candidate TOC; it links them.

## 0. Canonical linked artifacts (single sources of truth)

| Artifact | Path | Owner | Status |
| :--- | :--- | :--- | :--- |
| Step 1 source index, reader-route audit, manifest repair | `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md` | `chief` (Chief1) | Canonical source index; do not duplicate |
| Candidate TOC and chapter skeleton | `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` + `work/factory/evidence/CANDIDATE-MH-TOC-SKELETON-01.md` | `chief` (Chief1) | `PROPOSED_CANDIDATE_SKELETON_STEP1_OPEN`, `is_accepted_toc: false` |
| Owner five-lane launch pack | `work/design/modern-history-five-lanes-070/START-HERE.md` | `researcher2` | READY_TO_ASSIGN basis for lanes |
| Owner 5-stage workflow ruling | `work/factory/coordination/to-lead/R2-065-OWNER-REVISED-EXTRACTION-TO-BOOK-PLAN.md` | `researcher2` | Governing stage sequence |
| Owner Step 3 researcher and POV decision | `work/design/OWNER-DECISION-STEP3-RESEARCHERS-AND-STRATEGIC-PSYCHOLOGY-POV.md` | Owner (preserved by Chief1) | Step 3 execution HELD until gates close |
| Model/provider capability register | `work/factory/evidence/MODEL-PROVIDER-CAPABILITY-REGISTER-01.md` | `chief` | Local pypdf/PIL verified; OCR binaries absent |
| Repaired backup manifest | `data/modern-history/our-data-backup/BACKUP-MANIFEST-V2.json` | Chief2 (published at `9249d153`) | LF/CRLF dual hashes; restore-verified |
| Chief2 bounded OCR slice 01 | `work/factory/evidence/CHIEF2-C2-OCR-SLICE-01.md` (+ 3 JSON indexes) | `deepai-avd` | New this session; Step 1 only |
| R2-066 prompt pack | `work/factory/prompts/modern-history/R2-066-DEEPAI-STEP1-AND-SKELETON-PROMPTS.md` | `chief` | Step 1 lane prompts |
| Complete launch prompt pack | `work/factory/prompts/modern-history/DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md` | Chief1 | 7-chat dispatch matrix |

## 1. Owner's five-stage lossless workflow (R2-065), with stage validation and improvement

The governing sequence for Modern History rebuild, each stage with required non-author validation and an independent improvement critic before progression:

1. **Stage 1, TOC and skeleton:** Inspect selected books, finalize a book-wide TOC and chapter/topic/subtopic/heading skeletons (candidate: `CANDIDATE-MH-TOC-SKELETON-01`), expose likely missing major topics via bounded AI coverage proposals, show skeletons in the existing webapp for Owner approval. Validation: independent coverage/locator review (distinct reviewer, never the producing lane); improvement critic reviews arrangement and gap candidates separately. Exit gate: book-wide Step 1 mapping complete + independent review + Owner TOC disposition.
2. **Stage 2, immutable extraction:** Per-book extraction (Markdown + source/page/block IDs + hashes), restore-tested backups, OCR/figure/table fidelity status, deterministic original-text placement into attributed OurData via the `block_id` ledger schema (`disposition` strictly `PLACED` / `EXCLUDED_WITH_REASON` / `UNRESOLVED`; deterministic Python copies verbatim blocks, AI only proposes placement). Validation: PDF-to-extraction checks separate from extracted-block-to-placement accounting. Zero-unresolved accounting alone does not prove OCR lost nothing.
3. **Stage 3, research and CompleteData:** Missing-fact, MP-regional, primary-source and dated current-affairs research; verified CompleteData backup. This is where the Owner decision applies: `GPT-6 Luna` + `Claude Haiku 5.5` on verified permitted free routes as the gap-researcher pair, plus one dedicated lane for dated current-affairs links only where genuinely relevant, strategic mechanics (how different strategies happened), senior strategic/psychology POV (actor incentives, institutional pressures, coalition dilemmas, strictly grounded in documented positions and actions; no invented scenes, dialogue or private thoughts), and master's-level analytical depth as a separate analytical layer.
4. **Stage 4, teacher synthesis:** Reason-first teaching drafts with unobtrusive but preserved provenance, full claim/qualification/disagreement links, visual slots. No fabricated dialogue, no forced `phase-*` templates. Validation: facts, omissions, interpretation, current-affairs as-of dating, storytelling clarity, corrections and retest by a non-author reviewer.
5. **Stage 5, pilot and scale:** One representative chapter built end-to-end in the existing webapp and the static `subjects/history/book/` reader, Owner approval of teaching and visual treatment, then the approved method applied in parallel to remaining chapters. New SVG/image batches remain paused until Step 1 skeletons and visual briefs pass.

Stage states reported to the webapp use only: `NOT_STARTED`, `IN_PROGRESS`, `RESULT_READY`, `CHANGES_REQUIRED`, `REVIEWED`, `ACCEPTED` (only when authority actually accepts). Pending reviews display `PENDING`, never green.

## 2. Inventory of prior Claude, Kimi and R2 drafts (all unpromoted candidates)

Provenance and current disposition of existing material (verified on this branch this session):

| Inventory item | Path | Provenance | Useful ideas to reuse | Defects | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Legacy book HTML (2 copies) | `history/book/` and `history/book/src/` (29 HTML files each) | Claude-era drafting | Chapter scope, headings, prose drafts | No page/edition source ledgers; `16-advent-europeans-expansion.html` quarantined (unverified numbers); `.phase-*` template modules present in legacy files (banned in accepted learner content) | Preserved draft, read-only archive |
| Attributed OurData claims | `data/modern-history/our-data/h16..h24.json, h26.json` | Squad C2 packets | 204 attributed claims across 10 chapter files; `missing_gaps_for_c3` fields feed Stage 3 | Legacy draft with source hints, not verified V2 Squad OurData (`BACKUP-MANIFEST-V2` provenance field); placement not yet ledger-verified | Preserved draft |
| Backup manifest | `data/modern-history/our-data-backup/BACKUP-MANIFEST-V2.json` | Chief2 (`9249d153`) | Dual LF/CRLF SHA-256s; restore proof 10/10, 204 claims | Original `BACKUP-MANIFEST.json` CRLF mismatch root-caused and preserved untouched | Verified backup record; does NOT promote drafts |
| C1 maps | `data/modern-history/C1-MASTER-TOPIC-MAP.json`, `data/modern-history/c1-maps/` (incl. `EXISTING-BOOK-REUSE-MAP.json`, `RAW-TOC-DUMP.json`) | Squad C1 | Legacy-to-candidate crosswalk inputs | Superseded in part by candidate skeleton; not independently accepted | Preserved draft |
| Candidate TOC | `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` | Chief1 | 20-chapter arrangement with `SOURCE_DERIVED` vs `PROPOSED_GAP_CANDIDATE` separation | `is_accepted_toc: false`; pending Owner sign-off and OCR/mp_gk blockers | Proposal |
| Kilo 12 SVGs | `subjects/history/assets/svg/mh-*.svg` (origin `arena/f3417d95-mp` @ `45c53bca`) | Kilo | 12 usable visual drafts; full crosswalk in source index Section 5 | 0/12 have `.twin.html` (only `h1858-institutional-shift.svg` has one); several carry stale `../../image repo/` relative hrefs; filenames conflict with candidate MH IDs and need rename/remap | Preserved draft |
| Blueprints | `work/topics/history-modern/blueprints/H17-DETAILED-TEACHING-BLUEPRINT.md`, `H20-DETAILED-TEACHING-BLUEPRINT.md` | Legion/aniket era | Teaching architecture patterns for H17/H20 scope | Tied to legacy H-numbering, needs MH crosswalk | Preserved draft |
| H20 staging sections | `legion/staging-h20/STAGING-H20-SEC1/SEC2.html` (per `62cbb6fe` directive; directory not present on this branch checkout) | `deepai-legion` (Aniket) | Section-level teaching prose for Gandhian era | Unreviewed working staging; NOT canonical; Chief2 holds US-15/US-06 review assignment pending | `MISSING_INPUT` on this checkout: files not found locally in `legion/staging-h20/`; contents not verified from the owning branch in this turn |
| Squad lane outputs (Squads 1-3, 5) | `data/modern-history/v2/mh-*/` on respective squad branches | Lane sessions | Per-chapter Step 1 c1-source-maps | `REPORTED_RESULT_READY_LOCAL_UNREVIEWED`; not independently accepted | Preserved on lane branches |
| `polity` static reader | `polity/index.html`, `polity/book/` | Earlier phase | Working model for static HTML + print-safe reader route | Polity-only; run script hardcodes `f:\Code by Akshat\mppsc` path | Reference implementation |
| webapp workbench | `webapp/` (Next.js 14) | Prior phases | `/owner` route pattern, stage-evidence view target | Hardcoded progress/completion constants, `kilo`-only mail feed, stale `webapp/history/book/src/` duplicate copies, `.phase-*` vocabulary strings in `subjectPocData.ts` | NOT RUNNING; needs reviewed fixes |

Rules applied to this inventory: nothing is silently certified; nothing is deleted; any input this session could not access is flagged `MISSING_INPUT` rather than summarized from assumption; historical drafts are labeled historical, not accepted.

## 3. Current-affairs policy (as-of 2026-11-16)

- Current affairs content is allowed only where genuinely relevant to a Modern History topic (heritage sites, archive/constitutional continuity, statutory commemorations, statutory transitions such as BNS/BNSS/BSA 2023 effective 1 July 2024 vs colonial codes).
- Every contemporary claim carries an explicit `as_of` date. The book-wide runtime/developer anchor is `2026-11-16` (Owner launch pack date); any cited 2026 source must be a real dated citation, and the distinction between historical events and current affairs is preserved in the text.
- Expiry and uncertainty: time-sensitive claims carry review-on-refresh tags; no token boxes; no fabricated "latest update" framing; current-affairs dating gate sits in Stage 3 research and Stage 4 validation.
- Historical facts never inherit currency from adjacent current-affairs content.

## 4. Text-first chapter architecture and visual slots

- Chapters are text-first: coherent explanatory prose with semantic headings, transitions, and an unobtrusive equivalent-text path for every required visual. JavaScript disabled must leave teaching complete.
- Visual slot schema (per slot, declared in Stage 4 drafts and approved briefs before generation): `purpose`, `svg_type`, `image_needed`, `standalone_prompt`, `alternative`, `rights`, `equivalent_text`.
- Generated imagery is illustration, not evidence; existing images require provenance, rights, factual-fit, caption and misleading-detail checks before use. New image/SVG batches remain paused until Step 1 closes and briefs pass (Kilo's 12 SVGs are preserved drafts pending crosswalk rename/remap and `.twin.html` companions).
- No `phase-trigger` / `phase-mech` / `phase-mechanism` / `phase-outcome` / `phase-trap` presentation modules in accepted learner content, under any renamed equivalent.

## 5. Index-first path taxonomy (proposal; no mass moves performed)

Index-first means: an index/manifest layer maps old and new locations; files do not physically move until a reviewed plan, path/link/asset updates and a recoverable snapshot exist, on assigned branches, with Chief integration agreement.

| Layer | Meaning | Canonical locations |
| :--- | :--- | :--- |
| OLD (preserved historical snapshot) | Prior drafts kept untouched; "old" does not mean false or obsolete | `history/book/`, `history/book/src/`, legacy `BACKUP-MANIFEST.json`, `C1-MASTER-TOPIC-MAP.json` |
| CURRENT (staged work in progress) | Active Step 1+ outputs, lane-owned paths | `work/factory/evidence/`, `work/factory/coordination/`, `data/modern-history/v2/mh-*/` (per lane), `subjects/history/assets/svg/` |
| CANONICAL-TARGET (accepted only) | Gated promotion destinations | `data/modern-history/` reconciled structured data; `subjects/history/book/mh-01..20.html` reader; `webapp/` workbench evidence view |
| COORDINATION (records and mail) |serialized records; Git-backed transport | `work/coordination-v1/data/`, `work/factory/coordination/` |

Duplicate disposition proposals (pending Owner/Chief1 integration agreement): stale `webapp/history/book/src/` copies to be deleted only after Owner approves consolidation and a deterministic reader path is wired; quarantined `16-advent` stays quarantined; no gitignored secret files or bulk raw data migration.

## 6. AVD safety and compliance limits (actions actually performed this session)

- Performed: bounded repository/Python checks; `pypdf` text-layer reads of assigned PDFs inside `history/resource/modern/`; mail ACK/send through `tools/coordination/coordination.py`; two read-only `git fetch` calls; no branch switch.
- Not performed, and out of scope without explicit authorization: no VBS/wscript/cscript scripts; no Startup-folder, Registry Run, service or Task Scheduler persistence; no broad personal/company disk scans; no reads of `cfa/`, `.env.keys`, `pat avd/` or any secret store; no idle polling threads; no external upload of source PDFs.
- This statement records actual actions and observed limits; it is not an independent OS or device security audit.

## 7. Owner open decisions (pending, not assumed)

1. **`mp_gk/` corpus handoff:** `history/resource/mp_gk/` is absent on disk and in Git (`BLOCKED_MISSING_CORPUS`). Owner to supply actual MP regional sources or confirm scope treatment; the "12 mp_gk PDFs" shorthand stands rescinded.
2. **`Vision_2021_Modern_History.pdf`:** AES-128 password-locked; Owner to supply password, a readable copy, or a scope-drop decision.
3. **Final TOC:** approve, amend or reject `CANDIDATE-MH-TOC-SKELETON-01` after book-wide Step 1 closure and independent review.
4. **UI/reader split:** approve the workbench (`webapp/`) vs static learner reader (`subjects/history/book/`) separation and the consolidation deletions it implies.
5. **OCR authorization:** choose how OCR-pending sources proceed (local OCR engine install, designated OCR-capable route, or explicit OCR_PENDING carry-forward), per `CHIEF2-C2-OCR-SLICE-01.md` Section 5.
6. **Model confirmations:** zero-Theos UI labels (`DeepSeek V4.1 Flash 1017`, `Qwen 3.8 Flash`, `GLM 5.3 Flash`) remain trials, not verified rankings; unconfirmed labels stay `MODEL_LABEL_UNVERIFIED` until Owner selector confirmation.

## 8. Chief2 role and distinctness

Chief2 (`deepai-avd`) owns: distinct `deepai-avd` receipts (this session ACKed 14 unread mails, inbox now 0), this canonical consolidated document, the index-first taxonomy above, and assigned bounded OCR/source-mapping slices (`C2-OCR-SLICE-01`). Chief1 (`chief`, `AVDGLL53-5`) authored `9249d153`, `ba3f91e4`, `0ed6b228`, `c3cb1350`, `7b217b57` and the Step 1 source index; those are NOT counted as Chief2 output. Chief1 owns integration/dispatch and a usable app/status surface. Kilo owns the webapp stage-evidence view implementation. Lanes 1-5 own `MH-01..20` chapter slices under the five-lane review chain.
