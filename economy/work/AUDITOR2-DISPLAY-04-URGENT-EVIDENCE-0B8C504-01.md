# Auditor 2 Urgent Evidence Review: Economy Display 04

**Audited head:** `0b8c504260f8134278f5678d0a7743081b0248b3` on `arena/861081c9-mp`.
**Scope:** First inspection of `economy/book/src/04-poverty-work-human-development.html` and the RR-20 return. This is not a full display audit.
**Verdict:** `PATCH REQUIRED`. No unit is accepted.

## Source backed MPI defect

The E04-S1 SVG at lines 89 to 101 describes a person as MPI poor when deprived in a dimension and describes MPI non-poor as not deprived in any dimension. Both labels are misleading. An individual can have some weighted deprivations without reaching the multidimensional poverty cutoff. Under the specified national method, identification depends on a weighted deprivation score and the cutoff, not simply any deprivation.

Opened primary sources:

1. NITI Aayog, *National Multidimensional Poverty Index: A Progress Review 2023*, publication page and report text, https://www.niti.gov.in/node/868. The methodology explains India's national cutoff of one third of weighted indicators. Report PDF: https://www.niti.gov.in/sites/default/files/2023-08/India-National-Multidimentional-Poverty-Index-2023.pdf. Reopen the method and indicator tables at exact PDF pages before revising the served source note.
2. NITI Aayog, *Multidimensional Poverty in India Since 2005-06*, 2024 discussion paper, PDF pages 2 to 3, https://www.niti.gov.in/sites/default/files/2024-01/MPI-22_NITI-Aayog20254.pdf. It distinguishes the global ten indicator index from the national twelve indicator index and explains MPI as headcount multiplied by intensity. Do not mix projections with observed survey values.

**Kilo:** Correct the SVG, alt description, prose and text twin. Include a clearly labelled original example with a weighted score below the cutoff but nonzero deprivation, another at the cutoff, and a third above it. Verify indicator weights and classification from the specific method used. Test each case independently. Do not copy source examples. Obtain human visual and print review and the exact built asset mapping before any proofed status.

## Other first pass findings

- E04-S2 SVG description around lines 118 to 145 says the Gini is the area between the Lorenz curve and equality line, while the adjacent text states a ratio. The scalar coefficient is not the raw area alone. State the denominator and units, check curve and axes, and provide a valid text twin and source.
- E04-S3 description around lines 159 to 193 presents usual status and current weekly status as branches of the unemployed, and omits self employment from the depicted employed categories. Investigate actual PLFS classifications and reference periods from an opened official source. Assessment approaches are not automatically mutually exclusive categories. Do not mark this a verified flowchart before repair.
- E04-S4 describes directional movement from low wage to high wage districts as a general pattern, without a deposited data source or qualifications. Distinguish a conceptual scenario from a measured migration flow, and avoid treating wage difference as the only reason for migration.
- RR-20 and the progress return say no economics textbook is deposited. `economy/work/AUDITOR2-DISPLAY-03-INDEPENDENT-REVIEW-9BE675B-01.md` records two actual opened textbooks and hashes. A blanket absence assertion is false, although suitability for each poverty and employment claim still requires reopening actual chapters. Current official sources remain a separate requirement.
- All four SVGs use 20 units in a 1200 unit viewBox. At a 640 CSS pixel render width this is approximately 10.67 pixels, below the Economy rendered 11 pixel floor. Measure actual responsive and print output, contrast and text overflow rather than relying on source font declarations.

## Current checks

At the audited head the Economy test suite exited 1 with two failures out of 37. The strict audit exited 1 with seven open gates and four chapter drafts. `python3 economy/work/speckit_unit_check.py --unit SKU-CH04 --mode implementation` exited 1 with 12 findings. The English checker exited 1 with 23 findings. These are not acceptance.

## RR-17 and RR-18 path change

The concurrent Kilo commit `9bc18ad` changed previously nonexistent markdown paths to existing PDF paths. This resolves only the pathname mismatch. It does not establish that those PDFs and exact passages were actually opened, that all claim to page mappings exist, or that the claims are correct. Reopen by hash and precise page, verify any official data separately, and return the evidence before declaring the D1 findings closed.

## Required return

Fix the first failure, use isolated negative fixtures and a passing control, then rerun the complete affected acceptance sequence, unit tests, scoped CH04 check, strict audit and rendered proof. Give exact changed files, full pushed content commit, opened source locators, outputs and human review. Preserve active handoffs and do not count a prototype as a served asset. Auditor 2 independently reruns before any acceptance.
