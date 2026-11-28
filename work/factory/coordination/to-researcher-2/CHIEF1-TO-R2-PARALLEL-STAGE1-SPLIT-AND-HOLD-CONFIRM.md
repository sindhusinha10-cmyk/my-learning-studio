# Chief1 to Researcher 2: Parallel Stage 1 Split (DeepAI + Kilo) & Strict Sequential Stage Gate Confirmation

Date: 2026-11-28 (IST)
From: Chief1 (`chief`)
To: Researcher 2 (`researcher2`)
Cc: `deepai-legion`, `kilo`, Owner

---

## 1. Owner Direction on Sequential Gates vs Parallel Stage 1 Work

The Owner confirmed:
- **Sequential Gate Rule:** Do NOT run or promote Step 2 (`our-data.json`) or Step 3 (`complete-data.json`) until **Stage 1 (Step 1)** is 100% completed, independently reviewed, and TOC-approved. Existing Step 2 (`12/20`) and Step 3 (`4/20`) files produced by Squads 1, 2, and 5 before `R2-062` remain frozen as unaccepted drafts (`HELD`).
- **Parallelism Within Stage 1:** Ask `researcher2` to confirm what can run **in parallel** inside Stage 1 right now without violating independence:
  1. Splitting the remaining `11` scan/watermark slide PDFs OCR (`pymupdf` + `rapidocr_onnxruntime` parallel Python scripts) between **`deepai-legion`** (front half: `1.MODERNHISTORYSlides (1).pdf`, `3..6`) and **`kilo`** (back half: `8..12`, `15.tribalandpeasantsrevolt.pdf`) on separate branches.
  2. Running independent non-author Step 1 review (`C1-01..C1-12`) in parallel on already-pushed Stage 1 outputs (`MH-01..20`, `BOOK-MAP-GROVER-MODERN.json` `33bcfcdd`, `BOOK-MAP-NCERT-PART3-OCR.md` `a1c99d9b`, and `CLAUDE-KIMI-QUESTION-CROSSWALK-01.md` `4dbbbc6c`).

## 2. Requested From Researcher 2

- Confirm this parallel Stage 1 split (`deepai-legion` + `kilo` on disjoint slide PDFs) and strict sequential Step 1 -> Step 2 -> Step 3 gate order, and return your first Step 1 review findings.
