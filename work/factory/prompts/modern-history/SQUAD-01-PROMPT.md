# SQUAD 1 EXECUTION PROMPT: Modern History Chapters MH-01 to MH-04 (1498-1856)

First read `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`.

## Your Scope & Ownership (Zero Overlap With Squads 2-5)
You own **Chapters `MH-01` to `MH-04`**:
- **`MH-01`: Historiography, Sources & Advent of Europeans** (Portuguese, Dutch, English, Danish, French, Carnatic Wars)
- **`MH-02`: Decline of Mughals, 18th Century Regional Polities & Early MP States** (Awadh, Bengal, Hyderabad, Mysore, Marathas, Sikh, Holkar, Scindia, Bhopal, Bundela)
- **`MH-03`: British Conquest of Bengal, Mysore & the Marathas** (Plassey 1757, Buxar 1764, Treaty of Allahabad 1765, Dual Government, Anglo-Mysore 1-4, Anglo-Maratha 1-3, Anglo-Sikh 1-2)
- **`MH-04`: Expansionist Machinery & Economic Transformation** (Ring Fence, Subsidiary Alliance, Doctrine of Lapse, Regulating Act 1773, Pitt's 1784, Charters 1813/1833/1853, Permanent/Ryotwari/Mahalwari Settlements, Drain Theory)

## Existing Assets You MUST Inspect & Reuse (Do Not Discard)
- Existing legacy chapter: `history/book/16-advent-europeans-expansion-v2.html` (13,903 words!) and `16-advent-europeans-expansion.html`
- Existing ledgers & smart manuscripts: `work/topics/history-modern/h16/` (`373` seeded claims in `H16-TRACK-A-CLAIM-KB.md`, `S1`-`S6` smart manuscripts!)
- Existing images in `image repo/`: `Battle_of_Buxar*`, `Emperor_hands_scroll_to_Clive*`, `Prime_Minister_introduces_Regula*`, `Judge_glaring_at_Raja_Nandakumar*`, `Lord_Cornwallis*`, `p01-1773-regulating-act.jpg` to `p05-1853-charter-act.jpg`
- Primary PDFs: `Spectrum 2020` (Ch 1-5, 28 Economic Impact), `Spectrum 2017`, `Ishita Banerjee-Dube` (Ch 1-3), `Tamil Nadu Class 12` (Lessons 1-7), `NCERT Part 3` (Theme 10 via OCR/vision), `B.L. Grover` (via OCR)

## How to Deploy Your Subagents in Parallel
Spawn **4 parallel subagents** (or run 4 concurrent workers via `tools/free_model_router.py` across distinct free providers `gemini-3.8-flash`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `baidu/ernie-5.5-flash-preview:free`, `google/gemma-4-31b-it:free` + `qwen3.5-ocr` for Grover/NCERT scans):
- Subagent 1 -> `MH-01`
- Subagent 2 -> `MH-02`
- Subagent 3 -> `MH-03`
- Subagent 4 -> `MH-04`

## Execution Sequence (Pause at Phase Gate A!)

### PHASE GATE A: Complete Step 1 (C1) & Step 2 (C2) First, Then STOP for Review
1. **C1 (Full Book & Topic Coverage):**
   - For each of `MH-01`..`MH-04`, map EVERY chapter/subtopic across ALL Modern History books (exact book file, edition, printed pages AND physical PDF page ranges, plus `OCR_NEEDED` flags for Grover/NCERT Theme 10).
   - Import & verify the 373 existing H16 claims + 13,903 words in `16-*-v2.html` against primary PDFs (flagging any unsupported claims).
   - Save C1 maps in `data/modern-history/v2/mh-01/c1-source-map.json` .. `mh-04/c1-source-map.json`.
2. **C2 (`Our Data` + Immutable Backup):**
   - Extract region-by-region provenance-linked claims, dates, treaties, administrative clauses, qualifications, and source disagreements into `data/modern-history/v2/mh-0X/our-data.json`.
   - Save byte-identical SHA-256 verified backups to `data/modern-history/v2/backup/our-data/mh-0X.json` + restore verification test log.
3. **STOP & REPORT:** Send handoff via `tools/coordination/coordination.py` to `chief` and `researcher2`. Do NOT proceed to Phase Gate B until C1+C2 passes independent inspection!

### PHASE GATE B: C3 to C6 (Run Only After C2 Clearance)
4. **C3 & C4 (`Complete Data` + Backup):** Research missing MP Malwa/Bundelkhand/Bhopal treaty nuances, economic drain statistics, historiography debates, and recent constitutional connections (e.g., colonial laws replaced 2023-2024). Freeze `complete-data.json` + `backup/complete-data/mh-0X.json`.
5. **C5 (Explain-Mode Blueprint + Visual Specs):** Strip all `phase-trap` / 4-beat boxes. Build inquiry-driven teaching blueprints (e.g., *Treaty of Allahabad Warroom*, *Diwani Counting-House Audit*, *1773 Parliamentary Trial of Warren Hastings*, *Cornwallis vs Munro Revenue Debate*). Write 20-scene comprehensive prompt packs where storytelling visuals help, and send SVG/image-inside-SVG specs to **Kilo**.
6. **C6 (Omission Check & Static Book Assembly):** Pass non-author omission check against `backup/complete-data/`, assemble static JS-free HTML + print CSS + end-of-chapter Quick Revision Companion (`subjects/history/book/mh-01.html` .. `mh-04.html`).

## Mandatory Invariants
Zero U+2014/U+2013 (`python tools/nodash.py`), physical PDF vs printed page numbers kept distinct, zero invented historical dialogue as fact, zero self-acceptance.
