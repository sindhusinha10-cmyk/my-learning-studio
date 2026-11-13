# Page-by-page fact comparison: StudyIQ National Income

## Scope and rules

- Source: `economy/studyiq upsc economics crux/National-Income-Final_1694077226.pdf`.
- Snapshot compared: remote commit `3325c5a` of `arena/861081c9-mp`; target file `economy/book/src/01-national-income-aggregates.html` unless otherwise named.
- Pages below are PDF page numbers, which match the printed page numbers in this file.
- Review date: 25 October 2026.
- This is a targeted first pass through this 22-page source, not a completed forensic comparison of every fact in it or the other 143 source identities. Source claims are candidates to check, not inherently authoritative. A source can be outdated or wrong.
- `PRESENT` means located in the specified target passage, not accepted as a full and accurate treatment. `PARTIAL` means located in part or with an important limitation. `NOT LOCATED` means a targeted search did not find it in the files named, not proof of repository-wide absence. `SOURCE VERIFY` means check the source assertion against primary authority before using it. `PENDING` means no finding is asserted.

## Priority finding: contradictory GDP/GVA table

D01 lines 469 to 470 state `GDP at Market Prices = GVA at Market Prices + Net Product Taxes` and `GVA at Factor Cost = GDP at Market Prices - Net Product Taxes`. These conflict with the correct bridge elsewhere on lines 197 and 299. GDP at market prices equals aggregate GVA at basic prices plus taxes on products less subsidies on products. The factor-cost conversion also requires the proper treatment of other taxes and subsidies on production. Verify the whole table and its text twin using official national-accounts definitions; correct generated output and regression fixtures as well. Official reference: https://www.mospi.gov.in/sites/default/files/press_release/PressNote_onGDP_SAE_Q3_FRE_SRE_TRE01032024.pdf . The correct visual on its own does not cure the contradictory table.

## Page register and preliminary fact comparisons

### PDF page 1: contents, part 1

- Source coverage: introduction; GDP; factor cost and market price; nominal and real; three methods; NDP, GNP, NNP, national and personal income; deflator; national accounts series; potential GDP and welfare.
- Target: D01 headings include GDP/GVA, nominal and real, deflator, estimates and MP state income. `PRESENT` at heading level only.
- Personal income, disposable income and several measurement-boundary subtopics require explicit comparison on their substantive pages. Contents page itself is not a fact-coverage pass.

### PDF page 2: contents, part 2

- Source coverage: happiness index, human development index, Thriving Places Index and questions.
- Target: D04 covers human development and multidimensional poverty; exact GNH, HDI construction, alternative-index and question coverage remains `PENDING` after cross-chapter comparison.

### PDF page 3: meaning, residents and purpose

- `PRESENT`: D01 introductory paragraph at line 55 identifies output, income and expenditure accounting.
- `PARTIAL`: source distinguishes residents by economic interest rather than citizenship. D01 table at line 472 describes GNP as income of nationals worldwide. Review and correct the resident versus citizen distinction using official national-accounts guidance.
- `PARTIAL`: source lists policy formulation, sectoral composition, international comparison and per-capita uses. D01 Mains model at lines 951 to 957 discusses output, tax capacity, welfare limitations and evidence needs; not every source purpose was located in that passage.
- `SOURCE VERIFY`: the source's broad first definition of national income as goods produced inside a country should not be copied as if it were the same as net national income at factor cost.

### PDF page 4: exclusions, valuation and GDP

- `PRESENT`: D01 final-goods example and double-counting explanation appear around lines 197 to 321.
- `PARTIAL`: the informal-sector difficulty and unpaid-care boundary appear in D01 lines 333 onward and 955. Specific rules and classifications need source-by-source verification.
- `SOURCE VERIFY`: the source claims own-use subsistence production is excluded from GDP. Do not import that blanket statement. Check the national-accounts production boundary and imputation of own-use goods against the relevant official SNA and MoSPI methodology.
- `SOURCE VERIFY`: a transfer from abroad is not automatically factor income or national income; distinguish current transfers and national disposable income. Check the official accounts.
- `NOT LOCATED`: a complete table distinguishing second-hand sales, intermediary commissions, capital gains, non-market government output and transfers in D01. Targeted inspection only; search the rest of the book before claiming volume-wide absence.

### PDF page 5: valuation, domestic territory and residence

- `PRESENT`: D01 lines 197, 299 and 321 state the basic-price to market-price bridge.
- `PRESENT BUT CONTRADICTORY`: D01 lines 469 to 470 incorrectly identify the price bases, as detailed above.
- `NOT LOCATED`: a complete treatment of domestic economic territory, embassies, mobile equipment and residence exceptions in D01. The source's one-year examples also need checking against applicable SNA definitions, not mechanical copying.
- `SOURCE VERIFY`: source treats all subsidies as if they were included in factor cost and uses a simplified market-price formula. Distinguish taxes and subsidies on products from other production taxes and subsidies.

### PDF page 6: transfers and nominal versus real

- `PRESENT`: D01 lines 483 to 485 distinguish current and constant prices; lines 519 and 548 give the deflator ratio.
- `PARTIAL`: D01 line 61 names government transfers in the circular flow but does not there explain why transfers are not payment for current production. Search remaining stations and related chapters.
- `SOURCE VERIFY`: source example calls a stock gain interest and subtracts inflation as an exact real return. Exact real rate is `(1 + nominal rate) / (1 + inflation rate) - 1`; subtraction is an approximation. Its car example also switches between 2022-23 and 2021-22. Do not reproduce those defects.

### PDF page 7: three approaches and wage inflation

- `PRESENT`: D01 SVG description line 65 and text twin line 152 identify production, income and expenditure approaches; line 61 sets out the four-sector circular flow.
- `PARTIAL`: a complete reconciliation of price bases, statistical discrepancies and each expenditure component needs review; a short diagram label alone is not proof of a worked reconciliation.
- `SOURCE VERIFY`: 8 percent nominal wage growth and 2 percent inflation yield approximately 5.88 percent real wage growth, not exactly 6 percent. Source sector table is also irregular; use a coherent classification.

### PDF page 8: value added, exclusions and imputed rent

- `PRESENT`: D01 lines 197 to 321 include farm, mill and bakery value added and a zero-net-product-tax assumption.
- `PARTIAL`: in the adjacent twin the consumer row appears under `Intermediate Input`; final household consumption should not be counted as a producer's intermediate input. Correct the row and audit the meaning of all totals.
- `NOT LOCATED`: source's imputed rent and second-hand transaction distinctions were not found in targeted D01 search. A complete audit must check all target files and official definitions.
- `SOURCE VERIFY`: source's noodles example subtracts flour but not the separately named spice inputs. Do not reproduce the numerical example without all inputs.

### PDF page 9: factor income and expenditure

- `PARTIAL`: D01 SVG at lines 113 and 138 to 139 labels wages, rent, interest, profit and mixed income. It does not by itself demonstrate the precise gross versus net income-account bridge, consumption of fixed capital and taxes or subsidies.
- `PRESENT BUT CONTRADICTORY`: the factor-cost bridge in D01 table lines 469 to 470 requires repair as above.
- `PENDING`: verify coverage of employee compensation, employer contributions, operating surplus, mixed income and expenditure classification against full chapter and official national-account definitions.

### PDF page 10: expenditure components, depreciation and GNP

- `PRESENT`: D01 SVG description line 65 gives expenditure notation and the table lines 471 to 473 gives depreciation and NFIA relationships.
- `PARTIAL`: component-by-component worked expenditure account including inventory change, imports, second-hand goods, transfers and investment classification not established in targeted inspection.
- `SOURCE VERIFY`: source calls raw materials and wages investment without the necessary treatment of intermediate consumption and inventories; it also defines GNP using citizenship. Verify residency and asset classifications rather than copying.

### PDF page 11: GNP, NNP and national income

- `PRESENT`: D01 lines 471 to 473 state NDP, GNP and NNP factor-cost relations.
- `PARTIAL`: the correct numerical transition from market-price GDP to factor-cost NNP is not established by the factor-cost-only example at line 477. Include net product taxes and net other production taxes with clearly defined assumptions.
- `SOURCE VERIFY`: use residency, not nationality alone; avoid the source's assertion that net factor income from abroad has always been negative without time series evidence.

### PDF page 12: personal and disposable incomes

- `NOT LOCATED`: personal income, personal disposable income, national disposable income and their distinctions in the targeted D01 search. Search other target files and classify each atomic claim after inspection.
- `PENDING`: compare transfer and external current-transfer treatment against official statistical definitions. Do not treat source formulas as automatically authoritative.

### PDF page 13: per capita and deflator

- `PRESENT`: D01 lines 519 and 548 give the deflator as nominal GDP divided by real GDP times 100; lines 669 to 673 compare CPI and the deflator.
- `SOURCE VERIFY`: source numerical example writes `1000/500 = 2` after specifying a times-100 index. It is 200 on that index basis; 2 is the unscaled ratio. Historical income amounts and rank require their dates and original sources.
- `PENDING`: per-capita income formula and distribution limitations need comparison with D01 and D04, including which national-income aggregate is used.

### PDF page 14: base year and statistical institutions

- `PRESENT`: D01 line 307 distinguishes 2022-23 from historical 2011-12. MoSPI release: https://www.mospi.gov.in/uploads/latestreleasesfiles/1772189988424-Press%20Note%20on%20New%20Series%20of%20GDP%20Estimates%20with%20Base%20Year%202022-23_27022026.pdf .
- `SOURCE VERIFY`: source describes 2011-12 as present and a possible 2017-18 update. Treat as historical source context, not current fact.
- `PENDING`: exact present institutional arrangement, sector classification and SNA edition need dated official verification. Do not claim the old reference is the latest international standard without checking.

### PDF page 15: historical national-accounts revision

- `PARTIAL`: source explains historical 2004-05 to 2011-12 series and MCA21 enterprise data. D01 current base note does not by itself verify all historical methodological changes.
- `SOURCE VERIFY`: source ambiguously describes basic-price GVA as including product taxes and subsidies; reconcile with official basic-price treatment, where product taxes less subsidies bridge to GDP at market prices.
- `PENDING`: verify source claims about agriculture and livestock, sector datasets and enterprise coverage against official 2015 and 2026 methodologies.

### PDF page 16: GDP/GVA comparison

- `PRESENT BUT CONTRADICTORY`: source describes the correct market-price versus basic-price distinction but also says aggregate sector GVA simply equals GDP. D01 repeats a different contradiction in its table at lines 469 to 470. Correct both teaching and valuation assumptions based on official accounts.
- `PENDING`: historical FY21 and FY22 growth differences require dated vintage-specific official source tables; do not copy percentages without verification.

### PDF page 17: potential GDP and welfare

- `NOT LOCATED`: a complete definition of potential GDP, sustainable capacity, positive and negative output gaps was not found by the targeted search of D01 to D04. Check the entire volume and relevant syllabus before assigning a gap.
- `PRESENT`: D01 Mains model lines 951 to 957 distinguishes GDP from broader welfare.
- `PENDING`: Budget 2023-24 nominal growth estimate is a historical estimate, not a current or actual result; verify provenance if used.

### PDF page 18: GDP and welfare, green GDP

- `PARTIAL`: D01 lines 951 to 957 note inequality, unpaid care and environmental depletion. Check whether mechanisms, externalities and worked comparisons are fully taught, not just listed.
- `PENDING`: green GDP definition, accounting methods, caveats and source-based applications need a cross-chapter comparison and official or academic verification.

### PDF page 19: Gross National Happiness

- `PENDING`: check whether Bhutan, its happiness index domains, construction and limitations appear elsewhere in the Economy volume. Verify against Bhutan's official methodology and the correct edition before using numeric indicators.

### PDF page 20: GNH limitations and HDI

- `PENDING`: compare HDI health, education and GNI dimensions, source dates and calculation methodology against D04 and official UNDP methodology. Source limitations are candidates, not automatically verified findings.

### PDF page 21: HDI limitations, Thriving Places Index and question

- `PENDING`: compare HDI limits and alternative-index coverage across D04 and D03. Decide syllabus relevance before treating the Thriving Places Index as a mandatory core fact.
- `PENDING`: source attributes an MPI question to 2012. Locate the original official paper and key before labelling it a verified PYQ.

### PDF page 22: exam questions

- `PENDING`: source attributes national income and real GNP questions to 2013 and 2018 and a potential GDP Mains question to 2020. Verify official exam, paper, year, wording and answer against primary question papers and keys before reuse. Do not treat the coaching answer as official proof.

## Next work

Complete a line-by-line atomic comparison of this PDF, including linked non-D01 target chapters. Then continue every source page in the master inventory. Each fact needs source page, exact target anchor, evidence, disposition, correction owner and independent verification. Images, footnotes and scanned pages must be inspected visually or with validated OCR. Full coverage totals remain unknown; source inventory or extracted text counts cannot be used as completion percentages.
