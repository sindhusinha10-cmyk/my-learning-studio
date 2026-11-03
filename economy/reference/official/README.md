# Official Deposit Root

**Authority:** Architecture 06 Amendment 03
**Date:** 3 November 2026
**Branch:** `arena/861081c9-mp`

## Canonical root

`economy/reference/official/` is the single canonical root for new Government of India, State Government, Reserve Bank of India, UPSC and MPPSC deposits used by Volume 4.

New deposits use these subdirectories when files are actually supplied:

- `statistics/national-accounts/`
- `statistics/cpi/`
- `statistics/wpi-ppi/`
- `statistics/iip/`
- `statistics/madhya-pradesh/`
- `policy/rbi/`
- `examinations/upsc/`
- `examinations/mppsc/`

Do not create an empty subdirectory as evidence. A directory is not a deposited source.

## Relationship to existing roots

| Surface | Status after Amendment 03 |
|---|---|
| `economy/reference/official/` | Canonical storage root for new official deposits |
| `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv` | Register and evidence index for statistical and policy deposits; it is not file storage |
| `economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv` | Register and evidence index for examination deposits; it is not file storage |
| `economy/resource/` | Existing book and resource shelf. It is not the new official release root. |
| `economy/resource/exam/` | Legacy registered examination storage. Existing rows remain valid only at their recorded paths and hashes until a migration proves the same SHA 256 at the new path. |
| `economy/resource/official/` | Superseded name from an earlier return. Do not use it for new deposits. |

## Deposit rule

Every deposited official file requires one inventory row with title, issuing authority, official locator, deposited path, file bytes, page count where applicable, SHA 256, source opened date, release or vintage status and the exact page, table, paragraph or annex locator used by the book.

A search result, PIB summary, coaching reproduction or unopened download does not count as a deposited official source. PIB material may identify the governing release; the NSO, DPIIT, RBI, UPSC, MPPSC or State release itself remains the load bearing deposit for data and method claims.

## Present position

At Amendment 03, this file creates the canonical root and its contract only. It does not claim that the GDP, CPI, IIP, WPI, PPI, RBI policy or official examination packs have been deposited. Those files remain pending until Kilo deposits them and the corresponding inventory rows pass hash and locator checks.
