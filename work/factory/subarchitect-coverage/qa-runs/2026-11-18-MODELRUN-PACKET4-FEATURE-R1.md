# MODEL RUN: Packet 4 feature checker, Polity layers

Date: 2026-11-18 (IST)
Parent task: `factory-subarch-coverage-20261118-d1`
Execution class: `EXTERNAL_MODEL_RUN`, free tier
Provider: Cloudflare Workers AI
Model: `@cf/meta/llama-3.3-70b-instruct-fp8-fast`
HTTP status: 200
Response id: `chatcmpl-bced1cca-9a44-496c-b108-b60c2f884280`
Prompt SHA-256 (first 16): `b89831b7f8948096`
Detection was performed locally by tests/feature_check.py (raw output preserved in this folder as 2026-11-18-PACKET4-FEATURE-RUN.tsv); the model only transcribed and ranked it. Observation only, not approval.

---

Packet 4 Feature Checker Report, Polity serving layers, 2026-11-18

## 1 Layer table
The following tables show the feature check results for each layer:

### F:/Code by Akshat/mppsc deepai/polity/book/src
| Category | Value |
| --- | --- |
| files | 44 |
| script_tags | 0 |
| files_with_em_or_en_dash | 0 |
| svg_total | 43 |
| svg_missing_viewBox | 0 |
| svg_missing_title | 37 |
| svg_missing_desc | 37 |
| figures_with_svg | 20 |
| twinned | 0 |
| broken_internal_links | 0 |
| files_without_main_landmark | 44 |

### F:/Code by Akshat/mppsc deepai/polity/book
| Category | Value |
| --- | --- |
| files | 90 |
| script_tags | 1 |
| files_with_em_or_en_dash | 0 |
| svg_total | 342 |
| svg_missing_viewBox | 0 |
| svg_missing_title | 330 |
| svg_missing_desc | 330 |
| figures_with_svg | 296 |
| twinned | 0 |
| broken_internal_links | 2 |
| files_without_main_landmark | 90 |

### F:/Code by Akshat/mppsc deepai/polity
| Category | Value |
| --- | --- |
| files | 182 |
| script_tags | 42 |
| files_with_em_or_en_dash | 40 |
| svg_total | 1026 |
| svg_missing_viewBox | 0 |
| svg_missing_title | 1014 |
| svg_missing_desc | 1014 |
| figures_with_svg | 980 |
| twinned | 0 |
| broken_internal_links | 73 |
| files_without_main_landmark | 140 |

### F:/Code by Akshat/mppsc deepai/polity/src
| Category | Value |
| --- | --- |
| files | 33 |
| script_tags | 0 |
| files_with_em_or_en_dash | 23 |
| svg_total | 80 |
| svg_missing_viewBox | 0 |
| svg_missing_title | 80 |
| svg_missing_desc | 80 |
| figures_with_svg | 80 |
| twinned | 0 |
| broken_internal_links | 2 |
| files_without_main_landmark | 33 |

## 2 Critical findings list
The following critical findings are listed in order of severity:
* 73 broken internal links in the polity layer
* 40 files with em or en dash in the polity layer
* 23 files with em or en dash in the polity/src layer
* 2 broken internal links in the book layer
* 2 broken internal links in the polity/src layer
* 1 script tag in the book layer
* 42 script tags in the polity layer

## 3 Limits
The polity root layer scan is recursive and includes non-serving subdirectories. The twinned feature uses the in-figure twin contract with a value of 0. No gate is approved. Verdict vocabulary HOLD or REVISE per layer is not assigned here, as this report is for feature observation only.