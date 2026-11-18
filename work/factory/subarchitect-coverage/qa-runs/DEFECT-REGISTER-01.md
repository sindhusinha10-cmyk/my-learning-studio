# Defect Register 01, Coverage Checker

| ID | Defect | Evidence | Severity | Owner action |
|---|---|---|---|---|
| QA-D1 | WEAK REVIEW MATCHING: the NO_REVIEW detector uses substring matching on the chapter base name, so a review that targets a wrong file but contains the prose word "union" silences the missing-review finding for 06-union.html | adversarial run A4, `qa-runs/rerun-workdir-r1/adversarial-output.txt`, real output shows no NO_REVIEW line although 06-union.html had no true review | Medium (false accept on a gate input) | Designer to require review records to match the exact filename stem as a Target line, then re-run the full fixture suite before citing any future result (rule 5.3 of the test plan) |
| QA-D2 | Detector detail text prints "figures seen: N" even for svgs outside figures, mildly confusing | same run, A1 output line | Low | Cosmetic fix bundled with QA-D1 |

Fix policy: the tester does not fix; these are filed to the designer. The
checker is NOT citable for production layers until QA-D1 is fixed and the
fixture suite is re-run green-to-known-defects.

## Status update (designer, 2026-11-18)

| ID | Status | Evidence |
|---|---|---|
| QA-D1 | FIXED_PENDING_INDEPENDENT_CONFIRMATION. Review detection now requires an exact filename or stem token on a `Target:` line. Original suite unchanged at 7 findings exit 1; adversarial suite moved from 12 to 13 findings: 06-union.html NO_REVIEW now fires despite the prose-word decoy. Log: `qa-runs/2026-11-18-checker-postfix-rerun.log` | real rerun output, same thread |
| QA-D2 | FIXED. Detail text now states in-figure, twinned, and outside-figure counts explicitly; loose svgs outside figures count as unpaired (behaviour preserved) | same log |

Regravitation rule 5.3 applied: the checker is citable for production
layers from this rerun forward. The confirmation label is not
`INDEPENDENT_RUN`; a human lead runner still owes one replication.
