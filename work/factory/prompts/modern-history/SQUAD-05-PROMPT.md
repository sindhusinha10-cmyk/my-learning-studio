# SQUAD 5 EXECUTION PROMPT: Modern History Chapters MH-17 to MH-20 (1943-1956+ & Constitutional/MP Pillars)

First read `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`.

## Your Scope & Ownership (Zero Overlap With Squads 1-4)
You own **Chapters `MH-17` to `MH-20`**:
- **`MH-17`: Subhas Chandra Bose, Azad Hind Fauj (INA), Red Fort Trials & RIN Mutiny (1943-1946)** (Escape from Calcutta 1941, Berlin/Tokyo, Rash Behari Bose & Mohan Singh, Provisional Government of Free India in Singapore Oct 1943, Rani Jhansi Regiment & Lakshmi Sahgal, Andaman/Nicobar Shaheed-Swaraj, Imphal/Kohima, INA Trials Nov 1945 Red Fort Bhulabhai Desai defence of Shah Nawaz/Sehgal/Dhillon, 1946 RIN Mutiny HMS Talwar Karachi/Bombay)
- **`MH-18`: Post-War Transfers, Cabinet Mission, Partition, Independence & Integration (1944-1948)** (CR Formula 1944, Desai-Liaquat, Wavell Plan/Shimla 1945, 1945-46 Elections, Cabinet Mission 1946 grouping dispute, Direct Action Day, Interim Government, Attlee Feb 1947, Mountbatten June 3 Plan, Indian Independence Act 1947, Radcliffe Boundary Commission, Integration of Princely States Patel & Menon + Bhopal/Gwalior/Indore/Rewa accessions)
- **`MH-19`: Evolution of Indian Press, Education, Civil Services & Judiciary (Colonial Pillars)** (James Augustus Hickey 1780, Censorship 1799, Metcalfe 1835, Vernacular Press Act 1878, Newspaper Acts 1908/1910/1931; Calcutta Madrasa/Sanskrit College, Charter 1813 1 Lakh, Macaulay Minute 1835, Wood's Despatch 1854, Hunter 1882, Raleigh 1904, Sadler 1917, Hartog 1929, Wardha Nai Talim 1937, Sargent 1944; Civil Services & Judiciary lineage)
- **`MH-20`: Madhya Pradesh & Subaltern Freedom Fighters Master Chronicle (1818-1956)** (Dedicated MPPSC Paper 1/2 anchor unifying MP resistance: Appa Saheb Bhonsle & Mahakoshal 1818, Kunwar Chain Singh of Narsinghgarh 1824, Bundela 1842, Rani Durgavati/Gondwana legacy & 1857 heroes Shankar Shah, Avantibai, Tatya Tope, Jhalkari Bai, Nimad Bhil resistance Tantya Bhil, Bhima Nayak, Khajya Nayak, Praja Mandals in Bhopal/Indore/Gwalior/Rewa, 1949 Bhopal Merger, 1956 States Reorganisation forming MP from Part A/B/C)

## Existing Assets You MUST Inspect & Reuse
- Existing legacy chapters: `history/book/23-subhas-bose-ina-final-surge.html`, `24-partition-independence-integration.html`, `25-major-dynasties-of-madhya-pradesh.html` (colonial/princely parts only - exclude Ancient/Medieval!), `26-tribal-and-regional-freedom-fighters-of-mp.html` (50 KB, rich MP data but 40 `.phase` boxes to strip)
- Existing images in `image repo/`: `h26-tribal-assembly-mahua-tree.jpg`, `Assembly_holds_first_session*`, `Constituent_Assembly_holds_first*`, `11.ModernHistory-1935-47supM.pdf` (OCR), `history/resource/mp_gk/`
- Primary PDFs: `Spectrum 2020` (Ch 24-25, 27-31 Press/Education/Admin/Peasant, Ch 33+ Post-Independence Princely Integration), `Banerjee-Dube` (Ch 10-11), `NCERT Part 3` (Themes 14-15 via OCR), MP GK PDFs (`MP जनजाति`, `MP tribes unit 10`)

## How to Deploy Your Subagents in Parallel
Spawn **4 parallel subagents** across distinct free models/providers (`gemini-3.8-flash`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `baidu/ernie-5.5-flash-preview:free`, `qwen3.5-ocr` for MP Hindi/English GK PDFs & NCERT Themes 14-15):
- Subagent 1 -> `MH-17` | Subagent 2 -> `MH-18` | Subagent 3 -> `MH-19` | Subagent 4 -> `MH-20`

## Execution Sequence (Pause at Phase Gate A!)
1. **C1 (Full Book & Topic Coverage):** Map `MH-17`..`MH-20` across ALL Modern India + MP GK sources (`data/modern-history/v2/mh-17..20/c1-source-map.json`), including Spectrum's Press/Education/Integration chapters that were missed in the old 28-chapter outline!
2. **C2 (`Our Data` + Immutable Backup):** Extract full provenance-linked `our-data.json` + verified SHA-256 `backup/our-data/mh-17..20.json` (preserving transliteration/dates carefully from Hindi MP GK PDFs!).
3. **STOP & REPORT:** Send handoff to `chief` and `researcher2` for C1+C2 validation before Phase Gate B.
4. **C3-C6 (After C2 Clearance):** Cross-check Bhopal Nawab Hamidullah Khan merger negotiation, Gwalior/Indore/Rewa Instrument of Accession dates, and NEP 2020 / BNS current connections -> freeze `complete-data.json` + backup -> author Explain-Mode Blueprints (*1945 Red Fort Courtroom Trial*, *1946 Cabinet Mission Grouping Matrix*, *1835 Macaulay vs Orientalist Debate*, *Narsinghgarh & Nimar Resistance Map*) + SVG/image briefs for **Kilo** -> omission check -> assemble static HTML + Quick Revision (`subjects/history/book/mh-17.html` .. `mh-20.html`).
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
