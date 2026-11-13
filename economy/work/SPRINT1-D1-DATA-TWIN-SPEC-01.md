# Volume 4 Economy: Sprint 1 D1 Evidence and Data Twin Specification 01

**Status:** Auditor 2 specification for Kilo Code. This document is not an evidence deposit.

**Scope:** Display 01 National Income Aggregates and Display 02 Price Indices and Macro Stability.

**Machine readable specification:** `economy/research/SPRINT1-DATA-TWIN-SPEC-01.tsv`

**Implementor prompt:** `economy/prompts/KILO-SPRINT1-MASTER-PROMPT-04.md`

**SVG prototypes:** `economy/assets/generated/prototypes/README.md`

## 1. Purpose

The specification converts each Sprint 1 station from a general evidence duty into two exact evidence objects, one deposit route, one derivation and one HTML data twin design.

It does not create a parallel number ledger. Verified values must still enter:

1. `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv` for the deposited source.
2. RR-17 or RR-18 for the station evidence result.
3. `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv` for every served value.
4. The chapter HTML table or text twin for reader verification.

Every row in the TSV begins at `SPEC_ONLY_NOT_DEPOSITED`. Kilo Code may change a row only after the file is deposited, hashed, opened and located.

## 2. Coverage

| Display | Stations | Evidence specifications |
|---|---:|---:|
| Display 01 | E01-S1 to E01-S6 | 12 |
| Display 02 | E02-S1 to E02-S6 | 12 |
| Total | 12 stations | 24 |

Each station has a `PRIMARY` and a `SECONDARY` evidence slot. That satisfies the D1 requirement to compare candidate evidence before the D2 explanation lock. It does not require both objects to appear in the final station where one is used only to test method or comparability.

## 3. Minimum D1 packet for each evidence object

Kilo Code must return the following before a value enters prose or an SVG:

| Field | Required content |
|---|---|
| Title | Exact release, report, method or legal document title |
| Publisher | Official issuing authority |
| Official locator | Commission, ministry, NSO, DPIIT, RBI or State locator |
| Deposited path | File under the canonical directory in the specification |
| File identity | Bytes, page count where applicable and SHA 256 |
| Opened locator | Table, statement, sheet, page, paragraph or annex |
| Period | Reference period and release date stated separately |
| Geography | India, State, district, rural, urban or combined |
| Unit | Level, index, percent, percentage point, count or ratio |
| Denominator | Population, total basket, previous period, GDP or other exact base |
| Vintage | Advance, provisional, revised, quick, final, forecast or actual |
| Breaks | Base, coverage, classification, boundary or method break |
| Sample values | At least five observations where the object is numerical and the table permits |
| Permitted use | Concept, level, growth, comparison, method or legal rule |
| Prohibited use | Exact conclusion the object cannot support |

A search result, PIB summary or unopened download does not complete this packet.

## 4. Data twin table rule

The HTML data twin is the reader facing audit table. It must allow a reader to reproduce the figure without opening the SVG source.

Every data twin must include:

1. Period or observation label.
2. Geography or population segment.
3. Raw deposited value.
4. Unit and denominator.
5. Derived value where the figure uses one.
6. Formula or operation in words.
7. Base, vintage or revision status.
8. Source note with the exact locator.

The TSV field `html_data_twin_columns` gives the station specific column set. Kilo Code may add a column where a deposited table requires it. Kilo Code must not remove the denominator, vintage or operation merely to save space.

## 5. Derivation register

| Station | Derivation that must be shown |
|---|---|
| E01-S1 | GDP equals total GVA plus product taxes minus product subsidies; expenditure identity with discrepancy visible |
| E01-S2 | NDP equals GDP minus consumption of fixed capital; NNP equals NDP plus net factor income from abroad; per capita division |
| E01-S3 | Deflator equals nominal GDP divided by real GDP multiplied by 100 |
| E01-S4 | Benchmark moved by indicator; share shown only with numerator and denominator |
| E01-S5 | Revision equals later vintage minus earlier vintage |
| E01-S6 | Sector share and district per capita income from matching State and district denominators |
| E02-S1 | Inflation from current and year ago index levels |
| E02-S2 | Pipeline comparison by transaction gate and pass through limit |
| E02-S3 | Weighted production volume index and year on year base effect |
| E02-S4 | Contribution in percentage points equals weight in percent multiplied by group inflation divided by 100 |
| E02-S5 | Quarterly average inflation against the statutory target band and duration rule |
| E02-S6 | Dated channel trace from policy impulse to financial conditions, demand, output and prices |

## 6. SVG encoding rule

The reviewed SVG prototypes carry the mechanism. Deposited data decide whether widths, heights, slopes and colours may become quantitative.

Use these rules:

1. A bar length may encode a value only where the data twin contains that value.
2. A line may show a trend only where period, base and vintage are consistent.
3. A map may be drawn only from sourced boundary geometry.
4. A schematic width must be labelled schematic in the figure or caption.
5. A panoramic scene may sit below the SVG only where ECO-IMG-01 and D2 retain it.
6. A value in an SVG must also be present in the HTML twin and number ledger.

## 7. Quality checks before D2

Kilo Code must record the result of each applicable check in RR-17 or RR-18:

| Check | Failure response |
|---|---|
| Components sum to total | Show discrepancy or rounding; do not force the total |
| Weights sum to 100 | Record rounding and missing group treatment |
| Derived value recalculates | Correct the twin or the source locator before prose |
| Period and geography match | Split the comparison or withhold the conclusion |
| Current and constant prices are separated | Rebuild the table with one price basis per series |
| Base and vintage are named | Return the row to D1 |
| Year on year rate uses year ago level | Recalculate; do not subtract index points and call the result percent |
| Contribution uses percentage points | Recalculate and check overlap |
| Legal rule uses average and duration | Do not judge failure from one monthly print |
| Budget estimate and actual are separated | Label the stage in the twin and caption |

## 8. Fallback law

Where an official object cannot be deposited, the station may teach the concept through the reviewed SVG, a native table and a clearly labelled teaching example. The fallback must not state a current official value, trend, ranking or policy conclusion.

The TSV field `fallback_if_missing` gives the station specific fallback. Kilo Code must name the missing object in the return report and in the research result `GAPS` section.

## 9. Completion definition

A specification row is complete only when:

1. The official file is deposited at the canonical path.
2. SHA 256 matches the inventory row.
3. The exact locator has been opened.
4. Sample values and metadata appear in RR-17 or RR-18.
5. The transformation recalculates.
6. Served values are transferred to the number ledger.
7. The HTML twin and SVG use the same values.

The existence of this specification does not increase built representations, built assets or verified numbers.

**Auditor verdict:** **THE SPRINT 1 D1 EVIDENCE AND DATA TWIN DESIGN IS COMPLETE. OFFICIAL DEPOSITS AND VERIFIED VALUES REMAIN OPEN.**
