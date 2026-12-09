# Step 1 coverage measured against two syllabus trees: modern-history

Every column uses the same TOC rows, the same tokenizer, the same two-token floor, and the same refusals for an ambiguous or an unconfirmed heading. Only the unit list and the part rule change.

rows: 2326

| Syllabus tree | Part rule | Units | Covered | Percent | PARTIAL | GAP | part_conflict | part check not run | FULL / PARTLY / NONE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| authored teaching tree | on | 128 | 93 | 72.7 | 23 | 12 | 0 | 0 | 14 / 102 / 12 |
| authored teaching tree | off | 128 | 93 | 72.7 | 23 | 12 | 0 | 0 | 14 / 102 / 12 |
| official mppsc-2026 | on | 27 | 2 | 7.4 | 9 | 16 | 5 | 2 | 0 / 11 / 16 |
| official mppsc-2026 | off | 27 | 7 | 25.9 | 4 | 16 | 0 | 0 | 0 / 11 / 16 |

The percent is covered units divided by units in that tree. A tree with fewer units can produce a higher percent without covering more of the library, so read the covered count beside the percent.

A part check that did not run is counted in its own column: a row that prints no parent part has nothing to compare, and passing it silently would hide that.
