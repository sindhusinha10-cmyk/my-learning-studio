# Volume 4 Economy: Number and Data Value System 01

**Canonical ledger:** `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv`

**Census tool:** `economy/work/number_census.py`

**Audit gate:** `economy/work/audit_economy.py`

**Origin:** Auditor 1 Round 47, Part B, at planner commit `b5b0f2f3515cf30535daa2c9401d42e52ca48f9a`

## 1. Purpose

Architecture 06 required every number to carry period, geography, unit, denominator, release status and source. Before this amendment those fields were distributed across prose instructions and partial ledgers. There was no one row per served data value.

The number ledger is now the arithmetic spine of the book. A chart, table, formula example, current card, question solution or prose sentence may present a data value only when that value resolves to a ledger row.

## 2. One row rule

One row records one served value or one deliberately repeated value at one page home.

A time series does not hide forty values in one prose note. Each plotted or tabulated point receives a row. A repeated value in a second chapter receives a linked row when its page home, rounding or teaching use differs.

The ID form is:

```text
NUM-E02-S1-001
```

The station inside the ID must match `station_id`. Subtopics, claim IDs, current IDs, components and data twins link from the same row.

## 3. Field groups

| Group | Fields | Purpose |
|---|---|---|
| Identity | `number_id`, display, station, subtopics, claim and current links | Gives the value a teaching and audit home |
| Value | `indicator_name`, `value_text`, `numeric_value` | Separates the printed form from the machine parseable value |
| Ratio anatomy | Numerator and denominator labels and values | Prevents wrong denominator and invisible share errors |
| Time and place | Period label, start, end and geography | Prevents period and India or Madhya Pradesh mixing |
| Measurement | Unit, scale, base or price basis, definition or series | States what the number means |
| Vintage | Series vintage, series break status, release status and release date | Prevents a revised or superseded series from masquerading as current |
| Source | Title, publisher, locator, page or table and opened date | Makes the source reopenable |
| Calculation | Quoted or computed status, formula, input IDs and rounding rule | Makes arithmetic reproducible |
| Comparability | Comparison group and comparability note | States which values may be compared and where a break intervenes |
| Page use | Page home, component ID and data twin locator | Connects prose, table, chart and source |
| Review | Next review date, verification status, auditor status and notes | Controls expiry and acceptance |

## 4. Verification rule

A row may be marked `VERIFIED` only when the audit harness can see all of the following:

1. Indicator and value.
2. Period and geography.
3. Unit and rounding rule.
4. Base year or price basis.
5. Definition or series and series vintage.
6. Series break status and release status.
7. Source title, publisher, locator, page or table and opened date.
8. Quoted or computed status.
9. Page home and data twin locator.
10. A valid next review date that has not passed.

`NOT_APPLICABLE` is permitted only when the notes explain why the field cannot apply. A blank field is never treated as not applicable.

A rate, ratio, share, index, percentage, per capita value or per population value also requires `denominator_label`.

A computed value requires a formula and resolvable input number IDs. The calculation uses source precision. Rounding is a presentation rule, not a substitute for the calculation record.

Computed input geographies must agree. A cross geography comparison is permitted only when the row carries a comparison group, a comparability note and a geography field naming every input geography. The denominator label alone does not create a comparison basis.

## 5. Series vintage freeze

The governing locators were reviewed again on 3 November 2026 after the Auditor 1 independent source check. They remain locators, not deposited book sources. `SKU-SRC-01` must deposit and hash the governing files before a current value is served.

| Series | Current base or state | Release position | Required treatment | Governing locator |
|---|---|---|---|---|
| National Accounts and GDP | Base 2022-23; earlier base 2011-12 | Current estimates released 27 February 2026; official back series expected by December 2026 | Use the 2022-23 series for current teaching. Treat 2011-12 values as superseded historical material. Record a long comparison as pending until the official back series is deposited. | PIB, Understanding the New Series of GDP, 27 February 2026: https://www.pib.gov.in/FaqDetails.aspx?NoteId=157582&ModuleId=4&reg=3&lang=1 |
| CPI | Base 2024 = 100; earlier base 2012 = 100 | New series position stated for 12 February 2026; deposit the governing press note, FAQ and annexure before served use | Use base 2024 for current CPI teaching. Label an older row as base 2012, not as part of the national accounts 2011-12 break. | PIB Backgrounder, Counting What Counts, 28 January 2026: https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2219549&reg=3&lang=2 |
| IIP | Base 2022-23; earlier base 2011-12 | New series position dated 1 June 2026 in the Auditor 1 source review; deposit the MoSPI FAQ and release before served use | Use the 2022-23 base for the current IIP. A 2011-12 row is historical or officially linked only. The earlier planning date of 28 May 2026 is not the release date. | MoSPI IIP new series material to be deposited in `OFFICIAL-SOURCE-INVENTORY-01.tsv` |
| WPI and PPI | Base 2022-23; earlier WPI base 2011-12 discontinued | New series released 15 June 2026 | Use the 2022-23 WPI and PPI position for current teaching. Do not cite the February 2026 GDP FAQ sentence on the existing WPI as though it survived the June release. Published linking factors may be recorded, with the compiler position that no linking method is prescribed. | PIB, Press Release on New Series of Wholesale Price Index and Producer Price Indices with Base Year 2022-23, PRID 2272872, 15 June 2026 |

The freeze is a comparability rule, not a ban on history. An old value may be taught when the historical method itself is the subject. It must not be spliced into a current chart, growth calculation or ranking without an official link and a visible series break.

`series_break_status` uses only these values:

- `CURRENT_SERIES`
- `OFFICIAL_LINKED_BACK_SERIES`
- `BACK_SERIES_PENDING_DECEMBER_2026`
- `SUPERSEDED_SERIES_HISTORICAL_ONLY`
- `NOT_APPLICABLE`

Linked, pending and superseded rows require a comparability note. A national accounts row may not use `OFFICIAL_LINKED_BACK_SERIES` until an opened back series source exists under the harness date and title rule.

## 6. HTML contract

An inline served value uses a number reference:

```html
<span data-number-id="NUM-E02-S1-001">4.5 percent</span>
```

A table, figure or chart may carry several values only when the number of distinct declared IDs is at least the number of visible data values in the covered element:

```html
<figure data-number-ids="NUM-E02-S1-001 NUM-E02-S1-002">
```

In production, values should normally be tagged at cell, row, label or component level. A whole table should not use one ID as a blanket.

A number that is not an economic data value, such as an examination mark from a notification pattern, may be exempted only with a reason:

```html
<p data-number-exempt="Pattern value carried in the official notification inventory">200 marks</p>
```

The exemption applies only to the direct text of that element. A descendant span, cell or figure requires its own number ID or exemption. The exemption does not create evidence. It only tells the census why the direct token is outside the data value ledger.

## 7. Census limits

`number_census.py` is a floor, not a substitute for reading. It catches decimals, grouped numbers, percentages, currency values, large counts, controlled small counts, controlled number words, accessible attribute values and numbers followed by common economic units. It rejects unknown IDs, unverified IDs, referenced rows without a unit and a covering element whose visible data values exceed its distinct declared IDs.

The audit harness runs the same census on every present chapter draft. Human proof remains responsible for values generated only at runtime, chart geometry that carries no accessible label, unusual number language outside the controlled list and whether the printed value matches the ledger value and source table.

## 8. Workflow

```text
D1 source table opened
-> Candidate values extracted with metadata
-> Number rows written before chart or prose drafting
-> Calculations recomputed from input IDs
-> Series and denominator comparability checked
-> Data twin generated from the same rows
-> HTML values tagged with number IDs
-> Number census and audit harness run
-> Auditor 2 samples the source table and calculation
```

## 9. Commands

```text
python3 economy/work/number_census.py economy/book/src/02-national-income.html
python3 economy/work/audit_economy.py --allow-incomplete
python3 -m unittest discover -s economy/work/tests -v
```

At issue the ledger contains the frozen schema and zero invented values. Strict audit therefore reports zero verified numbers until D1 sources are deposited and opened.
