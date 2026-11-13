# Polity Blueprint Coverage and Teaching Specification

**Status:** Work specification, not evidence that any chapter has passed.
**Current pilot workflow:** Read `ONE-CHAPTER-RESEARCH-TO-VALIDATION-OPERATING-MODEL-01.md` first. It permits topic-appropriate blueprint structure and representation instead of compulsory stations, SVGs or historical scenes. The static book, source, ownership and independent review constraints continue to apply.
**Scope:** Polity chapter and subtopic blueprints, source coverage, pedagogy, visual planning and review.
**Acceptance criteria:** [POLITY-BLUEPRINT-COVERAGE-AC-01.md](POLITY-BLUEPRINT-COVERAGE-AC-01.md).
**Execution and evidence contract:** [POLITY-BLUEPRINT-COVERAGE-EXECUTION-01.md](POLITY-BLUEPRINT-COVERAGE-EXECUTION-01.md).
**Existing context:** [Master orchestration specification](MASTER-SWARM-ORCHESTRATION-AND-CONSOLIDATION-SPEC-01.md), [master acceptance register](ACCEPTANCE-CRITERIA-MASTER.md), and `polity/prompts/IMPLEMENTOR-1-MASTER-BLUEPRINT-EXECUTION-DIRECTIVE.md`.

## 1. Outcome and scope

Produce a chapter master blueprint for every chapter and an atomic blueprint for every subtopic in `polity-New/01-blueprints/master-inventory.json`. The observed starting snapshot has 10 parts, 34 chapters and 64 subtopics; these are a baseline, not a fixed coverage ceiling. Every chapter and subtopic is required, including chapter 05 in Part 2. The blueprint must account for the previously authored book and relevant material in the selected uploaded reference books, without assuming either is complete or correct.

Each part or chapter may be worked in parallel by an assigned owner. Integrate without overwriting another owner's work. This task specifies blueprints and their evidence, not a claim that the book, the app or any independent audit is complete. Do not edit `polity/blueprints/`, `polity/audit/` or `polity/speckit/STORY-LEDGER-01.tsv`.

## 2. Source scope and evidence

1. At the start of a work slice, record the inventory file revision and content hash. For each inventory chapter, record `chapter_id`, `chapter_file`, and all `sub_id` values. Map `chapter_file` to `polity/book/` and inspect the corresponding `polity/src/` where available. List absent, duplicate, retired or redirect pages and reconcile their actual content with the book map. Do not assume a file name proves its content has been covered.
2. Create a source register naming each selected book or source, edition, local path or stable URL, access status, and the relevant chapters and pages. Multiple books exist in `polity/resource/`; the particular uploaded book intended as the primary reference has not been identified in this request. Do not silently choose one and claim complete coverage. Record this as a collection-level blocker while progressing with sources that are identifiable and accessible.
3. Use the permitted canonical library and relevant official primary material: official Constitution, official CAD reports, Supreme Court judgments, Ambedkar, Austin, Basu, Pandey and Laxmikanth. Consult official state law and official exam papers for applicable MP and examination claims. The older book, inventory, PDF filenames, prompts and inherited notes are leads, not independent evidence. Do not use Wikipedia, NextIAS, YouTube or coaching sources as evidence.
4. Inventory the relevant chapters, sections, illustrations and assessment material of the selected reference books, with printed page and PDF page where possible. Scan the full chapter scope, not just keyword hits. Scanned or unsearchable pages require OCR or manual inspection and a quality check; failed extraction is a blocker, not an empty source. Document the examined range and technique, including any inaccessible ranges.
5. Every material fact, direct quotation, number, judgment, current-law status and asserted historical or doctrinal connection needs a pinpoint to an opened, appropriate source. Prefer relevant primary legal sources for law and judgments. Distinguish the text as enacted, commencement, amendment, operative holding, dissent and later treatment. Record the checked date for time-sensitive claims. Paraphrase sources in original language; do not bulk-copy copyrighted text.
6. Coverage means preserve and teach all relevant supported material, not repeat a known error. For each distinct existing-book and selected-reference coverage unit, map its source location to a blueprint destination. Mark a proposed omission, correction, split, consolidation or move with a reason and evidence; unresolved material is a blocker. When a subject spans several units, cross-reference without silently losing any part.
7. Newly discovered in-scope material absent from the inventory must get a durable gap ID, source pin, proposed parent, scope and disposition. It must be mapped to an existing subtopic or proposed as an additional tracked subtopic, with rationale and review. A frozen inventory snapshot alone cannot establish complete source coverage. Do not silently edit the master inventory as an individual author.

## 3. Blueprint hierarchy and required content

### Chapter master blueprint

Store it in the existing part folder under `polity-New/01-blueprints/parts/` using `<chapter_id>-chapter-blueprint.md`. Include:

- Identity, scope and inventory revision, source register and source-coverage matrix references.
- A chapter thesis, learning objectives, prerequisites, topic groups and an ordered map to every subtopic blueprint. The map must show topic group coverage even when the inventory does not define a separate topic ID. Additional discovered units remain visible.
- A multi-source synthesis: contribution of each applicable opened source, relevant additions, differences or conflicts and precise locations. Explain differences rather than creating an artificial consensus.
- A step-by-step chapter teaching plan, including relevant legal facts, historical context, examples, exceptions and exam applications. Depth and correctness take priority over a word ceiling.
- A visual sequence mapping concept, chosen representation, why it helps, accessibility, print strategy and associated subtopic. Explain meaningful backward and forward links to other chapters or subtopics, stating the nature of each link and citing any factual or causal claim.
- A list of open coverage gaps, source blockers and review findings, with links to the durable ledger.

### Atomic subtopic blueprint

Use a unique filename beginning with its stable `sub_id` in the same part folder. Record identity and chapter link, scope, learning objectives, source and coverage references, and the following six stations. Provide concrete authored content, not generic instructions or model-answer outlines.

1. **Human catalyst and teaching path:** a relevant opening problem, a five-step sequence when the topic supports it, and a household analogy with its limits. Explain the mechanism and outcome without inventing human drama.
2. **Fact and evidence engine:** relevant dates, provisions, clauses, decisions, exact figures and MP or exam context, with pinpoints and any contrary evidence. Include applicable CAD volume, date and speaker, exact sections, case bench and result where relevant and verified. A required applicable detail without a source is blocked.
3. **Visual specification:** chosen static representation, what it explains, logical sequence and complete accessible text equivalent. For SVGs, define viewBox, layout, labels, source-backed content and text twin; plan visual accessibility without relying on colour alone. For an applicable scene, specify period evidence, prompt, no embedded text, four observation points and review of visual accuracy. Do not insert a 1931 flag into an earlier scene or require a flag when unsupported.
4. **Exam application:** a verified or explicitly authored practice question, the trap and its correction, and a feasible 45-second sketch where appropriate. Official past questions need year, paper and location; do not label invented practice as past questions.
5. **Contemporary evolution:** relevant later developments with date checked and enacted, commenced, litigated or operative status. Explain relevance and distinguish the holdings from broader claims. Do not force unrelated cases or MP facts into every subtopic.
6. **Answer models:** full 3-mark, 5-mark and approximately 200-word 11-mark model answers with topic-specific substance and citations. The 11-mark answer has an introduction, reasoned body and conclusion; include the planned sketch if applicable. Accuracy and completeness override rigid length limits.

Where an item such as an MP link, scene or current development genuinely does not apply, record a specific reason and the scope checked. Unavailable evidence, limited research or an arbitrary preference is not a valid not-applicable reason. The subtopic remains blocked until all applicable items have evidence and the disposition is reviewed.

## 4. Visual and publication constraints

Implementor 1 can choose steppers, timelines, swimlanes, decision trees, matrices, radial trees, diagrams, scene plates, sketches or a better representation, based on the concept. Explain the choice and alternatives where useful; creative freedom is not freedom to fabricate. A visual is a teaching tool, not decoration. Chapters and subtopics must map to appropriate visual scaffolding, with an SVG specification and scene plan where applicable under the existing master criteria; a genuine non-applicability requires documented review, not an automatic exemption.

For the book, plan semantic HTML5, static inline SVG or HTML tables and print CSS. No JavaScript, WebGL, canvas or dynamic DOM for book teaching content. Plan readable labels, sufficient contrast, text equivalents and print legibility. The 16:9 scene example is not a universal requirement to depict historically unsupported details. Preserve the existing plate-label wording `non cooperation` where that carve-out applies.

## 5. Ownership, review and completion

Implementor 1 owns Polity. Research artifacts belong in the appropriate `polity-New/02-research-and-data/` working area, not temp. Independently verify inherited research. Auditor-owned and read-only areas stay untouched; request Auditor 1 disposition for new content findings and seek the appropriate independent review without impersonating a reviewer. No external agent has been dispatched or has returned a review merely because a packet exists.

Run author checks, submit evidence for independent review, fix actionable findings and repeat until every applicable criterion passes. Continue other unblocked chapters without an approval pause. If sources, source selection, owner review or other dependencies are unavailable, keep the affected item blocked and state precisely what is needed. A blocked item is not complete, and no numerical score can substitute for evidence. Do not claim whole-volume completion or publication certification unless the relevant gates are actually satisfied.

All authored documents and served content must contain zero em dashes and en dashes. Scratch stays inside the local `temp/`; durable evidence and deliverables stay outside it. The existing temp checker has limited coverage and cannot by itself prove recursive isolation.
