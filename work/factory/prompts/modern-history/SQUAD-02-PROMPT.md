# SQUAD 2 EXECUTION PROMPT: Modern History Chapters MH-05 to MH-08 (1757-1905)

First read `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`.

## Your Scope & Ownership (Zero Overlap With Squads 1, 3-5)
You own **Chapters `MH-05` to `MH-08`**:
- **`MH-05`: Pre-1857 People's Resistance & Early Uprisings** (Civil rebellions, Sanyasi, Paika, Poligar/Palayakkarar, Ramosi, Bhil, Bundela Rebellion 1842 in MP, Santhal Hul 1855, Indigo precursors, Vellore 1806 & Barrackpore Sepoy Mutinies)
- **`MH-06`: The Great Revolt of 1857 - Pan-India & Madhya Pradesh Epicenters** (Military/economic/socio-religious causes, Delhi/Kanpur/Lucknow/Jhansi/Arrah, MP Revolt: Mhow, Neemuch, Morar/Gwalior, Garha-Mandla Raja Shankar Shah & Kunwar Raghunath Shah, Ramgarh Rani Avantibai, Tatya Tope, causes of failure, historiography)
- **`MH-07`: The 1858 Settlement & Crown Administrative Evolution (1858-1905)** (GOI Act 1858 incl. verified Section 41 Council financial concurrence & Section 11 good-behaviour tenure, Queen Victoria's Proclamation, Indian Councils Acts 1861 & 1892, Mayo's financial decentralization, Ripon Local Self-Gov, Vernacular Press Act, Ilbert Bill Controversy)
- **`MH-08`: Socio-Religious & Cultural Reform Movements (19th Century)** (Ram Mohan Roy & Brahmo Samaj splits, Ishwar Chandra Vidyasagar, Prarthana Samaj, Phule & Satyashodhak Samaj, Arya Samaj, Ramakrishna/Vivekananda, Theosophical, Aligarh, Deoband, Parsi/Sikh reforms, Women & Anti-Caste legislation)

## Existing Assets You MUST Inspect & Reuse
- Existing legacy chapters: `history/book/17-great-revolt-1857.html` (70 KB, has MP details but **88 `.phase` boxes / 12 traps** to strip) and `history/book/18-socio-religious-reform-movements.html` (28 KB, **48 `.phase` boxes / 7 traps** to strip)
- Existing H17 & H1858 research: `work/topics/history-modern/avd/staging-h17/` (115 claims), `work/topics/history-1858/`, `data/our-data/history/h1858-gia-1858.json`, and R2's 1858 Act statutory verification (`1acc9fb0` on `origin/arena/0bc8aeb1-mp`)!
- Existing images in `image repo/`: `h17-revolt-1857-blowing-from-guns.jpg`, `Santhal_assembly_at_Bhagnadih*`, `p06-1858-proclamation.jpg`, `p07-1861-councils-act.jpg`, `p08-1892-councils-act.jpg`, `Protest_meeting_against_Ilbert_Bill*`
- Primary PDFs: `Spectrum 2020` (Ch 6-9, 26 Constitutional Development), `TN Class 12` (Lessons 8-12), `NCERT Part 3` (Theme 11 via OCR), `13.reformers.pdf`, `14.TheRevoltof1857.pdf`, `history/resource/mp_gk/`

## How to Deploy Your Subagents in Parallel
Spawn **4 parallel subagents** across free models (`gemini-3.8-flash`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `baidu/ernie-5.5-flash-preview:free`, `qwen3.5-ocr` for NCERT Theme 11 & Grover):
- Subagent 1 -> `MH-05` | Subagent 2 -> `MH-06` | Subagent 3 -> `MH-07` | Subagent 4 -> `MH-08`

## Execution Sequence (Pause at Phase Gate A!)
1. **C1 (Full Book & Topic Coverage):** Map `MH-05`..`MH-08` across ALL Modern History + MP GK books with exact chapter titles & physical PDF page ranges (`data/modern-history/v2/mh-05..08/c1-source-map.json`). Reconcile existing 115 H17 claims + H1858 dossier.
2. **C2 (`Our Data` + Immutable Backup):** Extract full provenance-linked `our-data.json` + verified `backup/our-data/mh-0X.json` with restore test. **Note for MH-07:** Reconcile R2's verified GOI Act 1858 Section 41 concurrence text cleanly.
3. **STOP & REPORT:** Send handoff to `chief` and `researcher2` for C1+C2 validation before Phase Gate B.
4. **C3-C6 (After C2 Clearance):** Fill MP tribal/Bundela/Gondwana gaps & legal/reform chronology conflicts -> freeze `complete-data.json` + backup -> author Explain-Mode Blueprints (e.g., *1857 Garha-Mandla Court Martial*, *Queen's 1858 Allahabad Durbar*, *Ilbert Bill Town Hall Debate*) + image briefs for **Kilo**'s image-inside-SVG compositions -> omission audit -> assemble clean static HTML + Quick Revision (`subjects/history/book/mh-05.html` .. `mh-08.html`).
