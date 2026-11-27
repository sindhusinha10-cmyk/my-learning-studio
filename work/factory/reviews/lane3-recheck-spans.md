# Lane 3 source span recheck

Recheck of the four requested locator claims against the named PDFs' pypdf text layer, using 1-based physical PDF sheet numbers. Quoted header lines preserve the visible text-layer wording; line breaks are shown as ` / ` where the PDF extraction split a line.

| Unit and claim | Direct observation | Result |
|---|---|---|
| Spectrum Modern India 2020, chapters 10 and 11: sheet 270 / printed 239; sheet 278 / printed 247; combined sheets 270-287 | Sheet 270: printed `239`, `Chapter 10`, title `Beginning of Modern Nationalism in India`. Sheet 278: printed `247`, `Chapter 11`, title `Indian National Congress: Foundation and the Moderate Phase`. Sheet 287 still contains the chapter 11 summary; sheet 288 opens Chapter 12. | MATCH. Both opening locators and combined physical range 270-287 agree. |
| Spectrum Brief History (2017 printing), chapters 13 and 14: sheet 341 / printed 315; sheet 354 / printed 328 | Sheet 341: `First Phase of Revolutionary Activities (1907-1917) 315`, then `13`, `315`, and the chapter title `First Phase of Revolutionary Activities (1907-1917)`. Sheet 354: `14`, `328`, title `First World War and Nationalist Response`; running header also shows printed `328`. | MATCH. Both sheet, chapter, and printed-page locators agree. |
| Ishita Banerjee-Dube, chapter 6: sheets 236-275, printed pages 220-259, offset +16 | Sheet 236 shows `6`, `Challenge and Rupture`, `Chapter outline`; no printed folio 220 is visible there. Text begins on sheet 237; sheet 238 visibly prints 222. Sheet 275 prints 259 but is in `References`; chapter 7 opens on sheet 276. | MISMATCH as stated. Sheet 236 is the chapter opener, but its printed page 220 is not visible in the text layer. Offset +16 is supported by sheet 238 (physical 238 / printed 222) and sheet 275 (physical 275 / printed 259). The endpoint sheet 275 is a references page, not substantive chapter text. |
| Tamil Nadu Board Class 12, lesson 15: sheet 85 pair includes printed 148; lesson ends by sheet 89 pair printed 156/157 | Sheet 85 pair: printed pages `149 148`; lesson header `LESSON 15 / INDIAN NATIONAL MOVEMENT (1905-1916)`. Sheet 89 pair: printed pages `157 156`; lesson 15 questions continue on this sheet. Sheet 90 pair is `159 158` and begins `LESSON 16 / THE INDIAN NATIONAL MOVEMENT (1917-1947)`. | MATCH. Lesson 15 begins on sheet 85 with the claimed pair member 148, continues through sheet 89 with pair 156/157, and lesson 16 begins on sheet 90 with pair 158/159. The two-up pairs are reported as extracted, not calculated from each other. |

## Exact observed header lines

- Spectrum 2020, sheet 270: `239` / `Chapter 10` / `Beginning of Modern` / `Nationalism in India`
- Spectrum 2020, sheet 278: `247` / `Chapter 11` / `Indian National` / `Congress: Foundation` / `and the Moderate Phase`
- Spectrum 2017, sheet 341: `First Phase of Revolutionary Activities (1907-1917)      315` / `13` / `315` / `First Phase of Revolutionary` / `Activities (1907-1917)`
- Spectrum 2017, sheet 354: `14` / `328` / `First World War and` / `Nationalist Response`
- Banerjee-Dube, sheet 236: `6` / `Challenge and` / `Rupture` / `Chapter outline`; printed folio not visible on this sheet
- Banerjee-Dube, sheet 275: `259` / `Challenge and RuptuRe` / `References`
- Tamil Nadu, sheet 85: pair `149 148` / `LESSON 15` / `INDIAN NATIONAL MOVEMENT (1905-1916)`
- Tamil Nadu, sheet 89: pair `157 156`; Lesson 15 model questions continue
- Tamil Nadu, sheet 90: pair `159 158` / `LESSON 16` / `THE INDIAN NATIONAL MOVEMENT (1917-1947)`

This is an AI text-layer recheck of locator arithmetic only, not a scholarly review of content.
