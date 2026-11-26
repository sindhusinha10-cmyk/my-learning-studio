# SQUAD 3 EXECUTION PROMPT: Modern History Chapters MH-09 to MH-12 (1885-1927)

First read `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`.

## Your Scope & Ownership (Zero Overlap With Squads 1, 2, 4, 5)
You own **Chapters `MH-09` to `MH-12`**:
- **`MH-09`: Birth of Indian Nationalism & the Moderate Phase (1885-1905)** (Pre-INC associations, Landholders Society to Indian Association, Foundation of INC 1885, Safety Valve vs Lightning Conductor debate, Moderate economic critique of Drain, constitutional agitation)
- **`MH-10`: Militant Nationalism, Swadeshi Movement & Morley-Minto (1905-1909)** (Partition of Bengal 1905, Boycott, Swadeshi Samitis, Lal-Bal-Pal & Aurobindo, Surat Split 1907, Simla Deputation & Muslim League 1906, Indian Councils Act 1909 Separate Electorates)
- **`MH-11`: First Phase Revolutionary Activities & Home Rule League (1907-1918)** (Anushilan Samiti, Yugantar, Alipore Conspiracy, Mitra Mela/Abhinav Bharat, London/Paris/Berlin committees, Komagata Maru & Ghadar Movement, Tilak & Annie Besant Home Rule Leagues 1916, Lucknow Pact 1916, August Declaration 1917)
- **`MH-12`: Emergence of Gandhi, Montford 1919 & Khilafat-Non-Cooperation (1915-1927)** (Gandhi in South Africa, Champaran 1917, Ahmedabad Mill Strike 1918, Kheda 1918, Rowlatt Act & Jallianwala Bagh 1919, GOI Act 1919 Dyarchy, Khilafat-NCM 1920 Nagpur session & MP linguistic PCCs, 1923 Flag Satyagraha at Jabalpur/Nagpur, Chauri Chaura, Swarajists vs No-Changers)

## Existing Assets You MUST Inspect & Reuse
- Existing legacy chapters: `history/book/19-early-nationalism-inc.html` (28 KB, **48 `.phase` boxes** to strip), `20-gandhian-era-mass-movements.html` (30 KB), `21-revolutionary-movements.html` (28 KB)
- Existing Legion H20 staging work: `work/topics/history-modern/legion/staging-h20/` (`H20-BLUEPRINT.md`, `P1-SOURCE-INTAKE.md`, `s1-gandhi-foundation.html`)
- Existing images in `image repo/`: `p09-1909-morley-minto.jpg`, `p10-1919-montford.jpg`, `Soldiers_firing_into_trapped_crowd*` (Jallianwala Bagh), `Protesters_lead_civic_resistance*`
- Primary PDFs: `Spectrum 2020` (Ch 10-17), `7.ModeratePhase1858-1905.pdf`, `8.ModernHistory-1905-1918supM.pdf` (OCR), `9.ModernHistory-1918-27supM.pdf` (OCR), `Banerjee-Dube` (Ch 5-7), `NCERT Part 3` (Theme 13 via OCR), `history/resource/mp_gk/`

## How to Deploy Your Subagents in Parallel
Spawn **4 parallel subagents** across distinct free models/providers (`gemini-3.8-flash`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `baidu/ernie-5.5-flash-preview:free`, `qwen3.5-ocr` for slide PDFs 8-9 & NCERT):
- Subagent 1 -> `MH-09` | Subagent 2 -> `MH-10` | Subagent 3 -> `MH-11` | Subagent 4 -> `MH-12`

## Execution Sequence (Pause at Phase Gate A!)
1. **C1 (Full Book & Topic Coverage):** Map `MH-09`..`MH-12` across ALL selected Modern India + MP books (`data/modern-history/v2/mh-09..12/c1-source-map.json`), absorbing `staging-h20` intake notes without duplicating.
2. **C2 (`Our Data` + Immutable Backup):** Extract provenance-linked facts, exact session presidents/locations (especially 1907 Surat, 1916 Lucknow, 1920 Calcutta/Nagpur), qualifications, and conflicts into `our-data.json` + verified SHA-256 `backup/our-data/mh-09..12.json`.
3. **STOP & REPORT:** Send handoff to `chief` and `researcher2` for C1+C2 validation before Phase Gate B.
4. **C3-C6 (After C2 Clearance):** Deepen MP coverage (1920 Nagpur reorganization of Mahakoshal/Vidarbha PCCs, Makhanlal Chaturvedi's *Karmaveer*, 1923 Flag Satyagraha at Jabalpur, Tilak Rashtriya Vidyalaya) + current commemorations -> freeze `complete-data.json` + backup -> author Explain-Mode Blueprints (*1907 Surat Congress Floor*, *1919 Dyarchy Dual-Ledger Simulation*, *1923 Jabalpur Flag Satyagraha*) + SVG briefs for **Kilo** -> omission check -> assemble static HTML + Quick Revision (`subjects/history/book/mh-09.html` .. `mh-12.html`).
