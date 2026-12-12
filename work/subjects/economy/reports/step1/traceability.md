# Economy Step 1 Traceability

Generated 2026-12-12T10:57:20Z. Every figure below is read from the live artifacts; none is asserted without a source.

## 1. Questions Asked

| # | Question | Answer | Evidence |
| --- | --- | --- | --- |
| Q1 | How many economy books are indexed and readable? | 168 indexed, 141 md_ready | runtime/step0/book_md_index.json |
| Q2 | Does every economy book have a POSIX path and SHA-256? | 138 of 138 catalog books have a POSIX relative_path and a valid md_sha256 | book_md_index.json, catalog.json |
| Q3 | Are there 0-page false completions? | 0 md_ready books with 0 pages | book_md_index.json |
| Q4 | What is real syllabus coverage? | 127/127 units credited (100.0%), 16 word-complete | coverage.json |
| Q5 | Which units are gapped? | 0 gap units | coverage.json |
| Q6 | Do all C1 guards pass? | NOT_RUN 1, PASS 11, PENDING 1 | latest_step1_validation.json |
| Q6b | Do all 17 named TOC checks pass? | 16 of 17 pass; failed: promoted_body_headings | latest_step1_validation.json checks |
| Q7 | Is the Owner gate signed? | No. acceptance_status PENDING_M4_REVIEW, is_accepted_toc false | skeleton.json |
| Q8 | How many current affairs files are bound? | 25 of 25 | blueprints/blueprint-current-affairs.json |

## 2. AI Thought / Actual Trace

| Step | Planned (thought) | Actual (measured) |
| --- | --- | --- |
| Register MP books | Add the 10 MP-specific economy books to the Step 0 index via the sanctioned amend tool | 10 added, 82 updated, 92 discovered; index 477 to 486 books |
| Re-extract TOC | Only new or changed books are re-extracted | 169 books in TOC, 127 rows |
| Coverage | MP units t-22/t-23 move from GAP to credited | 10 GAP units became credited; coverage 76.4% to 100.0% |
| Guards | All 17 TOC guards pass | 16 of 17 pass; failed: promoted_body_headings |
| Owner gate | Never auto-accepted | is_accepted_toc false |

## 3. Per-unit trace (book and page)

| Unit | Verdict | Matched chapter | Book | Sheets |
| --- | --- | --- | --- | --- |
| t-1-s1 | PARTLY | Concepts Related to National Income | National Income (1) | 6-6 |
| t-1-s2 | PARTLY | Importance of National Income | National Income (1) | 4-5 |
| t-1-s3 | PARTLY | 1.12 Nominal and Real GDP | Indian Economy (Vivek Singh) (z-library. | 29-31 |
| t-1-s4 | PARTLY | Importance of National Income | National Income (1) | 4-5 |
| t-1-s5 | PARTLY | Importance of National Income | National Income (1) | 4-5 |
| t-1-s6 | PARTLY | Importance of National Income | National Income (1) | 4-5 |
| t-2-s1 | PARTLY | HUMAN DEVELOPMENT | Human Development (1) | 1-1 |
| t-2-s2 | FULL | Poverty Estimation Approaches | Poverty-Inequality--Hunger-Final_1694077 | 1-3 |
| t-2-s3 | PARTLY | HUMAN DEVELOPMENT | Human Development (1) | 1-1 |
| t-2-s4 | PARTLY | Measurement of Human Development | Human Development (1) | 2-6 |
| t-2-s5 | PARTLY | 9 Human Development Index Ranking | Human Development | 17-24 |
| t-2-s6 | PARTLY | 9 Human Development Index Ranking | Human Development | 17-24 |
| t-3-s1 | PARTLY | Economic Planning | NITI Aayog | 2-2 |
| t-3-s2 | PARTLY | Five Year Plans | Five Year Plans | 1-29 |
| t-3-s3 | PARTLY | NITI Aayog- Introduction | NITI Aayog | 6-7 |
| t-3-s4 | PARTLY | 2.2 Development-Inclusive Growth | The Indian Economy by Sanjiv Verma (z-li | 110-123 |
| t-3-s5 | PARTLY | 3.3 Sustainable Development Goals (SDGs) | The Indian Economy by Sanjiv Verma (z-li | 205-205 |
| t-4-s1 | PARTLY | Economic Growth | Growth-and-Development--FINAL-Final_1694 | 1-1 |
| t-4-s2 | PARTLY | Main Proposals of the Current Union Budget | Union Budget, Direct and Indirect Taxati | 1-1 |
| t-4-s3 | PARTLY | Recent Changes in Tax, Labour and Banking Rules | Union Budget, Direct and Indirect Taxati | 3-3 |
| t-4-s4 | PARTLY | India's Trade and External Position in the Current | Union Budget, Direct and Indirect Taxati | 3-3 |
| t-4-s5 | PARTLY | Madhya Pradesh Current Affairs: 55-District Govern | Madhya Pradesh Current Affairs: 55-Distr | 1-3 |
| t-5-s1 | PARTLY | Zero Population Growth | Population-and-Demographic-dividend-Fina | 1-1 |
| t-5-s2 | PARTLY | Demographic Dividend For India | Population 2 | 27-29 |
| t-5-s3 | FULL | Fertility, Mortality and Migration | Demography, Census Data, Wages, Four Lab | 1-1 |
| t-5-s4 | PARTLY | Concepts Related to National Income | National Income (1) | 6-6 |
| t-5-s5 | FULL | Census and Its Limits as a Source of Economic Data | Demography, Census Data, Wages, Four Lab | 1-1 |
| t-6-s1 | FULL | Class-24-Unemployment-and-Labour-Reforms-final-Fil | Class-24-Unemployment-and-Labour-Reforms | 1-31 |
| t-6-s2 | FULL | Class-24-Unemployment-and-Labour-Reforms-final-Fil | Class-24-Unemployment-and-Labour-Reforms | 1-31 |
| t-6-s3 | FULL | Class-24-Unemployment-and-Labour-Reforms-final-Fil | Class-24-Unemployment-and-Labour-Reforms | 1-31 |
| t-6-s4 | FULL | Class-24-Unemployment-and-Labour-Reforms-final-Fil | Class-24-Unemployment-and-Labour-Reforms | 1-31 |
| t-6-s5 | FULL | Class-24-Unemployment-and-Labour-Reforms-final-Fil | Class-24-Unemployment-and-Labour-Reforms | 1-31 |
| t-7-s1 | PARTLY | Wage Determination, Minimum Wages and Living Wage | Demography, Census Data, Wages, Four Lab | 2-2 |
| t-7-s2 | PARTLY | Trade Unions and the Settlement of Industrial Disp | Demography, Census Data, Wages, Four Lab | 2-2 |
| t-7-s3 | PARTLY | 9.5.3 National Food Security Act (NFSA) 2013 | Indian Economy (Vivek Singh) (z-library. | 307-308 |
| t-7-s4 | PARTLY | The Labour Codes and Their Provisions | Demography, Census Data, Wages, Four Lab | 3-3 |
| t-7-s5 | PARTLY | Social Security, Pension and Health Cover for Work | Demography, Census Data, Wages, Four Lab | 3-3 |
| t-8-s1 | PARTLY | 5.2 Land Reforms post-independence | Indian Economy (Vivek Singh) (z-library. | 203-206 |
| t-8-s2 | PARTLY | 5.2 Land Reforms post-independence | Indian Economy (Vivek Singh) (z-library. | 203-206 |
| t-8-s3 | PARTLY | 5.2 Land Reforms post-independence | Indian Economy (Vivek Singh) (z-library. | 203-206 |
| t-8-s4 | PARTLY | 5.2 Land Reforms post-independence | Indian Economy (Vivek Singh) (z-library. | 203-206 |
| t-8-s5 | PARTLY | 5.2 Land Reforms post-independence | Indian Economy (Vivek Singh) (z-library. | 203-206 |
| t-9-s1 | PARTLY | Major Food and Cash Crops and Their Regional Distr | Agriculture and Irrigation in Madhya Pra | 1-1 |
| t-9-s2 | PARTLY | Major Food and Cash Crops and Their Regions | Agriculture, Irrigation, Procurement and | 1-1 |
| t-9-s3 | PARTLY | Irrigation Potential Created, Command Area Develop | Agriculture, Irrigation, Procurement and | 2-3 |
| t-9-s4 | PARTLY | From Green Revolution to Green Methods | Indian Economy for Civil Services, Unive | 35-35 |
| t-9-s5 | PARTLY | 6.1.1. Soil Health Card Scheme | VISION IAS MAINS 365 ECONOMY 2020 | 68-68 |
| t-10-s1 | PARTLY | Credit, Storage, Marketing/Distribution | Indian Economy for Civil Services, Unive | 220-220 |
| t-10-s2 | PARTLY | Credit, Storage, Marketing/Distribution | Indian Economy for Civil Services, Unive | 220-220 |
| t-10-s3 | PARTLY | Deposit Insurance and Credit Guarantee Corporation | 31 RBI | 3-3 |
| t-10-s4 | PARTLY | 6.3.1.4. Minimum Selling Price (MSP) | VISION IAS MAINS 365 ECONOMY 2020 | 80-80 |
| t-10-s5 | PARTLY | Market Prices and Factor Costs | National Income (1) | 9-9 |
| t-11-s1 | PARTLY | Public Distribution System (PDS) and Food Security | Agriculture and Irrigation in Madhya Pra | 4-4 |
| t-11-s2 | PARTLY | Procurement, MSP Operations and Food Security | Agriculture and Irrigation in Madhya Pra | 1-1 |
| t-11-s3 | PARTLY | 6.4.1. Animal Husbandry Sector | VISION IAS MAINS 365 ECONOMY 2020 | 82-82 |
| t-11-s4 | PARTLY | 6.4.1. Animal Husbandry Sector | VISION IAS MAINS 365 ECONOMY 2020 | 82-82 |
| t-11-s5 | PARTLY | 6.4.1. Animal Husbandry Sector | VISION IAS MAINS 365 ECONOMY 2020 | 82-82 |
| t-12-s1 | PARTLY | Industrial Sector Reforms | 21 liberalisation and privatisation | 1-1 |
| t-12-s2 | PARTLY | Industrial Sector Reforms | 21 liberalisation and privatisation | 1-1 |
| t-12-s3 | PARTLY | Expansion of the Public Sector | Indian Economy for Civil Services, Unive | 275-275 |
| t-12-s4 | PARTLY | Industrial Sector Reforms | 21 liberalisation and privatisation | 1-1 |
| t-12-s5 | PARTLY | Industrial Sector Reforms | 21 liberalisation and privatisation | 1-1 |
| t-12-s6 | PARTLY | Industrial Sector Reforms | 21 liberalisation and privatisation | 1-1 |
| t-13-s1 | PARTLY | Industry, Minerals and Energy in Madhya Pradesh | Industry, Minerals and Energy in Madhya  | 1-4 |
| t-13-s2 | PARTLY | Industry, Minerals and Energy in Madhya Pradesh | Industry, Minerals and Energy in Madhya  | 1-4 |
| t-13-s3 | PARTLY | Distribution of Major Minerals and Mining Activity | Minerals, Transport Infrastructure, Capi | 1-1 |
| t-13-s4 | PARTLY | Mining Regulation, Royalty and Environmental Limit | Minerals, Transport Infrastructure, Capi | 1-1 |
| t-13-s5 | PARTLY | Industry, Minerals and Energy in Madhya Pradesh | Industry, Minerals and Energy in Madhya  | 1-4 |
| t-14-s1 | PARTLY | 7.5.1. National Infrastructure Pipeline (NIP) | VISION IAS MAINS 365 ECONOMY 2020 | 110-110 |
| t-14-s2 | PARTLY | Railways: Network, Reform and Freight Traffic | Minerals, Transport Infrastructure, Capi | 2-2 |
| t-14-s3 | PARTLY | Ports, Shipping and Inland Waterways | Minerals, Transport Infrastructure, Capi | 2-2 |
| t-14-s4 | PARTLY | Civil Aviation and Air Connectivity | Minerals, Transport Infrastructure, Capi | 2-2 |
| t-14-s5 | PARTLY | 7.5.1. National Infrastructure Pipeline (NIP) | VISION IAS MAINS 365 ECONOMY 2020 | 110-110 |
| t-14-s6 | PARTLY | 8.14 Poverty Eradication: Public services or Incom | Indian Economy (Vivek Singh) (z-library. | 289-289 |
| t-15-s1 | PARTLY | Measures of Money Supply | Money | 18-21 |
| t-15-s2 | PARTLY | Monetary Policy | Indian Economy Quick Revision (for Compe | 13-46 |
| t-15-s3 | PARTLY | COST PUSH INFLATION | INFLATION (1) | 2-5 |
| t-15-s4 | PARTLY | Wholesale Price Index Vs Consumer Price Index | Inflation | 18-18 |
| t-15-s5 | FULL | Monetary Policy | Indian Economy Quick Revision (for Compe | 13-46 |
| t-16-s1 | PARTLY | Financial Inclusion - Role of Technology | Financial Inclusion | 12-13 |
| t-16-s2 | PARTLY | Financial Inclusion | Financial Inclusion | 2-3 |
| t-16-s3 | PARTLY | PRIORITY SECTOR LENDING | 37 Priority Sector Lending | 1-1 |
| t-16-s4 | PARTLY | Non-Banking Financial Company | Copy-of-Banking-Final-Final_1694077251 | 20-20 |
| t-16-s5 | PARTLY | Financial Inclusion | Financial Inclusion | 2-3 |
| t-17-s1 | PARTLY | Primary and Secondary Markets, Exchanges and Indic | Minerals, Transport Infrastructure, Capi | 3-3 |
| t-17-s2 | PARTLY | Securities Regulation and Investor Protection | Minerals, Transport Infrastructure, Capi | 3-3 |
| t-17-s3 | PARTLY | Liquid Debt Mutual Funds (LDMFs) | Copy-of-Banking-Final-Final_1694077251 | 22-30 |
| t-17-s4 | PARTLY | Insurance and Pension Regulation | Minerals, Transport Infrastructure, Capi | 3-3 |
| t-17-s5 | PARTLY | 2.16 Crypto currency and Central Bank Digital Curr | Indian Economy (Vivek Singh) (z-library. | 89-89 |
| t-18-s1 | PARTLY | 3.1.1. Status Paper on Government Debt | VISION IAS MAINS 365 ECONOMY 2020 | 30-30 |
| t-18-s2 | PARTLY | 3.1.1. Status Paper on Government Debt | VISION IAS MAINS 365 ECONOMY 2020 | 30-30 |
| t-18-s3 | PARTLY | 3.1.1. Status Paper on Government Debt | VISION IAS MAINS 365 ECONOMY 2020 | 30-30 |
| t-18-s4 | PARTLY | 3.1.1. Status Paper on Government Debt | VISION IAS MAINS 365 ECONOMY 2020 | 30-30 |
| t-18-s5 | PARTLY | 4.7 Fiscal Responsibility and Budget Management (F | Indian Economy (Vivek Singh) (z-library. | 168-169 |
| t-18-s6 | PARTLY | 3.1.1. Status Paper on Government Debt | VISION IAS MAINS 365 ECONOMY 2020 | 30-30 |
| t-19-s1 | PARTLY | Budget 2023-24: Reforms Proposed in Direct Taxes | Taxation-FINAL_1694077297 | 1-1 |
| t-19-s2 | FULL | Income Tax and Corporate Tax in India | Union Budget, Direct and Indirect Taxati | 2-2 |
| t-19-s3 | PARTLY | Issues and Challenges in Fiscal Policy Formulation | Budget-and-Fiscal-Policy_1694077426 | 32-32 |
| t-19-s4 | FULL | Customs Duty, Cesses and Other Levies | Union Budget, Direct and Indirect Taxati | 2-2 |
| t-19-s5 | FULL | Tax Reform, the Tax to GDP Ratio and Compliance | Union Budget, Direct and Indirect Taxati | 2-2 |
| t-19-s6 | PARTLY | • Promoting Micro-Finance to Increase Financial In | Introduction- Banking _ Financial Sector | 18-20 |
| t-20-s1 | PARTLY | Balance of Payments (BoP) and the Central Bank | External-Sector-Final---Copy_1694077452 | 1-1 |
| t-20-s2 | PARTLY | Foreign Exchange Reforms | 21 liberalisation and privatisation | 1-1 |
| t-20-s3 | PARTLY | Foreign Exchange Reforms | 21 liberalisation and privatisation | 1-1 |
| t-20-s4 | PARTLY | Balance of Payments (BoP) and the Central Bank | External-Sector-Final---Copy_1694077452 | 1-1 |
| t-20-s5 | PARTLY | Foreign Exchange Reforms | 21 liberalisation and privatisation | 1-1 |
| t-21-s1 | PARTLY | Trade and Investment Policy Reforms | 21 liberalisation and privatisation | 1-8 |
| t-21-s2 | PARTLY | Promotion to Foreign Investment | Indian Economy for Civil Services, Unive | 280-280 |
| t-21-s3 | PARTLY | Promotion to Foreign Investment | Indian Economy for Civil Services, Unive | 280-280 |
| t-21-s4 | PARTLY | National Investment Fund | Disinvestment | 19-19 |
| t-21-s5 | PARTLY | Trade and Investment Policy Reforms | 21 liberalisation and privatisation | 1-8 |
| t-22-s1 | FULL | Agriculture and Irrigation in Madhya Pradesh | Agriculture and Irrigation in Madhya Pra | 1-5 |
| t-22-s2 | FULL | Major Food and Cash Crops and Their Regions | Agriculture, Irrigation, Procurement and | 1-1 |
| t-22-s3 | PARTLY | Irrigation Potential Created, Command Area Develop | Agriculture, Irrigation, Procurement and | 2-3 |
| t-22-s4 | PARTLY | Agriculture and Irrigation in Madhya Pradesh | Agriculture and Irrigation in Madhya Pra | 1-5 |
| t-22-s5 | PARTLY | Minor Forest Produce (MFP) and the Tribal Economy | Agriculture and Irrigation in Madhya Pra | 4-4 |
| t-23-s1 | FULL | Industry, Minerals and Energy in Madhya Pradesh | Industry, Minerals and Energy in Madhya  | 1-4 |
| t-23-s2 | FULL | Mining, Quarrying and Environmental Limits in Madh | Industry, Minerals and Energy in Madhya  | 1-1 |
| t-23-s3 | PARTLY | Industrial Regions, Centres, Parks and Investment  | Industry, Minerals, MSMEs and Power Sect | 2-2 |
| t-23-s4 | PARTLY | Small and Medium Enterprise Promotion and Self-Emp | Industry, Minerals, MSMEs and Power Sect | 2-2 |
| t-23-s5 | PARTLY | Power Generation, Transmission and the Performance | Industry, Minerals, MSMEs and Power Sect | 3-3 |
| t-24-s1 | PARTLY | Civil Aviation and Air Connectivity | Minerals, Transport Infrastructure, Capi | 2-2 |
| t-24-s2 | PARTLY | Social Infrastructure, Employment and Human Develo | Indian Economy for Civil Services, Unive | 38-38 |
| t-24-s3 | PARTLY | Social Infrastructure, Employment and Human Develo | Indian Economy for Civil Services, Unive | 38-38 |
| t-24-s4 | PARTLY | Social Infrastructure, Employment and Human Develo | Indian Economy for Civil Services, Unive | 38-38 |
| t-24-s5 | PARTLY | Social Infrastructure, Employment and Human Develo | Indian Economy for Civil Services, Unive | 38-38 |
| t-24-s6 | PARTLY | Social Infrastructure, Employment and Human Develo | Indian Economy for Civil Services, Unive | 38-38 |

## 4. Planned vs Delivered

| Goal | Planned | Delivered | Status |
| --- | --- | --- | --- |
| Coverage >= 90% | 127 units | 100.0% | MET |
| 17/17 TOC guards | all pass | 16/17 | PARTIAL |
| Owner gate pending | PENDING_M4_REVIEW | PENDING_M4_REVIEW | MET |
| Blueprint pack | 4 blueprints | 4 blueprints | MET |
| Traceability + Allure | 1 md + 1 html | 1 md + 1 html | MET |

## 5. Owner gates

step0_accept, step1_accept_toc, pilot_calibration and step5_signoff remain PENDING_M4_REVIEW with auto_signed false until the Owner signs them manually.
