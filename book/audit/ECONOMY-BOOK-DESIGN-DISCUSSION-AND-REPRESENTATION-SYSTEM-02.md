# Economy book: detailed design discussion and representation system

Status: DISCUSSION RECORD AND PROPOSED SYSTEM. This file records what the user requested and the design options discussed. It is not acceptance of the volume, its source coverage, or an instruction to stop for another planning round. The Chief should resolve implementation details in one execution pass while asking the user only about consequential preferences that cannot be decided safely.

Branch: `arena/861081c9-mp`. At preparation, the active checkout was `9bb93b63b68eb6251a5e30ddba6232f0f4cb03a2`; the latest fetched remote was `6d2abfc0dd8a742714e2e8c96d6fee28c6994fd4`. The checkout and fetched branch are not the same. Several untracked files overlap the remote update, so preserve them and do not reset, clean, force-push or assume this file is already published on GitHub.

## 1. What the user wants

The book must be a self-sufficient, detailed, engaging learning resource. It must explain all important facts, not just display a short summary. Representation should follow the content:

- A story where an actor's decision or situation genuinely helps.
- A comparison where differences and similarities are the core lesson.
- A timeline where sequence and change matter.
- A flowchart where a process needs step-by-step explanation.
- A courtroom case where a judicial dispute, both sides' arguments and the actual judgment illuminate a legal or economic issue.
- Illustrations, equations, categories, bullets, tables, prose and diagrams in combinations appropriate to the subject.

Images may be numerous if they genuinely help. A raster scene may sit beneath a static SVG carrying arrows, labelled pointers, measurements, comparisons and optional dialogue clouds. The SVG and its adjacent complete text equivalent must explain the actual mechanism, not merely decorate it. Every important detail should be available without consulting the original source notes.

The user asked to explore more representations, discuss the design rather than present unilateral final decisions, and start with Economy. English will be considered separately later; Polity will be compared and improved in coordination with its independent ownership. The user has not chosen a universal visual density or a fixed in-chapter versus separate case-library layout. Do not state these choices as approved.

## 2. Core design principles

1. **Choose the form for the concept.** The question being taught decides whether the strongest form is a story, comparison, equation, chart, case file, timeline, decision tree or a combination.
2. **Teach the entire mechanism.** Explain the starting situation, actors, steps, assumptions, outcome, exceptions and misleading alternatives. Show the intermediate steps and causal directions.
3. **Preserve depth.** Include relevant facts, source detail, statutory conditions, data definitions and exam traps. Do not delete facts to satisfy a word ceiling; split a long unit into logically connected stations after reconciling station IDs.
4. **Use imagery for learning.** A scene should clarify place, actors or institutional setting. Avoid a raster image when a clean table or diagram explains the matter better. There is no arbitrary cap on image count, but each image must justify its teaching purpose, storage and maintenance cost.
5. **Make every visual accessible.** A title and short description are not the complete text twin. An adjacent twin must carry all labels, relationships, facts, dialogue, values, assumptions, calculations, source and limitations. Screen reader, mobile, A4, intended trim and grayscale proof are separate required checks.
6. **Distinguish fact from illustrative construction.** A named fictional participant, simulated numbers, AI reconstruction or imagined dialogue must be labelled illustrative. No invented historic quotation, legal argument, exam question or outcome.
7. **Use dated authoritative evidence.** Original notes inform coverage and teaching; primary official releases, laws and judgments govern factual claims. Identify publication and effective dates, geography, units, series, revisions and data status.
8. **Keep the book static and durable.** Semantic HTML5, print CSS, inline static SVG and local or appropriately packaged media. No JavaScript, canvas, animation, WebGL, dynamic DOM or essential third-party network dependency.
9. **Track independent acceptance.** `DEV_DONE` is an implementor report. Only Auditor 2 may mark Economy `ACCEPTED` after independent substantive and visual proof. Green tests are necessary where applicable, but not sufficient.

## 3. How a reader encounters one topic

The following functions may span one or several stations. This is a reading pathway, not a compulsory fixed template or a claim that every concept needs a story.

### 3.1 Entry question and orientation

Introduce the exact economic question, prerequisite knowledge and MPPSC syllabus paper and unit. Define difficult terms on first use. A simple question is preferable to a fictional crisis where no crisis exists.

Possible openings:

- A real verified event with a precise date and primary source.
- A clearly hypothetical decision faced by a producer, household or official.
- A comparison question such as why two deficit measures differ.
- A chart whose pattern the chapter explains.
- A legal issue or a statutory problem without a courtroom if no judgment is needed.

### 3.2 Foundation and categorisation

Provide definitions, institutions, rules and categories before applying them. Explain exactly what each term includes and excludes. Use short structured prose, bullets, a table or diagram according to the complexity. Examples must not displace definitions or exceptions.

### 3.3 Mechanism and process

Explain each causal or procedural step. Identify who acts, what information or resources they use, the conditions required, the intermediate result and the final consequence. Causation, correlation, policy target and actual outcome must not be conflated.

### 3.4 Worked application

For numerical subjects show inputs, units, price basis, dates, assumptions, formula, substitution, intermediate calculations, final result, interpretation and reconciliation. For qualitative subjects use a worked legal decision, counterexample, classification or evidence comparison rather than inventing numbers. Named characters are optional and must be clearly fictional unless they are part of an evidenced real event.

### 3.5 Visual walkthrough and complete text twin

Use one or more representations from the library below. An illustrative scene can supply context, but it is the SVG labels, text, table and explanation that convey the full teachable content. Number arrows or stages when sequence matters. The adjacent text twin must independently reproduce every meaningful element.

### 3.6 Outcome, limitations and forensic exam trap

State what the calculation, rule or evidence proves and what it does not. Show a plausible wrong inference, identify exactly why it fails and give the corrected rule. Where a result depends on assumptions, show at least one important changed-assumption scenario.

### 3.7 Current and MP lens

Keep historical baseline, current official position, future announcement and target distinct. Use MP-specific figures or examples when relevant and verify them against the actual MP source, period and geography. A comparison needs compatible definitions and denominators. Where evidence is inaccessible, open a numbered research request and retain `PENDING`.

### 3.8 Practice and answer lab

Separate verified official UPSC and MPPSC questions by exam, stage and year. Label newly written questions as original model practice unless an exam pattern is independently established. For Mains, provide argument structure, evidence, diagram and conclusion; genuine handwritten answers, transcripts and examiner commentary may be included when available. Never fabricate them.

## 4. Representation library: how processes work

Each format below must have a representation reason, precise data/claim IDs, text twin and acceptance checks. More than one format can be used for the same atomic concept.

### 4.1 Process flowchart

Use for a sequence with dependencies: a policy decision, transaction or administrative process. Each node names the actor and action; each arrow specifies the transfer or change. Indicate conditional and reversible paths. Example: policy-rate decision, bank pricing, borrower response and possible inflation effect. The arrows represent channels, not guaranteed outcomes.

### 4.2 Transaction trail

Follow goods, services, money, invoices, obligations or information between identifiable parties. Use a scenario, numbered steps and a reconciliation table. Example: a supplier, manufacturer and retailer in a GST credit chain. Label hypothetical amounts and the eligibility assumptions. Distinguish the invoice tax from the net tax remitted.

### 4.3 Before-and-after balance sheets

Show assets, liabilities and equity for each institution at both points in time. Align the same categories and verify that each balance sheet balances. Example: a bank creates a loan and corresponding deposit, with settlement or reserve consequences shown separately if relevant. Never imply that a simplified teaching case is a universal operational sequence.

### 4.4 Decision tree and exception table

Use for eligibility, classification or legal routes. At every branch show the question, applicable rule, answer, result, exception and effective date. Example: MSME classification based on both investment and qualifying turnover. Add an edge-case test at each threshold. Source the current law and any historic rules separately.

### 4.5 Circular flow and feedback loop

Show real and monetary flows separately with labelled actors and direction. For feedback, distinguish a logical economic response from an accounting identity. Example: household income, consumption, firms' production and factor payments. Do not imply that every labelled flow is equal at every moment.

### 4.6 Bottleneck map

Map a process from origin to outcome and identify where it can slow, leak or exclude people. Example: farmer to transport, mandi, storage, processor and consumer. Each bottleneck must be sourced or explicitly hypothetical. A gap in price is not automatically a participant's profit.

### 4.7 Institutional map

Show which body makes rules, collects information, administers programmes, hears disputes or is accountable. Include limitations, overlapping roles and relevant legal provisions. Do not infer exclusive authority from a visually separate box.

### 4.8 Layered systems map

Use a broad overview linked to several detailed views for complex systems such as money, banking, public finance or agriculture. The overview must show system boundaries and key links, while each detail page remains self-sufficient with a complete twin.

## 5. Representation library: comparison, time and evidence

### 5.1 Side-by-side comparison matrix

Use identical row headings for comparable properties. Distinguish CPI from WPI, revenue deficit from fiscal deficit, GDP from GVA, or liquidity from solvency. Include common features, differences, examples, caveats, source and dates. A visual juxtaposition without common criteria is not a complete comparison.

### 5.2 Then-versus-now and time series

Show the date of an old base, rule or policy, the transition, the date and terms of the change, and the latest verified position. Do not label a proposal or announcement as implemented. Preserve historic figures as historic when pedagogically relevant.

### 5.3 Same problem, alternative policy choices

Compare objective, instrument, eligibility, financing, implementation, intended result, evidence, tradeoffs and alternatives. Example: procurement versus a deficiency payment. A policy's claimed intention is not proof of outcomes.

### 5.4 National and MP comparison

Show the same indicator using compatible definitions, geographic scope, year, source, price basis and release status. Record if comparison is not valid. A national concept can include an MP example without inventing district statistics.

### 5.5 Event or reform timeline

Identify starting conditions, trigger, decision, implementation, later institutional change and outcome. Example: 1991 external-sector crisis and reforms. Use source references for claims, especially quotations and gold transactions. Separate a historical incident from a fictional explanatory scene.

### 5.6 Two-case comparison

Compare legally relevant facts, issues, provisions, holdings and later status. Two decisions may differ because their factual or statutory contexts differ. Do not imply that two cases are conflicting without legal verification.

### 5.7 Evidence and uncertainty table

Set out the competing claim, authoritative source, date, relevant excerpt, degree of confidence and what remains unresolved. Do not manufacture certainty where official evidence is unavailable or where different source series measure different concepts.

### 5.8 Source-revision panel

When data are revised or rebased, record both published vintages, publication dates, reason for change and whether figures remain comparable. Example: national accounts and CPI series. A newer release does not retroactively turn an old estimate into an actual.

## 6. Representation library: numbers, charts and measurement

### 6.1 Worked ledger

Each row shows a stage, actor, input, output, formula and result. Include assumptions, units and arithmetic check. For tax credit, sum net remittances and reconcile with the final transaction under the stated model. For government finance, distinguish revenue, non-debt capital receipts and borrowing.

### 6.2 Formula derivation card

Give the meaning of every variable, identity or behavioural assumption, dimensions, calculation and interpretation. A formula without variable definitions or intermediate steps does not satisfy the unit.

### 6.3 Proportion, bar and index charts

Provide readable axes, zero or a clearly marked truncation where applicable, units, numerator and denominator, time period, source and alternative text/twin. For index series, explain the reference base; for growth, distinguish level from rate.

### 6.4 Two-axis and relationship charts

Clearly label axes and units, sampling dates and uncertainty. Explain whether the relation is illustrative, correlational or causally supported. Do not imply a permanent Phillips curve tradeoff, guaranteed policy pass-through or universal debt rule.

### 6.5 Maps and district lenses

Use verified boundary and data sources, legend, period, data category, scale where useful and non-color-only encodings. Describe all marked places and information in the adjacent twin. Do not infer causation from spatial coincidence.

### 6.6 Changed-assumption or counterfactual panel

Demonstrate how one changed condition alters the outcome. Example: a reserve-only deposit expansion with and without cash leakage. Mark a simplified model as hypothetical, not an unconditional prediction of actual bank behaviour.

### 6.7 Calculator-free scaffold and independent exercise

Demonstrate one worked example, then provide a separate exercise and answer with units, assumptions and reasoning. Distinguish original practice from official exam evidence. Include a negative example to expose the common wrong calculation.

## 7. Policy, delivery and legal representations

### 7.1 Policy laboratory

Structure: problem, objective, instrument, legal authority, responsible body, financing, transmission channel, beneficiaries, expected effects, actual evidence, unintended effects, limitations and alternatives. Label all data vintages and distinguish a target from a measured outcome.

### 7.2 Beneficiary journey

Show eligibility, application, verification, disbursement or rejection, exclusion and inclusion errors, grievance, review and remedy. Use the effective official scheme order. A real benefit amount or eligibility threshold requires a source and effective date. A hypothetical journey must be marked as such.

### 7.3 Courtroom case file

Use when a verified judgment materially improves the topic. Include exact case name, court, bench, decision date and official citation, procedural context, essential facts, issue, relevant provisions, submissions from both sides with paragraph references, holding, ratio, relief, relevant concurrences or dissents, later treatment and current status. Distinguish submissions, observations and binding holdings.

The scene may show an illustrative courtroom, but never represent an AI-generated image as a real photograph. SVG clouds can contain accurately labelled paraphrases of submissions or verified verbatim quotations with paragraph references. Add an argument comparison, issue-to-decision tree, consequence, exam trap and complete adjacent text equivalent. If the original decision or later status is not opened, mark the case pending.

### 7.4 Legislative timeline

Distinguish bill, enactment, assent, notification, commencement, amendment, delegated rules, judicial interpretation and effective date. Do not describe a committee proposal as binding law. Source each transition.

### 7.5 Institutional and public-account accountability trail

Show who proposes, votes, implements, audits, adjudicates or reports. Example: distinguish a monetary-policy accountability report to the Central Government from reports or statements placed before Parliament. Cite the specific legal provision and any later amendment.

## 8. Image, SVG, dialogue and text architecture

### 8.1 Background raster layer

Specify the educational purpose, place, historical period, visual perspective, people and roles, technology, objects, clothing, factual exclusions and aspect ratio. Do not place lettering inside the raster. Use a genuine licensed archival image only when its provenance permits; identify AI-generated imagery as reconstruction. An illustrative scene need not be created for every unit.

For every selected scene, preserve the detailed image-generation prompt, factual locks, aspect ratio, selected output, license, source, generation date and shareable link if one exists. The user has requested approximately 1000-plus lines for a detailed scene prompt; track this as a scene-specific production requirement, not a claim that all prompts are already written. Preserve existing prompt files and avoid creating decorative raster assets merely to reach a count.

### 8.2 SVG pointer layer

Use static, responsive inline SVG for annotations, arrows, comparison panels, labels, measurement scales and optional speech clouds. Provide unique IDs, `role="img"`, substantive title and description, and valid `aria-labelledby`. Use a suitable viewBox; apply the required 1200 by 675 format where the agreed figure specification requires it. The SVG must remain aligned with the image at mobile and print sizes. All essential words must be selectable text rather than pixels.

### 8.3 Dialogue clouds

Dialogue is optional. Hypothetical characters may ask a short question that introduces a decision; identify the dialogue as illustrative. For real historical or courtroom scenes, do not invent statements. Either accurately paraphrase a verified position with attribution or quote the opened primary source with paragraph or page number.

### 8.4 Full adjacent text twin

The twin includes the entire meaningful content of the graphic: every actor, step, pointer, direction, number, formula, assumption, label, dialogue and limitation. It may be structured prose, bullets and a table rather than a long paragraph. The graphic's description and caption are not substitutes. If the raster is decorative, its alternative text can be empty, while the graphic's explanatory content and twin remain accessible.

### 8.5 Print, accessibility and technical evidence

Test the actual HTML and SVG at a narrow viewport, A4, intended book trim and grayscale. Inspect clipping, line breaks, overlay alignment, arrow targets, text size and screen-reader order. Enlarging font sizes without rearranging the layout may create overlap. If an image is unavailable or print backgrounds are disabled, the diagram and twin must still explain the topic. Record actual proof files, environment, reviewer, date and issues; do not claim proof without performing it.

## 9. Sample concept: GST input tax credit

This is a hypothetical educational model, not a substitute for verifying current GST law.

### Trigger

A manufacturer asks whether tax is charged repeatedly on the entire price as goods pass through a supply chain. The explanation must also tell the student that a credit is available only when applicable legal conditions are satisfied.

### Assumptions

Three registered businesses make eligible taxable intra-state supplies, with a hypothetical 18% GST rate. The rate is split into 9% CGST and 9% SGST for this example. All values are before tax. Credits are fully eligible and available, with no opening balance, inventory adjustment or other exception.

| Stage | Before-tax sale | Output tax | Eligible input credit | Net remittance |
|---|---:|---:|---:|---:|
| Supplier | Rs 100 | Rs 18 | Rs 0 | Rs 18 |
| Manufacturer | Rs 150 | Rs 27 | Rs 18 | Rs 9 |
| Retailer | Rs 200 | Rs 36 | Rs 27 | Rs 9 |

The net amounts remitted total Rs 18 + Rs 9 + Rs 9 = Rs 36. The final consumer pays Rs 200 plus Rs 36 tax, or Rs 236. This is a simplified worked example and does not establish the legal availability of credit in every real transaction.

### Representation options

1. A supply-chain scene under static SVG arrows and invoice pointers.
2. A standalone vector flowchart when a raster scene would reduce readability.
3. A worked table and calculation beside the figure.
4. A decision tree for eligible credit and a separately sourced legal exceptions box.
5. A verified judicial case, if one is material and has complete facts, both sides' submissions, holding and current status. Do not invent a case to fill this slot.

### Exam trap

Output tax on the invoice is not necessarily the additional net payment after eligible credit. This example does not demonstrate unrestricted cross-utilisation or prove that all credits are available. Verify current law and effective dates before publishing.

The separate file `book/auditor2-visual-prototypes/economy-gst-explanation-plate-01.html` is a nonproduction illustration of this teaching sequence. It is not print-proofed, legally cleared or accepted.

## 10. Source coverage and current-affairs pipeline

Use the page and atomic registers described in `ECONOMY-ATOMIC-COVERAGE-MASTER-EXECUTION-01.md`. Kilo studies the 16 StudyIQ PDFs page by page. Cline studies all identifiable Mrunal notes and the other Economy books, preserving existing English work. Compare each source page's facts, concepts, formulas, examples, exceptions and diagrams to the exact target station. Maintain provenance when several sources teach the same unit.

Prior seed registers recorded 508 StudyIQ pages, 350 pages across two identified Mrunal notes candidates and 4,367 pages in 16 other top-level Economy resource PDFs at an earlier snapshot. These numbers are inventory counts, not pages read or accepted. Recheck hashes, scope and page counts on the integration baseline. Separate solved-paper and MCQ books from notes; official exam evidence remains in scope and standalone MCQ-book coverage is deferred.

The fetched commit `6d2abfc` reports a part 1 import of 102 Ankit Agrawal static-notes PDFs and notes part 2 as not yet uploaded. The files and counts need independent inventory. Determine which pages are Economy content, record age and relevance, and add them without overwriting or silently expanding accepted source scope. Keep historical notes separate from current official evidence.

For current claims, capture source title, URL, page or table, geography, value, unit, data period, base year, revision status, publication date, effective date, last checked, next review and evidence status. Reserve an adjacent current-affairs panel for changes since 2020, with detailed post-2024 material when relevant and verified.

## 11. Researcher and Architect exchange

External Researcher cannot access local folders, PDFs or branch contents. Provide exact excerpts and formulas in a copyable request, the syllabus context and a specific question. Ask for 2 to 5 numbered answer parts, primary URLs, page/table/paragraph, applicable dates, limitations and unresolved questions.

Researcher writes its result to its own branch and sends the Architect the branch, commit and exact file path, or supplies a self-contained response. The Architect retrieves and evaluates the result and coordinates integration by the relevant implementor. Auditor 2 independently verifies the integrated content and marks it accepted or returned. Do not halt unrelated units while a request is pending.

## 12. Production roles and sequencing

- Chief Architect: reconcile display and station homes, set a single execution plan, assign files to avoid conflicting edits, establish milestone denominators, integrate Researcher results and maintain quality gates.
- Kilo: Economy production owner, StudyIQ page track and visual integration. Match content, generated SVGs, inline copies, text twins and approved station mapping.
- Cline: Mrunal and other-book source research in parallel, while preserving English work and coordinating any Economy edits with Kilo.
- Researcher: answer numbered self-contained evidence questions in a separate branch; do not claim direct shared-branch implementation.
- Auditor 2: independently review facts, mechanisms, creative representation, screen, print, accessibility and tests; create audit files, prototypes and image candidates, but do not edit production Economy HTML under the standing ownership constraint.
- Auditor 1: retain independent Polity ownership. Economy decisions must not silently override that review.

Suggested execution: establish a source inventory and exact station mapping; extract atomic units; implement a small representative set spanning a numerical mechanism, historical sequence and legal or MP application; get user and Auditor 2 feedback on the reading experience; then implement remaining units in parallel with ongoing current-source research. The sample does not replace the requirement to cover every source page.

## 13. Quality gates and completion

- Coverage: every in-scope page has a review or documented access issue; every atomic unit is mapped or has a justified pending or exclusion decision. An inventory is not a reading log.
- Accuracy: primary source, table/page/paragraph, time, place, value and legal scope checked; hypothetical arithmetic labelled; current and historical claims not mixed.
- Pedagogy: the selected form explains the learning need, mechanism, outcome, important caveats and trap. Narratives are not compulsory for every topic.
- Accessibility: semantic HTML, static SVG, unique resolved IDs, meaningful title/description, complete text twin and actual screen-reader checks.
- Print and mobile: A4, intended trim, grayscale and narrow-width render inspected for readability, clipping, layout and image alignment. Screenshots and PDF proof must be real, dated artifacts.
- Legal/judicial: official statute and decision opened, correct parties and procedural history, both submissions distinguished from the court's holding, later law checked.
- Zero dash: raw and entity-decoded authored HTML, SVG and reports scanned for U+2013 and U+2014. Preserve source PDFs and archival evidence and record exceptions rather than silently editing history.
- Regression: execute the prescribed narrow scanner, 37 Economy unit tests, English checker where relevant, broader Economy audit and new negative fixtures. Record commit, exits and counts. No test alone certifies completeness.
- Performance: use appropriately sized local assets and compressed derivatives, record asset weights and loading/print behaviour, maintain repository storage conventions. No arbitrary limit on useful images; no claim that unlimited heavy images are free of performance cost.
- Acceptance: evidence reviewed independently by Auditor 2. Report pages accounted for, units extracted, mapped, implemented, verified and accepted as separate counts with denominators. Unresolved items stay visible.

## 14. Open design choices for user discussion

1. How often should a major topic start with a scene versus a clean diagram or table? The user has not approved a fixed frequency.
2. Should major legal cases occupy full spreads inside the chapter, concise chapter cases linked to a full case library, or a mixture based on importance? The user has not chosen.
3. Which representative unit should be shown first for feedback: GST with arithmetic and potential legal case, the 1991 crisis, or MP agriculture? Agents may continue source extraction without waiting for this decision.
4. What print dimensions and visual density are intended for the final physical book? Until specified, provide A4 and a clearly labelled proposed trim proof; do not assert a final publishing trim.

These are genuine presentation choices, not excuses for repeated planning rounds. The Chief should propose reasoned defaults and proceed on nonconflicting work while inviting the user's input.
