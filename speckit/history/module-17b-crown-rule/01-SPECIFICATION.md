# Specification: Crown Rule 1858

Status: DRAFT FOR BOUNDED TEXTBOOK-AUTHORITY PRODUCTION

Canonical topic: `history-1858`

Charter: `G1-1858`

Evidence review: `AUD1-H1858-R1`

Primary-source verdict: `HOLD_PRIMARY_SOURCE`

## Learner question

In 1858 the Company stopped governing India. What actually changed in who decided things, and how much of the famous Proclamation was new machinery versus a promise?

## Why this question comes first

A learner can memorize "the Crown took over" and still miss the institutional point. The useful distinction is between three things:

1. The legal transfer of governing authority.
2. The London offices and accountability relationships created around that transfer.
3. The Proclamation's promises, which are not the same as implemented machinery.

The page must keep those three layers separate.

## Observable outcomes

| ID | Learner can | Observation |
|---|---|---|
| `G1-1858-O1` | Name the bodies replaced and the office and council created, with composition qualified | Completes a before-and-after structure and marks the Council figure as a textbook account |
| `G1-1858-O2` | Distinguish the Act from the Proclamation by instrument, issuer and function | Assigns statements to the correct instrument |
| `G1-1858-O3` | Classify Proclamation statements as assurance or mechanism | Gives a reason from a verified paraphrase that separates promise from implementation. Exact wording is not assessed at textbook authority with zero quotation. |
| `G1-1858-O4` | State what continued after 1858 | Names a documented continuity from an opened source |
| `G1-1858-O5` | Separate later labels from what the 1858 evidence says | Flags the imperial title as undated here and the 1861 reforms as later, without inventing a date for either |

## In scope

- The transfer described by the opened textbooks.
- The Secretary of State, Parliament, the Council of India in London, and the end of the old dual arrangement.
- Continuity of the Governor-General and the Viceroy designation as a Crown representation.
- The Act and the Proclamation as distinct instruments, with dates attributed to the textbook.
- Reported Proclamation assurances about princes, religion, law and service.
- Administrative continuity alongside the change in sovereign authority.

## Out of scope and held

- Exact section wording or legal operation of the 1858 Act.
- Section 41 financial concurrence.
- Exact Proclamation text or a complete list of exceptions.
- Council tenure, eligibility or vacancy rules.
- Rights clearance for the four textbooks.
- Claims that 1858 created self-government or enforceable individual rights.
- A claim that the Company was legally dissolved as a commercial corporation.
- The imperial title as an 1858 event.
- The 1861 Councils Act as 1858 content.
- A documentary Allahabad scene.
- Whole-book coverage.

## Evidence base

- 18 claim packets, with 17 promoted to `SOURCE_VERIFIED` at TEXTBOOK authority by `AUD1-H1858-R1`.
- `H1858-E15` remains `UNVERIFIED` because it is an inference.
- 10 opened pages across four textbooks.
- No primary Act, no primary Proclamation and no Section 41 text.
- All page rows remain `PARTIAL_TOPIC_SELECTION`.

## Representation

Required teaching forms:

1. A short narrative that follows one learner question.
2. A before-and-after institutional matrix in static SVG with an adjacent text twin.
3. A compact Act versus Proclamation comparison table in HTML.
4. A promise-reading table that separates assurance from mechanism.
5. A Quick Recap derived only from verified claims used on the page.

The institutional matrix may present five verified rows. The three rows required by the charter but not supported by committed claims (territories, European troops, Governor-General's Council composition) must appear only in a clearly labelled evidence-boundary table, not as verified matrix rows. This is a recorded deviation. It does not amend the charter and it keeps gate A3 open. The current draft is `work/topics/history-1858/content/draft-r4.html`; the canonical destination remains `history/book/src/17b-crown-rule-1858.html` and is not populated before technical acceptance.

## Acceptance boundary for this draft

This draft may be complete as teaching, but it is not publication-approved. It must carry the primary-source hold in the topic record, not as a visible workflow banner inside learner copy. Release requires the owner to obtain and open a provenance-bearing Act and Proclamation, and to clear rights.

## Non-negotiables

- Zero U+2014 and U+2013 characters.
- No client-side JavaScript.
- No exact quotation from the textbooks.
- Every factual passage carries a `data-claim` reference. Headings, table column labels, captions and explicit evidence-boundary meta statements are enumerated as non-claim text, not silently treated as facts.
- Every SVG has a valid `viewBox`, unique `title` and `desc` IDs, direct labels, and an adjacent `sr-only visual-twin`.
- Print CSS must preserve figures, tables, captions and source notes.
- The page must remain readable with JavaScript disabled.
