# Auditor 2 comparative return: Economy and imported reference

Baseline: fetched branch `arena/861081c9-mp` at `7b75487ccd9f1487a8025354383fbcbab7648f1b`. Status: RETURN FOR CORRECTION, NOT ACCEPTED.

The active checkout remains at `9bb93b6`; 46 untracked paths overlap the fetched branch update. This review used a detached worktree and did not alter production HTML or imported PDFs. An independent full page-by-page study and all-station fact verification have not been completed. Do not treat the 1,861-line gap report, its page labels, a keyword match, or this limited review as proof of full coverage.

## Reference inventory and sampled evidence

All 16 imported PDFs were opened with PyMuPDF. They contain 508 pages in total, and every page returned more than 30 extractable text characters. This is a document inventory and text-availability check, not a substantive reading of 508 pages. Selected pages inspected:

- National Income PDF pages 7 to 9: production, income and expenditure approaches and an intermediate-input example.
- Money PDF pages 14 to 16 and 19: reserve money, a reserve-ratio example, multiplier and multiple-choice examples.
- Taxation PDF pages 24 to 26: input tax credit example, including Rs 18,000 credit against Rs 27,000 output tax.
- Budget and Fiscal Policy PDF pages 11 to 12: fiscal and effective revenue deficit definitions.
- External Sector PDF pages 14, 15 and 28: BoP adjustment example and capital account convertibility.
- Poverty, Inequality and Hunger PDF pages 5 to 7: poverty-line methodologies, including the four named committees.

PDF page numbers above are physical page indices as opened, which match the printed page labels on sampled pages. The imported reference is a teaching input, not a substitute for current official releases. Some worked examples or claims may themselves need correction.

## Five requested mechanism checks

| Mechanism | Evidence in target pages | Audit decision |
|---|---|---|
| Value added | `01-national-income-aggregates.html` lines 184 to 280 contains wheat, flour and bread stages. Lines 401 to 407 contain an aggregate conversion example. | The report's claim that no complete worked value-added balance exists is overstated. The figure's general identity at line 280 wrongly equates GDP at market prices and total GVA without net product taxes. Label the zero-product-tax assumption in the example and give the general identity. |
| Deficit cascade | `05-budget-tax-expenditure.html` lines 237 to 294 provides definitions and narrative; effective revenue deficit is named. | Partially present, but a linked numerical reconciliation for all four deficits was not established in the inspected target station. The figure wrongly places disinvestment among non-tax revenue receipts. Use Budget classifications and an explicitly hypothetical numerical table. |
| Money multiplier | `07-money-inflation-rbi.html` lines 60 to 124 explains aggregates and labels broad money divided by reserve money. | No stepwise deposit and lending calculation was found in the inspected station. Distinguish observed M3/M0 from the simplified deposit multiplier and state reserve and leakage assumptions. |
| GST ITC | `05-budget-tax-expenditure.html` line 143 names GST components. Keyword search found no input tax credit or ITC worked example in this page. | Required sequential credit example is not established. Show taxable value, output tax, eligible credit and net remittance, with assumptions and intra-state versus inter-state distinctions. |
| BoP balance | `16-external-sector-bop-forex.html` lines 59 to 102 gives a high-level account diagram; its source is marked not deposited. | No reconciled numerical double-entry example was established in this station. The statement that CAD occurs when imports exceed exports ignores services, primary income and transfers. Include these and show errors and omissions and reserve-asset sign convention. |

These checks are targeted. No assertion is made that every station or alternative D01 to D24 page has been read line by line.

## Section 4: audit of all 16 proposed explanatory SVG specifications

The specified `economy/assets/generated/infographics/explanatory/` directory does not exist at this baseline. The table audits the designs as proposals, not completed SVGs. Existing narrative or in-page visuals can partially cover a concept and must be reconciled rather than duplicated.

| Spec | Review and correction before implementation |
|---|---|
| 01 Circular flow | Useful mechanism. Distinguish factor services from payment flows, and sector balances from a claim that every individual flow is equal. Include financial intermediation, leakages and injections with a readable text twin. |
| 02 National income tree | Useful, but identify valuation basis throughout: GDP at market prices equals GVA at basic prices plus taxes on products minus subsidies on products. Avoid treating factor-cost and basic-price conversions as identical. Add a numerical path. |
| 03 Deficit cascade | The listed four formulas and separation of disinvestment from revenue receipts are suitable starting points. Add a consistent numerical example and vintage. Correct conflicting existing E05 graphic. |
| 04 Money creation | **Mathematical error:** with initial deposit Rs 1,000 and a 10% reserve ratio, no currency leakage and full redeposit/lending, total deposits approach Rs 10,000, not total new loans of Rs 10,000. New loans approach Rs 9,000; reserves total Rs 1,000. The reserve-only model is not a general actual M3/M0 formula or automatic bank-lending rule. |
| 05 Monetary transmission | Do not promise instantaneous money-market response, uniform deposit or lending-rate pass-through, or guaranteed return to 4%. Show lags, external benchmarks, liquidity and credit-demand caveats. |
| 06 Inflation and Phillips curve | CPI 2012 basket and weights are historical, not current: NSO introduced CPI 2024=100 in 2026. Use a dated current basket and label the earlier series historical. Phillips relations are conditional, can shift and are not an immutable tradeoff. |
| 07 Asset quality | Verify SMA cutoffs, loan class and applicable RBI directions, and clarify that doubtful periods count time in doubtful category, not necessarily time since initial default. Insolvency timelines and extensions require current statutory sources and case-specific qualifications. |
| 08 Financial markets | The maturity distinction is a teaching convention, not an exclusive regulator test. RBI and SEBI responsibilities overlap across instruments and venues; source the scope of each instrument. |
| 09 GST ITC | The simplified example has net stage remittances 18 + 9 + 9 = 36 and final tax 36, assuming eligible credits and a uniform 18% rate. Identify taxable supplies, registered parties and intra-state CGST/SGST split. Do not infer inter-state utilisation rules from the arithmetic; verify current provisions. |
| 10 Lorenz and Gini | Formula A/(A+B) is appropriate for a conventional nonnegative distribution; identify ranked population and measurement basis, and note that equal Gini values need not imply identical distributions. |
| 11 Poverty committees | Use official committee reports and specify survey, price period, rural/urban and recall method for every threshold. Calorie norms are historical benchmarks, not current entitlements. The inspected D04 graphic covers Tendulkar and Rangarajan, but searches found no Alagh or Lakdawala in D01 to D24 HTML. |
| 12 Demographic transition | Treat stage boundaries and dividend window as analytical models, not exact dates or permanent India-wide classification. TFR, birth and death rates are distinct; date source and avoid projecting outcomes as guaranteed. |
| 13 Labour codes | Verify commencement, scope, establishment thresholds, strike notice rules, gig-worker scheme eligibility and safeguards against operative statutes and notifications. Do not imply every gig worker automatically receives a particular benefit. |
| 14 Industrial policy and MSME | Mark 2020 thresholds historical. MSME Ministry reports limits effective 1 April 2025 of Rs 2.5/10 crore, 25/100 crore and 125/500 crore for investment/turnover respectively. Date all other policy claims. |
| 15 BoP | Include primary and secondary income in current account. Separate capital and financial account terminology and India's presentation, errors and omissions, reserve changes, and sign convention. A CAD need not always be matched by a capital surplus alone. Provide a balanced numerical ledger. |
| 16 MP economic grid | A thematic map is a useful candidate, not a substitute for verification. Verify geographic boundaries, cluster specialisations, project status and PESA block coverage using dated state and statutory sources. Do not encode unverified claims as map facts. |

## Factual and statutory return

- `04-poverty-work-human-development.html` lines 323 to 333 names Tendulkar and Rangarajan but not Alagh or Lakdawala. The inline MPI panel at lines 340 to 359 assigns 1/6 weights to multiple indicators and does not show a complete bank-account indicator. The listed weights do not form a valid three-dimension weighted 12-indicator MPI. Rebuild directly from NITI methodology and reconcile the standalone and inline graphics.
- `16-external-sector-bop-forex.html` lines 227 to 230 and 297 to 301 calls the committee Tarapori and says it recommended full current account convertibility by June 1999. RBI identifies S.S. Tarapore's 1997 committee with a phased capital account convertibility framework. India accepted IMF Article VIII current-account obligations in August 1994. RBI also states that the proposed end of the three-year phase did not mean unlimited capital account opening. The alternate `16-external-sector-global-order.html` repeats the error. Distinguish the 1997 and 2006 committees and their recommendations from binding statutory targets.
- `06-deficits-debt-fiscal-federalism.html` lines 176 to 184 gives the NK Singh 60/40/20 debt and 3% fiscal deficit figures. Label them as committee recommendations with their intended period and verify the operative FRBM law separately; do not conflate the report with current binding law. The source line lacks exact report page and legislative vintage.
- The gap report section 1.1 and proposed SVG 06 use CPI 2012 and GDP 2011-12 without historical qualification. NSO introduced CPI 2024=100 in February 2026 and national accounts base 2022-23 in February 2026. Other series such as WPI and IIP must be checked against their own latest official releases instead of assumed to share the GDP base.
- The report's MP MPI claim of 2.30 crore needs its time and method: NITI's 2024 paper estimates this for the interpolated/extrapolated 2013-14 to 2022-23 comparison, not the NFHS-4 to NFHS-5 count. Its annexure reports MP headcount 36.57% and 20.63% for the latter surveys and estimates 41.57% and 15.01% for the earlier/later projected comparison. Do not combine vintages.

## Zero-dash and regression evidence

- Raw UTF-8 and HTML-entity-decoded scan of the 36 numbered D01 to D24 HTML files: zero U+2013 or U+2014 characters. This includes alternate homes, not necessarily every repository publication file.
- Same scan of the 16 standalone narrative SVGs: zero. Proposed explanatory SVGs do not exist and cannot be checked.
- A broader scan of readable Economy text files found 7,701 raw dash characters in 50 files, principally research and historical/source records. One EPUB was not decoded, and PDFs and other binary files were excluded. The imported reference PDFs must be preserved; do not silently rewrite source evidence to manufacture a zero result. Thus **all files** cannot be certified zero-dash.
- `python book/auditor2-regression/scan_retest_399a52a.py`: exit 0, zero narrow findings. The previously reported malformed D21 closing tag is fixed at this baseline.
- `python -m unittest discover -s economy/work/tests`: exit 0, 37 tests passed.
- `python tools/check_english.py`: exit 0, 7 pages, 16 stations, zero findings. These automated outcomes do not prove factual, coverage, print or accessibility acceptance.

## Source anchors and handoff

- NSO GDP series: https://www.mospi.gov.in/uploads/latestreleasesfiles/1772189988424-Press%20Note%20on%20New%20Series%20of%20GDP%20Estimates%20with%20Base%20Year%202022-23_27022026.pdf
- NSO CPI release: https://mospi.gov.in/uploads/latestReleases/latest_release_1770891893893_6b458c0a-c327-4fef-a554-41131ea67273_Press_Relase_of_CPI_for_Jan26.pdf
- Ministry of MSME annual report, section 1.2.4: https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf
- RBI historical account of Tarapore and IMF Article VIII: https://www.rbi.org.in/scripts/BS_ViewBulletin.aspx?Id=279
- NITI 2024 MPI discussion paper and annexure: https://www.niti.gov.in/sites/default/files/2024-01/MPI-22_NITI-Aayog20254.pdf
- Union Budget 2026-27 classification: https://www.indiabudget.gov.in/doc/Key_to_Budget_Document_2026.pdf

Kilo: correct the existing production errors and the 16 specifications before rendering. Build each chosen visual with a complete adjacent text twin, correct source and effective date, and proof on mobile, A4, book trim and grayscale. Record worked-example arithmetic and non-applicable assumptions. Reconcile alternate file homes with the Chief before embedding. Preserve all PDFs and research records. Auditor 2 must independently inspect the resulting pages and source evidence before signoff.
