# SQUAD 3 EXECUTION PROMPT: Modern History Chapters MH-09 to MH-12 (1885-1927)

All required master context, source books, schemas, free API routes, and invariants are embedded below (reference copy: `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`).

## Your Scope & Ownership (Zero Overlap With Squads 1, 2, 4, 5)
You own **Chapters `MH-09` to `MH-12`**:
- **`MH-09`: Birth of Indian Nationalism & the Moderate Phase (1885-1905)** (Pre-INC associations: Bangabhasha, Landholders 1838, Poona Sarvajanik Sabha 1870, Indian Association 1876 Surendranath; A.O. Hume & 72 delegates Bombay Dec 1885; **Safety Valve vs Lightning Conductor** vs Gokhale/Chandra historiography; **Moderate Economic Critique**: Dadabhai Naoroji *Poverty and Un-British Rule*, R.C. Dutt, Welby Commission 1895, Home Charges, 3Ps petition/prayer/protest & its structural limits)
- **`MH-10`: Militant Nationalism, Swadeshi Movement & Morley-Minto (1905-1909)** (Curzon's Calcutta Corp/Universities Act & Partition of Bengal Oct 16 1905; **Swadeshi & Boycott**: Samitis e.g. Ashwini Kumar Dutta Swadesh Bandhab, National Council of Education, Tagore Amar Sonar Bangla, PC Ray Bengal Chemicals; **Surat Split 1907** four Calcutta 1906 resolutions; **Simla Deputation Oct 1906 & All India Muslim League Dec 1906**; **Indian Councils Act 1909** Separate Electorates, Satyendra Sinha Viceroy Exec Council)
- **`MH-11`: First Phase Revolutionary Activities & Home Rule League (1907-1918)** (Why Swadeshi turned underground: Anushilan Samiti Pramathanath Mitra, Barindra/Bhupendranath *Yugantar*, Muzaffarpur/Alipore Bomb Case 1908 Aurobindo defended by CR Das, Nasik/Abhinav Bharat Savarkar, **Foreign Centres**: Shyamji Krishna Varma India House London, Madan Lal Dhingra, Madame Cama Stuttgart 1907, Berlin Committee, **Ghadar Movement 1913 San Francisco & Komagata Maru 1914**, Lahore Conspiracy 1915 Rash Behari Bose/Kartar Singh Sarabha; **Home Rule Leagues 1916** Tilak April Belgaum vs Besant Sept Adyar; **Lucknow Pact Dec 1916** & Montagu August 1917 Declaration)
- **`MH-12`: Emergence of Gandhi, Montford 1919 & Khilafat-Non-Cooperation (1915-1927)** (South Africa Tolstoy/Phoenix/Natal 1893-1914; 3 localized campaigns: Champaran 1917 tinkathia 3/20, Ahmedabad Mill Strike 1918 35% bonus first hunger strike, Kheda 1918 1/4th crop loss rule; Rowlatt Act 1919 & **Jallianwala Bagh 13 April 1919** Hunter Committee; **GOI Act 1919 Dyarchy** Transferred vs Reserved subjects; **Khilafat-NCM 1920** Calcutta Special & **Nagpur Session Dec 1920 forming linguistic PCCs incl. Mahakoshal & Vidarbha**; **MP Highlights**: Makhanlal Chaturvedi *Karmaveer*, Pandit Sundarlal, **1923 Flag Satyagraha at Jabalpur & Nagpur**; Chauri Chaura Feb 1922 suspension; **Swarajists CR Das/Motilal vs No-Changers** 1922-27)

## Deep Reason-First Questions & Debates Every Subagent Must Answer
1. **MH-09 Core Question:** *Why were the Moderates politically cautious yet economically radical?* Contrast their loyalist petitions with Naoroji and R.C. Dutt's statistical proof of structural capital drain, dissolving British moral legitimacy.
2. **MH-10 Core Question:** *How did the 1905 Partition transform politics from elite petitions to mass mobilization, while sowing both Surat Split (1907) and separate electorates (1909)?* Compare Tilak's vs Gokhale's methods and Lord Minto's divide-and-rule concession.
3. **MH-11 Core Question:** *Why did Wartime Ghadar and First-Phase Revolutionaries fail militarily yet reshape nationalist sacrifice, and how did Home Rule bridge Congress-League differences at Lucknow (1916)?* Critique the Lucknow Pact's acceptance of separate electorates.
4. **MH-12 Core Question:** *What was structurally flawed in GOI Act 1919's Dyarchy, and why did Gandhi halt NCM at Chauri Chaura when mass energy peaked?* Detail the exact fiscal trap of Transferred ministers without finance control, plus Central Provinces' pivotal Flag Satyagraha (`1923`).

## Existing Assets to Reuse & Reconcile
- Legacy HTML: `history/book/19-early-nationalism-inc.html` (28 KB), `20-gandhian-era-mass-movements.html` (30 KB), `21-revolutionary-movements.html` (28 KB) - **strip all 48 `.phase` boxes!**
- Legion H20 staging: `work/topics/history-modern/legion/staging-h20/` (`H20-BLUEPRINT.md`, `P1-SOURCE-INTAKE.md`, `s1-gandhi-foundation.html`)
- Images in `image repo/`: `p09-1909-morley-minto.jpg`, `p10-1919-montford.jpg`, `Soldiers_firing_into_trapped_crowd*`, `Protesters_lead_civic_resistance*`
- PDFs: `Spectrum 2020` (Ch 10-17), `7.ModeratePhase1858-1905.pdf`, `8.ModernHistory-1905-1918supM.pdf` (OCR), `9.ModernHistory-1918-27supM.pdf` (OCR), `Banerjee-Dube` (Ch 5-7), `NCERT Part 3` (Theme 13 OCR)

## Parallel Execution (4 Subagents -> Pause at Phase Gate A!)
1. **C1 + C2 First:** Map `MH-09`..`MH-12` across ALL books (including OCR for slide PDFs 8 & 9), extract `our-data.json` + verified SHA-256 `backup/our-data/mh-09..12.json`. **STOP & HANDOFF to `chief` and `researcher2`.**
2. **C3-C6 After C2 Clearance:** Deepen MP PCC/Flag Satyagraha + statistical drain details -> `complete-data.json` + backup -> Explain-Mode Blueprints (*1907 Surat Congress Floor*, *Alipore Conspiracy Courtroom*, *1919 Dyarchy Dual-Budget Room*, *1923 Jabalpur Town Hall Flag Satyagraha*) + SVG/20-scene image briefs for **Kilo** -> omission check -> static HTML + Quick Revision (`subjects/history/book/mh-09..12.html`).
---

## EMBEDDED MASTER CONTEXT (SELF-CONTAINED COPY)

# Master Context & 6-Checkpoint Pipeline: Modern History Full Book (MH-01 to MH-20)

Read EVERY section of this context carefully. Every Squad owns exactly 4 non-overlapping chapters (20 chapters total across 5 Squads) and MUST deploy parallel subagents across our verified free models/providers (or split by chapter/source/subtopic) while obeying every invariant below.

---

## 1. Pedagogical Soul: Reason-First, Graduate Depth & Zero Mechanical Boxes

1. **Audience & Depth:** Serious graduate preparing for **UPSC Civil Services (Prelims & Mains GS-I)** and **MPPSC State Service Exam (Paper 1 Part A)**. They already know basic terms; they need **reasons, causal chains, primary clauses, dissenting perspectives, numbers, and exact dates** - never slogans or shallow textbook summaries.
2. **Reason-First Causal Method:** *Every treaty, act, revolt, or movement existed because something had become intolerable first.* Never present an isolated list of dates. Always trace:
   - What breakdown or crisis made the status quo intolerable?
   - What instrument/revolt/movement emerged in response?
   - What new contradiction or crisis did that response generate next?
3. **Multi-Perspective Historiography & Conflict Preservation:** Keep Imperialist, Nationalist, Marxist, Cambridge School, and Subaltern interpretations distinct. When `Spectrum`, `Ishita Banerjee-Dube`, `B.L. Grover`, or `NCERT` disagree (on causes, casualties, chronology, or attribution), preserve **BOTH** accounts with source citations in `Our Data` - never silently pick one.
4. **Madhya Pradesh & Subaltern Anchors (Mandatory Dual-Lens):** Every chapter where relevant MUST weave in Central India / MP history (Malwa, Bundelkhand, Mahakoshal, Baghelkhand, Nimar, Gondwana, Bhopal, Holkars of Indore, Scindias of Gwalior, Rewa, Central Provinces & Berar, tribal uprisings) alongside pan-Indian history.
5. **Dated Current Affairs & Constitutional Horizon:** Explicitly connect colonial laws, movements, and sites to recent Indian developments up to **2026** (e.g., BNS/BNSS/BSA 2023 effective 1 July 2024 repealing 1860 IPC / 1872 Evidence Act; Post Office Act 2023; Telecommunications Act 2023; 75+ years of Independence/Republic; MP Janjatiya Gaurav / heritage sites / archival commemorations).
6. **Hard Ban on Formulaic Boxes:** Strictly **ZERO** `<div class="phase phase-trigger">`, `phase-mech`, `phase-outcome`, `phase-trap`, or "Exam Trap" boxes, or renamed equivalents of a forced 4-beat template. Important exceptions and qualifications belong directly inside the main teaching prose. Exam synthesis, Prelims facts, and 45-second Mains answer sketches belong strictly in a compact **end-of-chapter Quick Revision Companion**.

---

## 2. Source Book Corpus & Reuse Assets (Exact Locations & Readability)

### A. Text-Extractable Primary Books (`pypdf` / Python extraction ready)
1. `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` (879p)
2. `history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` (805p, 2017 ed. - keep page locators strictly separate from 2020 ed.)
3. `history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf` (481p, Cambridge UP)
4. `history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf` (203p)
5. `history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` (156p)
6. `history/resource/modern/Spectrum_Short_Notes.pdf` (83p)
7. `history/resource/modern/Udaan_Modern_History_2021.pdf` (104p)
8. `history/resource/modern/7.ModeratePhase1858-1905.pdf` (11p), `13.reformers.pdf` (8p), `14.TheRevoltof1857.pdf` (7p), `2.ModernHistory-syllabus (1).pdf` (15p)

### B. OCR / Custom-Font / Scan Books (Route through OCR / Vision subagent `qwen3.5-ocr` or `gemini-3.8-flash`)
1. `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616p - pure image scans + Telegram watermark text layer)
2. `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` (178p - Themes 10-15; custom CFF Type1 font encoding breaks `pypdf` body text; TOC mapped at `work/factory/evidence/BOOK-MAP-NCERT-CLASS12-PART3-MODERN.md`)
3. Slide & Infographic PDFs: `1.MODERNHISTORYSlides (1).pdf` (215p), `3.Governors1773-1828infographic.pdf`, `4.GGofIndia1833-1856infographics.pdf`, `5.Viceroys1856-1948infographics.pdf`, `6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf`, `8.ModernHistory-1905-1918supM.pdf`, `9.ModernHistory-1918-27supM.pdf`, `10.ModernHistory-1927-35supM.pdf`, `11.ModernHistory-1935-47supM.pdf`, `12.NewspapersandJournals.pdf`, `15.tribalandpeasantsrevolt.pdf`
4. `history/resource/mp_gk/` (12 MP GK PDFs for MP tribes, Princely States, freedom fighters)
5. `history/resource/modern/Vision_2021_Modern_History.pdf` (flagged `UNREADABLE_ERROR` in `pypdf` - diagnose/repair before counting as readable)

### C. Existing Repo Manuscripts, Staging & Images to Reuse (DO NOT Discard Valid Work)
- Legacy HTML Chapters: `history/book/16-advent-europeans-expansion-v2.html` (131 KB, 13,903 words!) through `26-tribal-and-regional-freedom-fighters-of-mp.html`
  - **Preserve:** Verified dates, personalities, battles, acts, treaties, and MP details.
  - **Purge:** Strip 100% of `.phase-trigger`, `.phase-mech`, `.phase-outcome`, and `.phase-trap` boxes!
- Existing Staging & Claim Ledgers: `work/topics/history-modern/` (H16's `373` claims in `H16-TRACK-A-CLAIM-KB.md`, H17's `115` claims, `staging-h20`) and `work/topics/history-1858/` (including R2's verified GOI Act 1858 Section 41 & 11 dossier at `1acc9fb0`)
- Existing Visuals: `svg representation/svg image representations part 1.txt` (master 8-category visual grammar), `history/assets/svg/svg-h16-s1-*` to `s6-*`, `subjects/history/assets/svg/h1858-institutional-shift.svg`, and `89` JPG illustrations in `image repo/` (`p01`-`p11`, `01 chapter/`, `downloaded_20261112/`, `h17-revolt-1857-blowing-from-guns.jpg`, `h26-tribal-assembly-mahua-tree.jpg`)

---

## 3. Verified Live Free Multi-Provider Routing (Zero Paid Spillover)

All API calls MUST go through `tools/free_model_router.py` (which loads gitignored `.env.keys` securely without logging secrets, validates structured JSON/citations, enforces `data_class` permissions, and blocks any unknown/non-free model):
- **Gemini Free Tier (LIVE_OK):** `gemini / gemini-3.8-flash` (`GEMINI_API_KEY_1..3` - note: use `max_tokens >= 2048` due to thinking tokens; `gemini-2.5-flash` returned HTTP 404 deprecated for new users)
- **OpenRouter Free Tier (`:free` strict suffix enforced):**
  - `openrouter / nvidia/nemotron-3-ultra-550b-a55b:free` (LIVE_OK - deep reasoning & consolidation)
  - `openrouter / baidu/ernie-5.5-flash-preview:free` (LIVE_OK - 1M context long extraction)
  - `openrouter / google/gemma-4-31b-it:free` & `google/gemma-4-26b-a4b-it:free` (live catalog `:free`, may hit transient 429)
  - `openrouter / nvidia/nemotron-3.5-super-vl:free` (vision/OCR support)
- **DEAD / BLOCKED ROUTES (DO NOT USE):**
  - NVIDIA NIM `meta/llama-3.3-70b-instruct` (HTTP 410 EOL)
  - OpenRouter `meta-llama/llama-3.3-70b-instruct:free` (HTTP 404 no longer free)
  - OpenCode `deepseek-v4.1-flash-free` (HTTP 429 FreeUsageLimitError)
  - Kilo Gateway `KILO_TOKEN` in `.env.keys` (HTTP 401 INVALID_TOKEN until refreshed)
  - Cloudflare Workers AI (`@cf/black-forest-labs/flux-1-schnell` image route): missing `CLOUDFLARE_ACCOUNT_ID` in `.env.keys`
- **Desktop / Native DeepAI Models (when run in DeepAI desktop UI):** `deepai/deepseek-v4.1-flash`, `deepai/qwen-3.8-flash`, `qwen3.5-ocr`, `GPT Luna`

---

## 4. Checkpoint Operating Protocol (Hybrid Step-Locked + End-to-End Context)

Every Squad finishes **Phase Gate A (C1+C2)** 100% completely across all 4 assigned chapters and pauses for Chief1 + Researcher 1/2 review before writing C3-C6 outputs:

### PHASE GATE A (Execute FIRST, then STOP for Chief1/Researcher Review)
- **C1 (All Books Covered & Mapped):**
  - Open actual source PDFs (minimum 20-page default TOC/index inspection window; continue until full TOC is captured).
  - Never compute printed page numbers from an assumed PDF offset: record `physical_pdf_page` AND `printed_page` separately.
  - Label every source region honestly: `OBSERVED_IN_TOC`, `PASSAGE_LOCATED`, `INSPECTED`, `EXTRACTED`, `OCR_NEEDED`, or `UNREADABLE`.
  - Output: `data/modern-history/v2/mh-XX/c1-source-map.json` + reuse catalog of existing legacy HTML/claims/images.
- **C2 (`Our Data` + Immutable Verified Backup):**
  - Deploy 4 parallel subagents (1 per chapter or split by source book) to extract every fact, date, clause, qualification, exception, statistic, and source disagreement region-by-region into `data/modern-history/v2/mh-XX/our-data.json`.
  - Copy byte-identical JSONs to `data/modern-history/v2/backup/our-data/mh-XX.json`, generate `BACKUP-MANIFEST.json` with SHA-256 hashes, AND execute a **scratch restore verification test** comparing hashes and record counts (do not just copy a file and call it verified).
  - **STOP GATE:** Push/handoff C1+C2 via `tools/coordination/coordination.py` to `chief` and `researcher2`. Wait for validation before Phase Gate B!

### PHASE GATE B (Execute After C2 Clearance)
- **C3 (Initial Gap Planning on `Our Data`):** Identify missing context, prerequisites, historiographical debates, MP regional details, dated current affairs (2023-2026), and conceptual learner questions.
- **C4 (Multi-Model Gap Research -> `Complete Data` + Backup):** Research C3 gaps across multiple distinct free models (`gemini-3.8-flash`, `nemotron-3-ultra`, `ernie-5.5-flash`) + primary statutes/gazetteers; reconcile conflicts by source authority (never vote by model majority!). Freeze `data/modern-history/v2/mh-XX/complete-data.json` + verified `data/modern-history/v2/backup/complete-data/mh-XX.json`.
- **C5 (Explain-Mode Teaching Blueprint + Visual/Room Design + 20-Scene Prompt Packs):**
  - Arrange `Complete Data` into natural categories/subcategories with vivid teacher storytelling (Courtrooms, Warrooms, Parliamentary Debates, Counting Houses, Decision/Gaming Rooms).
  - Use the **8-category Visual Grammar** (`svg representation/svg image representations part 1.txt`): propose multiple SVG options (timelines, multi-stage battle/expansion maps, Sankey revenue flows, treaty matrices) so Owner can compare Current vs Proposed.
  - Design **Image-inside-SVG compositions** (detailed scene briefs sent to **Kilo**): where storytelling/room illustrations are needed, author up to **20 separate comprehensive image prompts per pack** (each specifying period attire, architecture, props, lighting, foreground/midground/background, typography exclusions, caption, accessible equivalent, and *"Historical reconstruction: illustration, not archival evidence"* label).
- **C6 (Adversarial Omission Audit, Static Assembly & Quick Revision):**
  - Separate non-author reviewer compares Blueprint + HTML word-for-word against `backup/complete-data/mh-XX.json` (zero omissions).
  - Assemble static, JS-free HTML + print-safe CSS (`@media print` A4 rules) + compact **2 to 3-page Quick Revision & PYQ Companion** at chapter end (`subjects/history/book/mh-XX.html`).

---

## 5. Exact JSON Schemas Required at Phase Gate A (C1 & C2)

1. **`data/modern-history/v2/mh-XX/c1-source-map.json`**:
   - Keys: `chapter_id`, `title`, `squad`, `legacy_file`, `book_mappings` (`spectrum_2020`, `spectrum_2017`, `banerjee_dube`, `tn_class12`, `ncert_part3`, `grover`, `mp_gk`, `slides_notes` each with `{status, chapters, physical_pdf_pages, printed_pages}`), `subtopics` (list), `reusable_assets` (`legacy_claims_count`, `legacy_svgs`, `image_repo_matches`), `ocr_dependencies` (list), `c1_status`.
2. **`data/modern-history/v2/mh-XX/our-data.json`** (and byte-identical backup in `data/modern-history/v2/backup/our-data/mh-XX.json`):
   - Keys: `chapter_id`, `title`, `sources_inspected` (list of `{book, edition, physical_pdf_pages, printed_pages, disposition}`), `claims` (list of `{id, subtopic, fact, date, actors, qualifications, exceptions, disputes, source_ref, physical_pdf_page, printed_page}`), `entities`, `reusable_legacy_facts`, `gaps_for_c3`.

## 6. Non-Negotiable Quality & Technical Invariants
1. **Zero U+2014 (em-dash) and zero U+2013 (en-dash)** across all markdown, JSON prose, HTML, CSS, SVG, and code (`python tools/nodash.py`). Use ordinary `-`, `:`, or parentheses.
2. **No author self-acceptance:** Any file you write is `RESULT_READY` / `PREPARED`, never `ACCEPTED` until reviewed by an independent non-author actor.
3. **Reader prose stays clean:** Never pollute student reading text with audit logs or parenthetical excuses.
