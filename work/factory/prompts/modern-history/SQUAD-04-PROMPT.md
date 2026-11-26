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
