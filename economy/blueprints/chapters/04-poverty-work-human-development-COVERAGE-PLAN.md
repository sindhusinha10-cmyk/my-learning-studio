# Display 04: Poverty, Work and Human Development Coverage Plan

**Chapter source file to be built later:** `economy/book/src/04-poverty-work-human-development.html`

**Module:** `M1`

**Status:** Planning only. No economics book is deposited on the reachable branch. No D1 data discovery or D2 explanation lock is complete.

## 1. Chapter coverage contract

| Coverage item | Count |
|---|---:|
| Topics or stations | 6 |
| Provisional subtopics | 24 |
| D1 data discovery returns accepted | 0 of 24 |
| D2 explanation locks accepted | 0 of 6 stations |
| Book table of contents mappings accepted | 0 |

This plan does not claim that a named textbook contains a matching chapter. After deposit, every book table of contents and heading map must be searched against the 24 subtopic search terms in the subtopic blueprint.

**Official evidence family for D1:** PLFS and household surveys; NFHS; NITI Aayog poverty material; MP official social data

## 2. Topic data spine

| Topic | Data form | First evidence | Reader task | Master visual | Narrative |
|---|---|---|---|---|---|
| `E04-S1` Poverty lines, poverty gap and multidimensional poverty | DISTRIBUTION | Household consumption distribution, poverty line, poverty gap and MPI deprivation indicators | Calculate headcount, depth and deprivation contributions | Consumption distribution and MPI component bars | HOUSEHOLD_CASES |
| `E04-S2` Lorenz curve and Gini coefficient | DISTRIBUTION MODEL | Cumulative population shares and cumulative income or consumption shares | Construct the Lorenz curve and calculate the Gini area ratio | Phase by phase Lorenz builder | NO_STORY |
| `E04-S3` Labour force, unemployment and underemployment | SURVEY CLASSIFICATION | PLFS labour force, workforce, unemployment, usual status and current weekly status | Classify sample persons and calculate LFPR, WPR and unemployment rate | Status decision tree and denominator bars | MICRO_SCENARIO |
| `E04-S4` Women work, migration and informal livelihoods | DISTRIBUTION + FLOW | Women LFPR, work status, earnings, time use and migration streams | Decompose participation by work type and trace migration direction | Group bars and origin destination flow map | CASE_NARRATIVE |
| `E04-S5` Demography, health, education and nutrition | SOCIAL CROSS SECTION | Fertility, mortality, immunisation, schooling, learning and nutrition indicators | Separate inputs, service use and outcomes by age group | Small multiples with indicator definitions | NO_STORY |
| `E04-S6` Madhya Pradesh human development disparities | SPATIAL SOCIAL DATA | MP district MPI, health, education, nutrition and work indicators | Rank district gaps and test input against outcome patterns | District maps with indicator rank strips | NO_STORY |

## 3. Subtopic explanation blueprint

### E04-S1: Poverty lines, poverty gap and multidimensional poverty

**Explanation sequence after D2:** Show the whole distribution before any average; calculate headcount, depth and deprivation contributions; identify the groups the average hides; compare absolute and relative gaps.

**Failure mode:** Money metric poverty and multidimensional poverty are different measures

| Subtopic | Evidence that must establish it | Visual component | Current route |
|---|---|---|---|
| `E04-S1.1` Poverty line and headcount ratio | Within the station evidence hunt (Household consumption distribution, poverty line, poverty gap and MPI deprivation indicators), isolate the table, text, variable or case that directly establishes: Poverty line and headcount ratio. | separate distribution band, group bar or percentile row for Poverty line and headcount ratio | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S1.2` Poverty gap and severity | Within the station evidence hunt (Household consumption distribution, poverty line, poverty gap and MPI deprivation indicators), isolate the table, text, variable or case that directly establishes: Poverty gap and severity. | separate distribution band, group bar or percentile row for Poverty gap and severity | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S1.3` Multidimensional deprivation indicators | Within the station evidence hunt (Household consumption distribution, poverty line, poverty gap and MPI deprivation indicators), isolate the table, text, variable or case that directly establishes: Multidimensional deprivation indicators. | separate distribution band, group bar or percentile row for Multidimensional deprivation indicators | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S1.4` MPI construction and decomposition | Within the station evidence hunt (Household consumption distribution, poverty line, poverty gap and MPI deprivation indicators), isolate the table, text, variable or case that directly establishes: MPI construction and decomposition. | separate distribution band, group bar or percentile row for MPI construction and decomposition | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |

**MP rule:** CONDITIONAL MP COMPARATOR: add only where the same indicator, period and definition exist; otherwise record NO COMPARABLE MP CUT.

### E04-S2: Lorenz curve and Gini coefficient

**Explanation sequence after D2:** Show the whole distribution before any average; construct the Lorenz curve and calculate the Gini area ratio; identify the groups the average hides; compare absolute and relative gaps.

**Failure mode:** Income Gini and consumption Gini are not interchangeable

| Subtopic | Evidence that must establish it | Visual component | Current route |
|---|---|---|---|
| `E04-S2.1` Ranking and cumulative shares | Within the station evidence hunt (Cumulative population shares and cumulative income or consumption shares), isolate the table, text, variable or case that directly establishes: Ranking and cumulative shares. | separate distribution band, group bar or percentile row for Ranking and cumulative shares | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S2.2` Lorenz curve construction | Within the station evidence hunt (Cumulative population shares and cumulative income or consumption shares), isolate the table, text, variable or case that directly establishes: Lorenz curve construction. | separate distribution band, group bar or percentile row for Lorenz curve construction | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S2.3` Gini area calculation | Within the station evidence hunt (Cumulative population shares and cumulative income or consumption shares), isolate the table, text, variable or case that directly establishes: Gini area calculation. | separate distribution band, group bar or percentile row for Gini area calculation | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S2.4` Income against consumption inequality | Within the station evidence hunt (Cumulative population shares and cumulative income or consumption shares), isolate the table, text, variable or case that directly establishes: Income against consumption inequality. | separate distribution band, group bar or percentile row for Income against consumption inequality | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |

**MP rule:** CONDITIONAL MP COMPARATOR: add only where the same indicator, period and definition exist; otherwise record NO COMPARABLE MP CUT.

### E04-S3: Labour force, unemployment and underemployment

**Explanation sequence after D2:** Define the universe, frame and denominator; work a tiny classification example; classify sample persons and calculate LFPR, WPR and unemployment rate; state uncertainty before using the headline.

**Failure mode:** Low unemployment can coexist with poor quality work

| Subtopic | Evidence that must establish it | Visual component | Current route |
|---|---|---|---|
| `E04-S3.1` Labour force and workforce definitions | Within the station evidence hunt (PLFS labour force, workforce, unemployment, usual status and current weekly status), isolate the table, text, variable or case that directly establishes: Labour force and workforce definitions. | separate decision branch, frame box or repaired chart element for Labour force and workforce definitions | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S3.2` Usual and current weekly status | Within the station evidence hunt (PLFS labour force, workforce, unemployment, usual status and current weekly status), isolate the table, text, variable or case that directly establishes: Usual and current weekly status. | separate decision branch, frame box or repaired chart element for Usual and current weekly status | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S3.3` Unemployment rate denominators | Within the station evidence hunt (PLFS labour force, workforce, unemployment, usual status and current weekly status), isolate the table, text, variable or case that directly establishes: Unemployment rate denominators. | separate decision branch, frame box or repaired chart element for Unemployment rate denominators | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S3.4` Underemployment and visible hours | Within the station evidence hunt (PLFS labour force, workforce, unemployment, usual status and current weekly status), isolate the table, text, variable or case that directly establishes: Underemployment and visible hours. | separate decision branch, frame box or repaired chart element for Underemployment and visible hours | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |

**MP rule:** CONDITIONAL MP COMPARATOR: add only where the same indicator, period and definition exist; otherwise record NO COMPARABLE MP CUT.

### E04-S4: Women work, migration and informal livelihoods

**Explanation sequence after D2:** Show the whole distribution before any average; decompose participation by work type and trace migration direction; identify the groups the average hides; compare absolute and relative gaps.

**Failure mode:** Rising self employment is not automatic evidence of better work

| Subtopic | Evidence that must establish it | Visual component | Current route |
|---|---|---|---|
| `E04-S4.1` Female labour force measurement | Within the station evidence hunt (Women LFPR, work status, earnings, time use and migration streams), isolate the table, text, variable or case that directly establishes: Female labour force measurement. | separate map layer or ranked district strip for Female labour force measurement | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S4.2` Paid unpaid and care work | Within the station evidence hunt (Women LFPR, work status, earnings, time use and migration streams), isolate the table, text, variable or case that directly establishes: Paid unpaid and care work. | separate map layer or ranked district strip for Paid unpaid and care work | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S4.3` Migration streams and remittances | Within the station evidence hunt (Women LFPR, work status, earnings, time use and migration streams), isolate the table, text, variable or case that directly establishes: Migration streams and remittances. | separate map layer or ranked district strip for Migration streams and remittances | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S4.4` Informal livelihood risks | Within the station evidence hunt (Women LFPR, work status, earnings, time use and migration streams), isolate the table, text, variable or case that directly establishes: Informal livelihood risks. | separate map layer or ranked district strip for Informal livelihood risks | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |

**MP rule:** CONDITIONAL MP COMPARATOR: add only where the same indicator, period and definition exist; otherwise record NO COMPARABLE MP CUT.

### E04-S5: Demography, health, education and nutrition

**Explanation sequence after D2:** Put every unit on the same definition, period and denominator; rank before averaging; separate inputs, service use and outcomes by age group; inspect composition effects.

**Failure mode:** Each indicator has a different denominator and reference period

| Subtopic | Evidence that must establish it | Visual component | Current route |
|---|---|---|---|
| `E04-S5.1` Population age structure and fertility | Within the station evidence hunt (Fertility, mortality, immunisation, schooling, learning and nutrition indicators), isolate the table, text, variable or case that directly establishes: Population age structure and fertility. | separate ranked bar or paired comparison row for Population age structure and fertility | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S5.2` Mortality and public health outcomes | Within the station evidence hunt (Fertility, mortality, immunisation, schooling, learning and nutrition indicators), isolate the table, text, variable or case that directly establishes: Mortality and public health outcomes. | separate ranked bar or paired comparison row for Mortality and public health outcomes | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S5.3` Schooling and learning measures | Within the station evidence hunt (Fertility, mortality, immunisation, schooling, learning and nutrition indicators), isolate the table, text, variable or case that directly establishes: Schooling and learning measures. | separate ranked bar or paired comparison row for Schooling and learning measures | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |
| `E04-S5.4` Nutrition indicators and life cycle | Within the station evidence hunt (Fertility, mortality, immunisation, schooling, learning and nutrition indicators), isolate the table, text, variable or case that directly establishes: Nutrition indicators and life cycle. | separate ranked bar or paired comparison row for Nutrition indicators and life cycle | DATA_WATCH; INDIA_STRUCTURAL_2020_2024 + INDIA_CURRENT_2024_FREEZE |

**MP rule:** CONDITIONAL MP COMPARATOR: add only where the same indicator, period and definition exist; otherwise record NO COMPARABLE MP CUT.

### E04-S6: Madhya Pradesh human development disparities

**Explanation sequence after D2:** Map values before ranking them; inspect missing or changed boundaries; rank district gaps and test input against outcome patterns; explain the place specific mechanism.

**Failure mode:** District averages conceal social group gaps

| Subtopic | Evidence that must establish it | Visual component | Current route |
|---|---|---|---|
| `E04-S6.1` District MPI and deprivation | Within the station evidence hunt (MP district MPI, health, education, nutrition and work indicators), isolate the table, text, variable or case that directly establishes: District MPI and deprivation. | separate map layer or ranked district strip for District MPI and deprivation | MP_ECONOMY; DATA_WATCH |
| `E04-S6.2` Health and education disparities | Within the station evidence hunt (MP district MPI, health, education, nutrition and work indicators), isolate the table, text, variable or case that directly establishes: Health and education disparities. | separate map layer or ranked district strip for Health and education disparities | MP_ECONOMY; DATA_WATCH |
| `E04-S6.3` Work and income disparities | Within the station evidence hunt (MP district MPI, health, education, nutrition and work indicators), isolate the table, text, variable or case that directly establishes: Work and income disparities. | separate map layer or ranked district strip for Work and income disparities | MP_ECONOMY; DATA_WATCH |
| `E04-S6.4` Social group and regional gaps | Within the station evidence hunt (MP district MPI, health, education, nutrition and work indicators), isolate the table, text, variable or case that directly establishes: Social group and regional gaps. | separate map layer or ranked district strip for Social group and regional gaps | MP_ECONOMY; DATA_WATCH |

**MP rule:** EXPLICIT MP CUT REQUIRED: use the named MP source and align period, unit and definition with India.

## 4. Chapter visual production rule

Build one master visual per station only when the D1 evidence supports it. Every subtopic must map to a visible series, row, layer, node, step, branch or evidence tile. A subtopic that exists only in a caption is not visual coverage.

Raster scenes are optional and must be text free. All numbers, labels and conclusions remain SVG text with an HTML data twin.

## 5. Chapter acceptance checklist

1. All 24 subtopics have a D1 candidate evidence object or an approved downgrade.
2. All six station reader tasks are recalculated from supplied values.
3. Every deposited book table of contents has been searched against all 24 subtopics.
4. Textbook disagreements are recorded and settled by official evidence where the issue is current or numerical.
5. Every current claim updates a named variable, rule or outcome in this chapter.
6. Every graph has period, geography, unit, denominator, release status and locator.
7. Every master visual passes the rendered font floor and human proof by slug.
8. No subtopic is closed by a generic story, stock image or summary sentence.

## 6. Examination, current and visual closure under Architecture 05

This chapter closes under `economy/blueprints/EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md`. Teaching prose alone does not close the chapter.

| Closure duty | Chapter requirement | Canonical record |
|---|---|---|
| Current coverage | Six station rows closed across streams: INDIA_CURRENT_2024_FREEZE | `CURRENT-COVERAGE-MATRIX-01.tsv` and `CURRENT-EVIDENCE-LEDGER-01.tsv` |
| Official PYQ search | All 24 subtopics searched in UPSC Prelims, MPPSC Prelims, UPSC Mains and MPPSC Mains deposited papers | `QUESTION-COVERAGE-LEDGER-01.tsv` and `QUESTION-LEDGER-01.tsv` |
| Prelims model floor | 36 blueprints: 18 UPSC pattern and 18 MPPSC pattern | `QUESTION-COVERAGE-LEDGER-01.tsv` |
| Tier B Mains blueprints | `EMA-E04-S1-B`, `EMA-E04-S2-B`, `EMA-E04-S3-B`, `EMA-E04-S4-B`, `EMA-E04-S5-B`, `EMA-E04-S6-B` | `MAINS-ANSWER-LEDGER-01.tsv` |
| Visual density | Six station rows proofed on the built surface. Scene classes: MASTER_PLATE_REQUIRED_SCENE_ONLY_IF_D1_FINDS_A_REAL_SETTING: 3; RICH_MECHANISM_OR_DATA_PLATE_REQUIRED_NO_STOCK_PHOTO: 1; VECTOR_SCENE_OR_CLEARED_RASTER_REQUIRED: 2 | `VISUAL-DENSITY-LEDGER-01.tsv` |

### Tier A handwritten answer slots

| Slot | Primary station | Track and language | Pen visual duty |
|---|---|---|---|
| `EMA-D04-A1` | `E04-S1` Poverty lines, poverty gap and multidimensional poverty | UPSC; ENGLISH; marks pattern 15 | Two pen visual devices: one main diagram and one map, flow, account or mini chart: distribution sketch with cumulative shares or grouped bars and the equality reference |
| `EMA-D04-A2` | `E04-S3` Labour force, unemployment and underemployment | UPSC; ENGLISH; marks pattern 10 | At least one pen diagram placed where the argument turns: two by two classification box with one example in each cell |
| `EMA-D04-A3` | `E04-S5` Demography, health, education and nutrition | MPPSC; ENGLISH_OR_HINDI; marks pattern LOCK_FROM_MPPSC_NOTIFICATION | At least one pen diagram placed where the argument turns: two by two classification box with one example in each cell |
| `EMA-D04-A4` | `E04-S6` Madhya Pradesh human development disparities | MPPSC; HINDI_REQUIRED; marks pattern LOCK_FROM_MPPSC_NOTIFICATION | At least one pen diagram placed where the argument turns: outline map with three labelled zones, one route and one legend box |

### Chapter examination acceptance additions

1. A question receives the PYQ label only after the official paper is deposited, opened and mapped to station and subtopic IDs.
2. Every model question carries a visible MODEL label and a recorded trend, syllabus, book, data or current basis.
3. Every current claim in the chapter resolves to a verified current evidence row with a review date.
4. Every Tier A slot locks its question, evidence, script data and pen diagram during chapter production, even when ink production is batched later.
5. Figure and image counts are reported from the built reader surface, with source counts shown separately.

## 7. Final System closure under Architecture 06

### 7.1 Research and evidence entry

Chapter research begins with `RR-20`, issued at `economy/research/requests/RR-20-ch04-d1-research.md`. The returned result belongs at `economy/research/research-result/RR-20-ch04-d1-research.md`. A combined return is accepted only when it begins this chapter result with `## RR-20`.

The ingestion report must map every row to `E04-S1` to `E04-S6` and to the 24 subtopic IDs. Unmapped claims remain in the result conflicts section and do not enter chapter copy.

### 7.2 Representation, mathematics and fact closure

| Control | Chapter duty |
|---|---|
| Representation | Confirm 24 rows in `SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`. Use the carrier that fits the evidence form found at D1. |
| Mathematics | Research 6 rows in `MATHEMATICS-COVERAGE-LEDGER-01.tsv`. A formula row needs symbols, derivation or a no-formula reason, worked use and common error. |
| Fact and myth | Research 6 rows in `FACT-MYTH-COVERAGE-01.tsv`. Page claims enter `FACT-CHECK-LEDGER-01.tsv` before a verdict or myth card is served. |
| Numbers | Every served data value resolves to a verified row in `ECONOMY-NUMBER-LEDGER-01.tsv` with period, geography, unit, denominator where required, base or price basis, series vintage, release status, source table and calculation record. The chapter HTML must pass `number_census.py`. |
| Assets | Resolve 36 requests for this display: 6 master plates, 6 hand redraw specifications and 24 subtopic components. |
| Omni | Scene candidates remain in the decision queue until D1 facts, route and aspect ratio are locked and a prompt is released. |

Tables, category trees and Smart Diagrams carry structure. Long paragraphs are reserved for reasoning that cannot be represented more clearly without losing a fact.

### 7.3 User stories and test loop

The chapter story is `US-CH04`. Station stories `US-E04-S1` to `US-E04-S6` close only when evidence, representation, mathematics decision, fact decision, current duty, visual packet and examination bridge all pass.

Kilo runs the failing acceptance check first, implements the story, reruns acceptance from the first criterion, then runs unit, regression, render, performance and accessibility checks. Any failed criterion returns the story to analysis and implementation. Kilo may report `DEV_DONE`; Auditor 2 alone records `ACCEPTED`.

## Amendment 02: SpecKit unit binding

**Implementation unit:** `SKU-CH04`

**Unit specification:** `economy/speckit/units/SKU-CH04-04-poverty-work-human-development.md`

**D1 request:** `RR-20`

**Unit stories:** KUS-CH04-01; KUS-CH04-02; KUS-CH04-03; KUS-CH04-04; KUS-CH04-05

D1 closes only from deposited book and official evidence mapped to the six stations and 24 subtopics. D2 closes only when exact formula or no formula decisions, fact source pages, current duties, question routes, term links and 24 distinct representation differences are recorded. The starting representation rows for this display are `SEED_NOT_LOCKED` and do not authorise a build.

The scoped acceptance command is `python3 economy/work/speckit_unit_check.py --unit SKU-CH04 --mode implementation`. Kilo runs it before implementation, reworks every failure and retests from the first criterion. Station stories use the same command with the exact `--station` argument.
