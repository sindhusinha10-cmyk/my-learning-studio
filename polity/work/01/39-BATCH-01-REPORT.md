# Batch 01, steps 1 to 8, measured

One sheet. Every count was taken by running the instrument named in the Command column on the tree that commit produced, never by hand. Flags are the clarity scan's, read off the served chapter-01 pages, in the order LONG · SENT45 · CELLPROSE · NOBODY · METAPHOR · DEBRIS. Base is `151abef`, the tree Batch 01 started from; the last row is the current head `6cbb222`.

| # | Step | Command | Flags before → after | Rails (items, over 20 words) | What happened, and what failed |
|---|---|---|---|---|---|
| 0 | base | `python3 polity/audit/prototypes/clarity_scan.py /tmp/st-151abef` | 211: 68 · 44 · 126 · 0 · 5 · 1 | 0 | The spec's 44 SENT45 and 64 two-semicolon cells reproduce here exactly. They are absent at `e2c692c` only because that tree already contains steps 5 and 6. |
| 1 | the one third named by its base | text edit, `01c` row "1919 communal arithmetic" | 211 → 211 | 0 | The cell now reads 41 of the 125 Indian elected seats, 32.8 per cent, against the one third the Pact asked for. Nothing failed. |
| 2 | one stylesheet | `python3 tools/build_book.py` | 211 → 211 | 0 | `build_book.py` lost 185 lines; each served page shrank by about 6 KB. Failed in part: the pages still carry one inline `<style>` and no `<link>`, because the book must open from a file path with no server. One stylesheet block per page, not one external sheet. |
| 3 | two instruments | `python3 tools/numbers_agree.py --strict`; `python3 tools/check_polity.py` | 211 → 211 | 0 | `numbers_agree.py` written (222 lines), `check_polity.py` and `byhand_check.py` extended. A planted defect in a BY HAND section was caught: `check_polity` exit 1, then the tree restored and clean. The check was itself extended in this step, by 39 lines, to see a BY HAND section at all. |
| 4 | BY HAND blocks 8 to 13 | `python3 tools/byhand_round2.py` | 211 → 212 | 0 | Blocks 7 → 13. Flags rose by one: a new block carries one sentence over 45 words. Block 8 of the 43-block list, the Act of 1786, has no station in this tree (`p2-s6` is the 1793 Charter Act), so the six slots were filled by the next stations. |
| 5 | no sentence over 45 words | `python3 tools/split_long.py`, `tools/splits_ch01.py` | 212 → 170 | 0 | SENT45 45 → 0. LONG 68 → 48. Numerals and names were checked on the diff and held. Nothing failed. |
| 6 | table cells rebuilt as clause rails | `python3 tools/detach_cells.py --write` | 170 → 103 | 135 rails, 456 items, 59 over 20 words | CELLPROSE 126 → 13, two-semicolon cells 64 → 0, 135 cells rebuilt. Failed in part: LONG rose 48 → 87, because a rail carries no sentence stop, so the scan reads a rebuilt cell as one long sentence. |
| 7 | BY HAND blocks 14 to 19 | `python3 tools/byhand_round3.py`, `tools/byhand_sketches.py` | 103 → 110 | 135, 456, 59 | Blocks 13 → 19 (19 of 43). Flags rose seven: LONG 87 → 94, NOBODY 0 → 1. Block 8 was attempted again at `p2-s11` and reverted. The 24 stations still empty are the seven round-1 blocks and stations with no sketch. |
| 8 | this sheet | `python3 polity/audit/prototypes/clarity_scan.py .` | 110 → 121 | 135, 537, 0 | Batch 02 re-cut the rails: every item now 20 words or fewer (59 → 0), tags balanced, word multiset unchanged apart from `one-third` spelled out as "a little under one third" in the seat table. LONG rose 94 → 102 and CELLPROSE 13 → 15; 20 of the 121 flagged blocks sit inside a rail the step-6 rebuild created, which the scan still measures as prose. |

## What did not reproduce
The spec's counts are right, but they belong to the base, not to `e2c692c`. Measured at `151abef`: SENT45 44, two-semicolon cells 64, CELLPROSE 126. Measured at `e2c692c`: SENT45 0, two-semicolon cells 0, CELLPROSE 13. Earlier I reported the spec as unreproducible because I read it against the finished tree; that was my error, not the spec's.

## Still open
Block 8 of 43, the Act of 1786, has no station. The LONG count inside rails is a measurement question, not a prose question: giving each rail item a terminal stop would let the scan read items separately, at the cost of punctuating 537 items. That is a decision, not a fix.
