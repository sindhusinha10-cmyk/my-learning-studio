# Step 1 coverage measured against two syllabus trees: economy

Every column uses the same TOC rows, the same tokenizer, the same two-token floor, and the same refusals for an ambiguous or an unconfirmed heading. Only the unit list and the part rule change.

rows: 1619

| Syllabus tree | Part rule | Units | Covered | Percent | PARTIAL | GAP | part_conflict | part check not run | FULL / PARTLY / NONE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| authored teaching tree | on | 127 | 92 | 72.4 | 25 | 10 | 0 | 0 | 8 / 109 / 10 |
| authored teaching tree | off | 127 | 92 | 72.4 | 25 | 10 | 0 | 0 | 8 / 109 / 10 |
| official mppsc-2026 | on | 50 | 13 | 26.0 | 16 | 21 | 4 | 13 | 0 / 29 / 21 |
| official mppsc-2026 | off | 50 | 17 | 34.0 | 12 | 21 | 0 | 0 | 0 / 29 / 21 |

The percent is covered units divided by units in that tree. A tree with fewer units can produce a higher percent without covering more of the library, so read the covered count beside the percent.

A part check that did not run is counted in its own column: a row that prints no parent part has nothing to compare, and passing it silently would hide that.
