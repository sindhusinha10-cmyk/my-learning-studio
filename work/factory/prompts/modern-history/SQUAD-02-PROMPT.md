# SQUAD 2 EXECUTION PROMPT: Modern History Chapters MH-05 to MH-08 (1757-1905)

All required master context, source books, schemas, free API routes, and invariants are embedded below (reference copy: `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`).

## Your Scope & Ownership (Zero Overlap With Squads 1, 3-5)
You own **Chapters `MH-05` to `MH-08`**:
- **`MH-05`: Pre-1857 People's Resistance & Early Uprisings** (Why 1857 was NOT a sudden bolt from the blue: Sanyasi-Fakir 1763-1800, Chuar, Paika 1817, Poligar/Palayakkarar, Kuka, Faraizi/Wahabi, Indigo/Pabna precursors, Santhal Hul 1855-56 Sidhu-Kanhu, **MP Bundela Rebellion 1842** Madhukar Shah & Jawahar Singh Bundela, **Kunwar Chain Singh 1824** Narsinghgarh, **Appa Saheb 1818**, Sepoy Mutinies Vellore 1806 & Barrackpore 1824)
- **`MH-06`: The Great Revolt of 1857 - Pan-India & Madhya Pradesh Epicenters** (Enfield P53 greased cartridges, annexation/Inam Commission, Bahadur Shah Zafar, Nana Saheb/Kanpur, Begum Hazrat Mahal, Kunwar Singh, **Rani Lakshmibai of Jhansi**, **MP Epicenters**: Mhow/Neemuch/Morar/Gwalior, **Garha-Mandla Raja Shankar Shah & Kunwar Raghunath Shah executed 18 Sept 1857**, **Ramgarh Rani Avantibai & Girdhari Bai**, **Tatya Tope** captured Apr 1859 at Paron, Bhima Nayak Nimar; causes of failure & 1857 historiography: Savarkar vs Majumdar vs Sen vs Subaltern)
- **`MH-07`: The 1858 Settlement & Crown Administrative Evolution (1858-1905)** (**Government of India Act 1858 (21 & 22 Vict. c. 106)**: Abolition of Court of Directors & Board of Control, Secretary of State for India + 15-member Council of India, **verified Section 41 majority concurrence of Council for expenditure** & **Section 11 good-behaviour tenure** per R2 `1acc9fb0`, Queen Victoria's Proclamation 1 Nov 1858 at Allahabad, Indian Councils Acts 1861 & 1892, Mayo's 1870 decentralization, Lytton Royal Titles/Vernacular Press/Arms Acts, Ripon Local Self-Gov & **Ilbert Bill Controversy 1883-84**)
- **`MH-08`: Socio-Religious & Cultural Reform Movements (19th Century)** (Impact of Enlightenment & colonial critique: Ram Mohan Roy Atmiya Sabha 1814 / Brahmo Samaj 1828 / Sati Reg XVII 1829 / Debendranath vs Keshab splits 1866 & 1878, Vidyasagar Widow Remarriage Act 1856, Derozio Young Bengal, Prarthana Samaj 1867, **Jyotirao Phule Satyashodhak Samaj 1873 & Gulamgiri**, Dayananda & Arya Samaj 1875 Shuddhi/DAV vs Gurukul split, Ramakrishna/Vivekananda 1897, Theosophical Society, Syed Ahmad Khan Aligarh vs Deoband 1866, Parsi Rahnumai Mazdayasnan & Sikh Singh Sabha, Age of Consent 1891, Shri Narayana Guru Vaikom precursors)

## Deep Reason-First Questions & Debates Every Subagent Must Answer
1. **MH-05 Core Question:** *How did colonial forest laws, permanent revenue demands, and princely disbandment systematically dismantle pre-colonial moral economies?* Connect local MP rebellions (`1824` Kunwar Chain Singh, `1842` Bundela Rebellion against Bird Settlement & confiscation) to all-India patterns.
2. **MH-06 Core Question:** *Why did Awadh, Bundelkhand, and Garha-Mandla rebel simultaneously while Punjab, Bombay, and Gwalior's Scindia court stayed loyal/divided?* Trace exact military logistics, civic taxation grievances, and the role of *chapati/lotus* networks without inventing unverified dialogue.
3. **MH-07 Core Question:** *Did the 1858 Act genuinely curb London autocracy or merely transfer patronage?* Analyze the exact tension between **Section 41's Council majority financial lock** and the Secretary of State's Imperial overrides, plus how the **Ilbert Bill** backlash exposed racial legal privilege and accelerated pan-Indian political organization (`1885`).
4. **MH-08 Core Question:** *Why did 19th-century reform split between "Reformist" (Brahmo/Prarthana) and "Revivalist/Anti-Brahmanical" (Arya Samaj/Satyashodhak) streams?* Compare social base (urban Bhadralok vs agrarian Shudra-Atishudra mobilization under Phule).

## Existing Assets to Reuse & Reconcile
- Legacy HTML: `history/book/17-great-revolt-1857.html` (70 KB - strip 88 `.phase` boxes/12 traps!) and `18-socio-religious-reform-movements.html` (28 KB - strip 48 `.phase` boxes!)
- Verified research: `work/topics/history-modern/avd/staging-h17/` (115 claims), `work/topics/history-1858/`, `data/our-data/history/h1858-gia-1858.json`, plus R2's 1858 Act Section 41 verification (`1acc9fb0` on `origin/arena/0bc8aeb1-mp`)
- Images in `image repo/`: `h17-revolt-1857-blowing-from-guns.jpg`, `Santhal_assembly_at_Bhagnadih*`, `p06-1858-proclamation.jpg`, `p07-1861-councils-act.jpg`, `p08-1892-councils-act.jpg`, `Protest_meeting_against_Ilbert_Bill*`
- Primary PDFs: `Spectrum 2020` (Ch 6-9, 26), `TN Class 12` (Lessons 8-12), `NCERT Part 3` (Theme 11 via OCR), `13.reformers.pdf`, `14.TheRevoltof1857.pdf`, `history/resource/mp_gk/`

## Parallel Execution: Step 1 -> Step 2 -> Step 3 (Save All Step Outputs & Validation Results for Webapp)
Work ONLY on your own assigned branch/clean worktree (no branch switching inside shared folders). Deploy parallel subagents (or reuse idle slots / run sequentially if a 2-slot platform cap hits - NEVER stop unfinished across your 4 chapters!). Using R2-067 zero-Theos DeepAI models (DeepSeek V4.1 Flash 1017 extraction/mapping, GLM 5.3 Flash critic, Qwen 3.8 Flash structuring, GPT-6 Luna / Claude Haiku 5.5 Step-3 teaching synthesis):

1. **STEP 1 (`c1-source-map.json` + `step1-validation.json`):** Map all 4 owned chapters completely across all Modern + MP sources (exact physical PDF sheet & printed page ranges; `OCR_PENDING` for Grover/NCERT/Slides; `step1_skeleton` headings + conceptual questions; legacy `history/book/` reuse). Save `step1-validation.json` (`status: "RESULT_READY"`, `independent_acceptance: "PENDING"`).
2. **STEP 2 (`our-data.json` + Backup + `step2-validation.json`):** Extract provenance-linked verbatim claims/blocks (<=25w quotes or lossless `block_id`), preserve disputes & `gaps_for_c3`, write immutable backups to `data/modern-history/v2/backup/our-data/mh-XX.json` + **your own manifest `SQUAD-02-BACKUP-MANIFEST.json`**, run scratch restore check, and save `step2-validation.json`.
3. **STEP 3 (`complete-data.json` + Synthesis Blueprint + `step3-validation.json`):** Resolve C3 gaps (MP/regional context, historiography, dated current affairs, primary statutory links), freeze `backup/complete-data/mh-XX.json`, write Reason-First teacher explanation blueprint + courtroom/warroom/visual SVG & image-inside-SVG slot specs (ZERO `phase-trap` / 4-beat boxes!), run omission check vs Step 2 backup, and save `step3-validation.json`.

---

## EMBEDDED MASTER CONTEXT (SELF-CONTAINED COPY)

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
