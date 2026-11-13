# Solution approach: content architecture, parallel implementation and visual production

Repository: `sindhusinha10-cmyk/mp`
Branch: `arena/861081c9-mp`
Baseline: `0489aa0`
Date: 2026-11-08
Status: **Proposed technical and editorial solution. Not a completion or acceptance report.**

Read with `book/THREE-IMPLEMENTOR-TECHNICAL-ARCHITECTURE-AND-EXECUTION-PLAN-01.md` and `book/AUDITOR2-RETEST-399A52A-01.md`. Fetch the current head before assigning work; the baseline observations in this file may become stale.

## 1. The solution in one sentence

Build each book as a traceable pipeline from syllabus and opened source pages to structured lessons, independently solved assessments, meaningful visuals with complete text twins, an actual static reader, A4 proof and independent acceptance. Organise Cline, iCline and Kilo around distinct file ownership and small continuous handoffs, not a single all-or-nothing commit.

This is one continuous campaign with internal review cycles. It is not a promise that a single unchecked pass can establish accuracy, external evidence or human approval.

## 2. What exists and what must not be assumed

- Kilo owns Economy production; Cline owns canonical English production. iCline has reported separate ST01/ST02 work under `english/`. Chief must decide how that work relates to the canonical `language/english/` consolidation ruling. Preserve both trees until the decision and compare the actual local commit before integrating.
- At the baseline, Economy D01 to D12 and D24 to D26 exist as drafts; D13 to D23 do not. Existing HTML is not automatically correct or accepted.
- At the baseline, the English mechanical checker recognises G01 to G09, but the new G06 to G09 material contains serious faults. The whole P00 and G01 to G15 teaching and all 292 Aman pages are not established as complete.
- Official exam inventory rows, claimed external research, or an image prompt pack do not prove that every paper, key, passage, answer or image has been opened and verified. Trace actual paths, hashes, source date and locators.
- Do not rewrite history: the prior assembly hold was lifted by Chief. Independent source, examination, G15 and acceptance checks remain open.

## 3. Framework selection: use methods, not more installations

| Method | Purpose in this project | Actual artefact | Avoid |
| --- | --- | --- | --- |
| SpecKit | Define learner story, exact scope, syllabus anchor, criteria and tests | Existing `economy/speckit/`, `language/english/speckit/` and unit ledgers | A new duplicate requirements platform or claims that a filled ledger proves coverage. |
| BMAD | Separate analysis, architecture, development and review responsibilities | Role ownership and handoff reports in the existing work directories | Assuming role labels mean independent review happened. |
| GSD | Track bounded work, dependencies, first-failure loops and continuous delivery | Existing Economy roadmap and English completion board, with per-owner progress | An invented percentage or a whole-book freeze for one local blocker. |
| Backward design | Decide learner outcome and assessment before the explanation | Per-unit outcome and exam task in the existing blueprint | Starting from decorative images or a fixed number of paragraphs. |
| Accessibility and inclusive design | Offer equivalent visual, textual and reading paths | Semantic HTML, complete adjacent text twins, contrast, keyboard where applicable, human assistive review | Claiming WCAG conformance from a tag scan. |
| Risk-based QA and traceability | Match evidence and tests to highest-impact claims | Existing source, fact, question, visual and test records | New dashboards and infrastructure that replace the actual evidence. |

No additional installed framework is needed to begin. Production remains static HTML5, print CSS, inline SVG and accessible HTML equivalents. Python scripts, Git, actual browser/PDF inspection and optional tools support this output. No runtime JavaScript, interactive engine, canvas, animation or WebGL. If a browser automation tool is later approved, pin and document it rather than assuming an installation exists. Do not use AI-generated handwriting as genuine handwriting.

## 4. Information architecture: where material goes

### 4.1 Shared hierarchy

`Programme -> Volume -> Display or chapter -> Station -> Topic -> Subtopic -> Learner task -> Evidence -> Representation -> Assessment -> Proof`.

Every content item has one stable unit and source locator. One concept may link to several units without duplicating source facts or conflicting answers. Cross-references do not replace a readable explanation at the point of use. Use the existing ledgers and add proposal rows through the current owner; do not create parallel competing canonical data sets.

| Layer | Reader sees | Implementor records |
| --- | --- | --- |
| Volume opening | Scope, syllabus map, reading path, prerequisites and glossary guide | Syllabus version, scope, exact source path and build target. |
| Display or chapter | Topic purpose, learning outcomes and navigable station order | Source-to-station mapping, owner, dependencies, storyboard and visual inventory. |
| Station | Short explanation broken into labelled concepts, examples, tables, equations, visuals and traps | Every claim, source page, answer, unit and twin traced to a stable row or blueprint. |
| Practice | Independently solvable task, choices where applicable, answer and explanation | Original vs pattern-supported vs verified official PYQ, plus source and key locators where required. |
| Answer Lab | Mains questions, structures and actual handwritten examples at the end of the book | Separate UPSC/MPPSC track, prompt, marks, genuine handwriting, transcript and examiner evidence. |
| Back matter | Glossary, sources and navigation as specified by the existing contract | Bibliographic details, revision date, proof of links and build provenance. |

The exact exam syllabus wording must be opened and quoted or mapped with source locators. Do not invent paper or unit identifiers from memory.

### 4.2 Economy arrangement

Preserve Chief Amendment 03: F00 is Economic Reasoning; D01 National Income Aggregates; D02 Price Indices and Macro Stability; retain D01 to D26. Use `economy/blueprints/ARCHITECTURE-06-AMENDMENT-03-DISPLAY-AND-EXAMINATION-REMAP.md` and the actual syllabus as authority. Older filenames in `economy/blueprints/chapters/` may reflect earlier numbering; match stable display and station IDs, not filenames alone.

For every display, arrange **as appropriate to its subject**, not as a rigid repetitive template:

1. Why it matters and learner outcome; define unfamiliar words.
2. Categories and subcategories, with essential relationships and exceptions.
3. Mechanism or derivation, with a labelled worked example and a practical interpretation.
4. A suitable comparison table, timeline or static SVG plus a complete adjacent text or data twin.
5. Verified India and Madhya Pradesh context, latest applicable current evidence and a source-dated case where relevant. Separate catalyst, mechanism, intervention and exam lens.
6. Fact check, misconceptions and exam traps.
7. Separate Prelims and Mains, each with UPSC and MPPSC tracks; the final Mains Answer Lab comes after the instructional book.

Maintain the full fact-by-fact Economy books and Mrunal notes mapping. Standalone MCQ books may be deferred as earlier directed; official examination-source duties may not. Keep current banking and current Madhya Pradesh evidence in distinct records. Figures are target-based: 3 to 4 substantive SVGs per display and 100+ total are programme targets, not proof of quality or completion. F00 requires its own appropriate visual plan. A scene image cannot replace a mechanism or diagram.

### 4.3 English arrangement

P00 sentence anatomy precedes G01 to G15. Across Chapters 01 to 05, the intended map is:

| Unit | Topic |
| --- | --- |
| G01 | Tenses and conditionals |
| G02 | Agreement |
| G03 | Voice |
| G04 | Speech |
| G05 | Prepositions |
| G06 | Articles, determiners and modifiers |
| G07 | Error diagnosis |
| G08 | Sentence transformation |
| G09 | Conjunctions and parallelism |
| G10 | Synonyms and antonyms |
| G11 | One-word substitutions |
| G12 | Idioms |
| G13 | Confusing words |
| G14 | Comprehension and precis |
| G15 | Translation |

Within a topic, study Aman page order and record what actually happens. Arrange the lesson so that an initial idea can be seeded, a relevant detour explored, the idea revisited, the rule deepened and the concepts bound to a learner task. Do not pretend every page has all five stages. Use an original sentence, labelled rule, counterexample, stepwise decision or transformation, contextual exception and independently solved application where useful. The authentic source system is coverage and reasoning fidelity, not blind repetition of a wrong rule or wholesale copied prose.

For an a/an illustration, teach **English initial spoken sound**, not spelling or the Hindi script itself. `a European` and `an EU official` are distinct. A Hindi स्वर/व्यंजन analogy is optional assistance and requires bilingual verification. It does not govern English preposition usage.

Target 60+ meaningful SVGs across Chapters 01 to 05 with complete adjacent text twins. G15 has an independent bilingual evidence and human review gate. Continue nonconflicting work while it remains open.

## 5. Per-unit content arrangement: a flexible learning object

Each station's blueprint identifies its learning outcome and selects only applicable components. This list is an information architecture, not permission to omit facts or to force identical frames everywhere.

| Order | Component | Economy example | English example |
| --- | --- | --- | --- |
| 1 | Learner question and prerequisite | How does a basic-price value reach market-price GDP? | Which spoken sound determines a/an? |
| 2 | Core explanation | GVA, product taxes and subsidies defined separately | Countable singular use and sound choice distinguished |
| 3 | Mechanism or rule | Basic-price GVA + product taxes - product subsidies | Eligible noun phrase, then vowel/consonant initial sound |
| 4 | Static representation and full twin | Annotated equation bridge plus identical data in HTML | Decision tree plus an ordered HTML explanation of every branch |
| 5 | Worked application | Explicit hypothetical values, arithmetic and correct unit | Original sentence, reason, correction and contrasting example |
| 6 | Boundaries and traps | Gross versus net and valuation basis | `a European` versus `an EU official`; context before choosing |
| 7 | Practice with answer | Separate original model task and full calculation | Independently solved question, unique key and full rationale |
| 8 | Evidence and navigation | Authority, edition, release, exact locator, further linked units | Grammar source and page, source-page mapping and next topic |

A hypothetical example cannot be passed off as an official statistic. Model questions must be visibly labelled `Original model practice`, unless the actual MPPSC pattern is supported by opened evidence. A genuine PYQ requires the official paper, year, question and official key. Present source dates and unresolved items honestly. Use short paragraphs, headings, nested bullets, tables and necessary equations to keep the text readable without deleting facts. The 650-word station and 45-word sentence ceilings remain; if a subject requires more space, split it into properly linked stations rather than erase information.

## 6. Input-to-output data contracts

### 6.1 Unit input record

Before writing, the owner records in the existing blueprint and ledger: unit ID and owner; learner outcome; syllabus source and exact locator; source file/hash and physical page or official URL/section; each claim or formula and date; required examples and boundaries; prerequisite and other-unit links; planned tests; visual purpose; source confidence; and any blocker with owner and next action. Store raw third-party excerpts only where permissions allow. A PDF identity hash does not mean its pages were read.

### 6.2 Unit output record

Each return supplies source HTML path and exact commit; integrated asset path; related claim, exam, figure and proof IDs; source and output mapping; all test commands with exit codes; unresolved questions; proof limitations; and owner status. Examples and answer keys must be solved independently. The owner may report `DEV_DONE`; only Auditor 2 can accept Economy or English units.

### 6.3 Shared table and asset ownership

Shared source inventories, stylesheet, build scripts, indexes and global CSS have one active integration owner at a time. iCline or Auditor 2 produces a unique proposal or nonproduction prototype, and Cline or Kilo integrates only after a file-level handoff. Avoid simultaneous edits of a single HTML file. Fetch the latest branch, record base, stage only owned files, fetch again before push, reconcile safely and never force-push. Root resolution belongs to Chief.

## 7. Image and SVG solution: division of capability

### 7.1 Visual decision tree

1. Can the concept be understood more reliably as structured HTML, a table, an equation or a simple example? Use that representation.
2. Does a sequence, distinction, causal mechanism, geography, process or worked transformation need a visual? Create a **static SVG** that explains the relationship and an adjacent complete HTML twin.
3. Would a specific real context or illustrative setting help learners? A raster image is optional and may accompany, but never replace, the teaching SVG and twin.
4. Is this a real event or current claim? Open authoritative sources first; record exactly what is established. Do not fabricate a scene, historical dialogue, institution or statistic as documentary evidence. If the evidence is insufficient, use a labelled generic illustrative setting or defer the scene without stopping the unit.

### 7.2 Asset ownership and generation process

| Step | Lead | Output and release rule |
| --- | --- | --- |
| Identify pedagogic need | Kilo for Economy; Cline for English; iCline proposes | Unit ID, learner task, reason image is needed, alternatives and visual concept. |
| Source and factual lock | Subject owner with Auditor 2 research | Opened sources, timeframe, setting, what can and cannot be depicted, and if applicable the real-incident catalyst, mechanism, intervention and exam lens. |
| Detailed prompt and generation | Auditor 2 or Chief, because implementors report they cannot generate images | One scene per prompt, approximately 1000-plus lines when commissioned under the user's image-prompt requirement, a shareable link, aspect ratio, source lock, accessibility and no text in raster. Do not claim an existing short prompt meets that length. |
| Intake and review | Auditor 2; owner reviews teaching suitability | Record scene ID, AI-generated status, prompt link, model/tool where available, actual image file, dimensions, hash, provenance and visual observations. Reject inaccurate, misleading or illegible content. |
| Production integration | Kilo or Cline after handoff | Place approved raster below static SVG pointers if used, no raster typography, a complete adjacent text twin and an explicit illustrative label. Integrate without altering existing image prompt files. |
| Proof and acceptance | Owner then Auditor 2 | Open the actual served page, check mobile, A4, grayscale, layout, image, SVG, reading order and complete twin. Record scope; human accessibility and print proofs remain separate. |

The user asked that Auditor 2 or Chief actively help create images if implementors cannot. We can generate candidates, but generation is not acceptance and does not itself prove events, dates, values, historic people or source facts. Keep existing `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md` unchanged. Existing `economy/assets/prompts/IMAGE-PROMPTS-REAL-INCIDENT-SCENES-02.md` is a candidate prompt pack, not generated-image or individual scene compliance proof. Each commissioned scene still needs the required detailed prompt and shareable link.

### 7.3 Initial generated image candidate, not production-ready

- Candidate ID: `A2-E01-MILL-ILLUSTRATIVE-01`.
- Path: `book/auditor2-visual-prototypes/economy-image-candidates/e01-grain-mill-illustrative-01.png`.
- Asset: AI-generated, one coherent illustrative flour mill setting, not a historical image, official evidence, numeric diagram or factual record.
- Actual dimensions: 1672 by 941 pixels; 2,900,642 bytes; SHA-256 `cd25fdb1ee767c5cb7da7edc5ed6e0a0bf2572adb4d946478e005191fdf22d88`.
- Visual inspection: the image contains wheat, machinery, two workers and a pale wall with space for overlays; no obvious large lettering. Machine output appears grain-like rather than clearly flour, so the transformation could be misread. It has not been checked by a subject owner or seen in a browser, grayscale or A4 output. It is **NOT ACCEPTED** and must not be treated as a finished visual.
- Prompt used to generate this candidate was a short prototype prompt, not the approximately 1000-plus-line scene prompt requested by the user. No shareable long prompt exists for this specific image. Before production, prepare the required full prompt, verify physical process, obtain a suitable replacement if needed, create an original explanatory SVG and full adjacent text twin, and independently inspect the built result.
- One exact replacement prompt: `Create one standalone landscape 16:9 educational illustration of an ordinary small Indian flour mill, as one coherent room. An unmarked sack visibly contains whole wheat kernels. An adult worker pours whole wheat into the upper hopper of a realistic covered flour mill. From a separate outlet, a fine powder stream falls into a clean open flour container; no rice grains, intact kernels or coarse pellets appear in that outlet. A second adult safely gathers the fine flour. Show a calm dignified atmosphere and an uncluttered pale wall for later vector labels. Do not add arrows, prices, amounts, statistics, writing, numerals, signs, logos, watermarks, banknotes, government symbols or identifiable real people. This is a generic illustrative reconstruction, not a historical event, official photograph or evidence. Use a single scene, not a grid or montage.` This replacement prompt is for addressing the immediate defect; it does not replace the required full scene prompt and source/rights review.

## 8. Workstream solution and exact handoffs

### 8.1 Kilo, Economy owner

**Inputs:** current branch and `book/AUDITOR2-RETEST-399A52A-01.md`; Economy constitution and unit ledger; existing coverage plans; source and exam inventories; audited prototype package `book/auditor2-visual-prototypes/structured-learning-01/`.

**First handoff:** repair E01 table and coverage; preserve correct arithmetic; validate and scope the RBI NPA rule against the actual effective circular; escape SVG text; close D08 h2 and remaining malformed h3 tags. Produce negative tests and exact outputs. Continue researching official sources and building other safe topics at the same time.

**Main delivery:** complete F00 and D01 to D26 in bounded units. Map every source claim and remaining page, add appropriate visual mechanisms and accessible twins, preserve full content, add separate Prelims and Mains tracks, and deliver independently solved model questions. Ask Auditor 2 for an image only when the station needs a scene; request with unit, factual locks and intended teaching use. Kilo owns production integration, not Auditor 2.

### 8.2 Cline, English owner

**Inputs:** current branch; `language/english/speckit/`; `language/english/work/` source maps; the Aman PDF at `english/reference/aman-vashishth-english-grammar-class-notes.pdf`; retest report; Auditor 1 and 2 source returns.

**First handoff:** repair erroneous G06 to G09 answers, actual topic mapping, placeholder questions, visible labels, grammar claims and missing SVG. Ensure previous content is not silently lost. Use `a European` and `an EU` as separate regression fixtures. Independently verify every answer.

**Main delivery:** study and log all 292 physical pages, reconcile independent review and source identity, assemble P00 and G01 to G15 in five chapters with the authorized spiral, integrate meaningful SVGs and complete twins, and establish official paper/key provenance. Cline decides where visual needs cannot be met by SVG alone and submits image intake requests. Do not claim source completion merely from an existing page list.

### 8.3 iCline, English implementation and independent support

**First handoff:** report exact local ST01/ST02 commit, paths, sizes and clean/dirty state; do not force-push. Chief and Cline compare it with shared work and settle scope. Preserve both versions. Because iCline cannot reliably write through its reported shell, verify actual write access with a harmless uniquely named file in its assigned workspace and a readback before planning large changes. If that fails, return a patch or structured proposal to the owner; do not say production was modified.

**Main delivery:** prepare independently sourced agreement, voice, reported-speech and answer-key research; author isolated negative fixtures; build a distinct assigned English unit only when Cline/Chief explicitly hands off exact paths. Review answer uniqueness, Hindi/English meaning and page/source locators. Transfer via an exact commit or textual patch with base hash. Do not edit Kilo's files or an English file currently claimed by Cline.

### 8.4 Auditor 2 and Chief support

Auditor 2 continues independent Aman and Economy source study, generates or repairs requested image candidates, creates nonproduction SVG prototypes and negative fixtures, opens returned output and audits actual commits. The Chief resolves canonical paths, simultaneous ownership, missing source deposits and genuine human reviewers. Auditor 2 never edits production chapter HTML. Both may make image candidates without claiming they are final.

## 9. Execution sequence and quality gates

**Wave A: stop-the-bleeding.** Kilo and Cline work on separate files from the retest board. iCline checks actual local work and independently reproduces answer problems. Auditor 2 creates visual support and reviews changes. No agent waits for unrelated source deposits.

**Wave B: gold slices.** Kilo demonstrates E01 or another agreed Economy unit with accurate equations, a complete accessible mechanism and targeted tests. Cline demonstrates G06 with accurate articles, a proper SVG and text twin. iCline independently verifies the agreed slice or a separate handed-off unit. A gold slice validates the process, not the entire book.

**Wave C: full rollout.** Run parallel bounded units, complete source and syllabus maps, implement all remaining displays and English units, submit image requests only where genuinely useful and keep returning commits. Resolve evidence gaps while continuing nonconflicting work.

**Wave D: build and proof.** Record exact source-to-output paths and hashes. Independently inspect actual desktop and narrow views, A4 pages, grayscale, reading order, text twins, answer keys and all claimed sources. Perform human print, accessibility, bilingual and handwriting checks where required.

**Wave E: acceptance.** Owners close the findings; Auditor 2 re-fetches and retests affected units and regressions; Chief releases only when all applicable evidence gates pass. Reopen previously accepted material after a material source or content change. Do not set 90% or 100% by declaration.

## 10. Definition of done and measurable progress

A unit is `ACCEPTED` only when the correct committed and built files have been reviewed against the applicable syllabus, all source facts and examples, pedagogical completeness, accessible figures and twins, model or official exam provenance, tests and applicable human proofs. A book is complete only when all applicable units, linked back matter, current affairs, official sources, actual output and final A4/human proofs pass. Auditor 2 decides unit acceptance independently.

Progress reporting counts actual units by the existing state model, including `NOT_STARTED`, `RESEARCHING`, `BUILDING`, `DEV_DONE`, `CHANGES_REQUESTED`, `BLOCKED` and `ACCEPTED`. Report scope and denominator, evidence, latest commit, blocked items and next owner. A count of SVG files, ledgers, words, page opens, mechanical passes or AI claims does not establish learner-facing completeness.

## 11. Immediate implementation decisions

1. Chief decides whether `english/` is an independent deliverable, a historical source to integrate, or another relationship. Until then, preserve both trees and allow nonconflicting work.
2. Cline and iCline claim exact files and handoff order. Kilo remains sole owner of Economy production.
3. Chief or Auditor 2 reviews the image candidate and its obvious process ambiguity. Commission the full detailed prompt and replacement only if the E01 owner confirms a scene is pedagogically useful.
4. Each owner reports a real baseline and begins Wave A; launch source mapping and gold-slice work concurrently.
5. Provide the next exact commits for independent review. The current image, prototype, plan and prompt pack do not constitute completion.
