# BOOK-MAP: NCERT Class 12 Themes in Indian History Part III (Modern)

File: `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf`
Physical PDF Pages: 178
SHA-256: See `work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json`
Inspection Scope: PDF pages 1 to 15 inspected via `pypdf`
Disposition: `OBSERVED_IN_TOC` / `OCR_NEEDED_CUSTOM_FONT_ENCODING`

---

## Observed Table of Contents (PDF Page 2)

| Theme | Printed Start Page | Status |
|---|---|---|
| Theme Ten (Colonialism and the Countryside) | 257 | `OBSERVED_IN_TOC` (body text garbled in `pypdf` due to custom CFF Type1 font encoding) |
| Theme Eleven (Rebels and the Raj) | 288 | `OBSERVED_IN_TOC` |
| Theme Twelve (Colonial Cities) | 316 | `OBSERVED_IN_TOC` |
| Theme Thirteen (Mahatma Gandhi and the Nationalist Movement) | 346 | `OBSERVED_IN_TOC` |
| Theme Fourteen (Understanding Partition) | 376 | `OBSERVED_IN_TOC` |
| Theme Fifteen (Framing the Constitution) | 405 | `OBSERVED_IN_TOC` |

## Technical Finding
- Headings and page numbers are readable in `pypdf`, but body paragraphs extract as corrupted symbol glyphs (`fontTools` / custom WinAnsiEncoding CFF Type1).
- **Action:** Do not use `pypdf` text extraction on this file for `Our Data` (`C2`). Route to OCR (`qwen3.5-ocr` or Vision/OCR pipeline) or use clean-text editions.
