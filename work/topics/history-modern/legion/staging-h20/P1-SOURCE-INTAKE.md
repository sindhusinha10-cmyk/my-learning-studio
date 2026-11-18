# P1 SOURCE INTAKE REGISTER: H20 (Gandhian Era 1915-1942)

Agent: Source Intake Agent S3 (library verification), DeepAI Legion Stream B.
Method: python 3 + pypdf 6.18.0, local library only. All hashes are SHA-256 of the
exact bytes present at registration time (2024 staging run, Git Bash on Akshat-Legion).
Zero-dash rule observed. Full working evidence in `source-intake-notes.md` (same folder).

## 1. Registered Sources (history/resource/modern/)

Edition data below is what the extracted title/copyright pages actually show. If a
filename and the title page disagree, the title page wins and the disagreement is noted.

| ID | File | SHA-256 | PDF pages | Actual edition / year observed | Text layer |
|----|------|---------|-----------|--------------------------------|------------|
| S3-M01 | Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf | 0ad305209e31b8e46a2d10e0842f002fafdb816c79cf334bae374a2f6dd4c58f | 805 | A Brief History of Modern India, Rajiv Ahir; "Revised and Enlarged Edition 2017"; copyright page: "(c) 2017 Spectrum Books Pvt. Ltd., 23rd Edition 2017, ISBN 81-7930-654-2, first published 1995" | Good (Latin text extracts; contains Telegram watermark strings) |
| S3-M02 | Spectrum_Modern_India_2020_Edition.pdf | c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416 | 879 | Title page reads "Revised and Enlarged Edition 2019" despite the 2020 filename. No separate copyright/imprint page located in first 8 pages. Register as: Spectrum Brief History, 2019 RE print, layout distinct from S3-M01 | Good |
| S3-M03 | NCERT_Class_12_History_Part3_Modern.pdf | f78b7fa338b8f94cbed1b558ed83f0a7cb4f7369e61d62753c6178b51df1a102 | 178 | NCERT Themes in Indian History Part III (printed pages approx 257-390 per running heads; covers Theme Ten through Theme Thirteen) | Partial: Latin running heads and section labels extract; body words in a custom Devanagari-derived font come out as symbol garbage, so full-text keyword search is UNRELIABLE in this file |
| S3-M04 | B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf | 5c2388ca32fc240ec6540e558b809bc6a232061a8ec4f216f5c14fde61a850c6 | 616 | Edition/year NOT VERIFIABLE from text layer (image-only pages carry only a "Join Our Telegram Channel" watermark). Do not cite edition claims until OCR | None (image-only) |
| S3-M05 | 8.ModernHistory-1905-1918supM.pdf | abdac08189314a1650f1c0027013ab6416d13487097059126c6c8b51dd132797 | 14 | SupM lecture slides, period span 1905-1918 per filename only; no extractable title page | None (image-only, 0 chars total) |
| S3-M06 | 9.ModernHistory-1918-27supM.pdf | 14034783e437da35e121278d58b8de81f59bcd320a38937954f7de80c05fc11e | 9 | SupM lecture slides, span 1918-1927 per filename only | None (image-only, 0 chars total) |
| S3-M07 | 10.ModernHistory-1927-35supM.pdf | 84c543dbc2c96c6fd1bcf621fe8d929be6666858df787ec13a000ae179c3cfa6 | 29 | SupM lecture slides, span 1927-1935 per filename only | None (image-only, 0 chars total) |
| S3-M08 | 11.ModernHistory-1935-47supM.pdf | aa3b96685af6d26da6f8860fb431b51e904728a59ab7dee1717051ade030acca | 30 | SupM lecture slides, span 1935-1947 per filename only | None (image-only, 0 chars total) |
| S3-M09 | 15.tribalandpeasantsrevolt.pdf | f4c4243bef941c5d14d8357b406530aeabdeb2898a246352bd33760a765a50dd | 2 | Tribal and peasant revolt handout per filename; content undetermined (2 image pages, likely pre-1920 revolts) | None (image-only) |

Edition-separation rule: S3-M01 (2017 print) and S3-M02 (2019 print) are different
paginations. NEVER transfer a page number from one to the other. Hash check before use.

## 2. Spectrum Chapter Locators (directly observed, this run)

### S3-M01: Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf (2017 ed., 805 PDF pp.)
| Chapter | PDF page | Printed page | Observation basis |
|---------|----------|--------------|-----------------|
| Ch. 16 "Non-Cooperation Movement and Khilafat Aandolan" | 391 | 366 | Chapter head on page; footer "366 A Brief History of Modern India"; next page running head "...367" (offset PDF = printed + 25) |
| Ch. 19 "Civil Disobedience Movement and Round Table Conferences" | 433 | 408 | Chapter head; footer "408"; next running head "CDM and Round Table Conferences 409" (offset +25) |
| Ch. 23 "Quit India Movement, Demand for Pakistan, and the INA" | 525 | 501 | Chapter head on same page as running head "Quit India Movement, Demand for Pakistan, ... 501" (offset +24 here) |

### S3-M02: Spectrum_Modern_India_2020_Edition.pdf (title page: 2019 ed., 879 PDF pp.)
| Chapter | PDF page | Printed page | Observation basis |
|---------|----------|--------------|-----------------|
| Ch. 16 "Non-Cooperation Movement and Khilafat Aandolan" | 359 | 328 | "Chapter 16" head; footer "328 A Brief History of Modern India"; next running head "...329" (offset PDF = printed + 31) |
| Ch. 19 "Civil Disobedience Movement and Round Table Conferences" | 397 | 366 | "Chapter 19" head; footer "366"; next running head "...367" (offset +31) |
| Ch. 23 "Quit India Movement, Demand for Pakistan, and the INA" | 478 | 447 | "Chapter 23" head; "447" top line; later running head "...449" (offset +31) |

NCERT cross-locator (S3-M03): Theme Eleven (Nationhood and the People, the Gandhian
nationalism theme) begins printed p. 288 per TOC extract; verified via running heads at
PDF p. 34/35 (printed = PDF + 254 in that stretch; Theme Twelve begins printed 316).
Keyword search inside NCERT body text is unreliable (font garbage), see S3-M03 caveat.

## 3. MP Regional Term Search (history/resource/mp_gk/)

Requested file "MP GK 05 Class Notes.pdf" does not exist under that exact name; the
actual file is "MP GK 05 _ Class Notes.pdf" (spaces around underscore). Verified hashes:

| ID | File | SHA-256 | PDF pages |
|----|------|---------|-----------|
| S3-R01 | MP tribes unit 10.pdf | 52a8d09e5a9a79ea02e5d6f4d0d1e059c8a3f06d2cf1ffad4639f4aafbac26dd | 53 |
| S3-R02 | MP GK 05 _ Class Notes.pdf | 26944aee30bf22a654db8a12c4c67baa49a22aab8145da087574e698a8a841df | 21 |

Search terms used (case-insensitive): Charan Paduka, Charan, Korku, Ghoda Dongri, Ghoda,
Dongri, Betul, Nimar, Jhabua, Bhil, 1930, 1932, satyagraha, Quit India, Himmat, Babu.
Additional Devanagari sweep on S3-R02: चरण पादुका, कोरकू, बैतूल, नीमड़, निमाड़, झाबुआ, भील,
सत्याग्रह, भारत छोड़ो, क्विट इंडिया, 1930, 1932, गोडा डोंगी, डोंगी.

### S3-R01 MP tribes unit 10.pdf: ALL TERMS NOT_FOUND (no text layer)
Every one of the 53 pages is a full-page raster image; total extractable text = 0 chars.
Every term above is NOT_FOUND IN TEXT LAYER. This is NOT proof of absence of content:
the unit may well cover MP tribal movements visually, but it cannot be quoted, searched,
or page-located until OCR is run. OCR was not available in this environment
(no tesseract binary, no pytesseract). ACTION: OCR pass required before S3-R01 can back
any Charan Paduka / Baiga-Bhil satyagraha claim.

### S3-R02 MP GK 05 _ Class Notes.pdf: 1 hit, rest NOT_FOUND
Subject matter check: this is Lecture 05 "Current Position of MP in Indian Economy"
(AAGHAZ MPPSC Prelims Batch 2024, by Pavan Choudhary), an economics deck, not a history
unit. Most content sits in slide images; only overlay text extracts (7,386 chars total).
- Jhabua: FOUND, PDF p. 11, in a district poverty table. Exact extracted sentence
  fragment: "District Wise Highest Lowest District Poverty District Poverty Jhabua
  49.62% Indore 5.83% Alirajpur 40.25% Bhopal 6.75% Sheopur 38% Gwalior 9.75% Dindori
  34.57% Neemuch 9.88% B..." Modern poverty statistic, no 1930s value for H20.
- Charan Paduka, Charan, Korku, Ghoda Dongri, Ghoda, Dongri, Betul, Nimar, Bhil, 1930,
  1932, satyagraha, Quit India (plus all Devanagari variants): NOT_FOUND IN TEXT LAYER
  using the terms listed above. Search-miss caveat applies: slide-image text is not
  searchable without OCR.

Intake verdict for MP regional 1930-32 satyagraha evidence (Charan Paduka, Ghoda Dongri,
Betul-Korku/Baiga belt): NO VERIFIED TEXT-LAYER SOURCE IN mp_gk YET. Downstream dossier
authors must mark these claims "source pending" (OCR of S3-R01 or another MP file or a
print reference), not "unsourced fact".

## 4. Disclosure and Rights Assumptions (registered for H20)

1. All registered PDFs are third-party copyrighted works (Spectrum Books, NCERT,
   publisher/university materials, coaching slides) held as local private study
   references for MPPSC preparation.
2. Book chapters may use SHORT-LOCATOR CITATION ONLY: file ID + edition + chapter/
   page locator plus at most a brief quotation for verification or close reading.
   No whole-PDF republication, no bulk text transfer into book pages, no redistribution
   of watermarked Telegram-sourced copies.
3. Watermark hygiene: S3-M01 and S3-M04 contain Telegram channel watermark strings in
   the extracted text ("t.me/Ebooks_Encyclopedia27", "t.me/Magazines4all",
   "t.me/UPSCMaterials"). These are artifacts of the local copy, never provenance:
   they must never enter book copy, footnotes, or source lists. Source lists cite the
   printed work (author, title, edition, publisher, year), not the scan.
4. Provenance caution: S3-M02's filename ("2020 Edition") contradicts its title page
   (2019). Book source lists must describe it as observed, and validators must reject
   any "2020 edition" claim not supported by a printed page.
5. Image-only scans (S3-M04 through S3-M09) cannot support page-level quotation until
   OCR; any locator from them before OCR is invalid.

## 5. Handoff Notes for Stream B

- Use S3-M01 or S3-M02, not both, as the pagination spine for a given chapter section;
  record which one per locator. Section 2 gives both tables.
- D1 (national narrative) has been sent the verified Spectrum/NCERT locators via peer
  message; S3 artifacts are the register of record.
- Candidate extras not in the task list, present in library and 1915-1942 relevant:
  Spectrum_Revision_Notes_Ch1_to_Ch38.pdf, Spectrum_Short_Notes.pdf,
  Ishita_Banerjee_Dube_History_of_Modern_India.pdf, Tamil_Nadu_Board_Class_12_History_Modern.pdf,
  Udaan_Modern_History_2021.pdf, Vision_2021_Modern_History.pdf. Not hashed this run
  (out of requested scope); register before use.