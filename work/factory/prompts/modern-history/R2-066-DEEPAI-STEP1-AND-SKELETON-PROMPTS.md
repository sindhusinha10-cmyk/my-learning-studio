# R2-066 Self-Contained DeepAI Execution Prompts: Step 1 Gap Closure, Skeleton Proposal, Critic & Benchmark

- **Date:** 2026-11-27 (UTC)
- **Author / Orchestrator:** `chief` (Chief1, updated per `R2-067` `2e48ceff` and `R2-068` `caf108ce`)
- **Branch Rule (`R2-068` Point 3 Fix):** Every worker runs strictly on its **own ACTUAL session-assigned branch** (Legion/Kilo/Arena workers must NEVER be instructed to switch to Chief's branch `arena/deepai-master-factory`); Chief integrates reviewed returns onto `arena/deepai-master-factory`. Never switch branches inside a dirty working tree.
- **Model Selector Trial Labels (`R2-067` Screenshot Evidence):** Owner supplied four DeepAI UI selector screenshots showing zero-Theos trial candidates. These are **UI zero-Theos trial allocations ONLY** (`UI_ZERO_THEOS_OBSERVATION_ONLY_NOT_API_OR_VISION_PROOF`), NOT verified API IDs, benchmarked rankings, or vision/OCR proofs. Exclude all nonzero-Theos labels (`MiniMax M3`, `Kimi K3`, `Kimi K3.1 Pro`, `GLM 5.3` non-Flash, `GPT-6.1 Terra/Sol`, `MuseSpark 1.3`, `Gemini 4 Hydrogen/Carbon/Argon`) from automatic free-only runs. Recheck visible selection cost before every dispatch.
- **Hard Invariants (Apply to Every Prompt):**
  1. `STEP_1_OPEN | NO_BOOK_PASS | NO_DOWNSTREAM_PROMOTION`: Do NOT promote legacy `our-data/` or create new `our-data.json` / teaching HTML chapters.
  2. Zero `U+2014` em-dashes and zero `U+2013` en-dashes in all outputs.
  3. Zero invented printed-page offsets, zero invented quotes, zero `.phase-*` template boxes.
  4. Never read secrets from `.env.keys`, `pat avd/`, or any `cfa` folder. Never redistribute copyrighted PDFs externally.
  5. Preserve all source PDFs in `history/resource/` and legacy drafts in `history/book/` and `data/modern-history/` untouched.

---

## Prompt A: Step 1 Source/Topic Map Gap Completion (Text-Extractable Corpus)

- **Target Actor / Owner:** `deepai-legion` (or bounded Chief1 helper session, operating on its own assigned branch)
- **Model Selection (`R2-067` Zero-Theos Trial):** Primary trial `DeepSeek V4.1 Flash 1017`; alternate structured-text trial `Qwen 3.8 Flash`. Confirm `0 Theos/request` in UI before dispatch (`UI_ZERO_THEOS_OBSERVATION_ONLY`; vision/OCR NOT verified by alias).
- **Verified Inputs & SHA-256 Prefixes (`history/resource/modern/`):**
  - `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` (`e63a3cb434cf`, 481p) + existing `work/factory/evidence/BOOK-MAP-BANERJEE-DUBE-MODERN.md`
  - `Tamil_Nadu_Board_Class_12_History_Modern.pdf` (`406006e0c62e`, 203p) + existing `work/factory/evidence/BOOK-MAP-TAMIL-NADU-CLASS12-MODERN.md`
  - `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` (`65bfed8d911c`, 156p) + `work/factory/evidence/BOOK-MAP-SHORT-NOTES-AND-LECTURES.md`
  - `Spectrum_Short_Notes.pdf` (`a0be2b5aa473`, 83p) + `work/factory/evidence/BOOK-MAP-SHORT-NOTES-AND-LECTURES.md`
- **Source Rights:** Third-party copyrighted / coaching uploads for **internal inspection and structural indexing only**. No external upload or verbatim reproduction.
- **Exact Scope:**
  1. For `Banerjee-Dube` (`481p`), inspect all 11 chapter openings and subsection headings directly from the `pypdf` text layer (record physical PDF sheet AND observed printed page separately).
  2. For `Tamil Nadu Class 12` (`203p`), map internal subtopics across `Lessons 1-20` (confirming Lesson 11 & Lesson 16 locators) while explicitly isolating `Lessons 21-35` (World History) as out-of-scope.
  3. For `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` (`156p`), locate the remaining 34 chapter boundaries (`Ch 3-5`, `7-10`, `12-38`) with physical PDF sheet numbers.
  4. For `Spectrum_Short_Notes.pdf` (`83p`), list internal subtopic starts inside all 5 `TOPIC` blocks (especially sheets 62-83).
- **Output Path:** Append Revision 2/3 Addendums (preserving Revision 1 findings untouched!) to:
  - `work/factory/evidence/BOOK-MAP-BANERJEE-DUBE-MODERN.md`
  - `work/factory/evidence/BOOK-MAP-TAMIL-NADU-CLASS12-MODERN.md`
  - `work/factory/evidence/BOOK-MAP-SHORT-NOTES-AND-LECTURES.md`
- **Forbidden Edits:** Do NOT modify `BACKUP-MANIFEST.json`, `history/book/`, `webapp/`, or source PDFs. Do NOT inspect `B_L_Grover` or `NCERT` via `pypdf` alone (OCR-blocked).
- **Review Criteria:** Every sheet number and printed page must come verbatim from inspected text; separate `OBSERVED_IN_BODY` vs `UNVERIFIED`; zero U+2014/U+2013.
- **Stop & Return Condition:** Run zero-dash check on edited files, commit on assigned branch, and report via `python tools/coordination/coordination.py --actor deepai-legion send --to chief --subject "Prompt A Return: Step 1 Map Gap Closure" --body-file <path>` (Cc `researcher2`).

---

## Prompt B: Evidence-Backed Book TOC & Chapter Skeleton Proposal (`MH-01..20` Reconciliation)

- **Target Actor / Owner:** `deepai-avd` / `chief` coordinated skeleton worker (operating strictly on its own session-assigned branch)
- **Model Selection (`R2-067` / `R2-071` Zero-Theos Trial):** Primary trial `DeepSeek V4.1 Flash 1017`; alternate structured-text trial `Qwen 3.8 Flash`. (`Claude Haiku 5.5` and `GPT-6 Luna` are also permitted for source-grounded Step 1 trials per `R2-071` Point 6, selected by measured trial output.)
- **Verified Inputs:**
  - `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`
  - `work/factory/evidence/BOOK-MAP-SPECTRUM-2020-MODERN.md` (`c9eae14afbc5`)
  - `work/factory/evidence/BOOK-MAP-SPECTRUM-2017-MODERN.md` (`0ad305209e31`)
  - `work/factory/evidence/BOOK-MAP-BANERJEE-DUBE-MODERN.md` (`e63a3cb434cf`)
  - `work/factory/evidence/BOOK-MAP-TAMIL-NADU-CLASS12-MODERN.md` (`406006e0c62e`)
  - `work/factory/evidence/BOOK-MAP-NCERT-CLASS12-PART3-MODERN.md` (`f78b7fa338b8`)
  - `work/factory/evidence/BOOK-MAP-CROSS-BOOK-TOPIC-MAP.md`
  - `data/modern-history/C1-MASTER-TOPIC-MAP.json` (legacy `H16..H26` reference only)
  - `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md` (candidate `MH-01..20`)
- **Source Rights:** Derived structural metadata only (no copyrighted prose dumps).
- **Exact Scope:**
  1. Produce ONE normalized JSON + Markdown candidate skeleton covering `MH-01` through `MH-20` for review in the existing `webapp/` skeleton view.
  2. For every chapter (`MH-XX`) and topic/subtopic/heading, tag provenance cleanly:
     - `SOURCE_DERIVED` (citing exact `SRC-MOD-*` chapter numbers + sheets/printed pages)
     - `PROPOSED_GAP_CANDIDATE` (any missing MPPSC/UPSC subtopic or MP regional linkage suggested by AI, clearly marked **unverified external proposal** pending Owner TOC approval; never expand outside Modern History).
  3. Reconcile explicit ID crosswalk against legacy `H16..H26` (`C1-MASTER-TOPIC-MAP.json`) and Kilo's 12 SVG filenames (`45c53bca`).
- **Output Path:**
  - `work/factory/evidence/CANDIDATE-MH-TOC-SKELETON-01.md`
  - `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` (for read-only `webapp/` rendering; do NOT overwrite `C1-MASTER-TOPIC-MAP.json`).
- **Forbidden Edits:** Do NOT mark any chapter `COMPLETED` or `100%`; mark all chapters `CANDIDATE_SKELETON_STEP1_OPEN`. Do NOT fabricate `mp_gk/` coverage (corpus is currently `BLOCKED_MISSING_CORPUS`).
- **Review Criteria:** Zero orphaned legacy IDs; every `SOURCE_DERIVED` heading points to an observed `BOOK-MAP` entry; `PROPOSED_GAP_CANDIDATE` entries visually separated.
- **Stop & Return Condition:** Validate valid JSON + zero U+2014/U+2013, commit, and mail commit SHA + file SHA-256 to `chief` and `researcher2`.

---

## Prompt C: Independent Non-Author Step 1 Coverage & Omission Critic

- **Target Actor / Owner:** Independent reviewer session on its own assigned branch (must NOT be the author of Prompt A or Prompt B outputs; e.g., `researcher2` or a distinct non-author review session)
- **Model Selection (`R2-067` Zero-Theos Trial):** Independent critic trial `GLM 5.3 Flash` (reserve alternates: `MiniMax M3.1 Flash`, `MiMo 2.6 Flash`). Never reuse Prompt A/B's primary generator session or accept majority voting.
- **Verified Inputs:** Exact Git commit SHA + SHA-256 hashes of Prompt A (`BOOK-MAP-*.md`), Prompt B (`CANDIDATE-MH-TOC-SKELETON-01.*`), and `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`.
- **Exact Scope:**
  1. Verify forward coverage (every selected readable source chapter appears in at least one `MH-01..20` skeleton slot or explicit out-of-scope note like TN Lessons 21-35).
  2. Verify reverse coverage (`MH-01..20` topics have honest `BLOCKED_OCR_PENDING` / `BLOCKED_MISSING_CORPUS` labels wherever Grover, NCERT body, Slides, `Vision_2021`, or absent `mp_gk/` are required).
  3. Spot-check at least 10 physical PDF sheets against claimed titles/printed pages directly from PDFs.
  4. Return structural improvement critiques (grouping, sequencing, boundary overlaps between chapters) without inventing facts or expanding scope outside Modern History.
- **Output Path:** `work/factory/evidence/REV-STEP1-SKELETON-CRITIC-01.md` (with structured `VERDICT`: `APPROVED_FOR_OWNER_TOC_REVIEW | DEFECTS_FOUND`).
- **Forbidden Edits:** Critic does NOT edit author manuscripts or accept its own changes; defects return to producer for repair and re-review.
- **Stop & Return Condition:** Zero U+2014/U+2013; mail verdict and defect list to `chief` and `researcher2`.

---

## Prompt D: Lossless Extraction Benchmark & Block-Ledger Design (`R2-065`, Benchmark-Only Until Step 1 Gate Closes)

- **Target Actor / Owner:** `kilo` on `arena/f3417d95-mp` / Python deterministic tooling session (`chief` supervises integration on `arena/deepai-master-factory`)
- **Model Selection (`R2-067`):** Deterministic Python (`pypdf` / benchmark tools) first; Kilo documents its own underlying provider/model separately from UI name without secrets. Visual/OCR checks cannot assume `Qwen 3.8 Flash` supports vision (`VISION_OCR_UNVERIFIED`).
- **Precondition / Gate:** Allowed immediately ONLY as a **bounded 7-page benchmark** (`BENCHMARK_ONLY`, not full-book extraction!) after verifying local dependencies (`pypdf`, `PIL` installed; `PyMuPDF`, `pdfplumber`, `tesseract`/`ocrmypdf`, `paddleocr`, `docling` currently NOT installed on `AVDGLL53-5`). Full-book extraction remains blocked until Step 1 + Owner TOC approval close.
- **Benchmark Corpus (7 Representative Single Pages):**
  1. Clean single-column prose: `Spectrum_Modern_India_2020_Edition.pdf` sheet `34`
  2. Two-up paired scan: `Tamil_Nadu_Board_Class_12_History_Modern.pdf` sheet `103`
  3. Custom CFF font-corrupted page: `NCERT_Class_12_History_Part3_Modern.pdf` Theme 10 opening sheet
  4. Watermarked image scan: `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` sample sheet `50`
  5. Dense table/chart infographic: `12.NewspapersandJournals.pdf` sheet `1`
  6. Supplementary slide deck: `1.MODERNHISTORYSlides (1).pdf` sheet `16`
  7. Hindi MP GK page (`PENDING_BLOCKED`: substitute NOT allowed until Owner supplies `history/resource/mp_gk/`)
- **Exact Scope:**
  1. Benchmark candidate extraction tools on pages 1-6 (comparing extracted reading order, headers/footers, dates, names, negations, footnotes, and tables visually against rendered page images).
  2. Propose exact JSON Schema + deterministic Python validator for the `R2-065` lossless block ledger:
     - Required per-block fields: `block_id`, `source_id`, `edition`, `source_pdf_sha256`, `pdf_sheet_1based`, `observed_printed_page`, `bbox_order`, `kind` (`paragraph | table | caption | footnote | figure`), `extraction_method_version`, `raw_text`, `raw_text_sha256`, `disposition` (`PLACED | EXCLUDED_WITH_REASON | UNRESOLVED`), `primary_heading_id`, `linked_heading_ids`, `exclusion_reason`.
     - Deterministic reconstruction check proving `concat(sorted(placed + excluded blocks by bbox_order))` reproduces frozen extraction hashes 100%.
- **Output Path:** `work/factory/evidence/EXTRACTION-BENCHMARK-AND-BLOCK-LEDGER-SPEC-01.md` + `tools/schemas/lossless_block_ledger_schema.json`.
- **Forbidden Edits:** Do NOT dump whole books, do NOT auto-download unlicensed external models without documenting license/storage/hardware, do NOT blank or mutate extracted text files, and do NOT run OCR loops on encrypted `Vision_2021_Modern_History.pdf`.
- **Stop & Return Condition:** Zero U+2014/U+2013; include exact installed package/binary list and visual error notes per page; mail findings to `chief` and `researcher2`.
