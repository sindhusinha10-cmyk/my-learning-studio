# Lane Index and Final Status: Coverage and Quality

Task: `factory-subarch-coverage-20261118-d1`. This index is the entry point
for the lane. Coverage is not approval.

## Governance set

| File | Purpose |
|---|---|
| `00-CHARTER.md` | Scope, exclusions, independence, what counts as coverage |
| `01-TEAM.md` | Roles, caps, independence matrix, dispatch register |
| `02-COVERAGE-MODEL.md` | Six-layer map, denominators `INV`/`PROPOSED`/`OBS`, anti-invention rules |
| `03-READINESS-LEDGER.md` | Roll-up and critical findings across 97 rows |
| `04-QUALITY-SCORECARD.md` | K1 to K13 critical failures, lanes L1 to L6, override rule |
| `05-BOOK-TEST-PLAN.md` | Test families, contracts, regression discipline |
| `06-CRITIC-AND-BETA.md` | Critic and beta protocols, limits |
| `07-TASK-PACKETS.md` | Packets 1 to 8, dispatch register, lead guidance log |
| `08-LANE-INDEX.md` | This file |

## Deliverables

| ID | Path | State |
|---|---|---|
| A | `03-READINESS-LEDGER.md` plus `ledger/READINESS-LEDGER-DATA.tsv` | `DESIGNER_RUN` |
| A addendum | `deliverables/A-ADDENDUM-TWIN-CONTRACT.md` | `DONE`, adjacency contract |
| B | `deliverables/B-POLITY-DUPLICATE-AND-COUNT-AUDIT.md` | `DONE`, no count chosen |
| C | `deliverables/C-RELEASE-GATE-CHECKLIST-TEMPLATE.md` | `TEMPLATE_ONLY`, unapplied |
| D | `tests/coverage_check.py` plus `fixtures/` | `DONE`, 6 classes, suites 7 and 13 findings |
| E | `deliverables/E-CROSS-SUBJECT-CENSUS.md` plus `ledger/CROSS-SUBJECT-MANIFEST.tsv` | `DONE` |
| F | `deliverables/F-POLITY-SERVING-LAYER-ATTRIBUTION.md` | `DONE` |
| G | `deliverables/G-HUMAN-RUNNER-PACKET.md` | `PREPARED_NOT_ASSIGNED` |

## Registries

| Path | Content |
|---|---|
| `ledger/DEFECTS-PROPOSED.tsv` | 19 proposed rows, C-PROP and P-PROP, shared register untouched |
| `ledger/LEDGER-DELTA-01.md` | Twin contract correction, History downgraded to compliant |
| `qa-runs/DEFECT-REGISTER-01.md` | QA-D1 and QA-D2, fixed pending human confirmation |
| `scripts/` | `build_readiness_ledger.py`, `free_model_runs.py` |
| `tests/` | `coverage_check.py`, `census_run.py`, `serving_scan.py`, `feature_check.py` |

## Measured state at handoff

1. Rights `UNRESOLVED` on 97 of 97 readiness rows; administered human
   probes 0; bytes-bound reviews only for the pilot.
2. Twins under the adjacency contract: History 26 of 26 paired; Polity 0 of
   43 canonical; Economy 0 of 121; Language 0 of 10.
3. Broken links: canonical Polity layer 0; root generation 68 phantom; two
   archive css; two mirror index.
4. Counts 29, 39, 42 unresolved and owner owned (D7). No catalog ratified.

## Standing NOT_RUN

Print CSS conformance, assistive technology runs, human learner probes,
claim extraction in production copy, root generation deprecation plan.
