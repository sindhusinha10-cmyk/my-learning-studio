# Volume 4 Economy Research System

**Register:** `economy/research/RESEARCH-REGISTER-01.tsv`

**Requests:** `economy/research/requests/`

**Results:** `economy/research/research-result/`

## 1. Numbering law

Request and result use the same ID and the same base file name.

| Request | Result |
|---|---|
| `requests/RR-01-banking-awareness-current.md` | `research-result/RR-01-banking-awareness-current.md` |
| `requests/RR-18-ch02-d1-research.md` | `research-result/RR-18-ch02-d1-research.md` |

The register contains 42 requests: RR-01 to RR-16 for cross cutting systems and RR-17 to RR-42 for chapter D1 research.

## 2. How the user may return research

The preferred return is one result file per request.

Several results may be returned in one Markdown file only when the file uses this structure:

```text
# Combined research return

## RR-01

Result sections for RR-01.

## RR-02

Result sections for RR-02.
```

The combined file is placed in `research-result/` with `COMBINED` in its file name. Ingestion splits it by request ID and records the combined file as the source for each mapped row.

Do not paste unlabelled research into a canonical ledger. Auditor 2 or Kilo first maps it to display, station and subtopic IDs.

## 3. Required result sections

Every result file uses these sections:

1. `## Result summary`
2. `## Evidence rows`
3. `## Calculations and derivations`
4. `## Current and dated changes`
5. `## Fact check and candidate myths`
6. `## Visual and representation implications`
7. `## Examination implications`
8. `## Conflicts and unresolved items`
9. `## GAPS`

An empty section states `None found` or `Not applicable`, with the search performed. Silence is not a negative result.

## 4. Evidence row contract

Every evidence row states:

- Display, station and subtopic IDs where known.
- Claim or data object.
- Source title and publisher.
- Exact page, table, section, annexure or URL locator.
- Period, geography, unit and denominator where numerical.
- Release status and source date.
- Current review trigger where dated.
- Book title, edition and internal chapter where a book is the source.
- Examination relevance where a question or answer uses the row.

A row without a home enters `Conflicts and unresolved items`. It does not enter a chapter by proximity.

## 5. Fact check and doubt workflow

Research doubts use the same numbered system.

1. The researcher records the doubt under `Conflicts and unresolved items` with a local ID such as `RR-01-Q03`.
2. The user or another researcher may answer inside the same result file under that ID.
3. Auditor 2 classifies the answer as verified, conflict retained or still unverified.
4. Verified rows move to the relevant canonical ledger.
5. Unresolved rows remain visible in the chapter GAPS record.

Multiple answers to one doubt are preserved. The ingestion report states which source settled the point and why.

## 6. Ingestion workflow

```text
Result received
-> Register result file and hash
-> Split by RR ID and station IDs
-> Open settling sources
-> Map rows to canonical ledgers
-> Recalculate numbers
-> Classify fact verdicts
-> Update D1 status
-> Record conflicts and GAPS
-> Auditor 2 samples source locators
-> D2 may lock only from accepted rows
```

Canonical destinations include current evidence, book coverage, official source inventory, examination source inventory, question, schemes, mathematics, fact check, number, term and glossary, representation, asset and build provenance ledgers. The owning SpecKit unit is recorded in the ingestion report.

Before manual ingestion, run:

```text
python3 economy/work/research_result_check.py economy/research/research-result/RR-01-banking-awareness-current.md
```

For a combined return, add `--split-to economy/research/research-result`. The checker validates routing and section completeness. It does not verify a claim or mark ingestion complete. Numerical rows move to `ECONOMY-NUMBER-LEDGER-01.tsv` only after the source table and calculation are reopened.

## 7. Current research rule

Banking awareness is RR-01. Madhya Pradesh economy is RR-02. India structural and detailed current are RR-03 and RR-04. Data watch is RR-05. Schemes watch is RR-06.

A current result row must state event date, stream, window, old position, new position, affected variable or rule, indicator or series, base or price basis, series vintage, release status and date, station and subtopic IDs, official locator, source page or table and next review date. A policy event may state `NOT_APPLICABLE` for a series field only with a note explaining why no series applies.

## 8. Status vocabulary

| Field | Values |
|---|---|
| Request status | `ISSUED`, `IN_PROGRESS`, `RETURNED`, `SUPERSEDED` |
| Result status | `NOT_RECEIVED`, `RECEIVED_UNREVIEWED`, `PARTIALLY_INGESTED`, `INGESTED` |
| Ingestion status | `NOT_STARTED`, `MAPPING`, `SOURCE_CHECK`, `CONFLICTS_OPEN`, `COMPLETED` |
| Auditor status | `PENDING`, `PATCH_REQUIRED`, `ACCEPTED` |

Only Auditor 2 may set `ACCEPTED`.
