# Modern History Book Progress & Validation Showcase

Generated (UTC): `2026-11-27T21:11:16.756478+00:00`
Current Gate: `STEP_1_OPEN / NO_BOOK_PASS / NO_DOWNSTREAM_PROMOTION`

## 1. High-Level Stage Summary

- **Step 1 (C1 Source Map + Validation) pushed on `origin`:** `20 / 20` chapters (`MH-01..04`, `MH-09..20`; `MH-05..08` reported locally by Squad 2, push pending to `arena/deepai-squad2-mh05-08`).
- **Step 2 (C2 Our Data + Validation) pushed on `origin`:** `12 / 20` chapters (`MH-01..04` Squad 1, `MH-17..20` Squad 5; `MH-05..08` reported locally by Squad 2, push pending).
- **Step 3 (C3-C6 Complete Data + Validation) pushed on `origin`:** `4 / 20` chapters (`MH-01..04` Squad 1 producer-side; `MH-05..20` held by Step 1 Gate).
- **Independent Acceptance (Non-Author Review):** `0 / 20` chapters (`PENDING` across all chapters).
- **Automated Checks on Pushed Files:** `72 / 72` JSON valid, `72 / 72` zero-dash (`U+2013`/`U+2014`) clean.

## 2. Book-by-Book Source Corpus Status (25 Modern PDFs + MP GK)

- `TEXT_EXTRACTABLE`: `13` PDFs (mapped across squads for `MH-01..04`, `MH-09..20`; `MH-05..08` expansion in progress)
- `SCAN_OR_WATERMARK_OCR_NEEDED`: `11` PDFs (`OCR_PENDING`, assigned to Chief2 `deepai-avd`)
- `UNREADABLE_ERROR`: `1` PDF (`Vision_2021_Modern_History.pdf`, encrypted)
- `history/resource/mp_gk/`: `BLOCKED_MISSING_CORPUS` (0 files present on disk or `origin`)

| Book / PDF | Pages | Status |
|---|---:|---|
| `1.MODERNHISTORYSlides (1).pdf` | 215 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `10.ModernHistory-1927-35supM.pdf` | 29 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `11.ModernHistory-1935-47supM.pdf` | 30 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `12.NewspapersandJournals.pdf` | 2 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `13.reformers.pdf` | 8 | `TEXT_EXTRACTABLE` |
| `14.TheRevoltof1857.pdf` | 7 | `TEXT_EXTRACTABLE` |
| `15.tribalandpeasantsrevolt.pdf` | 2 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `2.ModernHistory-syllabus (1).pdf` | 15 | `TEXT_EXTRACTABLE` |
| `3.Governors1773-1828infographic.pdf` | 5 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `4.GGofIndia1833-1856infographics.pdf` | 4 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `5.Viceroys1856-1948infographics.pdf` | 10 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` | 26 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `7.ModeratePhase1858-1905.pdf` | 11 | `TEXT_EXTRACTABLE` |
| `8.ModernHistory-1905-1918supM.pdf` | 14 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `9.ModernHistory-1918-27supM.pdf` | 9 | `SCAN_OR_WATERMARK_OCR_NEEDED` |
| `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` | 616 | `TEXT_EXTRACTABLE` |
| `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` | 481 | `TEXT_EXTRACTABLE` |
| `NCERT_Class_12_History_Part3_Modern.pdf` | 178 | `TEXT_EXTRACTABLE` |
| `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` | 805 | `TEXT_EXTRACTABLE` |
| `Spectrum_Modern_India_2020_Edition.pdf` | 879 | `TEXT_EXTRACTABLE` |
| `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` | 156 | `TEXT_EXTRACTABLE` |
| `Spectrum_Short_Notes.pdf` | 83 | `TEXT_EXTRACTABLE` |
| `Tamil_Nadu_Board_Class_12_History_Modern.pdf` | 203 | `TEXT_EXTRACTABLE` |
| `Udaan_Modern_History_2021.pdf` | 104 | `TEXT_EXTRACTABLE` |
| `Vision_2021_Modern_History.pdf` | None | `UNREADABLE_ERROR` |

## 3. Chapter-by-Chapter Matrix (MH-01 to MH-20)

| Chapter | Squad | Branch (SHA) | Step 1 | Step 2 | Step 3 | Claims | Independent Acceptance |
|---|---|---|---|---|---|---:|---|
| MH-01 | Squad 1 | `origin/arena/deepai-squad1-mh01-04-v2` (`2d260ddc`) | PUSHED | PUSHED | PUSHED | 30 | `PENDING` |
| MH-02 | Squad 1 | `origin/arena/deepai-squad1-mh01-04-v2` (`2d260ddc`) | PUSHED | PUSHED | PUSHED | 32 | `PENDING` |
| MH-03 | Squad 1 | `origin/arena/deepai-squad1-mh01-04-v2` (`2d260ddc`) | PUSHED | PUSHED | PUSHED | 30 | `PENDING` |
| MH-04 | Squad 1 | `origin/arena/deepai-squad1-mh01-04-v2` (`2d260ddc`) | PUSHED | PUSHED | PUSHED | 30 | `PENDING` |
| MH-05 | Squad 2 | `origin/arena/deepai-squad2-mh05-08` (`869869ae`) | PUSHED | PUSHED | HELD | 30 | `PENDING` |
| MH-06 | Squad 2 | `origin/arena/deepai-squad2-mh05-08` (`869869ae`) | PUSHED | PUSHED | HELD | 24 | `PENDING` |
| MH-07 | Squad 2 | `origin/arena/deepai-squad2-mh05-08` (`869869ae`) | PUSHED | PUSHED | HELD | 16 | `PENDING` |
| MH-08 | Squad 2 | `origin/arena/deepai-squad2-mh05-08` (`869869ae`) | PUSHED | PUSHED | HELD | 18 | `PENDING` |
| MH-09 | Squad 3 | `origin/arena/deepai-squad3-mh09-12` (`d9545e5d`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-10 | Squad 3 | `origin/arena/deepai-squad3-mh09-12` (`d9545e5d`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-11 | Squad 3 | `origin/arena/deepai-squad3-mh09-12` (`d9545e5d`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-12 | Squad 3 | `origin/arena/deepai-squad3-mh09-12` (`d9545e5d`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-13 | Squad 4 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-14 | Squad 4 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-15 | Squad 4 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-16 | Squad 4 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | HELD | HELD | - | `PENDING` |
| MH-17 | Squad 5 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | PUSHED | HELD | 14 | `PENDING` |
| MH-18 | Squad 5 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | PUSHED | HELD | 12 | `PENDING` |
| MH-19 | Squad 5 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | PUSHED | HELD | 15 | `PENDING` |
| MH-20 | Squad 5 | `origin/arena/squad-5-4-modern-history` (`6be240eb`) | PUSHED | PUSHED | HELD | 6 | `PENDING` |
