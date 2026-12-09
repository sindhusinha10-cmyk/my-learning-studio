# Step 1 coverage measured against two syllabus trees: polity

Every column uses the same TOC rows, the same tokenizer, the same two-token floor, and the same refusals for an ambiguous or an unconfirmed heading. Only the unit list and the part rule change.

rows: 4231

| Syllabus tree | Part rule | Units | Covered | Percent | PARTIAL | GAP | part_conflict | part check not run | FULL / PARTLY / NONE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| authored tree (registered) | on | 112 | 55 | 49.1 | 57 | 0 | 53 | 40 | 18 / 94 / 0 |
| authored tree (registered) | off | 112 | 108 | 96.4 | 4 | 0 | 0 | 0 | 28 / 84 / 0 |
| official printed headings (draft) | on | 28 | 7 | 25.0 | 9 | 12 | 7 | 5 | 3 / 13 / 12 |
| official printed headings (draft) | off | 28 | 14 | 50.0 | 2 | 12 | 0 | 0 | 3 / 13 / 12 |

The percent is covered units divided by units in that tree. A tree with fewer units can produce a higher percent without covering more of the library, so read the covered count beside the percent.

A part check that did not run is counted in its own column: a row that prints no parent part has nothing to compare, and passing it silently would hide that.
