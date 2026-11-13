# Volume 4 Economy: Term, Glossary and Hindi System 01

**Canonical ledger:** `economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv`

**Owning SpecKit unit:** `SKU-TERM-01`

## 1. Purpose

The station packet promises concept and term treatment. Before this system, no carrier held an exact term, definition, false friend or Hindi equivalent. The glossary ledger now closes that gap.

A term row is an evidence record. It is not a dictionary entry copied from memory.

## 2. Term classes

| Class | Examples of record need |
|---|---|
| Concept | Definition, boundary, false friend and example |
| Institution | Legal or administrative identity and function |
| Statistic | Definition, unit, denominator and series link |
| Formula symbol | Exact symbol, quantity, unit and formula link |
| Abbreviation | Expansion, authority and first use rule |
| Hindi equivalent | Devanagari form, definition and proof state |
| False friend | Similar term, difference and examination consequence |

## 3. Required record

Every row carries one `term_id`, one station home and one or more subtopic IDs. It records:

- English term.
- Hindi Devanagari term and transliteration where a Hindi form is verified.
- Hindi term status and Devanagari proof status.
- Symbol or abbreviation where applicable.
- English definition.
- Hindi definition where the Hindi term is verified.
- False friend or confusion.
- Formula or number link.
- Example context.
- Source title, locator, page or table and opened date.
- Verification and auditor status.

One term with materially different meanings in two stations receives linked station specific rows. The false friend field states the difference.

## 4. Hindi rule

A Hindi term may be marked verified only from an official glossary, an official Hindi publication, a deposited canonical book or another opened source recorded in the row.

Transliteration is a search aid. It is not a substitute for Devanagari.

`hindi_term_status` uses:

- `VERIFIED`
- `CANDIDATE`
- `NOT_APPLICABLE`

`NOT_APPLICABLE` is reserved for symbols or proper names where translation would mislead. The notes must state the reason.

`devanagari_proof_status` must be `PASS` before a verified Hindi term enters served copy. Proof checks spelling, conjunct rendering, search text and print rendering.

## 5. Workflow

1. Extract candidate terms during D1 research.
2. Open the settling book, official glossary or official publication.
3. Record the English definition and source page.
4. Verify the Hindi form separately.
5. Record false friends and symbol links.
6. Link formula and number rows.
7. Proof Devanagari.
8. Auditor 2 samples the source and Hindi proof.

## 6. Acceptance tests

A term row may be `VERIFIED` only when:

1. Its station and subtopics resolve.
2. Its English definition and source page are present.
3. Its Hindi form is verified with Devanagari PASS, or its non applicable reason is recorded.
4. Its symbol agrees with the mathematics ledger.
5. Its number link resolves where a statistic is defined.
6. Duplicate term IDs are absent.

The strict book gate remains red while verified term rows equal zero. A chapter unit may close only when its load bearing terms have rows at the required state.
