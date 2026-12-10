# Step 1 subject readiness, 2026-12-10

Scope: the 10 book subjects of this factory. Step 1 is measured by the committed
validator through `tools/step1_validate_snapshot.py`, one report per subject at
`work/subjects/<slug>/reports/step1/validation.json`.

The tool names one of four states, so an empty subject is never read as a pass:

- PASS: the validator ran on real artifacts and every check passed.
- FAIL: the validator ran and at least one check failed.
- NO_EVIDENCE: a skeleton and TOC exist but hold no node, so there is no source
  behind them and nothing to validate.
- NOT_RUN: no skeleton exists, so no validation was possible.

`NO_EVIDENCE` and `NOT_RUN` write `ok` as null in the report. They are not passes.

## Measured state

| Subject | State | TOC rows | Skeleton nodes | Books | Evidence |
| --- | --- | --- | --- | --- | --- |
| polity | PASS | 1956 | 1738 | 40 | 108 of 112 syllabus units (96.4 percent) |
| economy | PASS | 1700 | 1602 | 136 | 98 of 127 syllabus units (77.2 percent) |
| modern-history | PASS | 1668 | 1599 | 26 | 93 of 128 syllabus units (72.7 percent) |
| ancient-history | NO_EVIDENCE | 0 | 0 | 0 | placeholder TOC and skeleton from 2026-12-07 |
| medieval-history | NO_EVIDENCE | 0 | 0 | 0 | placeholder TOC and skeleton from 2026-12-07 |
| language | NO_EVIDENCE | 0 | 0 | 0 | placeholder TOC and skeleton from 2026-12-07 |
| exam | NO_EVIDENCE | 0 | 0 | 0 | placeholder TOC and skeleton from 2026-12-07 |
| other | NO_EVIDENCE | 0 | 0 | 0 | placeholder TOC and skeleton from 2026-12-07 |
| geography | NOT_RUN | none | none | 36 | no runtime artifact and no `subjects/geography/sources/` file; book `49c9ee2a3463df28520d6eed` quarantined (NOT_USABLE), 35 remaining books all `SOURCE_MISSING` |
| science | NOT_RUN | none | none | 3 | no runtime artifact and no `subjects/science/sources/` file; all 3 books `SOURCE_MISSING` |

PASS is a technical measurement of the 14 deterministic checks. It is not the
Owner gate. Step 1 `accept_toc` stays PENDING for all three subjects.

## Where the sources are not ready

- `subjects/<slug>/sources/` holds no file for ancient-history, medieval-history,
  language, exam, other, geography and science. The scaffold exists, the sources
  do not.
- The five NO_EVIDENCE subjects have a runtime folder from an early placeholder
  build: an empty TOC, an empty skeleton and no book record. They are not a
  failed build; no book was ever ingested for them.

## Where the coverage floor is still short

G-COV-1 asks for 90 percent real topic coverage.

- economy: 98 of 127 units, 19 partial, 10 gap. All 10 gap units are Madhya
  Pradesh specific: state agriculture and irrigation, and state industry,
  minerals and energy. This corpus holds no Madhya Pradesh economy book, so the
  gap is a source gap, not a matching defect. One further economics volume that
  was never recorded in the economy TOC was added and measured: it changed no
  unit, so it was removed again.
- modern-history: 93 of 128 units, 23 partial, 12 gap.
- polity: 108 of 112 units, 4 partial, 0 gap, above the floor.

The floor is not raised or lowered by an edit. Both short subjects stay below it
until the corpus holds the chapters that teach those units.

## Quarantined non-subject books (audit B-006)

The following non-subject files were excluded from Step 1 intake and recorded as
`NOT_USABLE` in their per-book `implementation.json` (no runtime artifact was
touched; none of the three is present in any `runtime/step1/<subject>/toc.json`):

- `49c9ee2a3463df28520d6eed` — `_OceanofPDF.com_Web_Development_Toolkit_for_Java_Developers_-_Nirali_Dabhi.pdf` in `geography` (Web Development toolkit, not geography).
- `7d0dc8deb224664642330ae6` — `Modern nursing resume.docx` in `modern-history` (resume, not modern history).
- `371b694d8fd27689b4d17588` — `Welcome to HDFC Bank NetBanking.pdf` in `economy` (banking net-banking PDF, not economy).

`tools/run_step1_subject.py --subject geography` and `--subject science` both report
"no recorded books in .../toc.json" (no runtime toc exists), and
`tools/step1_validate_snapshot.py --subject geography|science` returns `state=NOT_RUN`.
Neither subject can produce real Step 1 artifacts until source markdown and page
ledgers exist for their books; all geography and science books are `SOURCE_MISSING`.
