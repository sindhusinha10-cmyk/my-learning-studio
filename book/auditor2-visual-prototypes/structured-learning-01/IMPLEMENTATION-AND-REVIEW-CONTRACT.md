# Structured explanations and static SVG: two-book implementation contract

**Repository and branch:** `sindhusinha10-cmyk/mp`, `arena/861081c9-mp`
**Reviewed baseline:** `96dff42`
**Scope:** Economy F00 and E01 to E26; English P00 and G01 to G15.
**Ownership:** Kilo implements Economy production; Cline implements English production. Auditor 2 researches, prototypes and reviews. This package is nonproduction and grants no release or acceptance.

## Learner need and acceptance criteria

A learner must be able to identify the main idea, its parts, the relationships between them, an illustrative application and common errors without navigating a wall of prose. Keep all relevant facts and reasoning. Do not compress by deleting conditions, exceptions, steps, cited evidence or exam distinctions. Use headings and short, coherent paragraphs for necessary explanation; categorised and nested bullets for classification; tables for comparisons; equations and labelled steps for calculations; and static SVG for relationships that benefit from visual explanation. Preserve a logical narrative when a list alone would obscure causation or grammar. Sentence and station limits in the two-book contract still apply. There is no arbitrary paragraph word limit or fixed figure count.

For every topic and subtopic, choose and document a suitable explanation structure and consider an SVG. Build or repair the figures needed to explain the underlying relationships, not a token diagram for every paragraph. If a specific idea is better served by a table, equation or short explanation, record why. This is not permission to omit required existing visuals. Develop diagrams across the whole book, not only the first units. Fully capture applicable facts in text and figure twins. Do not treat this planning inventory as evidence of coverage or completed figures.

### Implementation sequence

1. Identify unit, topic and subtopic from the authoritative syllabus and source-to-claim ledger. Reconcile with existing production and prior returns; do not overwrite another role's changes.
2. Break long text into a hierarchy: idea and definition, categories and subcategories, mechanism or rule, worked example, exceptions and exam traps, then separate Prelims and Mains applications where applicable. Combine a short paragraph with bullets where a list would break reasoning. Explain difficult terms at first use.
3. Select representation from the content: flow or decision tree for a sequence; branching structure for classification; comparison table for differences; equation bridge for arithmetic; annotated timeline for verified chronology; or compact prose for context. When a visual adds explanatory value, create a static SVG and an immediately adjacent complete text or data twin. Use only evidence-backed numbers and cases, or explicitly labelled hypothetical examples.
4. Carry every relevant claim, caveat, unit, assumption and source through the narrative, diagram, example, twin and answer key. Include meaningful worked reasoning. Do not make decorative charts or oversimplify a relationship into a false hierarchy. Exercise options and answer explanations require independent validation.
5. Keep one traceable visual record per chapter, topic and subtopic: asset ID, owner, source locations and version, conceptual purpose, production path, served unit and station, adjacent twin, provenance, state, visual proof, and affected tests. Add more than one row when needed. Preserve existing shared ledgers and add proposals via owner handoff rather than overwriting.
6. Test XML, unique accessible IDs, text equivalents, equations and negative fixtures. Inspect actual served HTML at desktop and narrow widths, keyboard and screen-reader order where applicable, A4 PDF and grayscale. Large desktop SVGs can scale text too small on mobile. Reflow, redesign or supply a readable alternative; do not claim success merely because a `viewBox` exists. Verify print source and resulting PDF, not an isolated render alone.
7. Submit exact pushed content commit, input sources, tests with exit codes, screenshots and PDF proof. Auditor 2 retests the content, visual twins and affected regressions. Only the independent auditor can accept; B3, G15, human handwriting and final freeze gates remain unchanged.

## Prioritised handoff

**Kilo, Economy:** Start with E01's GVA and GDP price bridge, then repair the gross and net identities separately. Cross-check the published source, all text, calculations and twins. Next address E02 CPI structure, E07 money-supply branching, E06 fiscal roles and E08 bank balance sheet and NPA distinctions from the prior independent return. Proceed across every remaining station in the inventory, including missing E13 to E23 and F00. Do not reuse this example as proof of completed E01.

**Cline, English:** Use the G06 prototype to consider how an explanatory decision tree, examples and text twin can complement the complete articles unit. Teach when the indefinite article is applicable as well as sound-based selection. Check questions, distractors, dialect and exceptions independently. Expand to each English unit and its actual subtopics after source and syllabus review. Respect the B3 Aman reconciliation and G15 bilingual gates; this prototype does not release either.

**Auditor 2:** Verify source statements, visual content, answered examples and exact served integration; return first failures and rerun. Maintain separate review evidence. Never edit production chapter HTML or production SVG in place of the assigned owner.

## Planning inventory and prototypes

`visual-planning-inventory.tsv` copies 156 Economy station identifiers and titles from `economy/work/STATION-COVERAGE-LEDGER-01.tsv`, plus a provisional F00 row and 16 English unit rows. These are planning candidates, not a claim that the syllabus and subtopic inventory is complete. English rows must be expanded to actual topics and subtopics; F00 must be mapped. `NOT_ASSESSED` means current figures have not been assessed here. `NONPRODUCTION_PROTOTYPE_ONLY` does not mean a production figure is absent, built, or accepted. Representation is intentionally `TO_SELECT` until the relevant sources and learner needs are checked.

The companion `index.html` demonstrates short explanations, headings, bullets, worked examples and two static SVGs with adjacent twins:

- `e01-gva-gdp-bridge.svg`: hypothetical price bridge, not a gross-to-net identity. MoSPI, GDP release of 29 February 2024, Statement 8A: https://www.mospi.gov.in/sites/default/files/press_release/PressNote_onGDP_SAE_Q3_FRE_SRE_TRE01032024.pdf
- `g06-indefinite-article-sound.svg`: sound-based a/an choice. Cambridge Grammar, “A/an and the”, section on choosing a or an: https://dictionary.cambridge.org/us/grammar/british-grammar/a-an-and-the . EU pronunciation: https://dictionary.cambridge.org/dictionary/english/eu . Applicability of an indefinite article is explained in adjacent text.

Both are nonproduction, self-contained SVGs. The prototype examples are original and illustrative, not real exam questions. Each must be reassessed as part of its complete unit. The individual SVGs were rendered and visually inspected at one desktop-sized resolution using PyMuPDF. The HTML page, browser, narrow-width view, screen reader, grayscale, A4 PDF and human proof were not tested. No claim of complete accessibility or print readiness follows.

## Prototype test evidence

From the repository root: `python3 book/auditor2-visual-prototypes/structured-learning-01/test_prototypes.py`, exit 0, four tests. Tests cover XML and two referenced IDs, duplicate-ID and missing-reference negatives, and selected adjacent twin content. They do not verify factual correctness, complete semantic equivalence, browser rendering or accessibility. The first run exposed a case-sensitive test mismatch on the English phrase; the assertion was corrected to compare case-insensitively and the suite rerun. Source review and human checks remain separate.

## Open work

This package does not build or audit all required production SVGs. Existing and missing assets need topic-level analysis and implementation. Economy's source and answer defects and the full source-to-fact mapping remain open. English Aman identity and full study, official syllabus mapping, B3 and G15 remain open. Current actual served output, narrow rendering, final PDFs and genuine human proof remain unverified. No unit or book is accepted by this package.
