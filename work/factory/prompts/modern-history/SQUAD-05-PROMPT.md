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
