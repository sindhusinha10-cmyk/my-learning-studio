# SQUAD 4 EXECUTION PROMPT: Modern History Chapters MH-13 to MH-16 (1927-1944)

All required master context, source books, schemas, free API routes, and invariants are embedded below (reference copy: `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`).

## Your Scope & Ownership (Zero Overlap With Squads 1-3, 5)
You own **Chapters `MH-13` to `MH-16`**:
- **`MH-13`: Simon Commission, Poorna Swaraj & Civil Disobedience (1927-1934)** (Why Simon Commission 7 all-white MPs triggered 1927 Madras boycott; **Nehru Report 1928** Dominion Status vs Bose-Nehru Independence League & **Jinnah's 14 Points 1929**; **Lahore Congress Dec 1929** Poorna Swaraj & Jan 26 1930 pledge; 11 Demands & **Dandi March 12 Mar - 6 Apr 1930**; Regional streams: Khan Abdul Ghaffar Khan Khudai Khidmatgar, Dharasana Sarojini Naidu, Rani Gaidinliu, **MP Jungle Satyagraha 1930 at Turia/Seoni & Ghoda Dongri Betul led by Ganjan Singh Korku**, **Charan Paduka Massacre 14 Jan 1931 Chhatarpur MP**; **Gandhi-Irwin Pact Mar 1931** & **Karachi Congress 1931** Fundamental Rights & Economic Policy; **RTC 1-3**, **Communal Award 1932** & **Poona Pact Sept 1932** Gandhi-Ambedkar depressed-classes seats vs joint electorates)
- **`MH-14`: GOI Act 1935, Congress Ministries & the Tripuri Crisis (1935-1939)** (**GOI Act 1935** structural anatomy: All-India Federation never operative, Federal/Provincial/Concurrent Lists, Provincial Autonomy ending Dyarchy, Bicameralism in 6 provinces, Federal Court 1937, RBI 1935, Burma separation; **1937 Elections & 28-month Congress Ministries** agrarian/civil liberty record, Pirpur Report critique, **CP & Berar Khare-Shukla Ministerial Crisis 1938**; **Haripura 1938 National Planning Committee** & **1939 Tripuri Session (Jabalpur MP)**: Bose defeats Pattabhi Sitaramayya, Pant Resolution, Bose resignation & Forward Bloc)
- **`MH-15`: Second Phase Revolutionaries, Left, Peasant, Tribal & Labour Movements (1920-1945)** (HRA 1924 Kakori 1925 -> **HSRA 1928 Feroz Shah Kotla**: Bhagat Singh, Sukhdev, Rajguru, Saunders 1928, Central Assembly Bomb 1929 Public Safety/Trade Disputes Bills, *Philosophy of the Bomb* Bhagwati Charan Vohra, **Chandrashekhar Azad**, **Surya Sen Chittagong Armoury Raid Apr 1930** Pritilata Waddedar & Kalpana Dutt; **Left Movements**: CPI 1920/25, Congress Socialist Party 1934 JP/Acharya Narendra Dev; **Peasant & Labour**: UP Kisan Sabha, Eka, **Bardoli 1928**, **All India Kisan Sabha 1936 Sahajanand Saraswati**, Bakasht, Tebhaga/Telangana precursors; **AITUC 1920** Lala Lajpat Rai, Trade Union Act 1926, **Meerut Conspiracy Case 1929-33**)
- **`MH-16`: World War II, Cripps Mission, Quit India 1942 & Parallel Governments (1939-1944)** (Congress resignation Oct 1939 over unconsented war involvement; **August Offer Aug 1940**; **Individual Satyagraha Oct 1940** Acharya Vinoba Bhave/Jawaharlal Nehru/Brahma Dutt + Babu Govind Das/MP participants; **Cripps Mission Mar 1942** provincial opt-out & post-dated cheque; **Quit India Aug 8 1942 Gowalia Tank Bombay** *Do or Die*, Operation Zero Hour, **Underground Networks**: Usha Mehta Congress Radio, Aruna Asaf Ali, JP/Lohia; **Parallel Governments**: Ballia Chittu Pandey, Tamluk Jatiya Sarkar/Matangini Hazra, Satara Prati Sarkar Nana Patil; **1942 in MP**: Jabalpur, Betul, Mandla, Sagar, Vidisha; Muslim League/CPI/Hindu Mahasabha stances)

## Deep Reason-First Questions & Debates Every Subagent Must Answer
1. **MH-13 Core Question:** *How did Civil Disobedience move beyond urban boycott to strike colonial revenue monopolies (Salt, Forest Laws in MP, Chowkidari Tax), and why did Ambedkar accept joint electorates in the Poona Pact?* Quantify the seat shift (71 to 148 in provincial legislatures).
2. **MH-14 Core Question:** *Why did Congress reject GOI Act 1935 yet contest the 1937 elections, and what ideological clash shattered unity at Tripuri (Jabalpur MP) in 1939?* Connect CP & Berar's ministerial turmoil directly to MPPSC regional history.
3. **MH-15 Core Question:** *How did Bhagat Singh & HSRA evolve from individual heroic assassinations to socialist mass revolution?* Compare HSRA ideology (*Why I Am an Atheist*) with Surya Sen's institutional armed raids and Meerut Conspiracy's anti-labour crackdown.
4. **MH-16 Core Question:** *Why did Gandhi sanction "Do or Die" in August 1942 despite earlier non-violent caution, and how did leaderless underground networks & Parallel Governments sustain months without central command?*

## Existing Assets to Reuse & Reconcile
- Legacy HTML: `history/book/20-gandhian-era-mass-movements.html`, `21-revolutionary-movements.html`, `22-peasant-tribal-trade-union.html`, `26-tribal-and-regional-freedom-fighters-of-mp.html` - **strip all 48 `.phase` boxes!**
- Staging: `work/topics/history-modern/legion/staging-h20/` and `h22` audit `63a3ee75`
- Images in `image repo/`: `p11-1927-simon-commission.jpg`, `Demonstrators_confronting_Simon*`, `Leaders_at_Karachi_Congress_session*`, `Men_negotiating_Poona_Pact*`, `Poona_Pact_negotiations_under_tree*`, `Sir_Samuel_Hoare_presenting_bill*`, `Tribal_villagers_defying_forest*`
- PDFs: `Spectrum 2020` (Ch 18-23, 30-32), `10.ModernHistory-1927-35supM.pdf` (OCR), `11.ModernHistory-1935-47supM.pdf` (OCR), `15.tribalandpeasantsrevolt.pdf` (OCR), `Banerjee-Dube` (Ch 8-9), `NCERT Part 3` (Theme 13 OCR)

## Parallel Execution (4 Subagents -> Pause at Phase Gate A!)
1. **C1 + C2 First:** Map `MH-13`..`MH-16` across ALL Modern + MP books (flagging slide PDFs 10, 11, 15 for OCR), extract full `our-data.json` + SHA-256 restore-verified `backup/our-data/mh-13..16.json`. **STOP & HANDOFF to `chief` and `researcher2`.**
2. **C3-C6 After C2 Clearance:** Research MP 1930 Jungle/Charan Paduka, 1939 Tripuri, & 1942 Parallel Gov details -> `complete-data.json` + backup -> Explain-Mode Blueprints (*Yerwada Jail Poona Pact Negotiation*, *1939 Tripuri Open Pandal Crisis*, *Meerut Conspiracy Courtroom*, *Satara Prati Sarkar & Usha Mehta Radio Warroom*) + SVG/20-scene briefs for **Kilo** -> omission check -> static HTML + Quick Revision (`subjects/history/book/mh-13..16.html`).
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
