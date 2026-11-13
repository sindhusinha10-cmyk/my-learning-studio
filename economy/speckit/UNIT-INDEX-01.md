# Volume 4 Economy SpecKit Unit Index 01

**Canonical ledgers:** `SPECKIT-UNIT-LEDGER-01.tsv` and `SPECKIT-UNIT-STORY-LEDGER-01.tsv`

**Scoped checker:** `economy/work/speckit_unit_check.py`

## Execution waves

| Wave | Units | Entry rule |
|---|---|---|
| 0 | SKU-CTRL-01 | Control patch and independent seeded rerun |
| 1 | SKU-SRC-01 and SKU-EXAM-01 in parallel | Deposit and inventory only |
| 2 | SKU-RES-01, SKU-DATA-01 and chapter D1 slices | Research and evidence, no chapter prose |
| 3 | SKU-MATH-01, SKU-TERM-01, SKU-FACT-01, SKU-CURR-01, SKU-SCHEME-01 and chapter D2 slices | Design lock only |
| 4 | SKU-CH02 | Gold calibration after D1 and D2 acceptance |
| 5 | Module opener chapter units, then lane order | One display per return |
| 6 | SKU-PRELIMS-01 and SKU-SCHEME-01 scale | Ledger batches |
| 7 | SKU-VIS-01 completion and SKU-MAINS-01 | Assets and genuine ink |
| 8 | SKU-GEN27-01, SKU-GEN28-01, SKU-BACK-01 and SKU-BUILD-01 | Generated reader |
| 9 | SKU-FREEZE-01 | Strict audit at one commit |

## Unit catalogue

| Unit | Title | Class | Owner | Stories |
|---|---|---|---|---:|
| [`SKU-CTRL-01`](units/SKU-CTRL-01-control-integrity-and-architecture-patch.md) | Control Integrity and Architecture Patch | CONTROL | Auditor 2 control lane; Kilo regression lane | 4 |
| [`SKU-SRC-01`](units/SKU-SRC-01-books-briefs-and-official-source-lock.md) | Books, Briefs and Official Source Lock | SOURCE | SRC source lane | 4 |
| [`SKU-EXAM-01`](units/SKU-EXAM-01-examination-source-lock.md) | Examination Source Lock | EXAMINATION | EXAM examination lane | 4 |
| [`SKU-RES-01`](units/SKU-RES-01-cross-cutting-research-ingestion.md) | Cross Cutting Research Ingestion | RESEARCH | RES research lane with INT integration | 4 |
| [`SKU-DATA-01`](units/SKU-DATA-01-number-data-vintage-and-data-twins.md) | Number, Data Vintage and Data Twins | DATA | DATA data lane | 4 |
| [`SKU-MATH-01`](units/SKU-MATH-01-mathematics-derivations-and-practical-calculation.md) | Mathematics, Derivations and Practical Calculation | MATHEMATICS | MATH mathematics lane | 4 |
| [`SKU-TERM-01`](units/SKU-TERM-01-terms-glossary-and-hindi-terminology.md) | Terms, Glossary and Hindi Terminology | LANGUAGE | LANG language lane | 4 |
| [`SKU-FACT-01`](units/SKU-FACT-01-fact-check-myths-and-claim-verdicts.md) | Fact Check, Myths and Claim Verdicts | FACT | FACT fact lane | 4 |
| [`SKU-CURR-01`](units/SKU-CURR-01-current-economy-evidence-and-review.md) | Current Economy Evidence and Review | CURRENT | CURR current lane | 4 |
| [`SKU-SCHEME-01`](units/SKU-SCHEME-01-schemes-delivery-systems-and-outcomes.md) | Schemes, Delivery Systems and Outcomes | SCHEMES | SCHEME schemes lane | 4 |
| [`SKU-VIS-01`](units/SKU-VIS-01-representation-svg-scenes-and-image-assets.md) | Representation, SVG, Scenes and Image Assets | VISUAL | VIS visual lane | 4 |
| [`SKU-PRELIMS-01`](units/SKU-PRELIMS-01-question-extraction-and-prelims-inputs.md) | Question Extraction and Prelims Inputs | QUESTIONS | EXAM question lane | 4 |
| [`SKU-MAINS-01`](units/SKU-MAINS-01-mains-tier-b-and-genuine-ink-tier-a.md) | Mains Tier B and Genuine Ink Tier A | MAINS | MAINS answer lane | 4 |
| [`SKU-GEN27-01`](units/SKU-GEN27-01-display-27-prelims-question-bank-generation.md) | Display 27 Prelims Question Bank Generation | GENERATED | BUILD generation lane | 3 |
| [`SKU-GEN28-01`](units/SKU-GEN28-01-display-28-mains-analytical-lab-generation.md) | Display 28 Mains Analytical Lab Generation | GENERATED | BUILD generation lane | 3 |
| [`SKU-BACK-01`](units/SKU-BACK-01-generated-back-matter-and-registers.md) | Generated Back Matter and Registers | GENERATED | BUILD generation lane | 3 |
| [`SKU-BUILD-01`](units/SKU-BUILD-01-reader-build-search-print-accessibility-and-performance.md) | Reader Build, Search, Print, Accessibility and Performance | BUILD | BUILD reader lane | 4 |
| [`SKU-FREEZE-01`](units/SKU-FREEZE-01-current-refresh-full-regression-and-final-acceptance.md) | Current Refresh, Full Regression and Final Acceptance | FREEZE | INT integration lane with Auditor 2 rerun | 4 |
| [`SKU-CH01`](units/SKU-CH01-01-national-income-aggregates.md) | Display 01: National Income Aggregates | CHAPTER | L1 | 5 |
| [`SKU-CH02`](units/SKU-CH02-02-price-indices-and-macro-stability.md) | Display 02: Price Indices and Macro Stability | CHAPTER | L1 | 5 |
| [`SKU-CH03`](units/SKU-CH03-03-growth-planning-structural-change.md) | Display 03: Growth, Planning and Structural Change | CHAPTER | L1 | 5 |
| [`SKU-CH04`](units/SKU-CH04-04-poverty-work-human-development.md) | Display 04: Poverty, Work and Human Development | CHAPTER | L1 | 5 |
| [`SKU-CH05`](units/SKU-CH05-05-budget-tax-expenditure.md) | Display 05: Budget, Tax and Public Expenditure | CHAPTER | L2 | 5 |
| [`SKU-CH06`](units/SKU-CH06-06-deficits-debt-fiscal-federalism.md) | Display 06: Deficits, Debt and Fiscal Federalism | CHAPTER | L2 | 5 |
| [`SKU-CH07`](units/SKU-CH07-07-money-inflation-rbi.md) | Display 07: Money, Inflation and the RBI | CHAPTER | L2 | 5 |
| [`SKU-CH08`](units/SKU-CH08-08-banking-markets-inclusion.md) | Display 08: Banking, Markets and Financial Inclusion | CHAPTER | L2 | 5 |
| [`SKU-CH09`](units/SKU-CH09-09-land-agriculture-climate.md) | Display 09: Land, Agriculture and Climate | CHAPTER | L3 | 5 |
| [`SKU-CH10`](units/SKU-CH10-10-agri-inputs-institutions-innovation.md) | Display 10: Farm Inputs, Institutions and Innovation | CHAPTER | L3 | 5 |
| [`SKU-CH11`](units/SKU-CH11-11-agri-markets-value-chains.md) | Display 11: Agricultural Markets and Value Chains | CHAPTER | L3 | 5 |
| [`SKU-CH12`](units/SKU-CH12-12-food-security-allied-livelihoods.md) | Display 12: Food Security and Allied Livelihoods | CHAPTER | L3 | 5 |
| [`SKU-CH13`](units/SKU-CH13-13-industry-msme-jobs.md) | Display 13: Industry, MSMEs and Jobs | CHAPTER | L4 | 5 |
| [`SKU-CH14`](units/SKU-CH14-14-infrastructure-energy-logistics.md) | Display 14: Infrastructure, Energy and Logistics | CHAPTER | L4 | 5 |
| [`SKU-CH15`](units/SKU-CH15-15-services-digital-tourism.md) | Display 15: Services, Digital Work and Tourism | CHAPTER | L4 | 5 |
| [`SKU-CH16`](units/SKU-CH16-16-external-sector-global-order.md) | Display 16: External Sector and the Global Order | CHAPTER | L4 | 5 |
| [`SKU-CH17`](units/SKU-CH17-17-mp-macro-profile.md) | Display 17: Madhya Pradesh Macro Profile | CHAPTER | L5 | 5 |
| [`SKU-CH18`](units/SKU-CH18-18-mp-agriculture-water-food.md) | Display 18: Madhya Pradesh Agriculture, Water and Food | CHAPTER | L5 | 5 |
| [`SKU-CH19`](units/SKU-CH19-19-mp-industry-msme-investment.md) | Display 19: Madhya Pradesh Industry, MSMEs and Investment | CHAPTER | L5 | 5 |
| [`SKU-CH20`](units/SKU-CH20-20-mp-natural-resources.md) | Display 20: Madhya Pradesh Natural Resources | CHAPTER | L5 | 5 |
| [`SKU-CH21`](units/SKU-CH21-21-mp-human-development-skills.md) | Display 21: Madhya Pradesh Human Development and Skills | CHAPTER | L6 | 5 |
| [`SKU-CH22`](units/SKU-CH22-22-mp-rural-urban-tribal-economies.md) | Display 22: Madhya Pradesh Rural, Urban and Tribal Economies | CHAPTER | L6 | 5 |
| [`SKU-CH23`](units/SKU-CH23-23-mp-public-finance-administration.md) | Display 23: Madhya Pradesh Public Finance and Administration | CHAPTER | L6 | 5 |
| [`SKU-CH24`](units/SKU-CH24-24-statistics-evidence.md) | Display 24: Statistics and Evidence | CHAPTER | L7 | 5 |
| [`SKU-CH25`](units/SKU-CH25-25-schemes-delivery-systems.md) | Display 25: Schemes and Delivery Systems | CHAPTER | L7 | 5 |
| [`SKU-CH26`](units/SKU-CH26-26-budgets-surveys-current-economy.md) | Display 26: Budgets, Surveys and the Current Economy | CHAPTER | L7 | 5 |

## Operating rule

Design mode proves the package. Implementation mode is the Kilo acceptance command for one unit. The global audit in allow incomplete mode is regression only until SKU-FREEZE-01 binds the strict audit.
