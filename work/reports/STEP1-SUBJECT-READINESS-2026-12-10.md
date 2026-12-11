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
| geography | NOT_RUN | none | none | 0 | no runtime artifact and no `subjects/geography/sources/` file |
| science | NOT_RUN | none | none | 0 | no runtime artifact and no `subjects/science/sources/` file |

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
## 2026-12-11 Onboarding Audit: geography and science (akfile)

Measured against `work/state/book_md_index.json`, `subjects/{geography,science}/sources/`,
`work/subjects/{geography,science}/books/`, `tools/run_step1_subject.py`, and
`tools/step1_validate_snapshot.py`:

- **geography (`NOT_RUN`, `ok: null`):**
  - `subjects/geography/sources/` contains only `.gitkeep` (0 source files).
  - `work/state/book_md_index.json` lists 36 `geography` entries marked `status: COMPLETED`
    and `md_ready: true` with `pages_done: 0` and `total_pages: null` (35 geography/notes
    titles plus 1 quarantined non-subject Java book `49c9ee2a3463df28520d6eed` per B-006).
  - Inspection of `work/subjects/geography/books/<book_id>/` shows `book.md` files are
    pointer stubs (~179 bytes referencing `E:\download docs\...`, not extracted text) and
    `pages.json` files are empty `[]` (2 bytes).
  - Raw geography/environment PDFs exist under root `geography/resource/` (PMF IAS, Shankar
    IAS, NCERT Class 11/12, GC Leong, Indian Geography, OnlyIAS, Vision, Vajiram), but they
    have not been copied into `subjects/geography/sources/` or run through real Step 0
    extraction.
  - No `runtime/step1/geography/toc.json` and no `canonical_topics.geography.json` scaffold
    exist, so `tools/run_step1_subject.py --subject geography` cannot bootstrap Step 1.
- **science (`NOT_RUN`, `ok: null`):**
  - `subjects/science/sources/` contains only `.gitkeep` (0 source files).
  - `work/state/book_md_index.json` lists 3 `science` entries (`Chemistry tonic.pdf`,
    `Physics.pdf`, `Science & Technology (Apr 2025 - Nov 2025).pdf`) marked `COMPLETED` /
    `md_ready: true` with `pages_done: 0` and `total_pages: null`.
  - Inspection of `work/subjects/science/books/<book_id>/` confirms `book.md` files are
    pointer stubs (~214 bytes referencing `E:\download docs\...`) and `pages.json` files
    are empty `[]` (2 bytes).
  - No `runtime/step1/science/toc.json` and no `canonical_topics.science.json` scaffold
    exist.
- **Unblock sequence for both subjects:**
  1. Place real source PDFs into `subjects/geography/sources/` and `subjects/science/sources/`
     and run real Step 0 extraction to produce non-stub `book.md` and non-empty `pages.json`.
  2. Add `canonical_topics.geography.json` and `canonical_topics.science.json` scaffolds.
  3. Run live Step 1 build to generate initial `runtime/step1/{geography,science}/toc.json`,
     then verify with `tools/run_step1_subject.py` and `tools/step1_validate_snapshot.py`.
  4. Owner gate `Step 1 accept_toc` stays `PENDING` (never auto-accepted).
