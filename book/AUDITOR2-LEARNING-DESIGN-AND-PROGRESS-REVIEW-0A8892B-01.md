# Independent Progress and Creative Teaching Review

**Branch:** `arena/861081c9-mp`.
**Inspected content head:** `0a8892bd2821daf382168416f1a87089ac90adff`.
**Scope:** Economy Displays 25 and 26, English G01, G05 and G06, current test output and the implementor progress return. Earlier Auditor 2 reviews remain active. This is a targeted review, not an audit of every chapter or every source.
**Verdict:** `IMPROVE AND RECHECK`. No chapter is accepted by this review.

## 1. What the latest checks actually show

| Check or observation | Result at inspected head | Meaning |
|---|---|---|
| Economy unit tests | 37 passed | The test harness works on its fixtures. This does not certify chapter accuracy or completeness. |
| Economy strict audit | Exit 1, nine failures | Seven programme gates remain open. Display 26 also fails register and sentence length. |
| Economy draft inventory | 15 of 26 drafts and 90 of 156 station anchors | A draft or anchor is not a finished lesson. Figures include pending placeholders. |
| Economy scoped implementation | CH01 and CH02 report zero findings. CH03, CH05, CH12, CH25 and CH26 each report 12 findings. | Scope checks do not establish correct facts, usable visuals, complete syllabi or human proof. |
| English mechanical checker | Exit 0, three files, six stations and zero findings | This resolves the earlier 23 mechanical findings on the currently present files. It is not proof that P00 and G01 to G15 are fully covered. |
| English consolidation | Commit `3488a48` removes five earlier files and adds G05 and G06 files. | The removed content remains in Git history. Map its useful material to canonical destinations before declaring it replaced. Do not restore it wholesale or count deletion as coverage. |
| Display 25 and 26 pictures | Both current HTML files contain zero `<svg` elements. | The progress return claims four inline SVGs in each. Correct that report through the owner and build or explicitly mark the missing visuals. A figure title or table is not an SVG. |
| RR-42 check | Routing checker exit 0 | Its format passes. The 24 named gaps do not constitute completed subject research. |

The strict Economy audit reports no included schemes, no actual questions, no completed Tier A handwritten slots, no verified current evidence, no visually proofed stations, no ingested research requests and no accepted stories. These are separate from the two Display 26 prose failures. The progress report says all sentences meet the ceiling, but the strict audit found a 52 word sentence. It also reports a 6.60 per 1000 informal or coaching vocabulary rate.

The categorical claim that no economics textbook is deposited remains false. The earlier D03 and D05 reviews name opened deposited books and exact PDF pages. These books do not replace official current evidence. Update each claim and distinguish source presence, relevance, opening, verification and permission.

## 2. A teaching architecture inspired by the requested method

Use lively narrative, concrete dilemmas and visual explanation as teaching methods. Do not copy a creator's language, distinctive scripts, artwork, characters or branding. Keep authorship and authority separate from teaching inspiration. A story must make a concept easier, not become the source of a factual claim.

For each topic, choose the representation from the nature of the knowledge:

| Knowledge form | Learner's question | Best first representation | Required deepening |
|---|---|---|---|
| A process with actors | Who does what, in what order, and where can it fail | A short decision story and labelled flow | Exceptions, accountable authority, time period and source |
| A classification | Why do two similar cases belong in different groups | Contrasting cases and a two by two matrix | Definitions, boundary cases and denominators |
| A calculation | What changes when an input changes | Small worked numbers beside a data twin table | Units, signs, derivation, zero denominator and interpretation |
| A change over time | Did the indicator actually improve | Dated series or labelled timeline | Base year, revision, comparability, causal limits and source |
| A constitutional or administrative rule | What must the institution do | Decision tree tied to exact clauses | Exception, legal status, jurisdiction and current amendment |
| A grammar choice | What meaning did the writer intend | Minimal sentence pair and labelled relation | Register, exception, practice and explained answer |
| A disputed claim | What would establish the conclusion | Claim and evidence table | Competing explanation, missing data and bounded judgement |

A unit need not use every representation. A recurring character is optional, not a universal plot. Vary the setting to match the data and avoid inventing real events, official actions or public statistics.

### Five moves for a learner

1. **Notice:** Start with a short, concrete situation. Identify whether it is fictional or sourced.
2. **Predict:** Ask a precise question before explaining. Give a reasonable distractor with a reason.
3. **Explain:** Name the concept in plain language, gloss difficult words, and show the causal or grammatical mechanism.
4. **Test:** Change one element. Show an exception, a counterexample or a numerical denominator.
5. **Transfer:** Connect the idea to the actual syllabus, a verified current source and separately marked exam practice. Provide an answer and reasoning.

Use these as quality goals, not a mandatory five-box layout. Keep stations within the 650 word ceiling and sentences within 45 words. Preserve all required facts in adjacent structured tables or linked static pages rather than deleting them for brevity.

## 3. Worked original prototype: Display 25, Station E25-S2

### Learner story

A district office tests a fictional assistance programme. Fourteen imagined applicants are checked against its imagined rules. Ten are eligible. Eight eligible people receive the benefit, but two do not. One ineligible person receives the benefit. Three ineligible people do not receive it.

**Predict:** Are the two errors the same size because one case is larger than the other?

**Explain:** Exclusion asks whether eligible people missed the benefit. Here, two of ten eligible people missed it: 20 percent. A different measure asks what share of recipients were ineligible. Here, one of nine recipients was ineligible: approximately 11.1 percent. These percentages answer different questions.

**Test:** If the excluded two people receive the benefit and nobody else changes, eligible exclusions become zero out of ten. Recipients become eleven. The ineligible share among recipients becomes one out of eleven, approximately 9.1 percent. The change in the second percentage does not mean the ineligible person's original eligibility changed.

**Recall:** Why is ten the denominator for exclusion? Because the question concerns the eligible group. Why is nine the denominator for the other measure? Because the question concerns all recipients.

**Boundaries:** These are invented teaching numbers, not a claim about Madhya Pradesh or any existing scheme. Different studies may define inclusion and exclusion indicators differently. State the numerator, denominator, population and source before comparing.

**Transfer task:** Once the current official scheme guidelines and authorised data are opened, make a separate real case. Show the eligibility rule, time period, geography, source locator and calculation. Keep a pending marker if the evidence is unavailable. Do not insert these fictional figures into the current affairs ledger.

### Nonproduction visual

`economy/assets/source/auditor2-prototypes/d25-s2-eligibility-decision.svg` is an original editable illustration for this fictional case. Its SVG has an accessible title and description, text labels in every cell, and no reliance on colour alone. It is not a served asset and does not claim actual scheme performance.

Its XML parsed successfully. PyMuPDF rendered it at 640 by 454 pixels, and Auditor 2 visually inspected that render. Its smallest declared 19 unit label is approximately 12.67 CSS pixels at 640 pixels of a 960 unit viewBox. This is not browser, mobile, grayscale or A4 print proof. Kilo must implement and prove any production version independently.

### A different learner task for the same concept

Give four anonymous case cards: eligible and received, eligible and missed, ineligible and received, ineligible and missed. Ask the learner to sort them before revealing the matrix. For print, the cards are static HTML or an A4 exercise, not a JavaScript interaction. The answer key must explain the classification and the denominator.

## 4. Worked original English prototype: G06 reference before terminology

**Situation:** A clerk enters a record room. Another clerk says, "Please bring a file." Several files are available, and none has yet been identified. Later the first clerk points to one and says, "The file is damaged."

**Reasoning:** The first phrase introduces one unspecified file. The second refers to the file now identifiable in context. This is a useful starting contrast, not a complete article rule.

**Change the case:** "Water is essential" has no article in this general use. "The water in this bottle is warm" identifies a particular supply. A chart that offers only a, an and the misses the zero article. Countability, context and intended meaning must be taught before a decision is made.

**Question:** Which phrase refers to a particular supply in the second pair? The second phrase does. The identifying phrase narrows the reference.

**Hindi reasoning aid:** Pehle sandarbh dekhiye. Kya baat kisi ek pahchaani hui vastu ki hai, ya samanya roop se vastu ki? English articles do not map word for word to every Hindi sentence. Verify any final translation and register against authoritative bilingual evidence.

**Visual choice:** Use two labelled document cards and a reference arrow, plus a native text table. Add an article sound branch only after the reference choice. Include a zero article path and explain its boundaries. The present G06 diagram treats the choice as only a known item versus any one item; it needs a scope note and other paths. It should not be presented as an exhaustive decision tree.

## 5. Corrections to implementor returns

### Kilo: Economy Displays 25 and 26

- Fix the mismatched heading closures and nested paragraphs in the existing HTML. Validate with an HTML parser and inspect the printed reading order. For example, D25 lines 81 and 101 and D26 line 61 close an `h2` with `p`.
- Correct the inventory discrepancy: no inline SVG is present in either current file. Select diagrams by topic, create actual served files or inline SVG, update the common record, and prove each mapping and rendered size.
- In D25, replace generic rows of pending cells with a meaningful, correctly labelled fictional teaching example plus the separately marked evidence gap. Add denominators, boundary cases and a qualified discussion of direct benefit transfers. Do not assert every transfer proves lower leakage or that every payment requires the same authentication route.
- In D26, distinguish Budget estimates, revised estimates and actual expenditure. Do not describe all budget figures as sanctioned expenditure. Source current Union and Madhya Pradesh budget and survey figures separately. Label vintage, period and release status. Keep banking current affairs separate from Madhya Pradesh current affairs.
- Correct the Display 26 sentence and register failures. Do not claim manual checks pass while the independent strict audit fails.
- Produce original Prelims and Mains exercises on the taught mechanisms. Separate UPSC and MPPSC tracks and verify official PYQs against their actual papers and keys. Keep genuine handwritten Mains proof open until supplied.

### Cline: English G01, G05 and G06

- Reconcile the removed G01 to G04 draft material against the canonical stations and topic inventory. Record retained, rewritten and still missing subtopics. Preserve Git history and do not equate file removal with completed migration.
- G01 currently claims a twelve form grid but its table lists ten rows, including a combined perfect continuous row. Make the coverage and labels internally consistent and explain tense and aspect with qualified modern terminology. Avoid unsupported statements about which errors occur most frequently on the paper.
- G05 describes the pen phrase as staying with the agent in its passive example. The phrase expresses the instrument, not the agent. Explain this distinction and preserve the sentence meaning.
- G06 has a narrowly drawn article tree. Add countability, generic use and zero article where appropriate, rather than turning a useful heuristic into a universal axiom.
- Both G05 and G06 use a table headed `MPPSC official answer` without a paper, question and official key locator for those entries. Replace the label with an honest teaching position unless an exact official question and key are independently verified. Statements about undeposited grammar authorities require opened edition and page evidence before they are asserted as consensus.
- Recheck SVG labels at actual rendering widths. For example, 11 viewBox units in the 1100 unit G06 viewBox scale to about 6.4 pixels at 640 pixels of width. Rebuild for legibility, accessible names, text alternatives and print.
- Use the Aman sequence as an organising spine only after completing the independent source study and reconciling Auditor 1. Avoid treating its categorical rules as automatically authoritative.

## 6. Definition of done for creative and complete teaching

| Gate | Evidence required |
|---|---|
| Coverage | Exact syllabus unit to topic and subtopic map, including every required fact, exception, derivation and current duty. |
| Story integrity | Fiction is labelled; real cases link to opened primary sources. The mechanism survives when the fictional names are removed. |
| Understanding | A beginner can explain the concept, sort a boundary case, complete a worked task and state why the tempting wrong answer fails. |
| Source and currency | Claim level locator, publisher, date, vintage, geography, definition, units, status and review date. Distinguish verified from pending. |
| Visual | Accessible text equivalent, actual served asset path, readable rendered labels, non-colour cue, desktop and mobile checks, grayscale and A4 print proof. |
| Assessment | Separate UPSC and MPPSC Prelims and Mains. Official PYQs require actual paper and key custody. Original exercises are marked model questions. |
| Mains | Authentic human handwritten answer, hand diagram, transcript, examiner detail and reviewed print proof. |
| Regression | Negative fixtures fail for their seeded defect, clean controls pass, then full affected checks rerun at the exact pushed commit. Only Auditor 2 can accept Economy or English. |

No criterion is satisfied merely because a placeholder, a `DEV_DONE` flag, a story title or a structural check exists.
