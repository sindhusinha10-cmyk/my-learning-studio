# Volume 4 Economy: Fact Check and Myth System 01

**Coverage ledger:** `economy/research/FACT-MYTH-COVERAGE-01.tsv`

**Claim ledger:** `economy/research/FACT-CHECK-LEDGER-01.tsv`

**Research request:** `economy/research/requests/RR-14-fact-check-myths.md`

## 1. Purpose

Fact checking is a production gate, not a decorative side box. It protects numbers, definitions, legal statements, comparisons, current claims and causal claims before they reach a chapter or question.

A Myth and Fact section is used where a documented trap exists. It is not created by inventing a popular misunderstanding.

## 2. Claim classes

| Claim class | Minimum check |
|---|---|
| Definition | Official or deposited book definition, boundary and false friend |
| Number | Period, geography, unit, denominator, release status and locator |
| Calculation | Inputs, formula, arithmetic, rounding and independent recalculation |
| Date or sequence | Official instrument, release or event record |
| Legal or institutional status | Current law, rule, notification or official institutional record |
| Scheme status | Guideline, Budget, dashboard and status date |
| Comparison | Same definition, period, denominator and geography or a stated break |
| Causation | Research design or official evaluation strong enough for the verb used |
| Current position | Event date, old position, new position and next review date |
| Examination provenance | Opened official paper and key source where published |
| Image claim | Source, licence, place and object identity, or reconstruction label |

## 3. Verdict vocabulary

| Verdict | Meaning |
|---|---|
| `VERIFIED` | The opened source supports the claim as written |
| `FALSE` | The opened source contradicts the claim |
| `OUTDATED` | The claim was once supportable but the position changed |
| `INCOMPLETE` | The claim omits a condition that changes its meaning |
| `WRONG_DENOMINATOR` | The numerator may be right, but the reference group is wrong |
| `DEFINITION_CHANGED` | The series or legal meaning changed across the comparison |
| `CAUSATION_NOT_PROVED` | Association or sequence exists, but the causal verb is unsupported |
| `UNVERIFIED` | The source has not been opened or does not settle the claim |

Only `VERIFIED` claims may be printed as settled facts. Other verdicts require correction, qualification, removal or an explicit research gap.

## 4. Fact check card

A reader facing fact card contains:

1. Claim in one sentence.
2. Verdict.
3. Correct statement.
4. Evidence in brief.
5. Source title, publisher, locator and date opened.
6. Calculation record where a number is involved.
7. Examination trap where the distinction is testable.

The full audit record stays in `FACT-CHECK-LEDGER-01.tsv`. The page card is a readable view of that record.

## 5. Myth and Fact card

A myth card requires evidence that the trap is real. Acceptable evidence includes:

- An official methodology warning.
- A repeated wrong option or demand trap in deposited official questions.
- A deposited textbook warning.
- An official correction or clarification.
- A documented learner error from an approved review process.
- A station failure mode that RR-14 verifies against a source.

The card states:

| Field | Content |
|---|---|
| Myth or trap | The wrong statement exactly as a candidate may meet it |
| Why it looks plausible | Similar term, old value, wrong denominator, headline or model simplification |
| Fact | Correct statement with period and source |
| Test | The quick check that separates the two |
| Exam use | Prelims trap, Mains limit or both |

Sensitive subjects are treated with dignity. A misconception about poverty, caste, tribe, gender, work, debt or distress is corrected without ridicule or comic framing.

## 6. Workflow

1. Extract load bearing claims from D1 research, book mapping and station drafts.
2. Assign each claim to a station and subtopic.
3. Classify the claim and identify the settling source.
4. Open the source and record the locator.
5. Recalculate numerical claims.
6. Assign one verdict.
7. Write the correct statement.
8. Decide page treatment: ordinary text, table note, fact card, myth card, question trap or removal.
9. Link current and question rows that use the claim.
10. Auditor 2 samples the ledger against opened sources at every display return.

## 7. Candidate traps already seeded

`FACT-MYTH-COVERAGE-01.tsv` carries one candidate trap per station from Blueprint 03 failure modes. Examples of the class include illustrative model numbers treated as market data, revised estimates spliced into one growth claim and district comparisons without boundary or denominator checks.

These are research candidates. RR-14 must decide whether each becomes a fact card, a myth card, a table warning, a Prelims trap or no reader facing component.

## 8. Research result handling

A research result may return unsupported or conflicting claims. Ingestion preserves both statements with their sources and marks the conflict `UNVERIFIED` until the settling source is opened.

The stronger source wins by authority and date, not by repetition. Two summaries repeating one wrong value do not outrank one official table.

## 9. Acceptance tests

A station fact row closes only when:

1. Every load bearing claim has a verdict.
2. Every number has a calculation or source table check.
3. Every causal verb is supported at the strength used.
4. Every current claim has a review date.
5. Every comparison passes definition and denominator checks.
6. Every reader facing myth has documented trap evidence.
7. No `UNVERIFIED` claim appears as settled copy.

## 10. Negative tests

The audit harness and human review must prove that the system can fail.

Required negative cases are a missing locator, a changed denominator, an outdated scheme status, a model question labelled as a PYQ, a revised estimate used as final, and a causal claim drawn only from a timeline.

## Amendment 01: Page level verdict carrier

`FACT-CHECK-LEDGER-01.tsv` now carries `source_page_or_table`. A verdict for a book, survey, report or official PDF must name the exact page, table, annexure or section that settles the claim. A document level locator alone is insufficient.

`SKU-FACT-01` owns claim closure. Each chapter unit supplies its scoped load bearing claims before D2 and D3.
