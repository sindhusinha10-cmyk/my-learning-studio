# BOOK-MAP: B. L. Grover, A New Look at Modern Indian History (32nd edition)

Evidence record for OCR-based page mapping of the 616-page scanned PDF `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf`, read from the corpus checkout at `F:/Code by Akshat/mppsc/history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (15,055,185 bytes, SHA-256 `5c2388ca32fc240ec6540e558b809bc6a232061a8ec4f216f5c14fde61a850c6`).

Status: `PROPOSED_EVIDENCE_OCR_STEP1_OPEN`. This is discovery evidence for Step 1 intake. It is not an accepted TOC and it does not certify the factual content of the book.

## Why OCR was necessary

The PDF has no usable text layer. `pypdf`/`PyMuPDF` extract only the repeated watermark line `Join Our Telegram Channel https://t.me/UPSCMaterials For Instant Updates` on all 616 pages, which is why the earlier corpus pass recorded the book as OCR-pending. Every page was therefore rendered and recognised with the native Windows OCR stack: `Windows.Data.Pdf` for rasterising at 1600 px width and `Windows.Media.Ocr` (en-US) for recognition, driven from PowerShell 5.1. Recognition ran in four chunks (physical pp. 1-154, 155-308, 309-462, 463-616) and produced 616 labelled page records.

Hindi/Devanagari glyphs are not usable: the engine is en-US, so no Hindi text is recovered or claimed anywhere in this map.

## Page conventions

- `physical` is the 1-based page index of the PDF file. Every range in this document is a physical range.
- `printed` is the number actually printed on the leaf, read from the running header. Roman front matter and arabic body paging are kept separate.
- Chapter opening leaves carry no printed folio in this scan. The printed start is taken from the immediately following leaf, whose folio is printed and is quoted in the JSON `printed_start_basis` field. No global offset is assumed or applied.
- The Contents itself occupies physical pp. 7-23 and was used only as a cross-check, never as a substitute for a page reading.

## Chapter map (51 chapter units)

`printed ch.` is the chapter number visible on the opening page; a dash means the number was not visible in this scan, not that the book lacks it. The book prints an unnumbered overview chapter before chapter 1.

| seq | printed ch. | chapter | physical | printed | aligned MH |
| --- | --- | --- | --- | --- | --- |
| 1 | - | The British Conquest of India: An Overview and Approach | 27-30 | xxvii-xxix | MH-01 |
| 2 | - | Decline and Disintegration of the Mughal Empire | 31-50 | 1-20 | MH-02 |
| 3 | - | Social and Economic Conditions in the Eighteenth Century and the Rise of New States | 51-63 | 21-33 | MH-02 |
| 4 | - | Maratha Administration under the Peshwas | 64-70 | 34-40 | MH-02 |
| 5 | - | Anglo-French Rivalry in the Carnatic | 71-78 | 41-48 | MH-01 |
| 6 | - | The Rise of the English Power in Bengal: Plassey and Buxar | 79-88 | 49-58 | MH-03 |
| 7 | - | Career and Achievements of Dupleix | 89-93 | 59-63 | MH-01 |
| 8 | - | Clive's Second Governorship of Bengal, 1765-1767 | 94-99 | 64-69 | MH-03 |
| 9 | - | Warren Hastings, 1772-1785 | 100-112 | 70-82 | MH-04 |
| 10 | - | Administrative Reforms of Cornwallis, 1786-1793 | 113-121 | 83-91 | MH-04 |
| 11 | - | Lord Wellesley, 1798-1805 | 122-131 | 92-101 | MH-04 |
| 12 | - | Mysore under Haidar Ali and Tipu Sultan | 132-137 | 102-107 | MH-03 |
| 13 | - | Lord Hastings and the Establishment of British Paramountcy in India | 138-146 | 108-116 | MH-03, MH-04 |
| 14 | - | Anglo-Maratha Struggle for Supremacy | 147-155 | 117-125 | MH-03 |
| 15 | - | William Bentinck, 1828-1835 | 156-161 | 126-131 | MH-04 |
| 16 | - | The Annexation of Sind | 162-168 | 132-138 | MH-04 |
| 17 | - | Career and Achievements of Ranjit Singh | 169-176 | 139-146 | MH-04 |
| 18 | - | The Panjab after Ranjit Singh and the Anglo-Sikh Wars | 177-183 | 147-153 | MH-04 |
| 19 | - | Lord Dalhousie, 1848-1856 | 184-196 | 154-166 | MH-04 |
| 20 | - | Changes in Agrarian Structure: New Land Tenures and Land Revenue Policy | 197-201 | 167-171 | MH-04 |
| 21 | - | Changes in Administrative Structure and Policies under the East India Company | 202-212 | 172-182 | MH-04, MH-07 |
| 22 | - | Tribal Revolts, Civil Rebellions, Popular Movements and Mutinies, 1757-1856 | 213-216 | 183-186 | MH-05 |
| 23 | 22 | The Revolt of 1857 | 217-232 | 187-202 | MH-06 |
| 24 | - | Administrative Reorganization under the Crown, 1858-1947 | 233-239 | 203-209 | MH-07 |
| 25 | 24 | India under Lytton and Ripon | 240-249 | 210-219 | MH-07 |
| 26 | 25 | Lord George Nathaniel Curzon, 1899-1905 | 250-261 | 220-231 | MH-07 |
| 27 | - | Anglo-Afghan Relations | 262-272 | 232-242 | MH-07 |
| 28 | 27 | The North-West Frontier | 273-277 | 243-247 | MH-07 |
| 29 | 28 | The Indian States | 278-286 | 248-256 | MH-07, MH-18 |
| 30 | - | History of the Growth and Development of Education in India | 287-296 | 257-266 | MH-19 |
| 31 | - | The History of the Indian Press | 297-302 | 267-272 | MH-19 |
| 32 | - | Cultural Awakening, Religious and Social Reforms | 303-316 | 273-286 | MH-08 |
| 33 | - | The Lower Caste Movements in Modern India | 317-321 | 287-291 | MH-08 |
| 34 | - | The Growth and Development of the Indian National Movement | 322-356 | 292-326 | MH-09, MH-10, MH-11, MH-12, MH-13, MH-14 |
| 35 | 34 | Eminent National Leaders of India | 357-368 | 327-338 | MH-09, MH-10 |
| 36 | 35 | The Left Movements in India | 369-373 | 339-343 | MH-15 |
| 37 | - | Growth of Industrial Working Class and the Trade Union Movement | 374-377 | 344-347 | MH-15 |
| 38 | 37 | Peasant Revolts and Agrarian Movements | 378-384 | 348-354 | MH-15 |
| 39 | - | The Development of Famine Policy | 385-388 | 355-358 | MH-07 |
| 40 | - | Growth of Local Self-Government in India | 389-393 | 359-363 | MH-07 |
| 41 | 40 | Growth of the Constitution under the Company's Rule | 394-405 | 364-375 | MH-04 |
| 42 | - | Growth of the Representative Government in India | 406-418 | 376-388 | MH-07 |
| 43 | 42 | The Road to Responsible Government I: Government of India Act, 1919 | 419-429 | 389-399 | MH-12 |
| 44 | 43 | The Road to Responsible Government II: Government of India Act, 1935 | 430-442 | 400-412 | MH-14 |
| 45 | 44 | The Transfer of Power | 443-456 | 413-426 | MH-16, MH-18 |
| 46 | 45 | Growth of Communalism and the Partition of India | 457-466 | 427-436 | MH-18 |
| 47 | 46 | Indian Economy under Colonial Rule | 467-482 | 437-452 | MH-04, MH-09 |
| 48 | 47 | The Constitution of the Indian Republic | 483-489 | 453-459 | MH-18 |
| 49 | 48 | The Impact and Legacy of British Rule in India | 490-498 | 460-468 | MH-04, MH-09 |
| 50 | 49 | Nehruvian Era: First Phase of Independence, 1947-1964 | 499-513 | 469-483 | MH-18 |
| 51 | 50 | Literary, Artistic and Cultural Movements in Modern India | 514-524 | 484-494 | MH-08, MH-19 |

## Topic anchors inside multi-MH chapters

Chapters 34, 41, 42, 43, 44, 45 and 46 each straddle more than one MH section. The printed page of each anchor below comes from the book Contents; the physical page is the leaf whose running header prints that number (or, for a chapter opening leaf, the leaf established by the next-leaf rule).

| chapter seq | topic | printed | physical | MH |
| --- | --- | --- | --- | --- |
| 34 | The First Phase, 1885-1905 | 301 | 331 | MH-09 |
| 34 | The Second Phase, 1905-1919 | 304 | 334 | MH-10 |
| 34 | The Third Phase or the Gandhian Era, 1919-47 | 316 | 346 | MH-12 |
| 34 | The Non-Cooperation Movement | 316 | 346 | MH-12 |
| 34 | The Civil Disobedience Movement | 318 | 348 | MH-13 |
| 41 | The Regulating Act of 1773 | 364 | 394 | MH-04 |
| 41 | The Amending Act of 1781 | 367 | 397 | MH-04 |
| 41 | Pitt's India Act of 1784 | 368 | 398 | MH-04 |
| 41 | The Act of 1786 and the Charter Act of 1793 | 369 | 399 | MH-04 |
| 41 | The Charter Act of 1813 | 370 | 400 | MH-04 |
| 41 | The Charter Act of 1833 | 370 | 400 | MH-04 |
| 41 | The Charter Act of 1853 | 372 | 402 | MH-04 |
| 41 | The Act for the Better Government of India, 1858 | 373 | 403 | MH-07 |
| 42 | The Indian Councils Act, 1861 | 376 | 406 | MH-07 |
| 42 | The Indian Councils Act, 1892 | 378 | 408 | MH-07 |
| 42 | The Indian Councils Act, 1909 | 381 | 411 | MH-07 |
| 43 | The Government of India Act, 1919 (Montagu-Chelmsford) | 389 | 419 | MH-12 |
| 44 | The Simon Commission, 1927-30 | 401 | 431 | MH-13 |
| 44 | The Nehru Report, 1928 | 401 | 431 | MH-13 |
| 44 | The Round Table Conferences, 1930-32 | 402 | 432 | MH-13 |
| 44 | Provisions of the Government of India Act, 1935 | 403 | 433 | MH-14 |
| 45 | The 'August Offer', 1940 | 413 | 443 | MH-16 |
| 45 | The Cripps Mission, 1942 | 414 | 444 | MH-16 |
| 45 | The Quit India Resolution and the August Revolt, 1942 | 416 | 446 | MH-16 |
| 45 | The Wavell Plan, 1945 | 418 | 448 | MH-18 |
| 45 | The Cabinet Mission Plan, 1946 | 420 | 450 | MH-18 |
| 45 | Attlee's Announcement and the Mountbatten Plan, 1947 | 424 | 454 | MH-18 |
| 45 | The Indian Independence Act, 1947 | 425 | 455 | MH-18 |
| 46 | The Communal Triangle | 427 | 457 | MH-18 |

## Appendices and notes

- Appendices occupy physical pp. 525-610, printed pp. 495-580. Appendix I starts at physical 525 (printed 495). Appendix XI, Subhas Chandra Bose and the I.N.A., is physical 560-564, printed 530-534.
- Physical pp. 611-616 are unnumbered NOTES leaves.
- The Contents (physical pp. 7-23), List of Maps (physical pp. 25-26) and the overview chapter (physical pp. 27-30, printed xxvii-xxix) form the front matter.

## Alignment to MH-01 to MH-20

| MH | Grover chapter sequence indexes | coverage note |
| --- | --- | --- |
| MH-01 | 1, 5, 7 | Overview chapter (approach and historiography; its conquest narrative is also used by MH-03 and MH-04), Anglo-French Carnatic rivalry, Dupleix. |
| MH-02 | 2, 3, 4 | Whole chapters: Mughal decline, eighteenth-century economy and new states, Peshwa administration. |
| MH-03 | 6, 8, 12, 13, 14 | Whole chapters: Bengal ascendancy, Clive, Mysore, Maratha struggle, Hastings paramountcy (shared with MH-04). |
| MH-04 | 9, 10, 11, 13, 15, 16, 17, 18, 19, 20, 21, 41, 47, 49 | Whole chapters: Company state-building, land revenue, annexations, administrative and economic transformation; also Constitution under the Company (ch. 41) and the colonial economy (ch. 47). |
| MH-05 | 22 | Whole chapter: pre-1857 tribal and civil rebellions (chapter is short, 4 physical pages). |
| MH-06 | 23 | Whole chapter: the Revolt of 1857. |
| MH-07 | 21, 24, 25, 26, 27, 28, 29, 39, 40, 42 | Whole chapters: Crown administration, Lytton and Ripon, Curzon, Afghan frontier, Indian States, famine policy, local self-government, representative government 1861-1909. |
| MH-08 | 32, 33, 51 | Whole chapters: cultural awakening and socio-religious reform, lower-caste movements; also literary and artistic movements (ch. 51). |
| MH-09 | 34, 35, 47, 49 | Whole chapters: national movement origins and Moderates, leaders, colonial economy; chapter 34 continues into later phases. |
| MH-10 | 34, 35 | Chapter 34 second phase and the leaders chapter; Swadeshi and Extremism are inside chapter 34, not a separate chapter. |
| MH-11 | 34 | Chapter 34 third phase; Home Rule and revolutionary strands are inside chapter 34. |
| MH-12 | 34, 43 | Chapter 34 (Gandhian era opening) and the Government of India Act 1919 chapter. |
| MH-13 | 34, 44 | Chapter 34 (later Gandhian phase through Civil Disobedience) and chapter 44 opening; Simon, Nehru Report and Round Tables are inside chapters 34 and 44. |
| MH-14 | 34, 44 | Chapter 44 whole: Government of India Act 1935 and provincial autonomy. |
| MH-15 | 36, 37, 38 | Whole chapters: Left movements, trade unions, peasant and agrarian movements; revolutionary terrorism sits inside chapter 34. |
| MH-16 | 45 | Chapter 45 first half: August Offer, Cripps, Quit India. |
| MH-17 | none | No body chapter; only Appendix XI (Subhas Chandra Bose and the I.N.A., physical pp. 560-564, printed 530-534) and Appendix XII chronology entries. |
| MH-18 | 29, 45, 46, 48, 50 | Chapter 45 second half (Wavell, Cabinet Mission, Mountbatten), chapter 46 partition, chapter 48 republic constitution, chapter 50 Nehruvian era, and chapter 29 princely states. |
| MH-19 | 30, 31, 51 | Whole chapters: education, press, and literary/artistic movements. |
| MH-20 | none | Not covered. Grover has no Madhya Pradesh-specific chapter or Gwalior, Indore, Bhopal or Rewa narrative; only the national tribal frame (ch. 22, ch. 38) touches the subject. |

## Coverage gaps and limits

- MH-20 Madhya Pradesh chronicle is not covered by this book at all; no page range can be cited.
- MH-17 INA is appendix-only (Appendix XI).
- Grover is chronological-thematic, not section-matched to MH-01..MH-20: chapters 34, 41, 42, 44 and 45 each straddle several MH chapters, so topic anchors are supplied for those.
- Several chapters end with Select Opinions that belong to the same chapter range; no separate page split was attempted.
- OCR errors remain in names, diacritics and Devanagari; chapter titles here are normalised from OCR and cross-checked against the printed Contents.
- The running header often merges with body text. Folios were matched to a monotone page sequence anchored on pages whose header begins with the folio: 495 of the 580 body leaves (physical pp. 31-610) carry a sequence-matched folio. The other 85 are 51 chapter opening leaves, blank or plate leaves, and leaves whose folio was not machine-readable; these are placed by the adjacent-leaf rule and flagged in printed_start_basis.
- Printed chapter numbers are recorded only where visible on the opening page; blank means not visible, not absent from the book.
- This map supports discovery and page location. It does not verify the factual accuracy of Grover text and does not replace reading the cited pages.

## Verification performed

- 616 of 616 physical pages recognised and labelled; watermark stripped before parsing.
- 51 chapter opening leaves identified from heading text plus the folio gap (previous leaf N, next leaf N+2) and checked against the Contents.
- Every chapter start in the table above matches the start page printed in the book Contents, except the roman-numbered overview chapter, which the Contents also lists as xxvii.
- Dash scan of this file and the JSON: zero U+2013 and zero U+2014 characters.
- Limit: this is a page map, not a content review. OCR errors in names and titles remain possible; verify wording against the cited leaf before quoting.
