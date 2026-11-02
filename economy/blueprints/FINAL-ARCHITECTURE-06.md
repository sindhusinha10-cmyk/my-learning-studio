# Volume 4 Economy: Final Architecture 06

**Volume:** Volume 4, Indian and Madhya Pradesh Economy

**Branch:** `arena/861081c9-mp`

**Branch link:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

**Status:** Final governing architecture for research, specification, chapter production, assets, testing and the generated book.

**Supersession rule:** Architecture 06 consolidates Architecture 04 and Architecture 05. Where a production detail differs, Architecture 06 and its named ledgers govern. The frozen spine remains 7 modules, 26 teaching displays, 156 stations and 624 provisional subtopics.

## 1. Final decision

Volume 4 is an evidence system that generates a book. It is not a set of independently written HTML essays.

One station closes only when its evidence, explanation, representation, mathematics, fact check, current position, visual assets and examination routes resolve to the same station and subtopic IDs.

| Layer | Designed units | Accepted production at issue |
|---|---:|---:|
| Modules | 7 | Architecture only |
| Teaching displays | 26 | 0 drafted |
| Stations | 156 | 0 accepted |
| Subtopics | 624 | 0 D1 accepted |
| Economics books deposited | 14 expected | 0 |
| Research requests | 42 | 0 results received |
| Mathematics station rows | 156 | 0 researched |
| Fact and myth station rows | 156 | 0 researched |
| Representation subtopic rows | 624 | 0 built |
| Current station duties | 156 | 0 closed |
| Actual question rows | Schema issued | 0 |
| Prelims model targets | 936 | 0 authored |
| Mains answer slots | 260 | 0 completed |
| SVG and image asset requests | 936 | 0 built |
| Omni decision queue | 141 | 0 prompts released |
| User stories | 182 | 0 verified |

## 2. Folder constitution

```text
economy/
  README.md
  blueprints/
    ARCHITECTURE-MAP-01.html
    DATA-FIRST-EXPLANATION-BLUEPRINT-03.md
    WHOLE-BOOK-ARCHITECTURE-04.md
    EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md
    FINAL-ARCHITECTURE-06.md
    REPRESENTATION-SYSTEM-01.md
    MATHEMATICS-AND-DERIVATION-SYSTEM-01.md
    FACT-CHECK-AND-MYTH-SYSTEM-01.md
    chapters/
      01 to 26 chapter coverage plans
  speckit/
    00-CONSTITUTION.md
    01-SPECIFICATION.md
    02-TECHNICAL-PLAN.md
    03-DATA-MODEL-AND-CONTRACTS.md
    04-TASKS.md
    05-TEST-AND-REGRESSION-PLAN.md
    06-PERFORMANCE-ACCESSIBILITY-AND-CREATIVE-REVIEW.md
    07-QUICKSTART.md
    USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv
  research/
    README.md
    RESEARCH-REGISTER-01.tsv
    requests/
      RR-01 to RR-42
    research-result/
      matching RR-01 to RR-42 result files supplied later
    canonical TSV ledgers
  resource/
    deposited books, briefs, syllabi, notifications and official papers
    exam/
      official examination source files
  assets/
    ASSET-GENERATION-SYSTEM-01.md
    SVG-IMAGE-REQUEST-LEDGER-01.tsv
    OMNI-IMAGE-PROMPT-QUEUE-01.tsv
    OMNI-IMAGE-PROMPTS-01.md
    source/
    generated/
    served/
  book/
    README.md
    BOOK-BUILD-CONTRACT-01.md
    src/
      authored chapter source files
    reader/
      generated actual book surface, never hand edited
  prototypes/
    representation and interaction proofs, never served as chapters
  prompts/
    Kilo, Antigravity and reviewer prompts
  work/
    protocol, progress, station ledger, GSD roadmap, audit harness and tests
```

`economy/book/src/` is the authored source surface. `economy/book/reader/` is the generated actual book surface. Acceptance counts the reader surface, because that is what a candidate sees.

## 3. Source and book system

### 3.1 Authority order

1. The Constitution, statutes, Gazette notifications and commission notifications settle legal and examination structure.
2. Official statistical releases settle values, methods and release status.
3. Official Budget, Survey, ministry, regulator and Madhya Pradesh department records settle policy and scheme status.
4. Deposited economics books support concepts, institutional explanation, sequences and cross checks.
5. Research results supply leads and organised evidence. They become book evidence only after their locators are opened.
6. Coaching or compilation material may suggest a search lead. It cannot settle a fact, key, wording or current status.

### 3.2 Book intake and OCR pipeline

Every deposited book passes eight steps:

1. Deposit under `economy/resource/` with a stable file name.
2. Record SHA-256, title, author, publisher, edition, year, ISBN where present and page count.
3. Test the text layer on front matter, table of contents, body, tables and index samples.
4. Classify the file as text native, mixed, image based, damaged encoding or unusable.
5. Run OCR only where the text layer fails. Preserve the original PDF, OCR text, page images used for proof and OCR confidence notes.
6. Extract the complete table of contents into `BOOK-TOC-COVERAGE-LEDGER-01.tsv`.
7. Map every internal book chapter to displays, stations and subtopics, or mark it absent or outside scope.
8. Grade each mapping as primary explanation, secondary cross check, data source, MP source, question source or absent.

At Architecture 06 issue, every searched branch head still contains zero files under `economy/resource/`. The 40 PDFs on the branch are Polity resources. No economics book can therefore be OCR processed, read or claimed as mapped yet.

## 4. Research operating system

`economy/research/RESEARCH-REGISTER-01.tsv` is the research control sheet. It contains 42 numbered requests.

| Request band | Scope |
|---|---|
| RR-01 | Banking awareness current |
| RR-02 | Madhya Pradesh economy current |
| RR-03 to RR-06 | India structural, India current, data watch and schemes watch |
| RR-07 | Books, OCR and table of contents mapping |
| RR-08 | Syllabus and examination pattern lock |
| RR-09 to RR-12 | UPSC and MPPSC Prelims and Mains official inventories |
| RR-13 | Mathematics, equations and derivations |
| RR-14 | Fact check, misconceptions and myths |
| RR-15 | Images, scenes and licences |
| RR-16 | Representation, accessibility and performance |
| RR-17 to RR-42 | Chapter D1 research for Displays 01 to 26 |

The result file uses the same base name under `economy/research/research-result/`. A researcher may return several request results inside one Markdown file only when each result begins with its request ID heading. The ingestion step splits the file by ID, maps each evidence row to canonical ledgers and preserves conflicts in a GAPS section.

A research result is not accepted because it is long. It is accepted row by row when the locator opens, the metadata agree and the home station resolves.

## 5. Whole book and chapter hierarchy

### 5.1 Learning progression

| Module | Displays | Progression duty |
|---|---|---|
| M1 Foundations and Measurement | 01 to 04 | Economic reasoning, accounts, growth, poverty, work and human outcomes |
| M2 State, Money and Finance | 05 to 08 | Budget, tax, deficits, debt, money, RBI, banking and financial markets |
| M3 Farm, Food and Rural Transformation | 09 to 12 | Land, water, inputs, institutions, markets, food and livelihoods |
| M4 Production, Infrastructure and the World | 13 to 16 | Industry, MSMEs, jobs, infrastructure, energy, services and external sector |
| M5 MP Structure and Sectors | 17 to 20 | State accounts, agriculture, water, food, industry and natural resources |
| M6 MP People, Places and Public Finance | 21 to 23 | Human development, skills, rural and urban economies, tribal economies and State finance |
| M7 Evidence, Schemes and Current Economy | 24 to 26 | Statistics, scheme anatomy, Budgets, Surveys and dated current synthesis |

Display 27 is the Prelims Question Bank. Display 28 is the Mains Answer Lab. B.1 to B.4 remain generated registers and revision outputs.

### 5.2 Chapter closure

Each chapter closes 24 D1 subtopic rows, 6 D2 station locks, 6 current duties, 36 Prelims model blueprints, 6 Tier B Mains blueprints, 4 Tier A plans, 24 representation rows, 6 mathematics rows, 6 fact rows, 6 visual density rows and 36 asset requests.

The 36 asset requests per chapter consist of 6 master plates, 6 hand redraws and 24 subtopic components.

## 6. Station learning packet

Every station presents the smallest complete packet that teaches the topic without a long undifferentiated essay.

| Packet part | Function |
|---|---|
| Station question | States the exact problem in plain language |
| Answer in brief | Gives the settled line before detail |
| Concept and terms | Defines terms, boundaries and false friends |
| Evidence form | Shows the account, table, distribution, process, map, law or model that carries the topic |
| Mathematics | Gives formula, symbols, derivation where meaningful, worked calculation and practical use |
| Representation layers | Combines table, category tree, Smart Diagram, chart, scene, case or timeline as the evidence requires |
| Fact check and myth | Corrects the documented trap and records the evidence verdict |
| India and MP application | Separates national evidence from valid State or district comparison |
| Current position | Updates the same variable, rule, stock, flow or outcome with a dated source |
| Scheme link | Connects design and delivery evidence where a scheme genuinely belongs |
| Prelims bridge | Links official and model items with provenance labels |
| Mains bridge | Gives value addition, diagram and Tier B or Tier A route |
| Revision strip | Compresses definitions, numbers, formula and trap into a generated revision view |

Prose remains necessary for mechanism, exception, consequence, judgement and gloss. It is not the default container for repeated attributes, sequences, categories or numbers.

## 7. Representation architecture

`REPRESENTATION-SYSTEM-01.md` is the component catalogue. `SUBTOPIC-REPRESENTATION-LEDGER-01.tsv` assigns a primary and secondary representation to all 624 subtopics.

The catalogue contains six families:

1. Reading components: brief answer, definition card, concept ladder, category tree and glossary strip.
2. Mathematics components: equation block, symbol key, derivation ladder, worked example, unit check and error panel.
3. Data components: data table, chart with table twin, revision ladder, map with rank strip and denominator panel.
4. Smart Diagram components: process, hierarchy, cycle, funnel, pyramid, matrix, timeline, swimlane, account flow and decision tree.
5. Scene components: room cutaway, annotated image plate, storyboard, value chain journey, case file and decision lab.
6. Examination components: current card, fact and myth card, PYQ or model card, Mains blueprint, handwritten answer and hand redraw.

Native HTML and SVG components are preferred over a picture of a table or diagram. A table stays a table. An equation stays selectable text. A category tree stays accessible list markup. Interaction may reveal a second view, but no fact may exist only behind hover or script.

## 8. Mathematics architecture

`MATHEMATICS-AND-DERIVATION-SYSTEM-01.md` and `MATHEMATICS-COVERAGE-LEDGER-01.tsv` govern formulae.

The 156 station rows currently classify as 32 accounting identities, 25 ratios and rates, 21 ratios or comparisons, 19 stock and flow balances, 14 derived formulae, 9 financial ratios or identities, 8 programme arithmetic rows, 7 threshold arithmetic only rows, 6 statistical methods, 5 growth and change rows, 5 index constructions, 4 model relations and 1 spatial ratio.

Every formula block states intuition, formula, symbols, unit, derivation or identity source, worked example, graph or table link, interpretation, practical use, limitation and common examination error. A station may close with no derivation only when the ledger gives a reason and the threshold arithmetic is still worked.

## 9. Fact check and myth architecture

`FACT-CHECK-AND-MYTH-SYSTEM-01.md`, `FACT-MYTH-COVERAGE-01.tsv` and `FACT-CHECK-LEDGER-01.tsv` govern claims.

A fact card separates claim, verdict, evidence, source, calculation and correct statement. A myth card is allowed only where a real trap is documented in an official correction, question pattern, deposited book, methodology note or learner error record. The station failure mode is a candidate trap, not proof that a myth exists.

Verdicts are `VERIFIED`, `FALSE`, `OUTDATED`, `INCOMPLETE`, `WRONG_DENOMINATOR`, `CAUSATION_NOT_PROVED`, `DEFINITION_CHANGED` and `UNVERIFIED`. `UNVERIFIED` material cannot enter served copy as a settled claim.

## 10. Current and examination architecture

Architecture 05 remains the detailed authority for current windows, question provenance and handwritten Mains answers.

The controlling floors remain:

- 156 current station duties.
- 624 subtopic PYQ search duties across four tracks.
- 936 Prelims model targets.
- 156 Tier B Mains blueprints.
- 104 Tier A handwritten answers.
- 26 Hindi Tier A answers.
- 624 Mains value addition atoms.

Current and question work begins during source lock and chapter research. Display 27 and Display 28 are generated later because they aggregate verified chapter outputs.

## 11. SVG and image generation architecture

`economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv` contains 936 controlled asset requests.

| Asset class | Count | Primary creator |
|---|---:|---|
| Station master plates | 156 | Kilo Code vector SVG, or a D2 approved scene route |
| Hand redraw specifications | 156 | Kilo Code specification, then Mains ink reference |
| Subtopic components | 624 | Kilo Code vector or native HTML, with raster only after D1 |
| Omni decision queue | 141 | Decision pending between vector scene, licensed image and generated reconstruction |

Kilo Code creates data plates, Smart Diagrams, maps, charts, flows, accounts and vector scenes from locked specifications. Omni or Google Flow is reserved for text free scene backgrounds or physical settings where a raster genuinely improves recognition. A licensed or archival photograph is preferred where the image itself is evidence.

No Omni prompt is released until D1 locks the exact fact, place, actors, objects, action, aspect ratio, dimensions and prohibited details. The Chief Architect and Auditor 2 may amend an asset row before release. Amendments are appended in the asset ledger with owner, date and reason.

## 12. SpecKit and GSD operating model

The build uses a story loop:

```text
Research request
-> Result ingestion
-> D1 evidence inventory
-> D2 explanation, mathematics, representation and asset lock
-> User story and runnable acceptance criteria
-> Failing test or negative fixture
-> Kilo implementation
-> Unit tests
-> Acceptance run
-> Regression run
-> Performance and accessibility proof
-> Creative and human visual review
-> Auditor 2 rerun at pushed commit
-> ACCEPTED or PATCH REQUIRED
```

Kilo Code is developer and regression tester. Kilo may mark a story `DEV_DONE`. Only Auditor 2 may mark it `ACCEPTED`.

A gate may not be weakened in the same return that turns it green. A checker change is a separate commit with a negative test. A failing acceptance criterion returns the story to analysis, implementation and full rerun from the first criterion.

## 13. Phases and subphases

| Phase | Name | Exit condition |
|---|---|---|
| Phase 0 | Final architecture and controls | Architecture 06, SpecKit files, ledgers, prompts and harness validate |
| Phase 1 | Source and examination lock | Books, briefs, syllabi, notifications, papers and hashes are deposited or exact blockers recorded |
| Phase 2 | Research ingestion and D1 | Research results are split, sourced and mapped to displays, stations and subtopics |
| Phase 3 | D2 design lock | Explanation, mathematics, fact, representation, current, question and asset decisions close by chapter |
| Phase 4 | Display 02 gold calibration | One chapter proves prose, data, visual, math, fact, current, examination and reader build quality |
| Phase 5 | Parallel chapter production | Module openers and remaining displays pass story loops in separate returns |
| Phase 6 | Schemes and questions at scale | Scheme batches, official extraction and model blueprint batches reconcile with chapter bridges |
| Phase 7 | Assets and handwritten production | SVG and image batches pass human proof. Tier A ink, transcripts and examiner layers pass |
| Phase 8 | Generated apparatus and book | Displays 27 and 28, B.1 to B.4, reader index, search and print surfaces generate from ledgers |
| Phase 9 | Freeze and final audit | Current rows refresh, stale items expire, full regression passes and Auditor 2 issues the final verdict |

Detailed subphases, entry gates, exit gates and reporting units are in `economy/work/GSD-ROADMAP-01.md`.

## 14. Testing architecture

Testing has seven layers:

1. Schema tests for every TSV header, row count, ID order and cross reference.
2. Unit tests for audit rules, provenance classes, formula calculations and generators.
3. Acceptance tests from user stories, each expressed as a command and threshold or a named human proof.
4. Regression tests at every pushed return, including negative fixtures that must fail.
5. Render tests for SVG font floor, phone restacking, print, no script fallback and broken asset paths.
6. Performance tests for page weight, image weight, largest content path and build repeatability.
7. Creative review for explanatory richness, scene specificity, non generic carriers and whether a better representation exists.

Creative review may require a better representation. It may not override source truth, accessibility or a failing acceptance test.

## 15. Book reader architecture

The generated reader contains a book home, module index, 26 chapter pages, Display 27, Display 28 and generated registers. Every chapter page exposes station navigation, source and data status, current review date, table twins, print view and examination bridges.

Search indexes station titles, subtopics, terms, formulae, schemes, current IDs and question IDs. Hindi terms and Hindi Mains material remain searchable text. The reader must work with script disabled for core reading, tables, equations and question study views.

## 16. Quality dimensions not left to taste

Architecture 06 also locks these non functional duties:

- Accessibility: semantic headings, lists, tables, figure captions, alt text, keyboard order and visible focus.
- Performance: compressed served raster files, lazy loading where suitable, declared dimensions and no external dependency for core reading.
- Print: complete static twin for every interactive component and no fact hidden in a panel.
- Language: English teaching text with Hindi terminology, Hindi MPPSC routes and Devanagari proof.
- Versioning: source hashes, data vintages, current review dates, asset hashes and generated output commit.
- Licensing: every raster image and book input carries deposit, source and permitted use records.
- Maintainability: every generated page can be regenerated from ledgers and source files without hand patching reader output.
- Dignity: poverty, work, gender, tribal life, debt and distress are never used as comic decoration.

## 17. Present state and next gate

Architecture 06 closes the planning system. It does not close source intake.

The next auditable work is Phase 1: WU-E0 for books and briefs, WU-E0X for official examination sources, and RR-01 to RR-16 cross cutting research in parallel. Display 02 work begins only after its D1 evidence and D2 design lock can be audited.

## Amendment 01: Number carrier and intake execution

Auditor 1 Round 47 identified a missing per number carrier. `NUMBER-AND-DATA-VALUE-SYSTEM-01.md` and `ECONOMY-NUMBER-LEDGER-01.tsv` now govern every served data value. A verified row must carry period, geography, unit, denominator where required, base or price basis, definition or series, series vintage, break status, release status, source and calculation record. Chapter HTML references values through number IDs and the audit harness runs the number census.

`PHASE1-INTAKE-EXECUTION-01.md` adds tested resource inventory, PDF text triage and research result validation commands. The ledger contains zero invented values at amendment issue, and RR-07 is a negative inventory. The amendment closes a control defect. It does not close WU-E0 or authorise chapter production.

## Amendment 02: SpecKit units and missing carriers

Auditor 1 independently reviewed Architecture 06 at planner commit `f965a8b760c2989e64af021e69fb1731e6539d0f` and returned `PATCH REQUIRED`. The ID spine and schemas were not rejected. Eight mechanical repairs were required.

`ARCHITECTURE-06-AMENDMENT-02-SPECKIT-UNITS-AND-CARRIERS.md` now divides all remaining work into 44 SpecKit units and 199 Kilo unit stories. It adds a scoped strict unit checker, rebinds all 182 product stories, repairs number geography, coverage, exemption and expiry controls, and completes formula, fact page, current vintage, terminology, source inventory and build provenance carriers.

The representation ledger is explicitly a seed until each row receives a D2 specific difference. The vintage freeze includes WPI and PPI and records the pending national accounts back series honestly.

Architecture 06 as amended still requires a Chief Architect acceptance instrument and a countersigning reviewer with no authorship of the architecture. Production remains at source and examination lock.
