# Source Intake Working Notes (S3, H20)

Companion evidence file for `P1-SOURCE-INTAKE.md`. Raw observations as produced by
pypdf 6.18.0 on the local library. Zero-dash rule observed.

## Environment
- python: Anaconda python on host Akshat-Legion; pypdf 6.18.0.
- OCR availability: none (no tesseract binary, no pytesseract module). All "NOT_FOUND"
  results below are text-layer search results, not OCR results.
- Library roots: `history/resource/modern/`, `history/resource/mp_gk/` under repo root
  `F:/Code by Akshat/mppsc deepai`.

## Method
1. SHA-256 computed over full file bytes (1 MiB streaming reads).
2. Page count and first 4 pages of extracted text captured per candidate.
3. Total-text-characters sweep per file to classify text-layer quality:
   - >0 chars, readable Latin: searchable (S3-M01, S3-M02).
   - >0 chars, partial garbage from embedded Devanagari-derived fonts: headings only
     (S3-M03; 576,041 chars total but body words render as symbol runs such as
     "✁ ✂ ✄ ☎"; Latin strings like "THEMES IN INDIAN HISTORY - PART III354" (source uses an en-dash glyph; normalized here per zero-dash rule) extract fine).
   - 0 chars: image-only (S3-M04 sampled at 15 offsets: every page carries only the
     watermark line "Join Our Telegram Channel https://t.me/UPSCMaterials For Instant
     Updates" as a text overlay, no book text; S3-M05 to S3-M09: 0 chars across all
     pages; S3-R01: 0 chars across all 53 pages).
4. Spectrum chapter hunt: case-insensitive regex "(NON[- ]COOPERATION|CIVIL
   DISOBEDIENCE|QUIT INDIA)" over every page's extracted text; then manual read of
   candidate pages to separate chapter opener heads from body mentions and to pair
   each head with its printed folio (footer or next-page running head).
   Hit counts: S3-M01 99 pages matched term set; S3-M02 104 pages.
5. mp_gk term hunt: literal case-insensitive substring search over all pages for the
   16 English terms listed in P1 section 3, snippet window 120 chars each side,
   capped at 8 hits/term; plus a 14-term Devanagari sweep on S3-R02.

## Key raw excerpts (verification anchors)

### S3-M01 (Spectrum Brief, 2017) page 1-2 text
p1: "A Brief History of Modern India by Rajiv Ahir I.P.S. ... Revised and Enlarged
Edition 2017 SPECTRUM BOOKS (P) LTD."
p2: "© 2017 Reserved by SPECTRUM BOOKS PVT. LTD. ... ISBN 81-7930-654-2 / First
published in 1995 by Spectrum India / 23rd Edition 2017 / Price: Rs. 365" (rupee glyph
extracts as backtick).

### S3-M02 (filename "2020 Edition") page 1 text
"A Brief History of Modern India by Rajiv Ahir I.P.S. ... Revised and Enlarged
Edition 2019 SPECTRUM BOOKS (P) LTD." Page 2 is the Editor's Note; no separate
copyright/imprint page found in PDF pages 2-8 (they are Contents). Edition claim for
this file must therefore stop at "title page states 2019 Revised and Enlarged Edition".

### Chapter head observations (verbatim line order as extracted)
S3-M01 PDF p391: "366 / A Brief History of Modern India", "16", "366",
"Non-Cooperation Movement", "and Khilafat Aandolan".
S3-M01 PDF p433: "408 / A Brief History of Modern India", "19", "408",
"Civil Disobedience Movement", "and Round Table Conferences".
S3-M01 PDF p525: running head "Quit India Movement, Demand for Pakistan, ... 501",
"23", "501", "Quit India Movement, Demand", "for Pakistan, and the INA".
S3-M02 PDF p359: "328 / A Brief History of Modern India", "328", "Chapter 16",
"Non-Cooperation", "Movement and", "Khilafat Aandolan".
S3-M02 PDF p397: "366 / A Brief History of Modern India", "366", "Chapter 19",
"Civil Disobedience", "Movement and Round", "Table Conferences".
S3-M02 PDF p478: "447", "Chapter 23", "Quit India Movement,", "Demand for Pakistan,",
"and the INA", "Quit India Movement".

### NCERT S3-M03 folio probe (running head "PART III<n>")
PDF 26 -> 280, PDF 28 -> 282, PDF 30 -> 284, PDF 32 -> 286, PDF 36 -> 290,
PDF 38 -> 292, PDF 40 -> 294, PDF 42 -> 296, PDF 44 -> 298; verso pages carry the bare
folio (PDF 35 -> 289). PDF 34 = theme opener (garbled title line, TOC gives THEME ELEVEN
288). TOC extract (PDF p2): "THEME ... 257 / THEME ELEVEN 288 / THEME TWELVE 316 /
THEME THIRTEEN 346". So in this file printed = PDF + 254 through the Theme Eleven span.

### S3-R02 Jhabua hit (only hit in either mp_gk file)
PDF p11: "District Wise Highest Lowest District Poverty District Poverty Jhabua 49.62%
Indore 5.83% Alirajpur 40.25% Bhopal 6.75% Sheopur 38% Gwalior 9.75% Dindori 34.57%
Neemuch 9.88% B..." (truncated snippet window). File header p1: "Lecture No : 05 /
Topic : Current Position Of MP In Indian Economy / By - Pavan Choudhary Sir / MPPSC /
AAGHAZ MPPSC Prelims Batch 2024". Confirms economics scope.

## Negative-result register (search miss != absence)
- S3-R01: 53 pages, 0 text chars. All 16 English terms + Devanagari equivalents:
  NOT FOUND IN TEXT LAYER (no text layer exists). Status: needs OCR before any use.
- S3-R02: NOT_FOUND for Charan Paduka, Charan, Korku, Ghoda Dongri, Ghoda, Dongri,
  Betul, Nimar, Bhil, 1930, 1932, satyagraha, Quit India, Himmat, Babu (English) and
  all 14 Devanagari terms; caveat: heavy content lives in slide raster images.
- S3-M04 to S3-M09: no locators possible (image-only). Filename spans for the supM
  series suggest 1918-27, 1927-35, 1935-47 coverage directly matching H20; OCR would
  make them quotable coaching slides, currently they are placeholders.

## Follow-ups logged (not done, out of S3 scope)
1. OCR S3-R01 (MP tribes unit 10, 53 pp) with Hindi+English, then re-run the term
   matrix; this is the single highest-value action for the Charan Paduka / Betul /
   Ghoda Dongri thread.
2. Optional OCR spot-pass on S3-M06/M07/M08 (9+29+30 slides) for quick national-move-
   ment timelines.
3. Validator should re-hash against the SHA-256 values in P1 before quoting pages;
   a hash mismatch means the file on disk changed and old locators are void.
4. Temporary scripts used for this run were kept outside the deliverable folder and
   deleted after registration; this file and P1 are the only S3 outputs.