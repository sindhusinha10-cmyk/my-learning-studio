# Master Context & Step 1-to-Step 3 Pipeline: Modern History Book (MH-01 to MH-20)

Read EVERY section of this context carefully. Each Squad owns 4 non-overlapping chapters (`20` chapters across `5` Squads) and MUST execute **Step 1 -> Step 2 -> Step 3 cleanly**, saving BOTH structured outputs AND machine-readable validation results under `data/modern-history/v2/mh-XX/` so the **webapp** renders real per-chapter progress and validation status!

---

## 1. Non-Negotiable R2-067 & R2-068 Rules (Read Before Running Anything)

1. **Stay on YOUR OWN Assigned Branch & Clean Worktree:** Never switch another session's branch, never push another worker's branch, and never share one dirty/mid-rebase checkout across multiple AIs. Write ONLY into your owned chapter folders (`data/modern-history/v2/mh-XX/`) and your OWN per-squad manifest (`SQUAD-0X-BACKUP-MANIFEST.json`) so shared manifests are never clobbered.
2. **Respect Checkpoint Validation Order:** Producing `step1`, `step2`, `step3` files is `RESULT_READY` (`PRODUCER_VERIFIED`), **NEVER** `ACCEPTED`. Real acceptance requires independent non-author / Researcher 1 or Researcher 2 validation. Keep `independent_acceptance: "PENDING"` in validation JSONs until verified externally.
3. **Pedagogical & Reason-First Standards:**
   - Audience: Serious UPSC/MPPSC graduate needing causal chains (*why a crisis made each Act/revolt inevitable*), exact dates, primary statutory clauses, dissenting historiography, MP regional links (Malwa, Bundelkhand, Mahakoshal, Gondwana, Bhopal, Gwalior, Indore, Rewa, Nimar), and dated current affairs (`2023-2026`, e.g. BNS/BNSS/BSA repeals, NEP 2020, 75+ year commemorations).
   - **HARD BAN:** Strictly ZERO `<div class="phase-trigger">`, `phase-mech`, `phase-outcome`, `phase-trap` ("Exam Trap") boxes or renamed 4-beat templates. Retain essential legal/factual exceptions directly inside main teaching prose.

---

## 2. Source Book Corpus & Reuse Assets (Complete Inventory)

### A. Text-Extractable Books (`pypdf` / Python Ready)
1. `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` (879p; observed offset printed = pdf - 31)
2. `history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` (805p, 2017 ed.; offset drifts - record physical PDF sheet + printed label per opening!)
3. `history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf` (481p, Cambridge UP)
4. `history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf` (203p; two-up pages)
5. `history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` (156p), `Spectrum_Short_Notes.pdf` (83p), `Udaan_Modern_History_2021.pdf` (104p)
6. `7.ModeratePhase1858-1905.pdf`, `13.reformers.pdf`, `14.TheRevoltof1857.pdf`, `2.ModernHistory-syllabus (1).pdf`
*(See existing Cross-Book & Book Maps in `work/factory/evidence/BOOK-MAP-*.md` from LEGION-W2 & Chief2 so you don't repeat already-completed TOC dumps!)*

### B. OCR / Encrypted / MP Sources (Flagged Honestly - Do NOT Pretend Unread Scans Were Read)
- `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616p: watermark-only text layer -> `OCR_NEEDED`)
- `NCERT_Class_12_History_Part3_Modern.pdf` (178p: Themes 10-15 garbled custom font -> `OCR_NEEDED`)
- Slide PDFs `1`, `3..6`, `8..12`, `15.tribalandpeasantsrevolt.pdf` (`OCR_NEEDED`)
- `Vision_2021_Modern_History.pdf` (encrypted -> `UNREADABLE`)
- `history/resource/mp_gk/` (12 MP GK PDFs; text-extract where clean, otherwise record `GAP_PENDING_MP_SOURCE`)

### C. Legacy Assets to Reuse Safely (Preserve Facts, Strip Boxes in Step 3+)
- Legacy HTMLs: `history/book/16-advent-europeans-expansion-v2.html` through `26-*.html` (mark uncorroborated claims `LEGACY_UNVERIFIED` until source-checked!).
- Existing Claim Ledgers & Staging: `work/topics/history-modern/h16/` (373 claims), `staging-h17/`, `staging-h20/`, `work/topics/history-1858/` (including R2's GOI Act 1858 Section 41 & 11 dossier `1acc9fb0`).
- Existing 89 JPGs in `image repo/` (`p01`-`p11`, `01 chapter/`, `h17-revolt-1857`, `h26-tribal-assembly`, etc.).

---

## 3. Verified Model Allocation (Screenshot-Exact R2-067 DeepAI Labels & Free API Rules)

- **Inside DeepAI Chat Windows (Zero-Theos UI Selection per R2-067 screenshots - check 0 Theos before dispatch; do NOT select Gemini 4 / Kimi K3 / MuseSpark nonzero-Theos models):**
  * **`DeepSeek V4.1 Flash 1017`:** Primary trial for source/topic coverage, block-to-heading mapping, and extraction.
  * **`GLM 5.3 Flash`:** Independent internal critic for Step 1-3 omission checks and schema validation.
  * **`Qwen 3.8 Flash`:** Alternate structured extraction and multilingual check (note: OCR/Vision requires verified local/OCR route, not assumed by name).
  * **`GPT-6 Luna` / `Claude Haiku 5.5`:** Step 3 teacher-quality narrative synthesis & alternative critique after validated Step 2 `Our Data`.
- **External Free API Router (`tools/free_model_router.py`):**
  * Use ONLY verified free routes (`gemini-3.8-flash` for public/internal tasks, `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free`, `openrouter/baidu/ernie-5.5-flash-preview:free`). Keep restricted copyrighted full-book uploads **BLOCKED** from external APIs (`data_class="restricted_source"` - extract locally via Python/`pypdf`).

---

## 4. Exact Step 1 -> Step 2 -> Step 3 Output + Validation Contract (Read by Final Webapp)

Save ALL files under `data/modern-history/v2/mh-XX/` (`mh-01`..`mh-20`). For EVERY step, write BOTH the **result file** AND its **validation JSON** (`webapp/` displays every step's output + validation badges!):

### STEP 1: All Books Mapped + Chapter/Topic/Subtopic Skeleton (`C1`)
- **`c1-source-map.json`**: Exact book coverage across Spectrum 2020/2017, Banerjee-Dube, TN Class 12, NCERT Part 3 (`OCR_PENDING`), Grover (`OCR_PENDING`), Revision Notes, MP GK, plus reusable claims/images and `step1_skeleton` (list of proposed headings, subheadings, conceptual questions, and missing-topic candidates).
- **`step1-validation.json`**: `{ "chapter_id": "MH-XX", "step": 1, "status": "RESULT_READY", "independent_acceptance": "PENDING", "books_mapped": 8, "ocr_pending": [...], "pages_inspected_ranges": [...], "validator_checks": {"schema_valid": true, "zero_dash": true, "no_guessed_offsets": true}, "open_notes": [...] }`

### STEP 2: Lossless `Our Data` + Immutable Verified Backup (`C2`)
- **`our-data.json`** (and byte-identical backup in `data/modern-history/v2/backup/our-data/mh-XX.json` + per-squad manifest `data/modern-history/v2/backup/SQUAD-0X-BACKUP-MANIFEST.json` recording LF/binary SHA-256!):
  * Include verified verbatim quotes (`<= 25 words` per claim where feasible, OR lossless `block_id` -> `raw_text_sha256` placement ledger per R2-065), physical PDF sheet + printed page label, verification tier (`SENTENCE_WINDOW_READ`, `KEYWORD_MATCH_ONLY`, `OCR_PENDING`, `LEGACY_UNVERIFIED`), open disputes preserved (`disputes`), and `gaps_for_c3`.
- **`step2-validation.json`**: `{ "chapter_id": "MH-XX", "step": 2, "status": "RESULT_READY", "independent_acceptance": "PENDING", "claim_count": N, "quote_substring_pass_count": M, "scratch_restore_pass": true, "backup_sha256": "...", "zero_dash": true, "disputes_open": [...] }`

### STEP 3: Gap Research, `Complete Data` + Teaching Synthesis Blueprint (`C3`/`C4`/`Step 3 Draft`)
*(NOTE: If R2 Step-1 gate is still open at the moment you finish Step 2, save Steps 1+2 cleanly first and ask OR proceed ONLY where Owner/Squad has cleared Step 2 -> Step 3; always preserve Step 2 backups immutable!)*
- **`complete-data.json`** (and backup `data/modern-history/v2/backup/complete-data/mh-XX.json`):
  * Merges Step 2 `our-data.json` with verified research for missing facts, prerequisites, MP regional details, historiography debates, and dated (`as_of: "2026-11-27"`) current affairs, plus `step3_teaching_blueprint` (natural topic categories, Reason-First causal narrative plan, storytelling/courtroom/warroom SVG & image-inside-SVG visual slots, zero `phase-*` or `Exam Trap` boxes!).
- **`step3-validation.json`**: `{ "chapter_id": "MH-XX", "step": 3, "status": "RESULT_READY", "independent_acceptance": "PENDING", "c3_gaps_resolved": K, "c3_gaps_remaining": [...], "omissions_vs_step2_backup": 0, "phase_trap_boxes_count": 0, "mp_anchors_verified": [...], "visual_slots_planned": V, "zero_dash": true }`

## 5. Non-Negotiable Technical Invariants
1. Zero U+2014 (em-dash) and zero U+2013 (en-dash) in ALL JSON strings, Markdown, HTML, and SVGs (`python tools/nodash.py` with absolute path!).
2. Never overwrite another squad's `BACKUP-MANIFEST.json` or checkout directory.
3. If subagent UI concurrency hits a 2-slot cap, release finished slots, reuse idle subagents via `send_message`, or finish sequentially in-thread - NEVER stop half-finished across your 4 assigned chapters!
