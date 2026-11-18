# Quality Scorecard: Lanes, Coverage Percentages, and the Override Rule

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`

## 1. The controlling rule

**A score never masks a critical failure.** Any row with at least one open
critical failure is `HOLD` regardless of lane scores. A high average across
lanes is not a pass, is not a release candidate, and must never be quoted
as one. Coverage is not approval.

## 2. Critical failures (automatic HOLD, no weighting)

| ID | Critical failure | Detection |
|---|---|---|
| K1 | Unsupported claim in learner copy | `data-claim` token with no ledger row, or status outside the verified allowlist |
| K2 | Invented page number | Page cited without a physical PDF page and observed printed page pair; any `page = f(chapter_id)` pattern (the KB formula `page = (chapter_id + 1) * 15` is the reference example of this failure) |
| K3 | Fabricated artifact | Any source, quotation, review, approval, screenshot, or test result not traceable to a real producing task |
| K4 | Stale-hash review | Review naming a SHA other than the frozen artifact it certifies |
| K5 | Duplicate canonical conflict | Two byte-different surfaces teach one duty with no owner family choice |
| K6 | Missing chapter in an authorised list | Inventory row whose named files are absent |
| K7 | Visual without twin | `svg` present with no adjacent `sr-only visual-twin` on a surface whose visual duty is defined |
| K8 | Rights breach | Learner copy carrying text, page images, or quotations from a source with rights `UNRESOLVED` |
| K9 | Coaching handle or non-canonical authority in learner attribution | Token scan against the `AGENTS.md` canon list |
| K10 | Dash breach | Any U+2014 or U+2013 in a generated file (Python scan, not grep) |
| K11 | JS carrying teaching content | Any `script` dependency for content presence or ordering |
| K12 | Generated imagery as evidence | A raster or model-made scene presented as historical documentation |
| K13 | Unrun test called PASS | Any gate row citing a result with no administered record |

## 3. Lanes and weights (used only after K1 to K13 are clear for that row)

| Lane | Weight | What it measures | Current book-wide evidence state |
|---|---|---|---|
| L1 Source | 30 | claim to opened page binding, authority tier, extraction method | `PARTIAL` on 1 surface (pilot); `ABSENT` elsewhere |
| L2 Teaching | 20 | story spine, misconception design, transfer probes, boundary honesty | `NOT_RUN` book-wide (pilot A2 `NOT_RUN` with a defective probe key) |
| L3 Visual | 15 | visual duty met, twins, greyscale, markers | `DISPUTED` duty sets; twins `ABSENT` on Polity, Economy, English surfaces carrying svg |
| L4 Technical | 15 | static, no-JS, print, links, landmarks, dash scan | pilot `PARTIAL` (screen reader `NOT_RUN`; no `main` and no `contentinfo` landmark); `NOT_RUN` elsewhere |
| L5 Coverage | 10 | ledger accuracy, missing and duplicate surfaces | first pass delivered here; `DESIGNER_RUN` only |
| L6 Rights and release | 10 | rights rows, owner approvals, freeze hygiene | `UNRESOLVED` on 97 of 97 ledger rows |

Lane scores are recorded 0 to 4: 0 `NOT_RUN`, 1 `ABSENT`, 2 `PARTIAL`,
3 `EVIDENCED`, 4 `CLOSED`. There is no 4 without an independent runner.

## 4. Coverage percentages: what is computable today

Only denominators with defined duty sets may be divided. Everything else
prints as `NOT_RUN` with its raw numerator and denominator shown so the
reader can see the gap.

| Metric | Value | Reading |
|---|---|---|
| Surfaces with claim ledgers | 1 of 97 rows (plus art136 register stub) | roughly 1 percent, duty defined book-wide only for the pilot |
| Surfaces with bytes-bound reviews | 1 of 97 | pilot only |
| Surfaces with administered learner probes | 0 of 97 | `NOT_RUN`; the pilot instrument itself needs re-keying |
| Surfaces with resolved rights | 0 of 97 | 0 percent is a measured fact, not a gap |
| History titles authorised | 0 of 28 | all `PROPOSED` |
| Polity Displays with adjacent twins on their svg | 0 of 6 svg-carrying Display rows | twin count 0 across all 44 files |
| Inventory rows reconciled to disk in this pass | 97 of 97 ledger rows scanned | reconciliation exists only as `DESIGNER_RUN` |

## 5. Scorecard template (one row per chapter, filled by leads)

```text
surface_id | K1..K13 flags | L1..L6 states | override | verdict | runner | bytes
```

`verdict` values: `HOLD`, `REVISE`, `EVIDENCED_PARTIAL`, `CLOSED_PENDING_OWNER`.
`CLOSED_PENDING_OWNER` requires every lane at 3 or better, zero K flags, and
an independent runner that is not the artifact producer. Release itself
stays owner-only.

## 6. Reading of the current book state under this scorecard

1. Every volume row currently carries at least one of K6, K7, K8, or K13
   exposure, so the whole book is `HOLD` at row level.
2. The pilot is the only row with any lane at 3 or above (L4 structural
   evidence), and it carries open K flags at A1, A3, and rights, so it too
   is `HOLD`. Its honest label remains
   `TEACHING_AND_TECHNICAL_CLOSED`, unchanged by anything in this folder.
3. No average score is quoted in this workstream this cycle. With 94 rows
   having no defined duty set for teaching or visual lanes, any average
   would manufacture precision the evidence does not support.
