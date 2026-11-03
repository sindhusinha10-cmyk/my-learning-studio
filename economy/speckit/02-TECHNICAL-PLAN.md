# Volume 4 Economy Technical Plan

## 1. Build surfaces

| Surface | Path | Owner |
|---|---|---|
| Canonical ledgers | `economy/research/*.tsv` and `economy/assets/*.tsv` | Auditor 2 schema; Kilo lands verified content through INT |
| Authored chapter source | `economy/book/src/` | Kilo Code |
| Generated reader | `economy/book/reader/` | Build system only |
| Asset sources | `economy/assets/source/` and `economy/assets/generated/` | Kilo Code or released Omni output |
| Served assets | `economy/assets/served/` | Build or asset landing step |
| Prototypes | `economy/prototypes/` | Auditor 2 or Kilo proof work |

## 2. Build pipeline

```text
Canonical ledgers and source files
-> Schema validation
-> Chapter source build
-> Asset resolution and hash check
-> Reader generation
-> Search and print generation
-> Render and link checks
-> Built surface counts
-> Audit harness
-> Completion report
```

The build must fail when a station, subtopic component, question, current row or asset ID does not resolve.

## 3. Component implementation

Native HTML carries tables, category trees, equations, definition cards and question study views. Inline SVG carries charts, maps, Smart Diagrams, scenes and annotated plates.

A component receives a stable ID derived from station and component type. The same ID is used in the source, reader, asset ledger and audit report.

## 4. Data handling

Every numerical visual has a data twin. The data twin may be a visible table or an accessible table in the same station region. Source period, geography, unit, denominator and release status travel with the table.

Rounding is presentation only. The audit calculation uses source precision from the data twin.

## 5. Asset handling

SVG generators receive locked specifications from the asset ledger. Omni outputs enter `economy/assets/source/` only after prompt release. Served copies are compressed and hashed.

The reader build reports source figure count, built figure count, built raster count and unresolved asset IDs by station.

## 6. Search and navigation

The search index contains station and subtopic titles, terms in English and Hindi, formula names, scheme IDs, current IDs and question IDs. Search results link to station anchors and generated apparatus anchors.

Navigation provides module, chapter, station, current stream, question class and Mains tier views without duplicating canonical content.

## 7. Failure behaviour

- Missing source file: build fails for the affected story.
- Missing asset: build fails rather than inserting a placeholder.
- Broken internal link: build fails.
- Oversized raster: performance gate fails.
- Unverified current row: reader generation excludes it and the audit reports the open duty.
- Unlabelled model question: generation fails.
- Tier A font marked complete: audit fails.
