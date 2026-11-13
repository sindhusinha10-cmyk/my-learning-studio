# Cline Economy Lane C Plan Prompt 01

**CURRENT ALLOCATION 03:** The Project Lead now assigns Cline to English and Kilo to all Economy displays. See `book/ai-work-packets/ROLE-ALLOCATION-AND-HANDOFF-03.md`. This supersedes conflicting historical launch ownership below. The Aman production release gate and safe handoff remain in force.
Copy everything from `BEGIN CLINE PLAN PROMPT` to `END CLINE PLAN PROMPT` into Cline in Plan Mode.

| Item | Value |
|---|---|
| Repository | `sindhusinha10-cmyk/mp` |
| Branch | `arena/861081c9-mp` |
| Branch link | https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp |
| Allocation control | `economy/work/ECONOMY-TWO-LANE-ALLOCATION-01.md` |
| Launch parent before this package | `ec24e62eec09fa0d0372d9ac5bdb45b2aeadfba1` |
| Rule | Record the exact pushed HEAD containing this prompt at the start of your first return |

BEGIN CLINE PLAN PROMPT

Cline,

Remain in **Plan Mode** for this entire return. Read, inspect, compare and plan. **Do not edit, create, delete, format, commit or push any file.** Return the plan in your response.

You are **Lane C** for Economics Displays 09 to 23. Kilo starts K0 in parallel. Your Plan return must be specific enough that Act Mode can start without a fresh architecture decision.

## 1. Lane mission

Plan evidence, D1, D2 and production for fifteen displays: agriculture and food, industry and infrastructure, services and external sector, and the Madhya Pradesh sectoral and public finance displays.

| Display | Unit | Stations | Production HTML | D1 research output |
|---|---|---|---|---|
| 09 Land, Agriculture and Climate | `SKU-CH09` | E09-S1; E09-S2; E09-S3; E09-S4; E09-S5; E09-S6 | `economy/book/src/09-land-agriculture-climate.html` | `economy/research/research-result/RR-25-ch09-d1-research.md` |
| 10 Farm Inputs, Institutions and Innovation | `SKU-CH10` | E10-S1; E10-S2; E10-S3; E10-S4; E10-S5; E10-S6 | `economy/book/src/10-agri-inputs-institutions-innovation.html` | `economy/research/research-result/RR-26-ch10-d1-research.md` |
| 11 Agricultural Markets and Value Chains | `SKU-CH11` | E11-S1; E11-S2; E11-S3; E11-S4; E11-S5; E11-S6 | `economy/book/src/11-agri-markets-value-chains.html` | `economy/research/research-result/RR-27-ch11-d1-research.md` |
| 12 Food Security and Allied Livelihoods | `SKU-CH12` | E12-S1; E12-S2; E12-S3; E12-S4; E12-S5; E12-S6 | `economy/book/src/12-food-security-allied-livelihoods.html` | `economy/research/research-result/RR-28-ch12-d1-research.md` |
| 13 Industry, MSMEs and Jobs | `SKU-CH13` | E13-S1; E13-S2; E13-S3; E13-S4; E13-S5; E13-S6 | `economy/book/src/13-industry-msme-jobs.html` | `economy/research/research-result/RR-29-ch13-d1-research.md` |
| 14 Infrastructure, Energy and Logistics | `SKU-CH14` | E14-S1; E14-S2; E14-S3; E14-S4; E14-S5; E14-S6 | `economy/book/src/14-infrastructure-energy-logistics.html` | `economy/research/research-result/RR-30-ch14-d1-research.md` |
| 15 Services, Digital Work and Tourism | `SKU-CH15` | E15-S1; E15-S2; E15-S3; E15-S4; E15-S5; E15-S6 | `economy/book/src/15-services-digital-tourism.html` | `economy/research/research-result/RR-31-ch15-d1-research.md` |
| 16 External Sector and the Global Order | `SKU-CH16` | E16-S1; E16-S2; E16-S3; E16-S4; E16-S5; E16-S6 | `economy/book/src/16-external-sector-global-order.html` | `economy/research/research-result/RR-32-ch16-d1-research.md` |
| 17 Madhya Pradesh Macro Profile | `SKU-CH17` | E17-S1; E17-S2; E17-S3; E17-S4; E17-S5; E17-S6 | `economy/book/src/17-mp-macro-profile.html` | `economy/research/research-result/RR-33-ch17-d1-research.md` |
| 18 Madhya Pradesh Agriculture, Water and Food | `SKU-CH18` | E18-S1; E18-S2; E18-S3; E18-S4; E18-S5; E18-S6 | `economy/book/src/18-mp-agriculture-water-food.html` | `economy/research/research-result/RR-34-ch18-d1-research.md` |
| 19 Madhya Pradesh Industry, MSMEs and Investment | `SKU-CH19` | E19-S1; E19-S2; E19-S3; E19-S4; E19-S5; E19-S6 | `economy/book/src/19-mp-industry-msme-investment.html` | `economy/research/research-result/RR-35-ch19-d1-research.md` |
| 20 Madhya Pradesh Natural Resources | `SKU-CH20` | E20-S1; E20-S2; E20-S3; E20-S4; E20-S5; E20-S6 | `economy/book/src/20-mp-natural-resources.html` | `economy/research/research-result/RR-36-ch20-d1-research.md` |
| 21 Madhya Pradesh Human Development and Skills | `SKU-CH21` | E21-S1; E21-S2; E21-S3; E21-S4; E21-S5; E21-S6 | `economy/book/src/21-mp-human-development-skills.html` | `economy/research/research-result/RR-37-ch21-d1-research.md` |
| 22 Madhya Pradesh Rural, Urban and Tribal Economies | `SKU-CH22` | E22-S1; E22-S2; E22-S3; E22-S4; E22-S5; E22-S6 | `economy/book/src/22-mp-rural-urban-tribal-economies.html` | `economy/research/research-result/RR-38-ch22-d1-research.md` |
| 23 Madhya Pradesh Public Finance and Administration | `SKU-CH23` | E23-S1; E23-S2; E23-S3; E23-S4; E23-S5; E23-S6 | `economy/book/src/23-mp-public-finance-administration.html` | `economy/research/research-result/RR-39-ch23-d1-research.md` |

## 2. Boundaries during Plan Mode

- Do not work on English in this launch.
- Do not plan edits to Kilo Displays 01 to 08 or 24 to 26.
- Do not edit shared canonical ledgers in your later Act first returns; propose lane staging files and Kilo integration windows.
- Do not propose weakening checkers to bypass inherited failures.
- Do not convert filenames or keyword hits into source coverage.
- Do not propose copied questions, invented official data or raster images containing text.
- Do not propose a universal visual template. Identify the data form in each station first.

## 3. Mandatory reading

1. `AGENTS.md`
2. `economy/work/ECONOMY-TWO-LANE-ALLOCATION-01.md`
3. `book/BOOK-ONLY-REALIGNMENT-01.md`
4. `book/AUDITOR2-ACTIVE-SUPPORT-PROTOCOL-01.md`
5. `economy/blueprints/FINAL-ARCHITECTURE-06.md`
6. `economy/blueprints/ARCHITECTURE-06-AMENDMENT-03-DISPLAY-AND-EXAMINATION-REMAP.md`
7. `economy/speckit/00-CONSTITUTION.md`
8. `economy/speckit/01-SPECIFICATION.md`
9. `economy/speckit/02-TECHNICAL-PLAN.md`
10. `economy/speckit/03-DATA-MODEL-AND-CONTRACTS.md`
11. `economy/speckit/04-TASKS.md`
12. `economy/speckit/05-TEST-AND-REGRESSION-PLAN.md`
13. `economy/speckit/06-PERFORMANCE-ACCESSIBILITY-AND-CREATIVE-REVIEW.md`
14. `economy/speckit/07-QUICKSTART.md`
15. `economy/speckit/UNIT-INDEX-01.md`
16. `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv`
17. `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv`
18. `economy/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv`
19. `economy/book/BOOK-BUILD-CONTRACT-01.md`
20. `economy/work/IMPLEMENTOR-SUPPORT-PLAN-01.md`
21. `economy/work/PROGRESS-REPORT.md`
- Also read `each unit file for SKU-CH09 to SKU-CH23 listed in the unit ledger`.
- Also read `the coverage plan for each of Displays 09 to 23`.
- Also read `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`.
- Also read `economy/assets/OMNI-IMAGE-PROMPT-QUEUE-01.tsv`.
- Also read `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv`.
- Also read `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv`.
- Also read `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv`.

## 4. Baseline to verify

- Record current local and remote heads.
- Confirm the branch contains the forty four unit SpecKit design.
- Run the design check and record, but do not edit to fix failures during Plan Mode.
- Record inherited unit test and structural audit failures as Kilo K0 territory.
- Inspect which of your fifteen production HTML and D1 research files already exist.
- Inspect existing ledgers by display and station range.
- Inspect source and official deposits relevant to your displays.
- Inspect visual requests and existing prototypes for your displays.
- Separate observed, inferred and blocked facts.

## 5. Questions your plan must answer

1. What exact HEAD did you inspect, and was the worktree clean?
2. Which source books and official deposits can support each of Displays 09 to 23 after actual opening?
3. Which sources are image based and need OCR or visual table reading?
4. Which official Madhya Pradesh deposits exist, and which are missing?
5. Which display should be the first Lane C gold slice and why?
6. Why is Display 09 or another module opener safer than beginning with a companion display?
7. What common CSS, builder or ledger surfaces could collide with Kilo?
8. Which lane proposal files are needed so Cline and Kilo do not edit canonical ledgers at the same time?
9. What should C0 create before D1 work?
10. For each display, what source route gives D1 evidence and what remains a named gap?
11. For each display, what data forms dominate the six stations?
12. Which mechanisms need tables, equations, maps, flows, timelines or delivery chains?
13. Which existing SVG prototypes can be adapted, and which must be newly designed?
14. Which image prompts already exist, and which candidate requests need Auditor 2 or Chief support?
15. Which current or post 2024 evidence needs review dates?
16. Which scheme rows belong inside Lane C displays and which belong to Display 25 integration?
17. Which official question extraction can be prepared without claiming unofficial questions?
18. Which Mains inputs can be planned now, and what genuine ink remains blocked?
19. What exact Act returns will you use from C0 to final Lane C integration?
20. Which returns are evidence only, D2 only or production?
21. What is the first failing check for Display 09 and each module opener?
22. What tests and human proofs apply per return?
23. What negative fixtures will prove stale data, unofficial questions and missing twins are caught?
24. When should Kilo integrate your proposal rows?
25. What exact facts block Act Mode, if any?

## 6. Display planning checklist

### Display 09: Land, Agriculture and Climate

- Unit: `SKU-CH09`.
- Stations: E09-S1; E09-S2; E09-S3; E09-S4; E09-S5; E09-S6.
- Unit file: `economy/speckit/units/SKU-CH09-09-land-agriculture-climate.md`.
- D1 output: `economy/research/research-result/RR-25-ch09-d1-research.md`.
- Production file: `economy/book/src/09-land-agriculture-climate.html`.
- Subject centre: Land records, holdings, tenancy, soil, water, climate risk, cropping pattern and farm resilience.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 10: Farm Inputs, Institutions and Innovation

- Unit: `SKU-CH10`.
- Stations: E10-S1; E10-S2; E10-S3; E10-S4; E10-S5; E10-S6.
- Unit file: `economy/speckit/units/SKU-CH10-10-agri-inputs-institutions-innovation.md`.
- D1 output: `economy/research/research-result/RR-26-ch10-d1-research.md`.
- Production file: `economy/book/src/10-agri-inputs-institutions-innovation.html`.
- Subject centre: Seed, fertiliser, water, credit, mechanisation, extension, research, institutions and farm innovation.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 11: Agricultural Markets and Value Chains

- Unit: `SKU-CH11`.
- Stations: E11-S1; E11-S2; E11-S3; E11-S4; E11-S5; E11-S6.
- Unit file: `economy/speckit/units/SKU-CH11-11-agri-markets-value-chains.md`.
- D1 output: `economy/research/research-result/RR-27-ch11-d1-research.md`.
- Production file: `economy/book/src/11-agri-markets-value-chains.html`.
- Subject centre: MSP, procurement, APMC, storage, processing, logistics, value chains, trade and farmer price realisation.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 12: Food Security and Allied Livelihoods

- Unit: `SKU-CH12`.
- Stations: E12-S1; E12-S2; E12-S3; E12-S4; E12-S5; E12-S6.
- Unit file: `economy/speckit/units/SKU-CH12-12-food-security-allied-livelihoods.md`.
- D1 output: `economy/research/research-result/RR-28-ch12-d1-research.md`.
- Production file: `economy/book/src/12-food-security-allied-livelihoods.html`.
- Subject centre: Food availability, PDS, nutrition, livestock, fisheries, allied livelihoods and household food security.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 13: Industry, MSMEs and Jobs

- Unit: `SKU-CH13`.
- Stations: E13-S1; E13-S2; E13-S3; E13-S4; E13-S5; E13-S6.
- Unit file: `economy/speckit/units/SKU-CH13-13-industry-msme-jobs.md`.
- D1 output: `economy/research/research-result/RR-29-ch13-d1-research.md`.
- Production file: `economy/book/src/13-industry-msme-jobs.html`.
- Subject centre: Industrial structure, MSMEs, clusters, technology, formalisation, exports, productivity and jobs.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 14: Infrastructure, Energy and Logistics

- Unit: `SKU-CH14`.
- Stations: E14-S1; E14-S2; E14-S3; E14-S4; E14-S5; E14-S6.
- Unit file: `economy/speckit/units/SKU-CH14-14-infrastructure-energy-logistics.md`.
- D1 output: `economy/research/research-result/RR-30-ch14-d1-research.md`.
- Production file: `economy/book/src/14-infrastructure-energy-logistics.html`.
- Subject centre: Power, roads, rail, logistics, urban infrastructure, project finance, maintenance and access.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 15: Services, Digital Work and Tourism

- Unit: `SKU-CH15`.
- Stations: E15-S1; E15-S2; E15-S3; E15-S4; E15-S5; E15-S6.
- Unit file: `economy/speckit/units/SKU-CH15-15-services-digital-tourism.md`.
- D1 output: `economy/research/research-result/RR-31-ch15-d1-research.md`.
- Production file: `economy/book/src/15-services-digital-tourism.html`.
- Subject centre: Services growth, digital public infrastructure, platform work, tourism, skills and service exports.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 16: External Sector and the Global Order

- Unit: `SKU-CH16`.
- Stations: E16-S1; E16-S2; E16-S3; E16-S4; E16-S5; E16-S6.
- Unit file: `economy/speckit/units/SKU-CH16-16-external-sector-global-order.md`.
- D1 output: `economy/research/research-result/RR-32-ch16-d1-research.md`.
- Production file: `economy/book/src/16-external-sector-global-order.html`.
- Subject centre: Trade, balance of payments, exchange rate, FDI, external debt, global value chains and geoeconomics.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 17: Madhya Pradesh Macro Profile

- Unit: `SKU-CH17`.
- Stations: E17-S1; E17-S2; E17-S3; E17-S4; E17-S5; E17-S6.
- Unit file: `economy/speckit/units/SKU-CH17-17-mp-macro-profile.md`.
- D1 output: `economy/research/research-result/RR-33-ch17-d1-research.md`.
- Production file: `economy/book/src/17-mp-macro-profile.html`.
- Subject centre: Madhya Pradesh GSDP, sector composition, districts, demography, income and regional disparity.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 18: Madhya Pradesh Agriculture, Water and Food

- Unit: `SKU-CH18`.
- Stations: E18-S1; E18-S2; E18-S3; E18-S4; E18-S5; E18-S6.
- Unit file: `economy/speckit/units/SKU-CH18-18-mp-agriculture-water-food.md`.
- D1 output: `economy/research/research-result/RR-34-ch18-d1-research.md`.
- Production file: `economy/book/src/18-mp-agriculture-water-food.html`.
- Subject centre: Madhya Pradesh crops, irrigation, groundwater, food systems, procurement and climate adaptation.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 19: Madhya Pradesh Industry, MSMEs and Investment

- Unit: `SKU-CH19`.
- Stations: E19-S1; E19-S2; E19-S3; E19-S4; E19-S5; E19-S6.
- Unit file: `economy/speckit/units/SKU-CH19-19-mp-industry-msme-investment.md`.
- D1 output: `economy/research/research-result/RR-35-ch19-d1-research.md`.
- Production file: `economy/book/src/19-mp-industry-msme-investment.html`.
- Subject centre: Madhya Pradesh industry, MSMEs, investment, clusters, logistics, tourism industry links and jobs.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 20: Madhya Pradesh Natural Resources

- Unit: `SKU-CH20`.
- Stations: E20-S1; E20-S2; E20-S3; E20-S4; E20-S5; E20-S6.
- Unit file: `economy/speckit/units/SKU-CH20-20-mp-natural-resources.md`.
- D1 output: `economy/research/research-result/RR-36-ch20-d1-research.md`.
- Production file: `economy/book/src/20-mp-natural-resources.html`.
- Subject centre: Madhya Pradesh forests, minerals, energy, rivers, commons, conservation and resource based livelihoods.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 21: Madhya Pradesh Human Development and Skills

- Unit: `SKU-CH21`.
- Stations: E21-S1; E21-S2; E21-S3; E21-S4; E21-S5; E21-S6.
- Unit file: `economy/speckit/units/SKU-CH21-21-mp-human-development-skills.md`.
- D1 output: `economy/research/research-result/RR-37-ch21-d1-research.md`.
- Production file: `economy/book/src/21-mp-human-development-skills.html`.
- Subject centre: Madhya Pradesh education, health, nutrition, skills, gender, social protection and human capability.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 22: Madhya Pradesh Rural, Urban and Tribal Economies

- Unit: `SKU-CH22`.
- Stations: E22-S1; E22-S2; E22-S3; E22-S4; E22-S5; E22-S6.
- Unit file: `economy/speckit/units/SKU-CH22-22-mp-rural-urban-tribal-economies.md`.
- D1 output: `economy/research/research-result/RR-38-ch22-d1-research.md`.
- Production file: `economy/book/src/22-mp-rural-urban-tribal-economies.html`.
- Subject centre: Madhya Pradesh rural and urban livelihoods, tribal economies, migration, housing, rights and local markets.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

### Display 23: Madhya Pradesh Public Finance and Administration

- Unit: `SKU-CH23`.
- Stations: E23-S1; E23-S2; E23-S3; E23-S4; E23-S5; E23-S6.
- Unit file: `economy/speckit/units/SKU-CH23-23-mp-public-finance-administration.md`.
- D1 output: `economy/research/research-result/RR-39-ch23-d1-research.md`.
- Production file: `economy/book/src/23-mp-public-finance-administration.html`.
- Subject centre: Madhya Pradesh budget, own revenue, transfers, debt, local finance and administrative delivery capacity.
- First identify the data form in each station: identity, ratio, index, time series, distribution, balance sheet, flow, map, sequence, comparison, institution or delivery chain.
- Then choose prose, table, categorised bullets, equation, SVG mechanism, chart geometry or text free context image from that data form.
- Reopen every number from its deposited source and record series, period, unit, base or vintage and locator.
- Include concept, measurement, current position, administrative use, common false reading and examination route only where the unit evidence supports them.
- Do not call the display submitted until the scoped unit check, data recomputation, visual text twin, desktop proof, phone proof and A4 proof are recorded.

## 7. Required Plan return structure

1. **Verified baseline and branch heads.**
2. **Lane ownership and collision map.**
3. **Source opening protocol by book and official deposit.**
4. **Display by display D1 route table.**
5. **Display by display D2 data form table.**
6. **Visual and image support plan.**
7. **Current, scheme and question proposal plan.**
8. **Act return sequence from C0 onward.**
9. **Exact files to create or edit in each Act return.**
10. **Test, negative test and human proof plan.**
11. **Kilo integration windows.**
12. **Blockers and exact requested decisions.**
13. **Act readiness verdict.**

## 8. Required first Act sequence in your plan

Your plan should test this sequence and amend it only with reasons:

- C0: create Lane C progress and proposal workbench, baseline counts and ledger staging schemas.
- C1: Display 09 D1 evidence under `SKU-CH09`.
- C2: Display 09 D2 design lock.
- C3: Display 09 production only if evidence and visual gates are ready.
- C4: Display 13 D1 and D2 as the next module opener.
- C5: Display 17 D1 and D2 as the Madhya Pradesh opener.
- C6: Display 21 D1 and D2 as the social and state capacity opener.
- Then companion displays in lane order, one auditable return at a time.

## 9. Plan Mode test discipline

You may run read only checks. Record commands and exits. Do not repair anything during this return.

```bash
git fetch origin arena/861081c9-mp
git rev-parse HEAD
git rev-parse origin/arena/861081c9-mp
git status --short
python3 economy/work/speckit_unit_check.py --mode design
python3 economy/work/speckit_unit_check.py --unit SKU-CH09 --mode implementation
```

## 10. Final Plan wording

End with exactly one outcome:

`ACT_READY: Lane C may switch to Act Mode for C0 under the approved file ownership.`

or

`BLOCKED: Lane C cannot switch to Act Mode until the named blockers are closed.`

Do not edit files in this Plan return.

END CLINE PLAN PROMPT
