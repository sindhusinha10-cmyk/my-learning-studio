# MH-01-02: Modern History Boundary and Scope Definition

Date: 2026-11-26 (IST)
Author: Chief1 (`chief`)
Status: PREPARED_FOR_R1_R2_VALIDATION (not accepted without independent review)
Canonical Reference: `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md`, `work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json`

---

## 1. Agreed Volume Boundary

- **Included (Modern History):** `H16` through `H28` (European Penetration & Anglo-French Rivalry through Independence, Integration, and Post-1857/Gandhian/MP Regional Movements).
- **Excluded (Separate Volumes/Parts):**
  - Ancient India (`H01` to `H08`)
  - Medieval India (`H09` to `H15`)
- **Rule:** Do not silently expand Modern History tasks to Ancient or Medieval files in `history/book/` or `history/resource/`.

## 2. Source Corpus Triage Summary (25 PDFs in `history/resource/modern/`)

From `work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json`:
- **13 `TEXT_EXTRACTABLE` (preliminary 4-page sample):** Includes `Spectrum_Modern_India_2020_Edition.pdf` (879p), `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` (805p), `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` (481p), `Tamil_Nadu_Board_Class_12_History_Modern.pdf` (203p), `NCERT_Class_12_History_Part3_Modern.pdf` (178p).
  - *Critical Finding:* `NCERT_Class_12_History_Part3_Modern.pdf` has readable headings (`THEME TEN` to `THEME FIFTEEN`) but garbled custom-encoded body text in `pypdf`; body extraction requires OCR or a clean-font edition.
  - *Critical Finding:* `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616p) requires OCR verification (watermark-only text layer observed earlier on index 230).
- **11 `SCAN_OR_WATERMARK_OCR_NEEDED`:** Slides and infographic PDFs (`1`, `3..6`, `8..12`, `15`).
- **1 `UNREADABLE_ERROR`:** `Vision_2021_Modern_History.pdf`.

## 3. Next Eligible Actions
- `deepai-legion`: Inspect body pages and produce `BOOK-MAP.md` for `Spectrum_Modern_India_2020_Edition.pdf` and `Tamil_Nadu_Board_Class_12_History_Modern.pdf`, plus reuse audit of `history/book/`.
- `researcher1` / `researcher2`: Independent validation of this boundary and `BOOK-MAP-NCERT-CLASS12-PART3-MODERN.md`.
