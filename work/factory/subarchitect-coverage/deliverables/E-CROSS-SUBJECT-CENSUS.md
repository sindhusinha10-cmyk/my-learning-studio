# Deliverable E: Cross-Subject Production Census (History, Economy, Language)

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`
Lead guidance: priority A, P0. Serving and content layers only. No source
archives, no PDFs. Stop-and-summarize threshold 200 findings per layer (not
reached). Coverage is not approval.

## 1. Inputs and method

1. Manifest: `ledger/CROSS-SUBJECT-MANIFEST.tsv`, 73 rows, same schema as
   the Polity manifest work (chapter_id, filename, title, layer,
   row_source, title_status). Economy canonical rows come from
   `book/CHAPTER-INVENTORY-01.tsv` surfaces only. History rows come from
   disk only and are `PROPOSED`; no catalog invented. Language keeps the
   one inventory-named file and records six observed files as
   `OBSERVED_OUTSIDE_INVENTORY`.
2. Checker: post-fix `tests/coverage_check.py` detectors, executed by
   `tests/census_run.py` per layer. Raw findings:
   `qa-runs/2026-11-18-CROSS-SUBJECT-CENSUS-RAW.tsv`.
3. Packet 4 feature scan extended to the three layers:
   `qa-runs/2026-11-18-PACKET4-EXTENSION-RUN.tsv`.

## 2. Checker results (exit semantics honestly stated)

The census wrapper is print-only and exits 0 by design; the citable
checker itself keeps its contract (exit 1 on findings, verified this cycle
by the fixture rerun: original 7 findings exit 1, adversarial 13 exit 1).
Findings per layer, all below the 200 stop cap:

| Layer | Files | Findings | DUP | NO_REVIEW | VISUAL (containment) | UNSUPPORTED | MISSING | BROKEN_LINK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| economy/book/src | 38 | 86 | 12 | 38 | 36 | 0 | 0 | 0 |
| history/book/src | 28 | 48 | 0 | 28 | 20 | 0 | 0 | 0 |
| language/english/book/src | 7 | 13 | 0 | 7 | 6 | 0 | 0 | 0 |
| Total | 73 | 147 | 12 | 73 | 62 | 0 | 0 | 0 |

`UNSUPPORTED_CLAIM` is zero because no production file in these layers
carries a `data-claim` token yet (0 tokens counted by direct scan); the
detector was armed against an empty claims set and correctly stayed quiet.
`MISSING_CHAPTER` is zero because every inventory-named Economy file is
present; the four generated inventory rows without reader files are
proposed as C-PROP-010 instead.

## 3. Twin contract clarification (the cycle's most important nuance)

The master transfer, section 2, rule 3, requires an "adjacent
`sr-only visual-twin`". My production contract (test plan section 3) says
"inside the figure". These diverge for the History layer:

| Reading | History | Economy | Language |
|---|---:|---:|---:|
| Containment (twin inside the figure element) | 0 of 26 paired | 0 of 121 | 0 of 10 |
| Adjacency (twin element immediately after the closing figure, or containing figure) | 26 of 26 paired | 0 of 121 | 0 of 10 |

Therefore:
1. History's 20 VISUAL_WITHOUT_TWIN findings are a placement-form deviation
   against my stricter contract, not twin absence. Filed as C-PROP-011
   pending a contract decision; counts above use containment and are
   labeled as such.
2. Economy and Language fail under BOTH readings. Their twin absence is
   S1 (C-PROP-001, C-PROP-002) regardless of the contract decision.

## 4. Feature scan (Packet 4 extension), same three layers

| Layer | Files | Script tags | Dash files | svg | svg missing title | svg missing desc | Broken links | Files without main landmark |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| economy/book/src | 38 | 0 | 0 | 121 | 38 | 39 | 0 | 38 |
| history/book/src | 28 | 0 | 0 | 26 | 0 | 0 | 0 | 28 |
| language/english/book/src | 7 | 0 | 0 | 10 | 2 | 2 | 0 | 2 |

Contrast with the Polity cycle: these three layers carry zero scripts,
zero dash breaches, and zero broken internal links. The Polity defects
do not generalize.

## 5. Top findings by class

1. `NO_REVIEW` 73 of 73: no bytes-bound review names any History, Economy,
   or Language chapter at current files (C-PROP-004).
2. Twin absence under every reading: 131 svg on Economy plus Language
   (C-PROP-001, C-PROP-002).
3. Duplicate canonical-versus-legacy families: 12 in Economy (C-PROP-003).
4. Contract divergence containment versus adjacency (C-PROP-011).
5. History numbering dispute persists (C-PROP-005).
6. Language inventory-versus-disk contradiction persists (C-PROP-009).

## 6. Proposed defect rows

`ledger/DEFECTS-PROPOSED.tsv`, 11 rows (S1 x2, S2 x4, S3 x5), each with
severity, exact path, observed fact, evidence command, and proposed owner
lane. Not merged anywhere; per guidance the shared register at
`F:\Code by Akshat\mppsc\work\factory\DEFECT-REGISTER.md` was not edited
and IDs will be assigned by the lead.

## 7. Boundaries honored

No git. No chapter edits. Frozen r4 pair untouched. Quarantined KB
untouched. No canonical count or catalog chosen. Every number computed
locally before any prose; no free-lane model was needed or used for this
deliverable (transcription by the designer directly, keeping call budget
for cases where the lead asked for it).
