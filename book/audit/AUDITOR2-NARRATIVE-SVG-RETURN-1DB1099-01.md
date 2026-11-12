# Auditor 2: Narrative SVG and Economy handover

Date: 2026-10-25. Status: RETURN FOR CORRECTION, NOT ACCEPTED.

## Baseline and limitations

The active branch `arena/861081c9-mp` points to `9bb93b63b68eb6251a5e30ddba6232f0f4cb03a2`. It does not contain the Economy volume, the 16 narrative assets, the named blueprint, or the three requested test paths. The fetched remote tracking tip `1db10998614ac455b4312005a49500479f4baa0f` contains them and was inspected in a detached worktree. This is a review of that remote snapshot, not proof that these files exist on the active tip. The repository is shallow; ancestry between the two tips is not established. Do not reset or force-push to reconcile them. Coordinate with the Chief and Kilo to establish the intended shared baseline and preserve the untracked Polity work.

No message was sent to Kilo and no Kilo implementation was supervised or verified. The instructions below are a handover, not evidence of implementation. No production HTML was edited. SVG text and XML inspection does not substitute for full fact checking, browser rendering, print proof, screen-reader review, or complete text-twin verification. None of the assets or displays is accepted on this evidence.

## Regression evidence

On active `9bb93b6`, the exact commands were run:

| Command | Outcome |
|---|---|
| `python book/auditor2-regression/scan_retest_399a52a.py` | Exit 2, script absent. |
| `python -m unittest discover -s economy/work/tests` | Exit 1, start directory absent. |
| `python tools/check_english.py` | Exit 2, script absent. |

On detached `1db1099`, the corresponding commands using `python3` returned: narrow scanner exit 0 and zero findings; 37 Economy unit tests passed; English checker exit 0, seven pages and 16 stations, zero findings. These are not active-tip results and do not establish factual or visual compliance. Separately, `python3 economy/work/audit_economy.py` returned exit 1 with 1,233 reported gate failures. Findings are not equivalent to distinct defects or rejected stations.

A separate UTF-8 scan of tracked files in the detached snapshot, excluding binary and files over 5 MB, found 17,019 em/en dash characters in 298 files. This broad repository inventory includes research and source material, and is not a served-page dash count. The English checker result must not be represented as a repository-wide zero-dash result.

## Matrix and placement checks

All 16 files in `economy/assets/generated/infographics/narratives/` parsed as XML and had `viewBox="0 0 1200 675"` at `1db1099`. Six lack an SVG title and `role=img`: E03, E04, E13, E14, E21 and E23. A title alone is insufficient: supply an accurate description and unique, resolved accessible references, including after inlining.

The following first-title-text search identifies likely existing copies, not a complete DOM or text-twin audit. Section identifiers are the nearest preceding section. Compare against the exact section 4.1 target and inspect HTML structure before editing.

| Asset | Required display and station | Observed first-title match |
|---|---|---|
| E01-P01 | `01-national-income-aggregates.html`, E01-S1 | Same file, E01-S1b, not E01-S1. |
| E01-P02 | `01-national-income-aggregates.html`, E01-S3 | Same file, E01-S3b, not E01-S3. |
| E02-P01 | `02-price-indices-and-macro-stability.html`, E02-S1 | No title-text match. |
| E03-P01 | `03-growth-planning-structural-change.html`, E03-S4 | No title-text match. |
| E04-P01 | `04-poverty-work-human-development.html`, E04-S2 | No title-text match. |
| E05-P01 | `05-budget-tax-expenditure.html`, E05-S3 | No title-text match. |
| E06-P01 | `06-deficits-debt-fiscal-federalism.html`, E06-S2 | Same file, E06-S1b. |
| E07-P01 | `07-money-inflation-rbi.html`, E07-S3 | Same file, E07-S1b. |
| E08-P01 | `08-banking-markets-inclusion.html`, E08-S3 | Same file, E08-S1b. |
| E12-P01 | `12-food-security-allied-livelihoods.html`, E12-S2 | No title-text match. |
| E13-P01 | `13-industrial-policy-disinvestment.html`, E13-S2 | No title-text match. |
| E14-P01 | `14-infrastructure-logistics.html`, E14-S3 | No title-text match. |
| E16-P01 | `16-external-sector-bop-forex.html`, E16-S1 | No title-text match. |
| E18-P01 | `18-mp-agriculture-water-food.html`, E18-S3 | Match in alternate `18-mp-agriculture-irrigation.html`, E18-S1b. |
| E21-P01 | `21-mp-tribal-rural-economy.html`, E21-S2 | No title-text match. |
| E23-P01 | `23-mp-public-finance-administration.html`, E23-S2 | No title-text match. |

All target filenames in this table were present in the reviewed snapshot. A title-text miss does not exclude an altered copy. Do not rename alternate files or paste unchecked graphics into target pages. Correct the generator and regenerated assets together, then place one validated inline SVG in each prescribed station inside `div.svg-wrap`. Reconcile duplicate IDs and existing figures, preserve content, and provide an adjacent complete text twin.

## Per-asset content returns for Kilo

1. E01-P01: GDP at market prices is not generally equal to GVA at basic prices. Add net product taxes; label the wheat example as zero net product taxes if equality is intended. Replace the obsolete current 2011-12 base claim. Recheck the inline copy as well as generator and asset.
2. E01-P02: Clearly distinguish a hypothetical base from the current 2022-23 national-accounts base. Unchanged output does not establish that no job was created. Explain real output and employment separately.
3. E02-P01: The depicted CPI 2012 basket and 45.86% food weight are old-series facts, not the required 2024-base CPI. Rebuild the 12-division comparison from the new official series. A high previous base does not automatically determine current inflation; demonstrate the conditional ratio. Avoid saying imported crude appears immediately in CPI.
4. E03-P01: 1991 licensing was not abolished for every industry. RBI history notes exceptions. Date separately later changes to reserved industries and FEMA; substantiate ICOR numbers and causal claims. Label the dialogue as hypothetical.
5. E04-P01: 36.57% minus 20.63% is 15.94 percentage points, not a 15.94% relative drop. Source and date the MP estimates, population count and district ranks; do not assert scheme causation without a defensible evaluation. MPI cutoff is at least one-third of weighted deprivation; MPI equals headcount times intensity.
6. E05-P01: Disinvestment is incorrectly listed under non-tax revenue receipts. Place it under the appropriate miscellaneous capital receipt category and check the current Budget receipt tables. Revenue expenditure is not synonymous with consumption. Date and source multiplier and deficit-target assertions.
7. E06-P01: `g > r` does not automatically reduce debt-to-GDP with any primary deficit. Define rates, period and ratios; give the exact discrete identity with consistent timing or clearly label an approximation. Include primary balance and other debt flows. Do not guarantee sustainability merely because borrowed capex may raise growth. Verify dated debt figures.
8. E07-P01: The inflation-target failure report goes to the Central Government, not Parliament. The test concerns average inflation beyond a tolerance threshold for three consecutive quarters. Transmission lags and loan-rate changes are illustrative, not guaranteed. Correct both the asset and existing inline copy.
9. E08-P01: Distinguish a hypothetical liquidity mismatch from verified IL&FS events. The 90-day label and 3-to-6-month maturity need reconciliation. Verify default amount, dates, board resolution and applicable NBFC liquidity rules; avoid claiming the entire bond market froze overnight.
10. E12-P01: Separate availability, access and biological utilisation; a stock figure is hypothetical unless sourced and dated. Verify Sen's exact quotation and context or paraphrase without quotation marks. Date and source NFSA entitlements and scheme extensions.
11. E13-P01: The graphic explicitly teaches 2020 thresholds as its operative classification, but the ministry revised them effective 1 April 2025. New investment/turnover ceilings in crore are micro 2.5/10, small 25/100 and medium 125/500. Revise the example and eliminate the claimed universal five-to-one ratio. Verify export exclusions and transitional benefits against the operative notifications.
12. E14-P01: The seven listed engines include mass transport, consistent with the cited PIB release. This positive check does not validate the undated logistics costs, portal counts, MMLP claims, projections or dialogue. Source and date each, and distinguish targets from outcomes.
13. E16-P01: RBI history states 47 tonnes went to Bank of England in July 1991; Japanese bilateral assistance was separate. Remove Bank of Japan from the gold pledge. Label reconstructed dialogue and verify any exact quotation. Date reserve figures; remove the universal CAD sustainability threshold and explain financing and risk conditions.
14. E18-P01: The example promises the full MSP minus mandi price unconditionally and asserts trader cartelisation. Verify the specific historical MP scheme rules, eligible crops, model price, payment limits, dates and evidence before teaching these claims. Clearly mark any worked example as hypothetical.
15. E21-P01: Central PESA section 4(i) provides consultation at the specified level before specified acquisition and rehabilitation; sections 4(k) and 4(l) require recommendations for specified minor minerals. They do not create the stated blanket consent for all land acquisition and mining. Verify separate MP rules before making MP-specific claims. Check minor forest produce ownership, tendu rates, value shares and geographical coverage with official instruments.
16. E23-P01: A summary incorrectly implies all state borrowing needs Centre consent; Article 293(3) has the outstanding central loan or guarantee condition, which the graphic itself later mentions. Date 15th Finance Commission devolution as historical rather than current. The MP scheme portal currently displays Rs 1,500 monthly, while the graphic says Rs 1,250; confirm the effective order and date. Verify fiscal and debt ceilings against applicable MP legislation and current budget documents.

## Displays 24 to 26 and completion protocol

The inspected D24, D25 and D26 pages have print CSS, but CSS presence is not a print proof. D24 has six inline SVG elements. D25 and D26 have none, so meaningful evidence-led visual and adjacent text-twin work remains. Each of the three pages contains six `Not deposited` source markers; resolve or transparently retain them as pending, not verified data. D25 headings repeat section numbers. D26 requires actual dated Union and MP Budget and Economic Survey evidence, RBI and NSO releases, release status, source tables, and a separation of 2020 to 2024 from post-2024 developments. This is a targeted readiness check, not a station-by-station acceptance review.

Kilo should return `DEV_DONE` only after implementing the fixes in the agreed branch, with commit and exact paths, source and effective dates, regenerated and inline SVG consistency, all station anchors, complete adjacent twins, and D24 to D26 source-gap disposition. Add negative tests for the specific wrong GVA identity, 2020 MSME as current, 45ZN recipient, disinvestment classification, PESA blanket consent, and debt ratio automatic fall. Run the three named commands plus the wider Economy audit; report full counts and remaining failures honestly. Inspect HTML5 structure, scripts, event handlers and external SVG references, duplicate IDs and accessibility references. Provide A4 and grayscale print proofs, small-screen readability, and keyboard/screen-reader evidence. Auditor 2 must independently retest before any `ACCEPTED` status.

## Official verification references

- NSO, 27 February 2026, new national accounts base 2022-23: https://www.mospi.gov.in/uploads/latestreleasesfiles/1772189988424-Press%20Note%20on%20New%20Series%20of%20GDP%20Estimates%20with%20Base%20Year%202022-23_27022026.pdf
- NSO, 12 February 2026, CPI base 2024 and 12 divisions: https://mospi.gov.in/uploads/latestReleases/latest_release_1770891893893_6b458c0a-c327-4fef-a554-41131ea67273_Press_Relase_of_CPI_for_Jan26.pdf
- Ministry of MSME annual report 2025-26, section 1.2.4: https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf
- RBI history, chapter 12, 1991 gold and industrial licensing: https://rbidocs.rbi.org.in/rdocs/content/PDFs/Chapter12_04122018.pdf
- RBI, inflation-target failure report to Central Government: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=20202
- PESA Act 1996, section 4: https://tribal.nic.in/actRules/PESA.pdf
- Union Budget 2026-27, Key to Budget Documents: https://www.indiabudget.gov.in/doc/Key_to_Budget_Document_2026.pdf
- NITI Aayog MPI discussion paper, definitions and limitations of interpolated estimates: https://www.niti.gov.in/sites/default/files/2024-01/MPI-22_NITI-Aayog20254.pdf
- PIB, PM Gati Shakti seven engines, 9 June 2022: https://www.pib.gov.in/PressReleasePage.aspx?PRID=1832635&reg=48&lang=2
- MP Ladli Behna official portal and linked orders: https://cmladlibahna.mp.gov.in/home.aspx

These sources support the narrow statements attributed to them, not every number or implementation claim in the graphics. Official MP Budget and Economic Survey, operative MP PESA and Bhavantar orders, and additional current RBI and NSO releases remain to be checked.

## Follow-up verification at fetched branch tip 56b256a

The branch was fetched again and full history established that `9bb93b6` is an ancestor of `56b256a33a737da0b6717bee9ad97a9fa7a99716`. The active checkout remains at `9bb93b6`: a fast-forward would overwrite numerous untracked Polity paths, so it was not attempted. The following suite was run in a clean detached worktree at the fetched tip, not in the active checkout.

- `python book/auditor2-regression/scan_retest_399a52a.py`: exit 0, 0 narrow findings.
- `python tools/check_english.py`: exit 0, 7 pages, 16 stations, 0 findings.
- `python -m unittest discover -s economy/work/tests`: exit 0, 37 tests passed.
- All 16 narrative SVGs parsed, with viewBox `0 0 1200 675`. No script, foreignObject, animate, animateTransform, set, or event-handler attributes were detected by this limited XML scan. Six files E03, E04, E13, E14, E21, E23 still lack title, description and role. This scan does not establish absence of every external reference, full static compliance, accessibility or legibility.
- `git diff 1db1099 56b256a` showed no changes to the narrative directory, Economy HTML, matrix blueprint, English checker or Economy test directory. Thus the per-asset and placement findings above still apply to the fetched tip. The broader Economy gate was not rerun at this tip; its 1,233 findings are the earlier `1db1099` result only.

No display or asset is accepted from these checks alone. The English checker does not establish content accuracy or full coverage. The handover has not been communicated to Kilo.

## Accessibility and print recheck at fetched tip 070dfaf

Fetched `070dfaf625c569bfcb40350ad17afb64c12432b9`, which includes `40ffc27737642fb14fbc96889c6cd4a008c42c96`. Full history confirms the active local tip is an ancestor, but 47 untracked file paths overlap the update. To prevent data loss, no pull or fast-forward was performed. Tests ran in a detached worktree at the fetched tip.

- `python book/auditor2-regression/scan_retest_399a52a.py`: exit 0, 0 narrow findings.
- `python tools/check_english.py`: exit 0, 7 pages, 16 stations, 0 findings.
- All 16 SVGs parse as XML; all have `viewBox="0 0 1200 675"`, `role="img"`, nonempty title and description, and root `aria-labelledby` referencing those elements exactly once within the individual file. No duplicated IDs within an individual asset were observed. A limited XML scan found no script, foreignObject, animate, animateTransform, set, or on-event attributes.
- The six patched descriptions for E03, E04, E13, E14, E21 and E23 are generic filename-derived phrases, not substantive explanations of mechanisms or the information in the graphic. They do not replace complete adjacent text twins. Review all descriptions for accuracy, including after correcting the economic content.
- The generator `economy/assets/source/generate_story_infographics.py` still defines those six SVG roots without the accessibility metadata. Regeneration can remove the new tags. Update the generator as well as outputs and add regression coverage. `tools/fix_svg_accessibility.py` is a separate post-processing script, not proof that generation retains the fix.
- Each file has a responsive viewBox but fixed intrinsic width 1200 and height 675. The inspected D01, D06, D07 and D08 HTML includes `svg { width: 100%; height: auto; }` and print CSS. This is not proof of all placements or printed legibility. E04, E13 and E14 contain text sized 11 SVG units; at an illustrative 170 mm figure width this scales to about 4.4 points. Verify actual layout at A4 and the intended book trim, and redesign or split dense figures where necessary.
- Browser rendering, print-to-PDF, grayscale, clipping, contrast, screen-reader behaviour, document-wide inline ID uniqueness and adjacent complete text twins were not verified. Previous substantive errors and station-placement findings remain open. Do not mark the figures accepted until corrected and independently retested.
