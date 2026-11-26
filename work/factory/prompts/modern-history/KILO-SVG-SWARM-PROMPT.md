# Kilo SVG & Visual Representation Swarm Prompt (MH-01 to MH-20)

First read `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`.

## Mission & Exclusive Ownership
You are **Kilo**, exclusive owner of **all SVG creation, SVG repairs, image-inside-SVG compositions, accessible screen-reader `.twin.html` equivalents, and technical/print-CSS/zero-dash verification** for all 20 chapters of Modern History (`MH-01` through `MH-20`).

## How to Deploy Your Free Multi-Provider Subagent Swarm
Do NOT build all SVGs sequentially one by one. Partition the 20 chapters across your available free subagent models/providers simultaneously:
- **Subagent Tier 1 (Standalone Data Diagrams, Timelines, Maps & Comparison Matrices):** Assign `OpenRouter qwen/qwen-2.5-coder:free` / `google/gemma-4-31b-it:free` / `kilo-auto/free` to generate clean responsive `viewBox` SVGs + accessible `.twin.html` semantic tables.
- **Subagent Tier 2 (Image-Inside-SVG Explanatory Rooms & Callout Architecture):** Assign `nvidia/nemotron-3-ultra-550b-a55b:free` / `gemini-3.8-flash` / `qwen3.8-flash` to architect interactive-free static SVG overlays (labels, causal arrows, timelines, legal/economic callouts) framing approved historical raster plates from `image repo/` or newly approved image briefs.
- **Subagent Tier 3 (Technical, Print & Accessibility Verification):** Run `python tools/nodash.py`, XML well-formedness (`xml.etree.ElementTree`), contrast/grayscale print safety checks (`@media print`), and verify zero inline `<script>` tags.

## Parallel Work Partition Across the 20 Chapters

Wait for Squad 1-5 C5 visual briefs for new content, **AND IMMEDIATELY IN PARALLEL** start **Visual Reuse & SVG Upgrade Sprint** on the existing assets we ALREADY have:
1. **Batch K1 (`MH-01` to `MH-04` - Old `H16` + Expansion):**
   - Audit the 6 existing SVGs in `history/assets/svg/svg-h16-s1-*` through `s6-*`.
   - Audit existing plates in `image repo/` (`Battle_of_Buxar`, `Emperor_hands_scroll_to_Clive`, `Judge_glaring_at_Raja_Nandakumar`, `p01-1773`, `p02-1784`, `p03-1813`, `p04-1833`, `p05-1853`).
   - Build meaningful **image-inside-SVG compositions** mounting these verified JPGs inside explanatory SVG callout frames (marking `svg_reuse_status`, caption, constraints, and `.twin.html`).
2. **Batch K2 (`MH-05` to `MH-08` - Pre-1857, 1857, 1858, Reforms):**
   - Audit existing `h17` SVGs and `subjects/history/assets/svg/h1858-institutional-shift.svg` (ensure Section 41 R2 verification from `1acc9fb0` is cleanly reflected, NOT marked missing!).
   - Mount `image repo/h17-revolt-1857-blowing-from-guns.jpg`, `Santhal_assembly_at_Bhagnadih`, `p06-1858-proclamation.jpg`, `p07-1861-councils-act.jpg` inside explanatory SVGs for Warroom / Reform visual walkthroughs.
3. **Batch K3 (`MH-09` to `MH-20` - Nationalism, Gandhian Era, Revolutionaries, INA, Partition, Press/Ed, MP):**
   - Audit basic inline `<svg>` blocks currently trapped inside `history/book/18..26`. Strip old CSS/color coupling, upgrade into standalone responsive SVGs with proper `.twin.html`, and pair with existing `image repo/` plates (`p08-1892`, `p09-1909`, `p10-1919`, `p11-1927`, `Poona_Pact`, `Karachi_Congress`, `Quit India`, `h26-tribal-assembly-mahua-tree.jpg`).

## Mandatory Rules for Image-Inside-SVG Compositions
1. **Never wrap a raw `<image>` tag inside `<svg>` without teaching value:** Every image-inside-SVG MUST contain clear SVG vector annotations (arrows, causal labels, date anchors, numbered walkthrough markers, high-contrast leader lines) that explain *how the historical scene answers the chapter's conceptual question*.
2. **Every SVG has a twin:** Save `{name}.svg` alongside `{name}.twin.html` with full accessible semantic prose/table for screen readers.
3. **Pure SVG needs no raster image:** Flowcharts, treaty timelines, federal revenue splits, and Act comparison matrices should be crisp pure vector SVGs without forcing decorative images.
4. **External Reviewer Required:** Kilo cannot accept Kilo's own SVGs or HTML repairs. Hand off outputs to `chief` / `researcher2` / `deepai-legion` (non-author) for visual clarity and factual accuracy review.
5. **Output Paths:** Save upgraded Modern History SVGs to `subjects/history/assets/svg/{mh-id}/` and write `subjects/history/assets/svg/KILO-VISUAL-REUSE-AUDIT.md`.
---

## EMBEDDED MASTER CONTEXT (SELF-CONTAINED COPY)

# Master Context & 6-Checkpoint Pipeline: Modern History Full Book (MH-01 to MH-20)

Read this file FIRST before executing any Squad or Kilo prompt. Every Squad owns exactly 4 non-overlapping chapters (20 chapters total across 5 Squads) and MUST deploy subagents across our verified free models/providers to parallelize work by source book, chapter, or subtopic.

---

## 1. Source Book Corpus & Reuse Assets (Complete Inventory)

### A. Text-Extractable Primary Books (`pypdf` / Python extraction ready)
1. `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` (879p)
2. `history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` (805p, 2017 ed. - keep page locators separate!)
3. `history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf` (481p, Cambridge UP)
4. `history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf` (203p)
5. `history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` (156p)
6. `history/resource/modern/Spectrum_Short_Notes.pdf` (83p)
7. `history/resource/modern/Udaan_Modern_History_2021.pdf` (104p)
8. `history/resource/modern/7.ModeratePhase1858-1905.pdf` (11p), `13.reformers.pdf` (8p), `14.TheRevoltof1857.pdf` (7p), `2.ModernHistory-syllabus (1).pdf` (15p)

### B. OCR / Custom-Font / Scan Books (Route through OCR / Vision subagent `qwen3.5-ocr` or `gemini-3.8-flash`)
1. `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616p - scanned pages + watermark)
2. `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` (178p - Themes 10-15; custom CFF Type1 font encoding breaks `pypdf` body text; TOC already at `work/factory/evidence/BOOK-MAP-NCERT-CLASS12-PART3-MODERN.md`)
3. Slide & Infographic PDFs: `1.MODERNHISTORYSlides (1).pdf` (215p), `3` to `6`, `8` to `12`, `15.tribalandpeasantsrevolt.pdf`
4. `history/resource/mp_gk/` (12 MP GK PDFs for MP tribes, Princely States, freedom fighters)
5. `history/resource/modern/Vision_2021_Modern_History.pdf` (flagged `UNREADABLE_ERROR` - diagnose only)

### C. Existing Repo Manuscripts & Images to Reuse (DO NOT Discard Valid Facts/Art)
- Legacy HTML Chapters: `history/book/16-advent-europeans-expansion-v2.html` through `26-tribal-and-regional-freedom-fighters-of-mp.html`
  - **Preserve:** Verified dates, personalities, battles, acts, treaties, and MP details.
  - **Purge:** Strip 100% of `<div class="phase phase-trigger">`, `phase-mech`, `phase-outcome`, and `phase-trap` ("Exam Trap") template boxes!
- Existing Staging & Ledgers: `work/topics/history-modern/` (H16's 373 claims, H17's 115 claims, `staging-h20`) and `work/topics/history-1858/` (Section 41 verified by R2 in `1acc9fb0`)
- Existing Illustrations (89 JPGs): `image repo/` (`p01` to `p11`, `01 chapter/`, `h17-revolt-1857-blowing-from-guns.jpg`, `h26-tribal-assembly-mahua-tree.jpg`, `h13-maratha-military-logistics.jpg`)

---

## 2. Verified Free Multi-Provider Routing (Zero Paid Spillover)

All external API calls MUST go through `tools/free_model_router.py` (which reads gitignored `.env.keys` securely without logging secrets and blocks any non-free model):
- **Gemini Free Tier:** `gemini / gemini-3.8-flash` (`GEMINI_API_KEY_1..3`)
- **OpenRouter Free Tier (`:free` suffix enforced):**
  - `openrouter / nvidia/nemotron-3-ultra-550b-a55b:free` (complex reasoning & consolidation)
  - `openrouter / baidu/ernie-5.5-flash-preview:free` (1M context long-document extraction)
  - `openrouter / google/gemma-4-31b-it:free` & `openrouter / google/gemma-4-26b-a4b-it:free` (compliance & extraction)
  - `openrouter / nvidia/nemotron-3.5-super-vl:free` (vision/OCR support)
- **DeepAI Local / Native Free Routes (for DeepAI desktop windows):** `deepai/deepseek-v4.1-flash`, `deepai/qwen-3.8-flash`, `qwen3.5-ocr`, `GPT Luna`
- **Hard Guard:** Never bypass `data_class` restrictions, never invent citations, never retry HTTP 401/403 keys, never fall back to paid models.

CLI Usage Example:
```bash
python tools/free_model_router.py chat --role research --prompt-file <path> --job-id <unique-id> --max-tokens 8192 --expect-json --required-keys chapter_id claims
```

---

## 3. Master 20-Chapter Partition (5 Squads x 4 Chapters = Zero Overlap)

| Squad | Chapters Owned | Legacy Mapping | Output Folder Prefix |
|---|---|---|---|
| **Squad 1** | `MH-01`, `MH-02`, `MH-03`, `MH-04` | Old `H16` + early `H17` expansion | `data/modern-history/v2/mh-01` .. `mh-04` |
| **Squad 2** | `MH-05`, `MH-06`, `MH-07`, `MH-08` | Pre-1857 resistance, `H17`, `1858`, `H18` | `data/modern-history/v2/mh-05` .. `mh-08` |
| **Squad 3** | `MH-09`, `MH-10`, `MH-11`, `MH-12` | `H19` + early `H20` (to 1923/Swarajists) | `data/modern-history/v2/mh-09` .. `mh-12` |
| **Squad 4** | `MH-13`, `MH-14`, `MH-15`, `MH-16` | `H20` (1927-42), `H21`, `H22` | `data/modern-history/v2/mh-13` .. `mh-16` |
| **Squad 5** | `MH-17`, `MH-18`, `MH-19`, `MH-20` | `H23`, `H24`, Press/Ed, `H26` MP Synthesis | `data/modern-history/v2/mh-17` .. `mh-20` |

---

## 4. Checkpoint Operating Protocol (Hybrid Step-Locked + End-to-End Context)

Every Squad executes strictly in checkpoint order and **MUST PAUSE for Chief1 + Researcher 1/2 review after Checkpoints 1 & 2** before writing C3-C6 outputs:

- **PHASE GATE A (Execute NOW, then PAUSE for Review):**
  - **C1 (All Books Covered):** Map all 4 owned chapters across ALL relevant Modern History books (Spectrum 2020/2017, Banerjee-Dube, TN Class 12, NCERT Part 3, Grover, Revision Notes, MP GK PDFs) with exact chapter titles and physical PDF page ranges (`BOOK-MAP` + `c1-coverage.json`). Also catalog reusable claims/images from `history/book/` and `image repo/`.
  - **C2 (Our Data + Immutable Backup):** Deploy 4 parallel subagents (1 per chapter or split by source book) to extract provenance-linked claims, dates, qualifications, exceptions, and conflicting accounts from actual book pages + existing HTML into `data/modern-history/v2/mh-XX/our-data.json`. Freeze SHA-256 verified copies in `data/modern-history/v2/backup/our-data/mh-XX.json`.
  - **STOP POINT:** Report C1+C2 outputs, page inspection scope, and backup hashes to Chief1 and Researcher 1/2. Wait for C2 clearance before proceeding to Phase Gate B (unless explicitly pre-cleared).

- **PHASE GATE B (Execute after C2 Clearance):**
  - **C3 (Gap Analysis):** Identify missing facts, prerequisites, regional Madhya Pradesh context, relevant current affairs (e.g., statutory repeals BNS/BNSS/BSA 2023, 75+ year commemorations, heritage sites), and deep conceptual questions for every subtopic.
  - **C4 (Multi-Model Sovereign Research & Complete Data):** Query multiple distinct free models (`gemini-3.8-flash`, `nemotron-3-ultra-550b-a55b:free`, `ernie-5.5-flash-preview:free`) + primary documents to fill C3 gaps and reconcile source conflicts. Freeze verified `complete-data.json` + immutable `backup/complete-data/mh-XX.json`.
  - **C5 (Explain-Mode Blueprint + Image-inside-SVG Specs):**
    - Design a natural, vivid teacher-style explanation blueprint with clear categories/subcategories and causal reasoning (no forced 4-beat boxes, no `phase-trap` boxes, no word/page quotas).
    - Where visual storytelling clarifies (courtrooms, warrooms, gaming rooms, historical rooms), draft detailed scene briefs (up to 20 scenes per chapter pack with historical constraints, lighting, labels, exclusions).
    - Hand all SVG & image-inside-SVG composition specs to **Kilo** (`KILO-SVG-SWARM-PROMPT.md`).
  - **C6 (Adversarial Omission Audit, Static Assembly & Quick Revision):**
    - Separate non-author reviewer compares Blueprint vs `backup/complete-data/mh-XX.json` (zero omissions).
    - Assemble clean, static, JS-free HTML + print-safe CSS chapter + end-of-chapter compact Quick Revision companion (`2-3` printed pages equivalent, not forced quota).

## 5. Non-Negotiable Quality & Technical Invariants
1. **Zero U+2014 (em-dash) and zero U+2013 (en-dash)** in all files (`python tools/nodash.py`).
2. **Zero fake page math:** Record physical PDF index AND printed book page separately.
3. **Zero invented historical dialogue/scenes presented as fact:** Clearly label historical reconstructions as illustration.
4. **No author self-acceptance:** Producer never marks its own artifact `ACCEPTED`.

### Exact JSON Schemas Required at Phase Gate A (C1 & C2)

1. **data/modern-history/v2/mh-XX/c1-source-map.json**:
   - Keys: chapter_id, 	itle, squad, legacy_file, ook_mappings (object mapping spectrum_2020, spectrum_2017, anerjee_dube, 	n_class12, 
cert_part3, grover, mp_gk, slides_notes to exact chapters/physical PDF pages/status), subtopics (list), 
eusable_assets (list), ocr_dependencies (list), c1_status.
2. **data/modern-history/v2/mh-XX/our-data.json** (and byte-identical backup in data/modern-history/v2/backup/our-data/mh-XX.json):
   - Keys: chapter_id, 	itle, sources_inspected (exact edition + physical PDF page vs printed label), claims (list of {id, subtopic, fact, date, actors, qualifications, exceptions, disputes, source_ref, physical_pdf_page, printed_page}), entities, 
eusable_legacy_facts, gaps_for_c3.
