# Lane 4 Step 1 - Independent Recheck (HAIKU second pass)

Scope: independent re-measurement of six units claimed in `work/factory/evidence/lane4/LANE4-STEP1-LOCATORS.json` (fields tested: `opening_pdf_sheet`, `printed_start_mapped`, `sheet_printed_map`).

Nature of this check: AI second-pass text-layer recheck using pypdf 6.15.0 on the PDFs under `history/resource/modern/`. It is not a human or scholarly review. It establishes locator arithmetic only, not factual accuracy of any heading, term, or historical claim.

Worktree: `arena/squad-5-4-modern-history`. No file under `data/` was edited; no commit, push, or branch change.

## Method

- Opening sheet: extracted text, checked the chapter/lesson number and title appear on it.
- Printed page read off the sheet:
  - Spectrum 2017: header line near top of sheet (3-digit page number adjacent to the header).
  - Banerjee-Dube: OceanSansStd-Book page-number run (expected printed = sheet - 16).
  - Tamil Nadu Class 12: two-up pair; both members checked.
  - Udaan 2021: ArialMT footer number (expected printed = sheet - 4).
- A null printed value in the evidence is not counted as a mismatch.

## Per-unit results

| Book / unit | Opening sheet check | Sampled sheets | Expected (evidence) | Observed (sheet) | Exact | Mismatch |
|---|---|---|---|---|---|---|
| spectrum_2017 unit 18 | 423: "18", "Simon Commission and the Nehru Report" present; printed 398 | 423, 426, 429, 432 | 398, 401, 404, 407 | 398, 401, 404, 407 | 4 | 0 |
| spectrum_2017 unit 23 | 525: "23", "Quit India Movement" present; printed 501 | 525, 532, 536, 541 | 501, 508, 512, 517 | 501, 508, 512, 517 | 4 | 0 |
| spectrum_2017 unit 31 | 667: "31", "Peasant Movements 1857-1947" present; printed 644 | 667, 672, 675, 679 | 644, 649, 652, 656 | 644, 649, 652, 656 | 4 | 0 |
| banerjee_dube unit 10 | 402: "10", "The Tumultuous Forties" present; no page-number run on sheet (printed null in evidence) | 404, 421, 436, 451 | 388, 405, 420, 435 | 388, 405, 420, 435 | 4 | 0 |
| tn_class12 lesson 19 | 109: "LESSON 19", "CONSTITUTIONAL DEVELOPMENT (1858 - 1947)" present; pair 195/194 | 109, 110, 112, 114 (both members each) | [195,194], [197,196], [201,200], [205,204] | [195,194], [197,196], [201,200], [205,204] | 4 sheets (8 values) | 0 |
| udaan_2021 unit 17 | 74: "17. The Movement of the Working Class" present; footer 70 | 74, 75 (only 2 sheets in span) | 70, 71 | 70, 71 | 2 | 0 |

Sheet-level totals: 22 sampled sheets, 22 exact, 0 mismatch. (Tamil Nadu: 8 printed values, all exact.)

Notes on the sampling:
- Udaan unit 17 `sheet_span_used` is [74, 75], only two sheets, so four samples were not possible; both sheets were checked.
- Banerjee-Dube sheets 402 and 403 are null in the evidence; the sample started at 404 to test the printed run.

## Qualifications

1. `printed_start_mapped` for banerjee_dube unit 10 (value 386) is not read off its opening sheet. Sheet 402 is a chapter opener with no OceanSansStd-Book page-number run; the evidence records it as null. Sheet 401 reads 385, so 386 follows by sequence and the stated +16 offset, but it is not an observed value on the opener. This is the single unverified field.
2. Tamil Nadu lesson 19 `printed_start_mapped` = 194 is the lower member of the opening pair [195, 194]; the check is consistent with the map, but the pair layout was taken as-is.
3. Spectrum header text is read from the text layer; the evidence's own method note says headings are text-layer observations, not verified facts.
4. A minor typo in the evidence title for banerjee_dube unit 10 ("Tumultous"); the source sheet reads "Tumultuous". Not a locator issue.

## Verdict

PARTIAL - all 22 sampled sheets and 5 of 6 opening printed values match exactly with 0 mismatches; banerjee_dube unit 10 printed_start_mapped (386) is not read off its opening sheet (null there) and rests on the constant +16 offset.

This is locator arithmetic only. It does not verify any factual claim about the modern history content.
