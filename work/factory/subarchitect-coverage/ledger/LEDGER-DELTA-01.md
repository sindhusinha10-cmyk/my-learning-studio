# Ledger Delta 01: Twin Contract Correction

Date: 2026-11-18
Applies to: `ledger/READINESS-LEDGER-DATA.tsv` and `deliverables/E-CROSS-SUBJECT-CENSUS.md`

## Correction

The readiness ledger recorded `visual_twin_count` from a per-file class
count of `visual-twin`, without a placement test. After the lead decision
that adjacency is the canonical contract:

| Volume | Ledger value | Contract-corrected value | Meaning |
|---|---|---|---|
| History (28 files, 26 svg) | 20 files carry twin classes | 26 of 26 svg paired by adjacency | PASSES the contract; earlier 20 findings withdrawn |
| Economy (38 files, 121 svg) | 0 | 0 of 121 | twin absence, S1 |
| Language (7 files, 10 svg) | 0 | 0 of 10 | twin absence, S1 |
| Polity canonical (44 files, 43 svg) | 0 | 0 of 43 | twin absence, S1 |

## What did not change

Every other column of the readiness ledger stands: claim status, review
status, rights `UNRESOLVED` on all rows, missing-file rows, duplicate
families, and all gate states. No status was upgraded by this correction;
two History rows were downgraded from apparent defect to compliant.

## Reproduction

`python tests/serving_scan.py` for Polity layers;
`python tests/census_run.py` for History, Economy, Language. Raw output in
`qa-runs/`.
