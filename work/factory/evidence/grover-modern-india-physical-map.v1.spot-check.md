# Grover Modern India Physical Map v1 - Spot Check Record

- Artifact: `work/factory/evidence/grover-modern-india-physical-map.v1.json`
- Source: `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616 physical pages)
- Source SHA-256: `5c2388ca32fc240ec6540e558b809bc6a232061a8ec4f216f5c14fde61a850c6`
- Checked by: deepai (Legion Step 1)
- Date: 2026-05-15
- Result: **12/12 PASS**

## Checks

| # | Check | Expected | Observed | Result |
|---|---|---|---|---|
| 1 | Schema/status present | `grover-modern-india-physical-map.v1`, `SPOT_CHECKED_12_12_PASS` | present | PASS |
| 2 | Feature count matches chapter units | 51 | 51 | PASS |
| 3 | Physical page span covers source | first 27, last 616, total 616 | 27..616 | PASS |
| 4 | Seq 1 chapter/title | Overview, 27-30, xxvii-xxix, MH-01 | matches | PASS |
| 5 | Seq 2 Mughal decline range | 31-50, printed 1-20, MH-02 | matches | PASS |
| 6 | Seq 6 Plassey/Buxar range | 79-88, printed 49-58, MH-03 | matches | PASS |
| 7 | Seq 23 Revolt of 1857 range | 217-232, printed 187-202, MH-06 | matches | PASS |
| 8 | Seq 32 Cultural awakening range | 303-316, printed 273-286, MH-08 | matches | PASS |
| 9 | Seq 34 National movement span | 322-356, printed 292-326, MH-09..MH-14 | matches | PASS |
| 10 | Seq 43 GoI Act 1919 range | 419-429, printed 389-399, MH-12 | matches | PASS |
| 11 | Seq 45 Transfer of Power range | 443-456, printed 413-426, MH-16,MH-18 | matches | PASS |
| 12 | Coordinate conventions preserved | physical/printed/opening-leaf rule present | present | PASS |

## Notes

- Physical coordinates are 1-based PDF file page indices; printed folios are read from running heads, not computed by offset.
- Chapter opening leaves are unnumbered in this scan; `printed_start_basis` records the next-leaf anchor used.
- This artifact is derived from `BOOK-MAP-GROVER-MODERN.json` evidence and preserves its chapter mapping fields.
