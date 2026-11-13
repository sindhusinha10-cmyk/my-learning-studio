# Auditor 2: Economy ten-gate triage at c40ae4d

Status: RETURN FOR CORRECTION. No display accepted. Scope: fetched branch tip `c40ae4db62a7d56387d652fadc82e4feeec5438c`; the active branch checkout is still `9bb93b6`. Its 46 overlapping untracked files prevent a safe fast-forward, so the fetched tip was examined in a detached worktree. No production HTML was edited. This is a first-failure and mechanical triage, not a completed station-by-station ten-gate review or full numerical verification.

## Requested test suite

- `python book/auditor2-regression/scan_retest_399a52a.py`: exit 1, one finding: `economy/book/src/21-mp-tribal-rural-economy.html`, SVG 3, mismatched tag at SVG-relative line 72 column 144.
- `python tools/check_english.py`: exit 0, 7 pages, 16 stations, 0 findings. This is a scoped test, not English content certification.
- `python -m unittest discover -s economy/work/tests`: exit 0, 37 tests passed.
- Additional `python economy/work/audit_economy.py`: exit 1, 1,497 reported gate failures, including unregistered numerical values. This is a count of tool findings, not a count of unique defects or failed stations. It reports 68 of 156 architecture station anchors, 0 of 156 visual rows proofed, 0 of 104 Tier A handwritten slots completed, and 0 stories accepted. The tool covers more than Displays 01 to 23.

## Per-display preliminary triage

The table uses the older `STATION-COVERAGE-LEDGER-01.tsv` required home and checks its six literal station `id` values, raw Unicode dash characters, and presence of `@media print`. It does not decide whether a station is substantively complete, whether figures are printable, or whether numbers are true. D13 to D23 contain alternate filenames and topic assignments; reconcile with the blueprint matrix and Chief before migrating material or replacing any file.

| Display | Ledger home in `economy/book/src/` | Expected IDs found | Raw dash count | Print rule present |
|---|---|---:|---:|---|
| 01 | `01-national-income-aggregates.html` | 6/6 | 0 | yes |
| 02 | `02-price-indices-and-macro-stability.html` | 6/6 | 0 | yes |
| 03 | `03-growth-planning-structural-change.html` | 6/6 | 0 | yes |
| 04 | `04-poverty-work-human-development.html` | 4/6 | 0 | yes |
| 05 | `05-budget-tax-expenditure.html` | 3/6 | 0 | yes |
| 06 | `06-deficits-debt-fiscal-federalism.html` | 3/6 | 0 | yes |
| 07 | `07-money-inflation-rbi.html` | 6/6 | 0 | yes |
| 08 | `08-banking-markets-inclusion.html` | 3/6 | 0 | yes |
| 09 | `09-land-agriculture-climate.html` | 5/6 | 0 | yes |
| 10 | `10-agri-inputs-institutions-innovation.html` | 3/6 | 0 | yes |
| 11 | `11-agri-markets-value-chains.html` | 2/6 | 0 | yes |
| 12 | `12-food-security-allied-livelihoods.html` | 3/6 | 0 | yes |
| 13 | `13-industry-msme-jobs.html` | 0/6 | 0 | yes |
| 14 | `14-infrastructure-energy-logistics.html` | 0/6 | 0 | yes |
| 15 | `15-services-digital-tourism.html` | 0/6 | 0 | yes |
| 16 | `16-external-sector-global-order.html` | 0/6 | 0 | yes |
| 17 | `17-mp-macro-profile.html` | 0/6 | 0 | yes |
| 18 | `18-mp-agriculture-water-food.html` | 0/6 | 0 | yes |
| 19 | `19-mp-industry-msme-investment.html` | 0/6 | 0 | yes |
| 20 | `20-mp-natural-resources.html` | 0/6 | 0 | yes |
| 21 | `21-mp-human-development-skills.html` | 0/6 | 0 | yes |
| 22 | `22-mp-rural-urban-tribal-economies.html` | 0/6 | 0 | yes |
| 23 | `23-mp-public-finance-administration.html` | 0/6 | 0 | yes |

## Ten-gate return

1. **Zero dash:** The 23 ledger homes above have no raw em or en dash characters. This is not a repository-wide or entity-decoded scan; alternate files and external assets require their own check. Do not equate it to full publication clearance.
2. **Static:** Limited text search for script, canvas, animation, foreignObject and common inline event handlers across numbered HTML returned no matches. It is not a full CSS, event-handler or external-dependency audit.
3. **Numbers:** FAIL/PENDING. Automated census reports numerous unregistered values. Both required source reconciliation and independent fact-by-fact review are incomplete. Examples are below. A 2024-25 source cannot establish every historical, legal, later-current or illustrative value; use the correct primary source and vintage per claim.
4. **Station IDs and headings:** FAIL/PENDING. The table shows missing literal ledger IDs in D04 to D06, D08 to D23. The directive requests `data-station` attributes and four exact phase classes; the existing blueprint and ledger use another structure. These contracts and chapter mappings conflict, so do not silently rename files. Reconcile with the Chief, then independently inspect heading semantics and unique IDs.
5. **SVG XML and accessibility:** FAIL. The narrow scanner locates malformed D21 inline SVG 3: line 230 closes a `tspan` with `</td>` rather than `</tspan>`. Also inspect nested `figcaption` elements around lines 95 and 148: HTML captions belong inside the enclosing figure, not inside SVG groups. All 16 standalone narrative assets parse with required viewBox, role, nonempty title/desc and internally resolved title/desc references. Six previously generic standalone descriptions were improved in `dcf226b`; however the E21 inline copy at lines 159 to 161 still contains the old generic description. Check all inline copies and unique document-wide IDs against the corrected assets. SVG metadata does not establish a complete text twin or content accuracy.
6. **Four-phase scaffolding:** FAIL under the directive's literal `phase-trigger`, `phase-mech`, `phase-outcome`, and `phase-trap` class requirement: none of those strings occurred in the 23 ledger homes. A string scan does not prove the conceptual phases are absent. Resolve the representation contract and inspect every station rather than adding empty wrappers.
7. **Canonical source attribution:** PENDING. Broad gate reports zero verified official-source rows. Open primary sources, record exact table/page and release vintage per figure, and reject unsupported claims even where a source name appears.
8. **MP specificity:** PENDING for each station; presence of the state name alone would not establish meaningful, supported comparison.
9. **Mains answers:** PENDING; the broad harness reports no completed Tier A handwritten slots. The prompt prescribes tight word counts that conflict with the standing requirement to preserve sufficient explanation. Obtain a Chief ruling and do not truncate facts to satisfy a mechanical limit.
10. **Print:** PENDING. `@media print` presence does not prove page-break behaviour, legibility, contrast, grayscale or A4 and book-trim rendering. Some narrative graphics contain 11-unit text, approximately 4.4 pt at a 170 mm printed width. Browser, PDF, screen-reader and human proof were not performed.

## Quantitative source check and open exceptions

- The official Union Budget at a Glance 2024-25, summary paragraph 6 and aggregate table rows 9, 13 and 17, reports 2024-25 Budget Estimates: total expenditure Rs 48,20,512 crore, capital expenditure Rs 11,11,111 crore, fiscal deficit Rs 16,13,312 crore and 4.9% of GDP. These are estimates, not outturns. Source: https://www.indiabudget.gov.in/budget2024-25/doc/Budget_at_Glance/budget_at_a_glance.pdf
- The official MP Economic Survey 2024-25 location `https://mprna.mp.gov.in/uploads/files/E-Survey_2024-25_English_small.pdf` returned HTTP 500. It has not been opened, so no claim is certified against it. The local Economy dossier concerns an earlier MP survey and explicitly says official primary page pinpoints are pending.
- The protocol's numerical matrix itself must not be treated as a primary source. Its 2.30 crore MP and 24.82 crore India MPI exit figures and 41.34% to 15.10% figures need their periods and estimation method checked. NITI's 2024 discussion paper abstract identifies 2.30 crore and 24.82 crore as 2013-14 to 2022-23 interpolated/extrapolated estimates, not direct 2015-16 to 2019-21 counts. Its discussion reports 1.36 crore MP for the latter comparison. https://www.niti.gov.in/sites/default/files/2024-01/MPI-22_NITI-Aayog20254.pdf
- D21 inline graphic line 228 states mandatory consent for land acquisition and mining; line 231 characterises minor minerals as consultation. Central PESA section 4(i) specifies consultation for specified acquisition and rehabilitation; 4(k) and 4(l) require prior recommendation for specified minor-mineral decisions. Examine relevant MP rules separately; do not assert blanket consent. https://tribal.nic.in/actRules/PESA.pdf
- D21 inline graphic line 225 claims TRIFED pays Rs 2,500 per 100 tendu leaves. Its source, unit, timing and implementing agency are unverified and the unit is especially suspect. Quarantine the claim pending official documentation.
- D23 ledger home lines 46 to 47 and 141 give undated MP debt ratios and devolution totals without opened source pages; withhold until the original state budget, Finance Commission tables and correct periods are reconciled. Do not substitute the Union Budget for MP financial accounts.
- Prior identified issues in GDP/GVA, CPI base, budget receipt classification, debt dynamics, inflation-target failure report and 2020 MSME thresholds need rechecking in both standalone and newly inline copies. A change in metadata is not a factual correction.

## Implementor return

Kilo: fix the D21 malformed closing tag and invalid nested captions; compare every inline narrative copy with its source asset; correct economic and legal claims using official evidence; repair the generator so metadata and content persist after regeneration; add a negative XML fixture and data-vintage tests. Reconcile station homes with the Chief rather than moving content blindly. Provide complete adjacent text twins and proof at mobile, A4, grayscale and book trim. Rerun all three requested commands and the broad audit; report the full remaining failure list and source/page ledger. `DEV_DONE` is not `ACCEPTED`.
