# Volume 4 Economy Book Build Contract 01

## 1. Inputs

The build reads authored files from `economy/book/src/`, canonical ledgers from `economy/research/` and `economy/assets/`, and served assets from `economy/assets/served/`.

It does not read research result files as book copy. Research enters only through canonical ledgers and audited chapter source.

## 2. Outputs

```text
economy/book/reader/
  index.html
  modules/
  chapters/
  prelims/
  mains/
  registers/
  search/
  print/
```

Exact file names are fixed by the Display 02 gold build and then treated as reader contracts.

## 3. Required generation

1. Book home with module and chapter status.
2. Twenty six teaching chapter pages.
3. Display 27 UPSC and MPPSC Prelims views.
4. Display 28 Mains method, banks, Tier B and Tier A views.
5. B.1 schemes register.
6. B.2 data and graph register.
7. B.3 current and revision register.
8. B.4 question and answer register.
9. Search index by station, subtopic, term, formula, scheme, current ID and question ID.
10. Print views with static tables, equations, figure keys and answer transcripts.

## 4. Build failures

The build fails on a missing station anchor, unresolved subtopic component, missing asset, broken question link, stale current row in a live view, unlabelled model question or missing data twin.

The build report states source files read, reader files generated, figure count, SVG count, raster count, unresolved IDs and output bytes.

## 5. Hand edit prohibition

Reader files are generated. A defect in reader output is fixed in chapter source, a canonical ledger, an asset or the builder, then regenerated.

## 6. Build provenance

Every reader output requires one row in `economy/research/BUILD-PROVENANCE-LEDGER-01.tsv`. The row records build time, source commit, builder identity and version, command, exit code, input file hashes, output path, output hash, display, station IDs, story IDs, unit IDs and output bytes.

A reader file with no provenance row is an uncontrolled artefact. It must be regenerated or removed. `SKU-GEN27-01`, `SKU-GEN28-01`, `SKU-BACK-01` and `SKU-BUILD-01` bind their outputs to this rule.
