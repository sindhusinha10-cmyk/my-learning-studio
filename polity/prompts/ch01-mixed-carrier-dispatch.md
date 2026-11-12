# Dispatch, the mixed-carrier page

Chapter 01, stations 3 to 28. Auditor head `8408a23`. Implementor head `c0eccef`.
Supersedes the panel-only grammar in `ch01-round-4.md` from step 2 onward.

Read `polity/prompts/sync-protocol.md` first. No merge. Read files, prove them by hash.

---

## 1. Sync, and the proof

```
git fetch origin refs/heads/arena/edcf8c4f-mp:refs/remotes/origin/arena/edcf8c4f-mp
git checkout origin/arena/edcf8c4f-mp -- polity/audit/CONVERSION-MANIFEST-01.md \
    polity/audit/DEFECTS-01-repetition.md polity/audit/RULING-01-panels-vs-prose.md \
    polity/audit/prototypes/build_page_campaigns.py polity/audit/prototypes/page-campaigns.svg \
    polity/audit/prototypes/fact_coverage.py polity/audit/prototypes/station_census.py \
    polity/prompts/ch01-mixed-carrier-dispatch.md
```

Then the receipt, two lines that must be identical:

```
git rev-parse origin/arena/edcf8c4f-mp:polity/audit/prototypes/fact_coverage.py
git hash-object polity/audit/prototypes/fact_coverage.py
```

Name every path. Never a directory, never `.`, never `git add -A`.

---

## 2. What a page is now

A page is not a grid of panels. It is four carriers on one A4 sheet, each doing the job it
does best. Pick the carrier by the shape of the fact, not by habit.

| Carrier | Use it when the facts are | Rules |
|---|---|---|
| **Card** | five or six fixed fields repeated across cases | 5 fields, cell 12 words max, cards equal size, read down the column to compare |
| **Arrow** | a wait, a lag, a sequence, a cause and its result | length carries the number, label the number in the unit, a broken arrow for the case that produced nothing |
| **Compact table** | a list to scan: names, years, one short cell | one line per row, 2 columns above 8 rows, 12 words max, no paragraph cells |
| **Text block** | the argument as written in the exam | 120 words max, numbered reasons, one per page |

Supporting elements, unchanged: two sentence rails of 20 words each, a glossary strip of
terms with a bracket gloss of 12 words, the BY HAND answer where the station has one.

**What a page must never be:** all panels when the content is a list, or all text when the
content has a shape. That is the defect this dispatch fixes.

Measured benchmarks, both real:

| Page | Source | Page | Ratio |
|---|---|---|---|
| `page-1919.svg` | 2,614 words | 848 | 0.32 |
| `page-campaigns.svg` | 3,429 words in tables | 679 | 0.20 |
| `page-lag.svg` | one table, 6 rows | 420 | a table made legible, not shortened |

`page-campaigns.svg` is the model for this dispatch: six campaign cards, six lag arrows, a
twelve row table, one answer box, one A4 side.

---

## 3. The frame and the budgets

Page 1240 by 1754, margin 36, twelve columns of 88 with gutter 10. Header band 86.

| Element | Limit |
|---|---|
| page title | 6 words, plus one line of 12 for the subtitle |
| card field label | one word, upper case |
| card cell | 12 words |
| table row, first cell | a name, no verb |
| table row, second cell | a year, a number, or 8 words |
| arrow label | the number and its unit, 3 words |
| answer box | 120 words, numbered reasons |
| sentence rail | 20 words, two per page |
| glossary gloss | 12 words in brackets |
| page total | 600 to 950 words |

The builder must refuse an overflow rather than draw it. A cell that will not fit in 12
words is two facts and takes two cells.

---

## 4. The workflow, five steps per station

Do not skip step 2. Do not start drawing before step 2 is committed.

1. **Fact list.** Read the station as it stands and write one row per fact:
   `polity/work/01/42-facts-<station>.csv`, header
   `id,fact,type,old_location,carrier,status`. `type` is one of
   `number|name|date|cause|consequence|provision`. `carrier` is `card|arrow|table|text`.
   Minimum rows: 20 for a station under 1,500 words, 40 above, 70 above 3,000.
2. **Allocate every fact to a carrier before drawing.** A row with no carrier is a fact you
   have decided to lose. Commit the CSV and print the totals: facts, numbers, names.
3. **Draw.** Builder script `tools/build_page_<slug>.py` in the style of
   `build_page_campaigns.py`: `if __name__ == "__main__"` guard, output beside the script,
   no work at import time. One page per station, inlined into the station at the end.
4. **Render and look.** `resvg-py` with the DejaVu fonts, then open the PNG. An unrendered
   SVG is an unchecked drawing. Devanagari renders as tofu: Hindi stays in HTML.
5. **Tick the list, then remove the prose.** Set every row to `placed` with its carrier, then
   replace the station body with: page, two rails, glossary, answer box, BY HAND block.
   Nothing else. Git history is the archive.

---

## 5. The batch order, 25 stations, 26 pages

Two pages exist, 3.12 and 3.13. Twenty five stations remain. Six turns.

| Batch | Stations | Pages |
|---|---|---|
| 1 | 2.3, 2.4, 2.5, 2.6, 2.8 | 5 |
| 2 | 2.9, 2.10, 3.2, 3.3, 3.4 | 5 |
| 3 | 3.5, 3.9, 3.10, 3.11 | 4 |
| 4 | 3.14, 3.6, 3.7, 3.8 | 4 |
| 5 | 1.1, 1.2, 2.1, 2.2 | 4 |
| 6 | 2.7, 3.19, 4.3 | 4 |

3.6 is one page, not two: `page-campaigns.svg` proves it carries its own campaign sheets,
the lag table and the organisation register together. 4.3 may take two pages if the map
needs it, and then the bill is 27.

Carrier assignments, to save you guessing:

- **Cards:** 3.6 campaigns, 3.11 three Round Tables, 3.7 six strategies, 2.7 nine statutes.
- **Arrows:** 3.6 lag, 3.2 1857 to 1858, 3.14 nine months, 1.1 1600 to 1757, 3.8 districts by
  year, 2.10 legislation becoming a function.
- **Tables:** 4.3 chronology, 2.6 and 2.8 the charter clauses, 3.19 article by article,
  3.4 and 3.5 council composition, 3.9 electorates.
- **Text:** every answer box, and the two rails.

---

## 6. Acceptance, six tests, and the six decide whether a page counts

1. **Fact list complete.** Every row `placed`. Facts out equal facts in, proven by CSV.
2. **The number gate against the old tree.**
   `python3 polity/audit/prototypes/fact_coverage.py <tree-at-77f700e>/polity/<chapter>.html
   <station> <page.svg>` must exit 0. Never run it against your own converted station: a stub
   compared with its own page passes every time. This loophole was found on 3.13.
3. **Budgets.** No cell over 12 words, no table first cell with a verb, no arrow label over 3,
   page total between 600 and 950 words.
4. **Carriers.** At least two carrier types per page. A page of one carrier type is a page
   that has not been thought about.
5. **The gates.** `check_polity.py` clean, `nodash.py` clean, clarity `0 flags`,
   `numbers_agree.py --strict` 0 new. `byhand_check.py` all rules hold.
6. **Read it in a Z without the caption.** If the page needs prose to be understood, it is a
   diagram of the prose.

---

## 7. Hard rules and the failures already paid for

- **No generated images** except the three plates P25 to P27. Everything else is drawn.
- **No dashes**, no third-party coaching attributions, no invented date.
- **No repeated caption.** A caption prints once per page. 3.6 printed one six times.
- **No stranded caption.** 2.10 carried captions belonging to 2.3 to 2.6.
- **No label collisions.** Draw a lollipop or a table when points crowd; 1907 to 1925 has six
  entries in eighteen years and a single timeline cannot label them.
- **No half empty band.** If a band is under 45 per cent filled, merge it or enlarge the type.
- **No editor's notes in the text.** The Chanderi correction belongs in a footnote.
- **No page outside the chapter.** 3.13's page was inlined, correctly; a loose SVG no one
  embeds is not a conversion.

## 8. Report, one line per page

```
3.6 | page-campaigns | facts 84 in 84 out | words 3429 to 679 | carriers card, arrow, table, text | gate 0
```

No prose report. The line, the CSV, the PNG, and the gate exit code.

## 9. Stop rule and escape hatch

One batch per turn. If a batch cannot finish, stop at a station boundary and say which.

A fact the station does not settle is marked `to verify` in the cell and listed in the report.
A page with three honest `to verify` cells is publishable. A page with one confident wrong
date is not.
