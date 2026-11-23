# data/our-data - Checkpoint 2 Conventions (Raw Extraction)

Status: PILOT_SCOPE_ONLY (one topic slice, three pages; full shelf extraction not started).

## Directory purpose

`data/our-data/` holds the raw extraction output of the 6-checkpoint pipeline, organized
per topic with physical page IDs. Checkpoint 2 (Raw Extraction) records, for each source
page, the PDF index, the printed page label as OBSERVED in the extracted header line, and
the verbatim `extract_text()` output of pypdf 7.1.1 under `raw_text`. No paragraph
normalisation, summarisation, or rewriting happens at this checkpoint; that belongs to
later checkpoints.

File naming: `<subject>/article-<n>-<source>-p<start>-<end>.json`.

## Locator rule (physical page IDs)

Source: `polity/resource/Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf`
(SHA-256 starts with `b399e02193b7`, recomputed at extraction time; 1198 pages).

Rule verified in `work/topics/polity-art136/evidence/ART136-EVIDENCE-PACK.md`:
PDF page index N carries printed page N+1 in its header. Verified pairs:
index 420 = printed 421, index 421 = printed 422, index 432 = printed 433.
Labels are read from the extracted header line, never computed; if a header line is
absent the entry records `header_observed: false`.

## Backup rule

`data/our-data-backup/` is the immutable copy made at extraction time. Files there must
never be edited. To change content, regenerate the file under `data/our-data/` and
re-copy it byte for byte into `data/our-data-backup/` at the mirrored path. Verification
is by SHA-256 equality between the two copies.

## Zero-dash invariant

No output file may contain a literal em-dash (U+2014) or en-dash (U+2013) code point.
JSON files are written as ASCII-escaped JSON (`ensure_ascii=True`), so dashes present in
the verbatim book text appear only as the escape sequences `\u2014` and `\u2013` and
JSON-decode back to the exact source text. Markdown and other prose outputs avoid these
characters entirely.

## Current pilot entry

- Topic: polity / Article 136 (Special Leave Petitions) slice.
- File: `polity/article-136-laxmikanth-p421-422.json` (plus its byte-identical copy at
  `data/our-data-backup/polity/article-136-laxmikanth-p421-422.json` in the repository root).
- Pages extracted: PDF indexes 420, 421, 432 (printed 421, 422, 433), all headers observed
  and matching the locator rule; char counts 2915, 2367, 2891, matching the evidence pack.
- JSON SHA-256 at extraction: `1f4fc56d71b63f5465fc665e051f7ce46895f9692ec3f0b164ff76c11a6d2a84`.
