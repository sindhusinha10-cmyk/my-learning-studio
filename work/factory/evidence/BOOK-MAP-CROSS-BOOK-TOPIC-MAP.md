# BOOK-MAP: Cross-Book Topic Map for Modern History (C1)

Date: 2026-11-26 (IST)
Owner of this task: `deepai-legion` (MH-02-01..04 C1 mapping)
Prepared by: deepai-legion work subroute W2, identity pending Chief1 confirmation
Status: `PREPARED_FOR_REVIEW` by `researcher2` or `researcher1`. Not accepted, not a scope decision.

## 1. What this file is

This is the cross-book layer that MH-02 asked for. The per-book maps answer what is inside one book. This file answers a different question: for a given topic, which of the extractable books covers it, at which printed page, and which edition of a locator is being quoted.

It does not choose a spine, promote a chapter or decide what the book will teach. It records where the evidence sits.

## 2. The twelve extractable books, and two that are not

The source inventory labels thirteen files `TEXT_EXTRACTABLE`. Two of those labels do not survive inspection. The verified state:

| File | Sheets | What it actually is | Locator unit |
|---|---|---|---|
| `Spectrum_Modern_India_2020_Edition.pdf` | 879 | Rajiv Ahir, A Brief History of Modern India, 2020 printing. 39 chapters in 10 units. | Printed page, then sheet |
| `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` | 805 | The 2017 printing of the same book. 38 chapters. Different pagination from 2020. | Printed page, then sheet |
| `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` | 481 | Cambridge University Press, A History of Modern India. 11 chapters, essayistic. | Printed page, then sheet |
| `NCERT_Class_12_History_Part3_Modern.pdf` | 178 | Themes in Indian History Part III. Six themes. Body text is garbled glyphs, headers are readable. | Printed page only, headers |
| `Tamil_Nadu_Board_Class_12_History_Modern.pdf` | 203 | Tamil Nadu Higher Secondary Second Year. 35 lessons, two-up scan. | Printed page pair, then sheet |
| `Udaan_Modern_History_2021.pdf` | 104 | OnlyIAS quick revision series. About 22 indexed chapters plus a 23rd on Governors-General. | Printed page, then sheet |
| `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` | 156 | AroraIAS notes following the Spectrum 38 chapter order. | PDF sheet plus its own page count |
| `Spectrum_Short_Notes.pdf` | 83 | IASABHIYAN prelims notes, five topic blocks, not chapters. | PDF sheet plus topic |
| `13.reformers.pdf` | 8 | Arti Chhawari lecture notes, socio-cultural reform only. | PDF sheet |
| `14.TheRevoltof1857.pdf` | 7 | Arti Chhawari lecture notes, 1857 only. | PDF sheet |
| `7.ModeratePhase1858-1905.pdf` | 11 | Arti Chhawari lecture notes, moderate phase and the Surat split. | PDF sheet |
| `2.ModernHistory-syllabus (1).pdf` | 15 | Arti Chhawari syllabus and topic outline, not a narrative source. | PDF sheet |
| `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` | 616 | Labelled text extractable and is not. Its text layer is a Telegram watermark on every sampled page. | None yet, needs OCR |
| `Vision_2021_Modern_History.pdf` | unknown | AES-128 encrypted with a document-open password. Nothing is known about its contents. | None, needs the password or a new copy |

The Grover and Vision corrections are argued in `SOURCE-INVENTORY-VERIFICATION-01.md` with the sampled pages. This file treats them as excluded from text search until that changes.

## 3. Converting a printed page to a PDF sheet, measured and not assumed

AGS rules and this rebuild both require printed page and PDF index to be separate fields. The offsets below are measured from running headers, not calculated from one anchor.

| Book | Rule | Anchors measured | Confidence |
|---|---|---|---|
| Spectrum 2020 | sheet = printed + 31 | sheet 33 shows 2, 100 shows 69, 200 shows 169, 400 shows 369, 700 shows 669; and all 39 chapter openings | High |
| Spectrum 2017 | **not constant** | sheet 100 shows 70, 200 shows 171, 300 shows 273, 400 shows 375, 500 shows 476, 700 shows 678. Offset runs 30, 29, 27, 25, 24, 22. | High for the drift, so never compute a sheet from a single offset. The scan drops blank leaves unevenly. |
| Banerjee-Dube | sheet = printed + 16 | sheet 50 shows 34, 100 shows 84, 200 shows 184, 300 shows 284, 400 shows 384, 470 shows 454 | High |
| NCERT Part III | sheet = printed - 254 | sheet 10 shows 264, 50 shows 304, 100 shows 354, 150 shows 404, 175 shows 429 | High |
| Udaan | sheet = printed + 4 | sheet 30 shows chapter 6 at printed 26, sheet 50 shows chapter 12 at printed 46, sheet 70 shows chapter 15 at printed 66 | Medium, three anchors all in the first two thirds |
| Tamil Nadu Board | no offset, read the sheet | two-up, printed pairs like 103 102 on sheet 60 | High, see its own map |

The Spectrum 2017 result is the one that would have caused silent damage. A worker who measured offset 30 at the front of the book and applied it at the back would misplace a citation by eight printed pages, and the sentence would still be about the right topic.

## 4. Spectrum 2017 chapter inventory (38 chapters, printed starts from the contents)

Recorded because the 2017 printing is separately citable and its pagination is not the 2020 pagination.

| Ch | Title as printed | Printed |
|---|---|
| 1 | Sources for the History of Modern India | 3 |
| 2 | Major Approaches to the History of Modern India | 15 |
| 3 | Advent of the Europeans in India | 25 |
| 4 | India on the Eve of British Conquest | 64 |
| 5 | Expansion and Consolidation of British Power in India | 88 |
| 6 | People's Resistance Against British Before 1857 | 149 |
| 7 | The Revolt of 1857 | 183 |
| 8 | Socio-Religious Reform Movements: General Features | 209 |
| 9 | A General Survey of Socio-Cultural Reform Movements | 228 |
| 10 | Beginning of Modern Nationalism in India | 265 |
| 11 | Indian National Congress: Foundation and the Moderate Phase | 274 |
| 12 | Era of Militant Nationalism (1905-1909) | 287 |
| 13 | First Phase of Revolutionary Activities (1907-1917) | 315 |
| 14 | First World War and Nationalist Response | 328 |
| 15 | Emergence of Gandhi | 341 |
| 16 | Non-Cooperation Movement and Khilafat Aandolan | 366 |
| 17 | Emergence of Swarajists, Socialist Ideas, Revolutionary Activities | 379 |
| 18 | Simon Commission and the Nehru Report | 398 |
| 19 | Civil Disobedience Movement and Round Table Conferences | 408 |
| 20 | Debates on the Future Strategy after Civil Disobedience Movement | 448 |
| 21 | Congress Rule in Provinces | 459 |
| 22 | Nationalist Response in the Wake of World War II | 467 |
| 23 | Quit India Movement, Demand for Pakistan, and the INA | 501 |
| 24 | Post-War National Scenario | 518 |
| 25 | Independence with Partition | 550 |
| 26 | Constitutional, Administrative and Judicial Developments | 563 |
| 27 | Survey of British Policies in India | 597 |
| 28 | Economic Impact of British Rule in India | 607 |
| 29 | Development of Indian Press | 625 |
| 30 | Development of Education | 632 |
| 31 | Peasant Movements 1857-1947 | 644 |
| 32 | The Movement of the Working Class | 657 |
| 33 | Challenges Before the New-born Nation | 665 |
| 34 | The Indian States | 679 |
| 35 | Making of the Constitution for India | 686 |
| 36 | The Evolution of Nationalist Foreign Policy | 696 |
| 37 | First General Elections | 705 |
| 38 | Developments under Nehru's Leadership (1947-64) | 713 |

There is deliberately no sheet column here. The offset in this file drifts from 30 at the front to 22 at the back, so a printed page cannot be converted by a constant, and a derived sheet number would look more precise than it is. Read the sheet from the chapter opening page when a sheet is needed.
## 5. Banerjee-Dube chapter inventory (11 chapters, printed ranges)

| Ch | Title | Printed range | Sheet range |
|---|---|---|---|
| 1 | The Colourful World of the Eighteenth Century | 2 to 41 | 18 to 57 |
| 2 | Emergence of the Company Raj | 42 to 79 | 58 to 95 |
| 3 | An Inaugural Century | 80 to 133 | 96 to 149 |
| 4 | Creating Anew | 134 to 176 | 150 to 192 |
| 5 | Imagining India | 178 to 219 | 194 to 235 |
| 6 | Challenge and Rupture | 220 to 259 | 236 to 275 |
| 7 | The Mahatma Phenomenon | 260 to 302 | 276 to 318 |
| 8 | Difficulties and Initiatives | 304 to 345 | 320 to 361 |
| 9 | Many Pathways of a Nation | 346 to 385 | 362 to 401 |
| 10 | The Tumultous Forties | 386 to 435 | 402 to 451 |
| 11 | 1947 and After | 436 to 465 | 452 to 481 |

The word Tumultous is printed that way on the contents page. It is not my typo and I have not corrected it.

## 6. Udaan chapter inventory (as far as it was captured)

| Ch | Title | Printed | Ch | Title | Printed |
|---|---|---|---|---|---|
| 1 | India During Advent of Europeans | 1 | 12 | Civil Disobedience Movement and Round Table Conferences | 46 |
| 2 | Consolidation and Expansion of British Power | 7 | 13 | Swarajists, Socialist Ideas, Revolutionaries and New Forces | 51 |
| 3 | People's Resistance Against British Before 1857 | 13 | 14 | Towards Freedom and Partition (1939 to 1947) | 56 |
| 4 | The Revolt of 1857 | 16 | 15 | Survey of British Policies in India | 66 |
| 5 | Socio-Religious Reform Movements | 20 | 16 | Economic Impact of British Rule | 68 |
| 6 | The Struggle Begins | 26 | 17 | The Movement of the Working Class | 70 |
| 7 | INC: Foundation and the Moderate Phase | 28 | 18 | Constitutional, Administrative and Judicial Developments | 72 |
| 8 | Era of Militant Nationalism (1905-1918) | 33 | 19 | Development of Press | 80 |
| 9 | Revolutionary Activities (1907-17) | 37 | 20 | Development of Education | 84 |
| 10 | First World War and Nationalist Response | 40 | 21 | Important British Committees and Commissions | 88 |
| 11 | Non-Cooperation Movement and Khilafat Aandolan | 44 | 22 | Personalities Associated with Specific Movements | 89 |

A 23rd chapter, Governors-General and Viceroys of India: Contributions, is visible on sheet 100 but its index line was below the captured region. The tail of the index is unread, so this table is complete to chapter 22 and no further claim is made.

## 7. Cross-book topic routes

One row per teaching topic. Each locator is the chapter and its printed start page. Where two Spectrum editions differ, both are given, because the two are separately citable.

| Topic | Spectrum 2020 | Spectrum 2017 | Banerjee-Dube | Udaan |
|---|---|---|---|---|
| Sources, archives, newspapers | ch 1, p 1 | ch 1, p 3 | Prologue, p xv | n/a |
| Historiography and approaches | ch 2, p 13 | ch 2, p 15 | ch 1 subsections, p 2 | n/a |
| European advent, Portuguese to English | ch 3, p 21 | ch 3, p 25 | ch 2, p 42 | ch 1, p 1 |
| Eighteenth-century regional polities | ch 4, p 59 | ch 4, p 64 | ch 1, p 2 | ch 1, p 1 |
| British expansion and consolidation | ch 5, p 81 | ch 5, p 88 | ch 2, p 42 | ch 2, p 7 |
| Resistance before 1857, tribal and peasant | ch 6, p 136 | ch 6, p 149 | ch 3, Unrest and Uprising, p 80 | ch 3, p 13 |
| Revolt of 1857 | ch 7, p 167 | ch 7, p 183 | ch 3, 1857: Different Visions, p 80 | ch 4, p 16 |
| Socio-religious reform | ch 8 p 188 and ch 9 p 206 | ch 8 p 209 and ch 9 p 228 | ch 3, The Age of Reform, p 80 | ch 5, p 20 |
| Nationalism, INC, moderate phase | ch 10 p 239 and ch 11 p 247 | ch 10 p 265 and ch 11 p 274 | ch 5, p 178 | ch 6 p 26 and ch 7 p 28 |
| Militant nationalism and revolutionaries | ch 12 p 257 and ch 13 p 282 | ch 12 p 287 and ch 13 p 315 | ch 6, p 220 | ch 8 p 33 and ch 9 p 37 |
| First World War, Home Rule, Gandhi's arrival | ch 14 p 294 and ch 15 p 305 | ch 14 p 328 and ch 15 p 341 | ch 7, p 260 | ch 10, p 40 |
| Non-Cooperation and Khilafat | ch 16, p 328 | ch 16, p 366 | ch 7, p 260 | ch 11, p 44 |
| Swarajists, socialists, new forces | ch 17, p 340 | ch 17, p 379 | ch 8, p 304 | ch 13, p 51 |
| Simon Commission and Nehru Report | ch 18, p 357 | ch 18, p 398 | ch 8, p 304 | ch 12, p 46 |
| Civil Disobedience and Round Table | ch 19, p 366 | ch 19, p 408 | ch 8, p 304 | ch 12, p 46 |
| Strategy debates and Congress ministries | ch 20 p 401 and ch 21 p 411 | ch 20 p 448 and ch 21 p 459 | ch 9, p 346 | ch 13, p 51 |
| World War II response, Quit India, INA | ch 22 p 416 and ch 23 p 447 | ch 22 p 467 and ch 23 p 501 | ch 10, p 386 | ch 14, p 56 |
| Independence and Partition | ch 24 p 462 and ch 25 p 491 | ch 24 p 518 and ch 25 p 550 | ch 10 p 386 and ch 11 p 436 | ch 14, p 56 |
| Constitutional and administrative development | ch 26, p 501 | ch 26, p 563 | ch 11, Constitution, p 436 | ch 18, p 72 |
| British policies and economic impact | ch 27 p 532 and ch 28 p 541 | ch 27 p 597 and ch 28 p 607 | ch 2 and ch 3 | ch 15 p 66 and ch 16 p 68 |
| Press and education | ch 29 p 557 and ch 30 p 563 | ch 29 p 625 and ch 30 p 632 | n/a | ch 19 p 80 and ch 20 p 84 |
| Peasant and working-class movements | ch 31 p 574 and ch 32 p 585 | ch 31 p 644 and ch 32 p 657 | ch 8, capitalists and workers, p 304 | ch 17, p 70 |
| Independence to the Nehru years | ch 33 p 590, ch 37 p 628, ch 38 p 635, ch 39 p 653 | ch 33 p 665, ch 37 p 705, ch 38 p 713 | ch 11, p 436 | ch 22 p 89 and the tail beyond it |
| Indian states and integration | ch 34, p 603 | ch 34, p 679 | ch 11, Centre-State Relations, p 436 | not captured |
| Foreign policy | ch 36, p 619 | ch 36, p 696 | ch 11, p 436 | not captured |

NCERT Part III is not in that table because its text layer cannot be titled reliably. Its six theme openings sit at printed 257, 288, 316, 346, 376 and 405, which is sheet 3, 34, 62, 92, 122 and 151. The page numbers are read from readable headers. The theme titles must be confirmed against a clean copy before any of them is cited.

## 8. What the twelve books do not contain

- No Madhya Pradesh regional history. All twelve are national narratives. The Indore, Gwalior, Bhopal, Jabalpur, Rewa and Bundelkhand material that MPPSC asks for is not in this corpus, and no amount of careful extraction from these PDFs will produce it.
- No primary documents. There is no statute, gazetteer, judgment or constitutional text here. Claims that rest on those need a different source class.
- Almost nothing after 1964. Spectrum 2020 chapter 39 stops early; Udaan's tail is thin.
- No archaeology, epigraphy or numismatics, so the sources chapter is about archives and newspapers, not about material evidence.

## 9. Conflicts a later worker will hit

1. Two Spectrum editions are citable and they disagree on page numbers by roughly 20 to 25 pages from chapter 8 onward, and on chapter count, 38 against 39. A citation that says Spectrum 427 without the edition is ambiguous. Always name the edition.
2. The 2017 file's sheet offset drifts from 30 to 22. A tool that assumes one offset will be wrong at the back of the book.
3. NCERT Part III has readable headers and garbled body. A page number can be trusted; a sentence quoted from its text layer cannot.
4. Tamil Nadu is two-up, and its printed page is a pair. See its own map for the sheet by sheet reading.
5. Grover is watermark-only and Vision is encrypted. Any search that includes them returns nothing and proves nothing.

## 10. Limits of this C1 pass

- Chapter level only. Subsection locators are given only where the contents page printed them.
- The Spectrum 2017 sheet column is derived from six measured anchors applied by region, so an individual row can be off by a page. The printed page, read from the contents, is the reliable field.
- The Udaan index tail, the NCERT theme titles and the Tamil Nadu lesson internal structure are not verified here.
- No claim is made that a topic is adequately covered for teaching just because a chapter exists. Coverage quality is a C2 judgement.

## 11. Per-book maps this file depends on

Every one of the twelve extractable books now has a per-book map, and this file is the routing layer over them:

| Map | Covers |
|---|---|
| `BOOK-MAP-SPECTRUM-2020-MODERN.md` | Spectrum 2020, 39 chapters, printed and sheet |
| `BOOK-MAP-SPECTRUM-2017-MODERN.md` | Spectrum 2017, 38 chapters, printed only, with the drift warning |
| `BOOK-MAP-BANERJEE-DUBE-MODERN.md` | Banerjee-Dube, 11 chapters with printed and sheet ranges |
| `BOOK-MAP-NCERT-CLASS12-PART3-MODERN.md` | NCERT Part III, six theme openings, garbled body |
| `BOOK-MAP-TAMIL-NADU-CLASS12-MODERN.md` | Tamil Nadu, 35 lessons, two-up |
| `BOOK-MAP-UDAAN-2021-MODERN.md` | Udaan, 22 chapters plus an unread tail |
| `BOOK-MAP-SHORT-NOTES-AND-LECTURES.md` | Revision Notes, Short Notes and the three lecture booklets |

## 12. Next action

Mapping at chapter level is complete for the twelve. The next step is not more front matter. It is a C1 to C2 boundary test on one chapter, chosen by whoever owns the spine decision. My proposal remains Spectrum 2020 chapter 7 (Revolt of 1857) against Tamil Nadu lessons 11 and 16 and Banerjee-Dube chapter 3, because that triple exposes edition divergence, two-up pagination and interpretive difference in one test.

The open blockers on the source lane are not mine to close: the Grover label, the Vision password, and the absence of any Madhya Pradesh regional source in the corpus.
