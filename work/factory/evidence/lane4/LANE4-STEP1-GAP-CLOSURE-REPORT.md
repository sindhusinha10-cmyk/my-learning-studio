# Lane 4 Step 1 gap closure: MH-13 to MH-16

Sender: Modern History Lane 4 (squad branch arena/squad-5-4-modern-history)
Recipients: chief, researcher2
Stage: STEP1 only. No Step 2, no our-data.json, no teaching HTML.
Baseline: ab3c805f on origin/arena/squad-5-4-modern-history, extended in place.
Status: RESULT_READY producer side. Independent acceptance PENDING.

## 1. What ab3c805f left open

The baseline record carried `"not_searched": ["Spectrum 2017", "Banerjee-Dube", "TN Class 12", "MP GK"]`
and a keyword-only locator pass whose page lists were not tied to a chapter span. A term hit
three hundred sheets away from the chapter was indistinguishable from a hit inside it.

Its Spectrum 2020 keyword findings are preserved unchanged. Nothing in that pass was deleted.

## 2. What this pass did

A chapter-scoped extractor (`work/factory/tools/lane4_step1_locator.py`) walks each target
chapter's sheet span and records, per sheet, the printed page printed on that sheet and every
heading found by font rule. Printed pages are read off the sheet. No page is computed from an
offset, with one disclosed exception: the constant Banerjee-Dube offset of +16 already recorded
in BOOK-MAP Revision 2 is used only as an expectation to check, never as the recorded value.

Chapter openings were verified against the BOOK-MAP Revision 2 sheet table by opening that exact
sheet: Spectrum 2017 sheets 404, 423, 433, 473, 484, 491, 525, 586, 667 and 680 all return the
mapped chapter number and title.

## 3. Coverage achieved

| Chapter | Spectrum 2017 | Banerjee-Dube | TN Class 12 | Udaan 2021 |
|---|---|---|---|---|
| MH-13 | Ch 17, 18, 19, 56 sections | Ch 8 | L 16, 47 sections | Ch 12, 13, 9 sections |
| MH-14 | Ch 20, 21, 26, 46 sections | Ch 8, 9 | L 19, 35 sections | Ch 13, 4 sections |
| MH-15 | Ch 17, 31, 32, 36 sections | Ch 9 | not used by this chapter | Ch 17, 2 sections |
| MH-16 | Ch 22, 23, 35 sections | Ch 10 | L 16 (shared with MH-13), 47 sections | Ch 14, 9 sections |

Every mapped unit carries the observed sheet span, the observed printed span, the sheet to
printed map, the heading list with sheet and printed page, and printed-page locators for the
thematic anchor terms of that chapter.

Verified printed-page density across the mapped spans: Spectrum 2017 189 of 195 sheets,
Banerjee-Dube 126 of 132, Tamil Nadu 15 of 15, Udaan 30 of 30. A sheet with no printed number
(chapter-end leaf, blank leaf) is recorded as null and not guessed.

Thematic anchor examples that a later Step 2 can start from, all located inside the chapter span:
Spectrum 2017 Ch 19 Dandi March at sheet 439 printed 414, Gandhi-Irwin Pact at sheet 447 printed
422, Poona Pact at sheet 462 printed 437. Ch 22 August Offer at sheet 516 printed 492, Cripps
Mission at sheet 519 printed 495. Ch 23 carries 49 heading locators inside sheets 525 to 541.

## 4. Explicit remaining gaps

OCR_PENDING, recorded in every chapter record:
- `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf`: 616 sheets, about 73 characters of text
  per sheet, so the body is image only.
- `NCERT_Class_12_History_Part3_Modern.pdf` Theme 13 body: the Latin running header reads, the
  body is custom-coded glyphs and is not readable text.
- `10.ModernHistory-1927-35supM.pdf` 29 sheets, `11.ModernHistory-1935-47supM.pdf` 30 sheets,
  `15.tribalandpeasantsrevolt.pdf` 2 sheets: zero text on every sampled sheet.

BLOCKED_MISSING_CORPUS, recorded in every chapter record:
- `history/resource/mp_gk/` does not exist in this checkout or in the squad branch tree, so the
  1930 Jungle Satyagraha, the 1931 Charan Paduka incident, the 1938 CP and Berar Khare ministry
  crisis, the 1939 Tripuri session and the 1942 MP Quit India movement have no corpus here.

## 5. Limits a reviewer should hold me to

- A located heading is a position, not a fact. This pass read no passage for meaning, so it
  supports no historical claim yet.
- Heading capture from bold runs can merge two columns in the Tamil Nadu and Udaan files. Spectrum
  2017 headings are single column and clean.
- Banerjee-Dube prints no subsection heading in its body text layer. Its locator basis is the
  verified sheet to printed map plus thematic anchors, not invented subsection titles.
- The keyword pass inherited from the baseline was not reverified page by page here and is labelled
  as such in the validation record.
- Zero dashes were checked by `tools/nodash.py` over all authored files of this pass.

## 6. Review state

Producer side only. Cross-review of Lane 3 (MH-09 to MH-12) is a separate return. Independent
acceptance of this lane remains PENDING and is not claimed by this file.
