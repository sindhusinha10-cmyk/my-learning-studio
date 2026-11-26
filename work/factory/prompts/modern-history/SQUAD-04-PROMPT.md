# SQUAD 4 EXECUTION PROMPT: Modern History Chapters MH-13 to MH-16 (1927-1942)

First read `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`.

## Your Scope & Ownership (Zero Overlap With Squads 1-3, 5)
You own **Chapters `MH-13` to `MH-16`**:
- **`MH-13`: Simon Commission, Poorna Swaraj & Civil Disobedience (1927-1934)** (Simon Boycott 1927, Nehru Report 1928, Jinnah's 14 Points, Lahore Congress 1929, 11 Demands & Dandi March 1930, Regional forms incl. MP Jungle Satyagraha at Turia/Ghoda Dongri, Charan Paduka Massacre 1931 Chhatarpur, Gandhi-Irwin Pact 1931, Karachi Congress 1931 Fundamental Rights, RTCs 1-3, Communal Award & Poona Pact 1932)
- **`MH-14`: GOI Act 1935, Congress Ministries & the Tripuri Crisis (1935-1939)** (GOI Act 1935 All-India Federation / Provincial Autonomy / Federal Court, 1937 Elections & 28-month Congress Ministries incl. Central Provinces Khare-Shukla crisis, Haripura 1938 National Planning Committee & 1939 Tripuri Session Jabalpur crisis)
- **`MH-15`: Second Phase Revolutionaries, Left, Peasant, Tribal & Labour Movements (1920-1945)** (HRA/HSRA Bhagat Singh, Chandrashekhar Azad, Surya Sen Chittagong Armoury, CPI/CSP/Nehru-Bose Socialist currents, All India Kisan Sabha 1936, Tebhaga/Bakasht, AITUC/Trade Union Act 1926/Meerut Conspiracy Case, Tribal movements incl. MP Bhil/Gond/Korku)
- **`MH-16`: World War II, Cripps Mission, Quit India 1942 & Parallel Governments (1939-1944)** (Congress resignation 1939, August Offer 1940, Individual Satyagraha incl. Vinoba Bhave / MP participation, Cripps Mission 1942, Quit India Do-or-Die resolution, Underground Radio/JP/Aruna Asaf Ali, Parallel Governments at Ballia/Tamluk/Satara, Quit India in MP/Bundelkhand)

## Existing Assets You MUST Inspect & Reuse
- Existing legacy chapters: `history/book/20-gandhian-era-mass-movements.html`, `21-revolutionary-movements.html`, `22-peasant-tribal-trade-union.html`, plus `26-tribal-and-regional-freedom-fighters-of-mp.html`
- Existing staging: `work/topics/history-modern/legion/staging-h20/` and `h22` audit `63a3ee75` on DeepAI Legion's branch!
- Existing images in `image repo/`: `p11-1927-simon-commission.jpg`, `Demonstrators_confronting_Simon*`, `Leaders_at_Karachi_Congress_session*`, `Men_negotiating_Poona_Pact*`, `Poona_Pact_negotiations_under_tree*`, `Sir_Samuel_Hoare_presenting_bill*`, `Hoare_presents_legislative_bill*`, `Tribal_villagers_defying_forest*`
- Primary PDFs: `Spectrum 2020` (Ch 18-23, 30-32), `10.ModernHistory-1927-35supM.pdf` (OCR), `11.ModernHistory-1935-47supM.pdf` (OCR), `15.tribalandpeasantsrevolt.pdf` (OCR), `Banerjee-Dube` (Ch 8-9), `NCERT Part 3` (Theme 13 via OCR), `history/resource/mp_gk/`

## How to Deploy Your Subagents in Parallel
Spawn **4 parallel subagents** across distinct free models/providers (`gemini-3.8-flash`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `baidu/ernie-5.5-flash-preview:free`, `qwen3.5-ocr` for slide PDFs 10, 11, 15):
- Subagent 1 -> `MH-13` | Subagent 2 -> `MH-14` | Subagent 3 -> `MH-15` | Subagent 4 -> `MH-16`

## Execution Sequence (Pause at Phase Gate A!)
1. **C1 (Full Book & Topic Coverage):** Map `MH-13`..`MH-16` across ALL Modern India + MP sources (`data/modern-history/v2/mh-13..16/c1-source-map.json`), including page ranges from slides 10/11/15 once OCR'd.
2. **C2 (`Our Data` + Immutable Backup):** Extract full provenance-linked claims, dates, acts, conspiracy trials, and peasant/tribal movements into `our-data.json` + verified SHA-256 `backup/our-data/mh-13..16.json`.
3. **STOP & REPORT:** Send handoff to `chief` and `researcher2` for C1+C2 validation before Phase Gate B.
4. **C3-C6 (After C2 Clearance):** Research deep MP links (1930 Jungle Satyagrahas Ganjan Singh Korku & Vishnu Singh Gond, 1931 Charan Paduka Jallianwala of Bundelkhand, 1939 Tripuri Session & MP Congress politics, 1942 Quit India in Jabalpur/Betul/Sagar) -> freeze `complete-data.json` + backup -> build Explain-Mode Blueprints (*Yerwada Jail Poona Pact Negotiation*, *1939 Tripuri Open Session Floor*, *Meerut Conspiracy Courtroom*, *Satara Prati Sarkar Warroom*) + SVG/image briefs for **Kilo** -> omission check -> assemble static HTML + Quick Revision (`subjects/history/book/mh-13.html` .. `mh-16.html`).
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
