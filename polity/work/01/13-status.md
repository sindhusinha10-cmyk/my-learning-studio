# Where the course stands

*24 October 2026. Written after the chapter one rebuild, so that the next session starts from
the truth rather than from a memory of it.*

## Chapter one, complete

| | 1A, Company rule | 1B, Crown rule |
|---|---|---|
| Words | 16,093 | 26,913 |
| Sections | 10 (1.0 to 1.6, 1.7 to 1.9) | 22 (1.9B to 1.30) |
| Instruments | 8 (1773 to 1853) | 7 (1858 to 1947), plus the three missions |
| Cards | 7, one per Act, 1786 inside the 1793 card | 7, one per Act |
| Category ledgers | six categories, sub-categories, dates, statuses, verdicts | six categories, 1.18B, with a revision set |
| Facts marked | 56 | 76 |
| Em dashes in prose | 0 | 0 |

Both halves open with a map: the ladder with a test at each rung, the line of instruments with
one line each, and the numbers worth carrying. 1A carries twelve; 1B carries eight more.

The apparatus that closes the chapter: the exam hall at 1.28 with forty prelims items, nine of
them previous year questions reprinted from Ghatna Chakra with their examination and year; a key
that names the section for every answer; twelve mains questions; two written skeletons. The
memory hall at 1.29 with fifteen verdict sentences, fifteen dates and the sub-dates worth a
mark, and a four pass schedule. The coverage ledger at 1.30.

## Figures

Sixteen diagrams and eleven plates across the two halves. Four were built this week, all
generated from data and checked by `figcheck` before they were placed:

1. **`ch01-rungmap`**, the eight rung staircase with the crisis written on each riser.
2. **`ch01-pillarheat`**, six categories against fifteen instruments, with empty cells for
   instruments that left a category alone.
3. **`ch01-legisize`**, the size of the central chamber against the elected share, 1773 to 1919.
4. **`ch01-crowntrack`**, which category reached its 1950 state in which year.

Two source tables were deliberately not charted. The 1935 Act fixes 635 seats across two
chambers and 1,585 across eleven provinces, and both figures are asserted by the standard
books but were not found in a primary text this session, so they are printed in prose with a
mark and kept out of the figures.

## The shelf

38 files, 27 with a usable text layer. Laxmikanth 8e, Disha, PW Udaan and Ghatna Chakra each
name all 28 course topics; Subramanian 27; Sampoorna, Ufaber, PW Mindmap, CivilsDaily and the
OnlyIAS judgements book between 21 and 28. Seven files cannot be read by machine: the two D D
Basu scans, Vision Governance 2021, the handwritten notes, Khan Sir, Raj Holkar, and the
encrypted Vision Parts 1 to 4. The index is `polity/work/SHELF-INDEX.md`.

## Open rows

`polity/work/01/11-verification-queue.md` holds fourteen questions that could not be settled
from the shelf, among them the dead at Charan Paduka, the Bombay and Sind reserved seats, the
date of the Simon report, and the authority cited by the Nagpur Letters Patent. Each is printed
in the chapter with the defensible figure and the discrepancy stated, never resolved by guess.

## What remains

1. **Chapters 2 to 29 are planned, not written.** The shelf and the index are ready for them.
2. **The 1935 seat totals** need a primary source before they enter a figure.
3. **Seven shelf files** need OCR before any claim can be made about them.
4. **The demand ledger from 1892** is written in the chapter but has not been extended to the
   Crown phase as a table of its own.
5. **Hindi glosses** are present on key terms and not on the cards.

## Turn 26 : audit and plates

- `14-book-audit.md` : 25 readable books, 1,310 passages naming an instrument, 1,085 carried (83%).
- `15-coverage-and-visuals.md` : the report: gaps closed, the visual form per category and fact
  type, and the four layer recipe for image plus text.
- Chapter 1 gained: 1608 arrival (§1.1), President and Deputy President of the central chamber
  (§4.4a), Ripon 1882 with the Royal Commission on Decentralisation and the 1919 transferred
  subject (§5.6a), the Criminal Tribes Act 1871 to denotification 1952 (1B, before the current
  affairs windows), and a new section **1.12B**, the pressure from below, 1805 to 1936.
- Seven new figures: `ch01-1857`, `ch01-congress`, `ch01-rowlatt`, `ch01-quit`, `ch01-peasant`
  (plates), `ch01-movement` (timeline), `ch01_lifespan` (bar chart). 185 diagrams, 34 pages.
- `figkit.cascade` is the plate base; plates are marked `data-kind="plate"` and held to a
  sixty text node ceiling, diagrams to twenty two.

## Turn 27 : the open rows closed

- **OCR.** `tools/ocr_shelf.py` reads the scanned books through `rapidocr-onnxruntime` and
  `pymupdf`, caching text in `polity/work/01/ocr/`. Basu (22 pages of Chapter 1) and the Vision
  Governance compendium (5 pages) came out readable; J N Pandey, Khan Sir, Raj Holkar and the
  handwritten set are Devanagari page images and produce noise with an English model.
- **Encrypted.** Vision Polity Parts 1 to 4 need a user password and cannot be opened by any
  parser. Recorded as unreadable, not as unaudited.
- **Audit now 28 rows, 1,327 passages, 1,125 carried (85%)**, with OCR files read beside the
  PDFs and names matched with spaces removed.
- **1,585 resolved** from Hansard, 7 April 1936 (1,585 seats, 1,275 constituencies). The wrong
  "635 seats in 1935" line in §1.30 is corrected to a Federal Assembly of 375 and 1,585
  provincial seats.
- **New §1.18C**, the Crown phase demand ledger: eleven demands, accepted or diluted or rejected.
- **Hindi gloss line on all fourteen cards** (`tools/gloss_cards.py`, `p.hi` in both style sheets).
- **Added:** the offer of October 1943 in the missions table; the fact that the central half of
  the 1935 Act never operated and the 1919 Executive Council advised the Governor-General until
  the appointed day of 15 August 1947.
- Chapter 1 is complete against every readable source. Chapters 2 to 29 remain.
