# Economy: Findings, Research and Design Plan 02

**CURRENT ALLOCATION 03:** The Project Lead now assigns Cline to English and Kilo to all Economy displays. See `book/ai-work-packets/ROLE-ALLOCATION-AND-HANDOFF-03.md`. This supersedes conflicting historical launch ownership below. The Aman production release gate and safe handoff remain in force.
**Status:** Controlling planning synthesis, not source verification or accepted production. Read `book/TWO-BOOK-SPECKIT-DESIGN-AND-EXECUTION-PLAN-02.md` first. Existing ledgers and approved amendments remain canonical.

## 1. Product and programme decisions

- The common PSC system covers six volumes. Economy is Volume 4. Its static HTML, print CSS and PDF proof are a book, not a visualizer or video. Teach UPSC and MPPSC using opened official syllabus and papers. Do not assert that every possible examination fact is covered without a mapped source and audit.
- Amendment 03 is `APPROVED DEFAULT`: Display 01 National Income Aggregates; Display 02 Price Indices and Macro Stability; Economic Reasoning is Foundation Primer F00; 26 displays remain. Base year treatments require current official releases and version checks: National Accounts 2022-23, CPI 2024 = 100, and IIP, WPI and PPI 2022-23 are programme targets, not a substitute for opened release evidence. Check whether each release and series actually uses the proposed base.
- The former fixed ten frame story and recurring cast are withdrawn. The data or evidence form controls the explanation and visual. Use a story only where a real mechanism, case or sequence warrants it. No fact is removed to make a design shorter.
- The resource baseline is 18 unique deposited rows, not 19 distinct books. Kilo removed the duplicate PMF copy. Chief must hash compare the 14 authority PDFs to these rows before any transfer. Book deposits are not automatic official statistics or official examination evidence.
- Banking awareness and Madhya Pradesh current research are distinct streams. Place structural material from 2020 to 2024 and detailed later changes at their teaching homes, with release date, vintage, update owner and review date. If there is no comparable MP cut, say so.
- Conceptual drafting is not held for secondary IIP or PPI deposits. Use explicit pending markers. Official figures, comparisons and exam claims stay blocked until verified. Follow the K0 technical gate and lane ownership separately.

## 2. Canonical design and discussion map

| Need | Control and how to use it |
|---|---|
| Current assignments | `book/ai-work-packets/ROLE-ALLOCATION-AND-HANDOFF-03.md`; Kilo owns all Economy displays after safe Cline handoff. |
| Complete architecture and display remap | `economy/blueprints/FINAL-ARCHITECTURE-06.md` and `ARCHITECTURE-06-AMENDMENT-03-DISPLAY-AND-EXAMINATION-REMAP.md`. Older chapter coverage plans are leads when their display numbering conflicts. |
| Station decisions | `economy/research/TOPIC-DATA-EXPLANATION-MATRIX-01.tsv` has 156 station data forms, candidate evidence, reader tasks, explanation sequences, visuals and failure modes. |
| Subtopic decisions | `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv` and `SUBTOPIC-REPRESENTATION-LEDGER-01.tsv` have 624 proposed subtopics. Use `ECONOMY-TOPIC-SUBTOPIC-DESIGN-INDEX-02.md` to read the full topic and subtopic map. Old intake status text can be historical and must be rechecked. |
| Displays 01 and 02 | `economy/blueprints/BLUEPRINT-V04-D01-NATIONAL-INCOME.md`, `BLUEPRINT-V04-D02-PRICE-INDICES.md`, `economy/work/SPRINT1-D1-DATA-TWIN-SPEC-01.md` and current D1 returns. |
| Representation and visuals | `economy/blueprints/DATA-FIRST-EXPLANATION-BLUEPRINT-03.md`, `REPRESENTATION-SYSTEM-01.md`, asset ledger, prototype files and three image prompt packs. Prototypes are not served assets. |
| Maths and facts | `MATHEMATICS-AND-DERIVATION-SYSTEM-01.md`, `FACT-CHECK-AND-MYTH-SYSTEM-01.md`, `NUMBER-AND-DATA-VALUE-SYSTEM-01.md` and their research ledgers. |
| Term learning | `TERM-GLOSSARY-AND-HINDI-SYSTEM-01.md` and `TERM-AND-GLOSSARY-LEDGER-01.tsv`. Explain new and difficult words at first use with source and context. |
| Questions and Mains | `EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md`, official source inventory, question coverage and question ledgers, and Mains ledger. Separate UPSC and MPPSC, Prelims and Mains. Tier A requires genuine handwriting and hand diagrams, transcript and examiner review. |
| Full delivery | `SPECKIT-UNIT-LEDGER-01.tsv` has 44 units and 199 unit stories; specification, tasks and regression plan define work and tests. The product story ledger separately has 182 stories. |
| Known defects | `book/AUDITOR2-TWO-BOOK-VALIDATION-AND-RECOVERY-01.md`, K-01 to K-04. Do not infer acceptance from the two scoped green checks. |

## 3. D1 research protocol for each station and subtopic

1. Open official syllabus and map exact UPSC or MPPSC paper and unit. Record source identity, edition, date, hash, page or table and scope. Open primary official statistics, laws, institutional material and deposited reference pages. Use numbered request and result records. Do not make an official PYQ out of a coaching compilation.
2. Identify data form first: stock or flow, accounting identity, series, distribution, spatial comparison, process, institutional rule, survey method or case. Identify every required variable and the reader's calculation or discrimination. Distinguish planned values from opened values.
3. For each numerical observation record geography, unit, denominator, period, price or base, release vintage, comparability, calculation inputs and review date. Recalculate. Do not splice incomparable series or imply causation from correlation.
4. Extract definitions, historical context, mechanism, consequences, counterexamples, limitations, State application, official current changes and source conflicts. Gloss technical words and abbreviations on first use. Explain unfamiliar ordinary words only when they impede comprehension.
5. If a source is unavailable, name the exact gap and owner. A conceptual illustration may be original and clearly labelled. No invented evidence, fabricated locator, retrospective source attribution or false `VERIFIED` status.

## 4. D2 explanation and visual design

Each unit's design records prerequisites, four subtopic dispositions, central question, simple definition, mechanism, relevant facts and counterexamples, worked derivation, practical use and reasoned assessment. The relevant blueprint's component is a candidate, not a command to force a chart. Choose table, bullets, equation, data twin, editable SVG, illustrated case or no image from the material itself.

For each visual specify ID, teaching claim, inputs and sources, table twin, chart type and scale where applicable, alt text, desktop and mobile layout, printable size, grayscale distinction and factual lock. Human review checks the built and served surface. Panoramic images use 16:9, Mains reference boxes 4:3, and badges 1:1 when justified. Raster images carry no typography. A genuine handwritten Mains artefact is not a generated image or a handwriting font.

## 5. Implementation, negative tests and acceptance

- Unit tests cover each story's required mechanism, station anchors, source IDs, calculation and data twin, visual and exam track. Include seeded missing source, wrong denominator, expired data, unreasoned causal claim, missing term meaning, wrong formula unit, invented PYQ, broken static twin and missing diagram proof.
- Run `python3 economy/work/speckit_unit_check.py --mode design`, the scoped unit command from the unit ledger, `python3 -m unittest discover -s economy/work/tests -v`, relevant research result checks and `python3 economy/work/audit_economy.py`. Record actual exits. `--allow-incomplete` cannot substitute for strict audit.
- Repair the first failed test or proof, rerun it, then affected and full regressions. Existing failure assumptions must be made isolated and truthful, not deleted. Unit test success never establishes a fact, diagram readability or sufficient pedagogy on its own.
- Implementors report `DEV_DONE` only when their scoped work is complete and supported, or `BLOCKED` with owner and evidence. Auditor 2 samples primary sources, calculations and visuals and accepts only at the exact pushed commit after human print and reader proof.
