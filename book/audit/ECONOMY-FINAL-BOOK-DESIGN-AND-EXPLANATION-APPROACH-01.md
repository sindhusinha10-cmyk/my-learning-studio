# Economy book: final design and explanation approach

Status: design contract for implementation and independent review, not a claim that the Economy volume is complete. Owner: Chief Architect and Kilo for production; Auditor 2 for independent review and visual prototypes; Cline for source research and coordination. Branch: `arena/861081c9-mp`.

This contract is the Economy-first decision. Apply it to Economic Reasoning F00 and Displays 01 to 26. Displays 01 to 23 remain the immediate audit scope; D24 to D26 are not excluded from the finished book. English and Polity will receive separate comparison and adaptation after the Economy approach has been tested. It is not an instruction to redesign those volumes now.

## 1. Design promise

A learner should understand what happens, why it happens, what changes and where a tempting inference fails. The book must be complete enough to study without consulting the original notes, while clearly identifying historical evidence, current official figures and unresolved gaps.

Use the form that makes the evidence easiest to understand. A story is valuable when a person's decision clarifies a mechanism. A comparison table, timeline, worked ledger, diagram, courtroom case, map or structured explanation may be better for another topic. Never use a fixed story, dialogue or ten-frame template merely to fill space. A meaningful visual is required where it improves understanding; decoration is not evidence of coverage.

Every substantial unit needs a clear entry point, a mechanism, the consequence and an exam trap. A worked calculation is required where the topic is quantitative. For a legal rule or qualitative classification, a worked decision, counterexample or evidence comparison may be more suitable than invented arithmetic.

## 2. Source completeness before visual design

Use `ECONOMY-ATOMIC-COVERAGE-MASTER-EXECUTION-01.md` and the accompanying page and visual registers. StudyIQ, Mrunal and the other Economy books are source inputs, not authorities for present law or current statistics. Preserve every relevant fact, method, exception and example with page provenance. Reconcile duplicate teaching points without erasing their multiple source references.

The existing source seed registers were created against an earlier fetched snapshot. The latest fetched branch at preparation, `6d2abfc0dd8a742714e2e8c96d6fee28c6994fd4`, reports the import of 102 Ankit Agrawal old static notes PDFs as part 1. That commit message is not a verified inventory or proof of complete coverage. Inventory and hash the actual files, count their pages, classify the period and subject, and add every in-scope page to the same review process. Part 2 is reported as not yet uploaded; log it as pending without blocking other source work. Do not overwrite earlier StudyIQ, Mrunal or book ledgers.

For each claim, record source, page, time period, unit, price basis, legal scope and current status. Check factual claims against NSO, RBI, the Union and MP Budgets and Economic Surveys, government notifications, statutes, judicial decisions and other appropriate primary authorities. If a source cannot be opened or a value is not verified, show an internal `PENDING` record and do not present it as established.

## 3. Representation selection: decide by learning need

| Learning need | Preferred form | Essential information | Exam failure it prevents |
|---|---|---|---|
| A person's decision under constraints | Short named scenario or verified real incident | Situation, options, assumptions, mechanism, outcome and limits | Confusing motive with outcome |
| A sequence with dependencies | Numbered flowchart or process strip | Starting condition, actor, action, direction, intermediate state and consequence | Skipping a step or reversing causality |
| A numerical mechanism | Worked ledger, equation and small diagram | Inputs, units, assumptions, substitution, intermediate results and check | Memorising a formula without understanding it |
| Similar concepts with different rules | Comparison table or split explanatory figure | Common dimensions, differences, exceptions, examples and period | Treating similar terms as identical |
| A change across time | Timeline with evidence markers | Event date, valid time period, trigger, change and later position | Mixing historical and current rules |
| An institutional hierarchy | Nested map or responsibility matrix | Authority, powers, limits, accountability and relevant source | Assuming one body controls all stages |
| A disputed law or judgment | Courtroom case file and decision tree | Facts, issue, each side's submissions, governing provisions, holding, reasoning and subsequent status | Treating one party's argument as the court's holding |
| A distribution or relationship | Correctly scaled chart plus data table | Axes, definitions, source, period, denominator, unit, limitations and text equivalent | Confusing levels, changes, correlation and causation |
| Geographic variation | Sourced map or regional matrix | Boundary source, legend, scale, dates, place names and uncertainty | Inferring uniform effects across MP |
| A rule with choices or exceptions | Decision tree and exception table | Eligibility, conditions, sequence, exceptions and effective date | Treating a conditional benefit as automatic |
| Several connected systems | Layered overview and linked detail panels | System boundary, actors, flows and links to detailed explanations | Losing the whole process in isolated facts |
| Evidence is disputed or missing | Evidence table and research note | Competing claims, official sources, dates, status and unresolved question | Presenting uncertainty as certainty |

The list is open. Agents may choose another representation if they explain why it better preserves the mechanism, factual detail and accessibility.

## 4. Structure of a self-sufficient teaching unit

1. **Learning question and syllabus anchor.** State the question, prerequisite and MPPSC paper/unit. Introduce difficult terms in plain language.
2. **Trigger or orientation.** Use a real event only if evidence supports the facts and chronology. Otherwise label the scenario hypothetical. Do not force a crisis into a stable institutional topic.
3. **Mechanism.** Give the actual sequence, actors, legal or economic conditions, definitions and distinctions. Use short prose, categories and bullets instead of a long unstructured block.
4. **Worked application.** Show quantities, formulas, units, timing, assumptions and checks. For qualitative units, show a worked decision, comparison, counterexample or short legal analysis. Named fictional people are optional.
5. **Explanatory visual.** Show the same mechanism through a diagram, a detailed comparison, a timeline, a scene with SVG overlays, or a combination. Every number and arrow must mean something.
6. **Complete adjacent text twin.** A text reader must receive all labels, dialogue, values, chronology, formulas, actor roles, relationships, result, caveats and source dates. The figure title or caption alone is not sufficient.
7. **Result, limitation and exam trap.** State what follows, what does not, likely confusion, and why the correction is right.
8. **Evidence and current-affairs update.** Cite exact primary source and date, include historic/current distinction, MP application when relevant, pending research and next review date.
9. **Practice and answer lab.** Clearly mark original practice. An official previous-year question needs its verified source and year. Separate UPSC and MPPSC, Prelims and Mains. Mains answer labs may contain genuine handwritten responses, transcripts and examiner feedback when actually available; do not fabricate them.

A station ceiling is a layout and review constraint, not permission to delete substance. Split an overfull topic into clearly linked stations and preserve all source facts and the adjacency of each twin.

## 5. Image plus SVG: a layered explanatory plate

Use a raster scene below SVG pointers where a real or hypothetical setting improves understanding. Use a standalone diagram without raster when an image would be decorative or make printing harder. Hundreds or thousands of images are allowed when they materially help, but quantity is not a quality measure. Every asset needs an identified teaching purpose and maintenance owner.

### Layer A: background image

- A historically and geographically appropriate scene, with no lettering in the raster. Specify time, location, actor roles, objects, clothing, technology, perspective and factual locks.
- A scene based on a real event is a reconstruction unless a licensed documentary image is used. Never present an AI-generated image as a photograph of the event.
- Preserve image provenance, license, generation prompt, selected file, dates and shareable link. For each selected scene provide the required detailed generation prompt, approximately 1000-plus lines where requested, without pretending that the prompt or link has already been produced.

### Layer B: static SVG explanation

- Overlay numbered pointers, actor labels, arrows, mini tables, measurement scales or optional speech clouds. Render these as real vector text and shapes, not baked into the raster.
- Dialogue in a hypothetical scene must be labelled illustrative. Exact historical statements and courtroom submissions need primary evidence and must be attributed accurately. Do not invent an advocate's words, a judge's quotation or a verdict.
- Keep pointers legible and located over their real referents. The visual must work in grayscale and without relying on color or hover. For dense information, split the plate into linked figures rather than shrinking labels.

### Layer C: accessible equivalent

- Give meaningful figure title, substantive description, source note and an adjacent complete text twin. Resolve all SVG IDs within the document. When a raster is purely decorative, do not duplicate an unhelpful screen-reader announcement; the twin still explains the full content.
- Support narrow screens and responsive print. Verify the overlay remains aligned with its image at each size. If background printing is disabled, the figure must still make sense through the SVG and twin.

## 6. Economy courtroom and legal case design

Use a courtroom case file when an actual judgment materially clarifies an economic, tax, banking, property, labour, federal or regulatory issue. Do not add a courtroom purely because a law is mentioned. A statute or rule may be better explained by a decision tree.

### Required verified case record

- Exact case name, court, bench, decision date, neutral citation or official report and accessible primary judgment URL.
- Procedural posture, relevant statutory or constitutional provisions, facts essential to the issue and any material later appeal, review, larger-bench decision or amendment.
- Narrow question before the court. Identify petitioner/appellant and respondent roles accurately.
- Submissions of **both** sides, attributed to the correct party and supported by paragraph references. Separate a party's argument from court reasoning.
- Holding, ratio and relief with paragraph references. Separate binding holding from observations and concurrences or dissents. Explain the effect on taxpayers, government, firms or households only within the actual judgment's scope.
- A timeline, two-column argument comparison and decision path where each improves understanding. A reconstructed courtroom image is illustrative; speech clouds must paraphrase verified submissions or quote a verified passage with a locator.
- Exam trap, law-as-of date and current-status check. If the judgment is not opened or later status is uncertain, mark the unit pending. Do not invent case names, citations, arguments or results.

## 7. Worked model unit: GST input-tax credit

This is a deliberately hypothetical teaching example, not a claim about a real taxpayer or the full GST law. Kilo must verify the operative legislation, credit eligibility, classification and the effective date before integrating it.

### Trigger

A manufacturer asks: if every stage pays tax on its sale, is the buyer paying the full tax repeatedly? The question is not whether every business automatically receives credit; eligibility conditions matter.

### Assumptions

Three registered businesses make eligible taxable intra-state supplies. Tax is 18%, split 9% Central GST and 9% State GST in this simplified example. Prices shown before GST. Credits are fully eligible and available. There is no opening input credit, inventory change or other adjustment.

| Stage | Before-tax sale | Output GST | Eligible input credit | Net GST remitted |
|---|---:|---:|---:|---:|
| Supplier | Rs 100 | Rs 18 | Rs 0 | Rs 18 |
| Manufacturer | Rs 150 | Rs 27 | Rs 18 | Rs 9 |
| Retailer | Rs 200 | Rs 36 | Rs 27 | Rs 9 |
| Total | Not the sum of sales | Final consumer tax Rs 36 | Credits offset prior tax | Rs 36 |

The supplier remits 18; the manufacturer offsets 18 against 27 and remits 9; the retailer offsets 27 against 36 and remits 9. Total remitted is 18 + 9 + 9 = 36, matching the tax on the final Rs 200 price. The consumer pays Rs 236 including tax. This arithmetic is not a complete legal account of all input-tax-credit restrictions.

### Visual and twin

Use a three-stage horizontal ledger with arrows for invoices and credit. A small shop or factory background is optional, with all labels and arithmetic in static SVG, not in the raster. The text twin must reproduce every table value, all assumptions and the final check. Optional fictional dialogue can explain the initial question, but cannot replace the table.

### Trap

The full output tax at each stage is not the same as the amount newly remitted after eligible credit. This example does not establish entitlement to credit in every transaction or unrestricted use of CGST, SGST and IGST credits. Cite the relevant current statute and rules for those legal conditions.

## 8. More Economy-specific design opportunities

- **Compare two budgets:** same categories and same period, clearly distinguish Budget Estimate, Revised Estimate and actual. Provide a data table and source release date.
- **Causal diagnostic:** distinguish supply shock, demand shock and base effect with labelled paths and a counterexample for inflation.
- **Balance-sheet pair:** show assets and liabilities on both sides of a bank or public account transaction; reconcile opening and closing totals.
- **Policy laboratory:** present policy objective, tool, transmission, intended result, tradeoff, evidence and unintended effects. Separate actual outcomes from targets.
- **District lens:** compare MP districts only when definitions, survey years and sample limitations permit. Include a table and map source, not a decorative heat map.
- **Timeline with legal status:** distinguish enactment, notification, commencement, amendment and court interpretation. Mark pending research explicitly.
- **Counterfactual card:** show which assumption changes the result, such as currency leakage in a simplified money multiplier. It should supplement, not replace, the main derivation.
- **Source comparison:** when official series are revised, show earlier and revised vintages and explain why two published values differ.
- **Decision and appeal journey:** show scheme eligibility, application, exclusion, grievance and remedy, using the effective scheme order.
- **Calculator-free exam scaffold:** provide a worked derivation followed by an independent practice problem and answer, not only a visual summary.

## 9. Visual register and implementation workflow

For every atomic unit, record the source page, exact topic, unit ID, station, existing representation, proposed representation and reason. Record whether the unit needs a new scene, reusable diagram, table, courtroom case, timeline or no raster image. Link the graphic, prompt, generation result, source, twin, current-affairs record, proof and acceptance decision.

Kilo and Cline first finish source extraction and propose representations in their respective ledgers. The Architect reconciles alternate chapter homes and selects the production sequence. Kilo builds the Economy pages and synchronizes generator, SVG and inline copies. The Researcher receives self-contained numbered requests and reports findings in its own branch. The Architect integrates the verified result; Auditor 2 independently reviews the integrated page. Do not wait for one pending source before progressing unrelated units.

Reuse a visual only when its facts and scope fit the new unit. Separate common diagrams from period-specific data overlays. Version figures and current-data tables so that a new CPI base, a court ruling or an MP scheme order can be updated without replacing unrelated historical explanations.

## 10. Quality gates and performance

- **Completeness:** every in-scope source page accounted for and every atomic unit mapped, verified or explicitly pending. Do not claim full coverage from a design packet.
- **Accuracy:** each factual number, legal provision, judicial proposition and historical statement has an opened authority, page/paragraph and applicable date.
- **Pedagogy:** mechanism is visible and explained; worked examples reconcile; the exam trap tests a real distinction; a representation is justified by the concept.
- **Accessibility:** semantic HTML5, static inline SVG, unique identifiers, substantive title and description, complete adjacent text twin, correct reading order and keyboard/screen-reader testing.
- **Print and mobile:** A4, intended book trim, grayscale, narrow viewport and PDF proof. Check text size, line and arrow alignment, clipping and page breaks. Font enlargement without re-layout is not proof of legibility.
- **Static and privacy:** no JavaScript, canvas, WebGL, animation or dynamic DOM; no reliance on third-party trackers, remote fonts or live API calls for essential content.
- **Dash rule:** zero em and en dashes in authored publication text and SVG. Scan raw and entity-decoded HTML. Preserve imported PDFs and faithfully quoted archival evidence; log source exceptions rather than silently altering evidence.
- **Asset budget:** preserve original high-quality files and use compressed, appropriately sized derivatives for served pages. Record actual dimensions, formats, file size and loading performance. Do not impose an arbitrary image count; split or paginate long pages and avoid making the print book depend on network access.
- **Regression:** run the requested narrow scanner, 37 Economy unit tests, English checker where relevant, broad Economy audit and negative fixtures. Report the exact baseline, commands, exits and findings. Green checks are not independent acceptance.
- **Review ownership:** implementors report `DEV_DONE`; Auditor 2 alone records `ACCEPTED` for Economy after evidence and human proof. No acceptance is granted by this design document.

## 11. Decision and next steps

This Economy design approach is ready to guide production. It does not approve any particular source claim, courtroom case, illustration or existing display. The immediate implementation sequence is: inventory all source pages including the new notes import; extract and map atomic units; reconcile station homes; create and verify a few representative units; independently review screen, print and accessibility; then scale the proven system across all 26 displays while research runs in parallel.

For later work, compare the Economy system with the existing Polity implementation and its independent Auditor 1 decisions. Adapt the representation library to English only after analysing its teaching sequence and grammar-specific needs. Do not transplant Economics stories or courtroom visuals into unrelated English topics by default.
