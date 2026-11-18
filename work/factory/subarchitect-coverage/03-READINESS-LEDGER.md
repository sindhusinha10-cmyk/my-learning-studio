# Readiness Ledger: All Current Chapter Surfaces

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`
Deliverables A and C of the dispatch.
Data file: `ledger/READINESS-LEDGER-DATA.tsv` (97 rows), regenerated from
actual files by `scripts/build_readiness_ledger.py`, a read-only scan. This
is a `DESIGNER_RUN`; an independent lead re-run is required before any
status in it is upgraded.

## 1. Counts observed (denominator: rows on disk plus inventory rows)

| Volume | Ledger rows | Chapter HTML files observed on disk | Notes |
|---|---:|---:|---|
| V1 Polity | 31 | 44 in `polity/book/src/` | 29 inventory rows (28 Displays + APP) + 2 unauthorised extra surfaces |
| V2 History | 29 | 28 in `history/book/src/` | Every title `PROPOSED`; no authorised catalog (`INV-HIS-VOL` `PLANNED` / `NOT_STARTED`) |
| V4 Economy | 30 | 38 in `economy/book/src/` | 12 duplicate numeric prefix families |
| English Support | 2 | 7 in `language/english/book/src/` | Numbers 02 to 05 absent; files 00, 06 to 10 exist while inventory row says `NOT_STARTED` |
| Pilot topic | 1 | `work/topics/history-1858/` | The only fully provisioned surface |
| Parked topic | 1 | `work/topics/polity-art136/` | Evidence stub only, no content file |
| V3, V5, V6 | 3 | 0 | No volume book directory present |
| Total | 97 | 117 chapter HTML files | Plus mirror layers, see section 3 |

## 2. Deliverable A: status, evidence, duplicate, missing, next gate

Full per-row detail is in the TSV. The roll-up:

| Column | Distribution across 97 rows |
|---|---|
| `title_status` | `AUTHORISED_INVENTORY` 61, `PROPOSED` 28 (all History files), `NO_AUTHORISED_LIST` 4, `UNAUTHORISED_EXTRA_SURFACE` 2, `PILOT` 1, `NOT_IN_FIRST_THREE` 1 |
| `claims` | `NONE_FOUND` on 94 rows. Only the 1858 pilot has a claim ledger (18 units, 17 `SOURCE_VERIFIED` at TEXTBOOK authority, E15 `INFERENCE`). Art136: all `PENDING_SOURCE` |
| `reviews` | Bound-to-bytes review records exist for exactly 1 surface (1858, 9 records). 92 rows: none bound. Inventory marks `INV-POL-APP` `AUDITED` but no review file naming those bytes is present in this working tree: keep as `DISPUTED` input for the release gate auditor |
| `rights` | `UNRESOLVED` on 97 of 97 rows |
| `tests` | `NOT_RUN` everywhere except the pilot (gate table A1 `BLOCKED`, A2 `NOT_RUN`, A3 `BLOCKED`, A4 `PARTIAL`, A5 `NOT_RUN`) and History 17 (`history/work/tests/test_history_acceptance.py` exists, never administered by this lane: `SCRIPT_EXISTS_NOT_RUN`) |
| `duplicate_status` | 16 rows carry a duplicate flag: 2 Polity extra surfaces (Display 01 second family), 12 Economy prefix families, 1 History numbering conflict marker on the volume row, 1 Polity Display 01 aggregate row |
| `missing_status` | `INV-POL-APP`: 4 named back-matter files absent from this tree. Economy F00, 27, 28, BACK: no reader files (`PLANNED`). English: numbers 02 to 05 absent. Art136: no content file. V3, V5, V6: no volume directory |

Next-gate summary (TSV column `next_gate`):

1. Polity Displays: owner canonical-family and count decision, then A1
   source work. APP: reconciliation of `AUDITED` claim against absent bytes.
2. History files: catalog ratification, then per-chapter evidence packs.
   Nothing may enter A2 before A1 has a claim ledger.
3. Economy: resolve 12 duplicate families, then Amendment 03 scoped checks.
4. English: disk-versus-inventory stocktake before any gate.
5. Pilot 1858: primary Act and Proclamation, charter decision on the
   seven-row matrix, AT run, re-keyed probes, rights, owner release.
6. Art136: official source acquisition. Remains parked.

## 3. Mirror layers (surface duplication beyond Display 01)

Observed on disk 2026-11-18:

1. All 44 `polity/book/src/` HTML files have byte-identical copies directly
   in `polity/book/`, plus `index.html` and `read.html` at that level.
2. `polity/` root and `polity/src/` carry a further 33-file layer in which
   Display 01 and Display 04 variants are byte-different from the
   `polity/book/src/` versions (see deliverable B memo).
3. Consequence: any whole-book link, twin, or coverage check must state
   which layer it scanned. The ledger row column `observed_surfaces` names
   layers explicitly.

## 4. Deliverable C: asset map per chapter (claims, evidence, visuals, twins, reviews, tests, rights)

Roll-up across the 117 chapter HTML files:

| Asset | Polity 44 files | History 28 files | Economy 38 files | English 7 files | Pilot 1858 | Art136 |
|---|---|---|---|---|---|---|
| SVG present | 43 svg across 6 Display rows; 22 of 28 Displays have zero svg | 26 svg; 8 files zero | 121 svg | 10 svg | 1 figure `fig-1858-matrix` | none |
| Adjacent `sr-only visual-twin` | 0 files | 20 files carry twin classes; 8 do not | 0 files | 0 files | 1 twin, six columns | none |
| Claim ledger | none | none | none | none | 18 units at r4 | register exists, all `PENDING_SOURCE` |
| Evidence packet with opened pages | none | none | none | none | yes, at superseded revision for Auditor 1 | no opened pages |
| Review bound to bytes | none | none | none | none | 9 records | none |
| Test administered | none | none | none | none | structural checks evidenced; screen reader `NOT_RUN` | none |
| Rights | `UNRESOLVED` | `UNRESOLVED` | `UNRESOLVED` | `UNRESOLVED` | `UNRESOLVED` | `UNRESOLVED` |

Plain statement of what is missing: book-wide, 116 of 117 chapter HTML
files have no claim ledger, no evidence packet, no bound review, no
administered test, and no rights decision. Twins are absent on 100 percent
of Polity, Economy, and English surfaces that carry SVGs. History is the
only volume with a twin practice, and 8 of its 28 files carry no visual at
all while 20 do.

## 5. Critical ledger findings (feed the scorecard, `04-QUALITY-SCORECARD.md`)

1. `CF-01` Zero rights resolution book-wide. Any release claim is invalid.
2. `CF-02` Display 01 teaches with at least four byte-different surface
   variants across three directories, plus a second file family. Canonical
   identity unresolved (deliverable B).
3. `CF-03` 22 of 28 Polity Displays ship SVG-less under an inventory that
   marks the volume `IN_DRAFT`, while the visual duty is defined by the
   charter only for the pilot. The duty set for Polity Displays is
   undefined: report as `NOT_RUN`, not as failure.
4. `CF-04` Economy and English carry 131 svg total with zero adjacent
   twins. Under the factory's own twin rule this is a critical
   accessibility structure gap for every served visual on those surfaces.
5. `CF-05` History file numbering contradicts the proposed H01 to H28
   architecture: file `17-great-revolt-1857.html` occupies slot 17 while
   architecture H17 is "British Expansionist Policies" and H20 is the
   Revolt. A learner-facing index built on either numbering silently
   misroutes. `DISPUTED`, do not auto-renumber.
6. `CF-06` `INV-HIS-VOL`, `INV-ECO-*` PLANNED rows, and `INV-ENG-REST`
   contradict disk reality (files exist). Inventory drift is itself a
   critical QA defect for the release gate.
7. `CF-07` The quarantined KB store is the only "claims" corpus at scale
   (205 rows, 41 chapter IDs). It may not enter any coverage numerator.

## 6. Known limitations of this pass

1. Counts are working-tree observations at dispatch time; the r4 frozen
   pair bytes are recorded in the pilot gate review and are not re-hashed
   by this lane.
2. The claim-token contract (`data-claim`) is defined prospectively in
   `05-BOOK-TEST-PLAN.md`; production files do not yet carry tokens, so the
   claim detector reports `NONE_FOUND` rather than zero-claim.
3. Review extraction for Economy (AUDITOR2 files under `economy/work/`)
   and Polity (`polity/audit/CH01, CH02`) exists as prose records but is
   not machine-bound to current file bytes; ledger marks these `NONE_BOUND_TO_BYTES`.
