# The page system: panels instead of paragraphs

The editor's instruction of 26 October 2026: cut the text, keep every fact, put the
facts into diagrams, flowcharts and infographics, partition the page so that no space
is wasted, and write the sentences so that a candidate could reproduce them in the hall
with the technical term first and the plain meaning in brackets.

This file is the specification. The worked example is
`polity/audit/prototypes/page-revenue-1772.svg`, built from the real section 2.2 of the
chapter, with its accounting in section 7.

It sits under `polity/prompts/ch01-writing-standard.md`. That file governs the sentence;
this one governs the page.

---

## 1. Why panels, in one paragraph

The chapter is 88,524 words and a candidate can carry about a tenth of that into a hall.
A paragraph hides its facts inside grammar: to find the four revenue streams a reader
must read forty words of introduction, then a table, then two paragraphs that explain a
distinction the table already made. A panel has no grammar to hide behind. The fact sits
in a box with its number and its date, and the eye finds it in one pass. The saving is
not from deleting facts; it is from removing the sentences that only introduce facts.

## 2. The frame

A page is one portrait frame, 1240 by 1754, which is A4 at 150 dots to the inch.

- Margin 36 on all sides.
- Twelve columns of 88, gutter 10. A panel spans 3, 4, 6 or 12 columns. Nothing spans
  a fraction of a column.
- Every panel has a header strip of 26, a body, and a hairline rule. No panel is empty
  and no panel is half empty: a panel that would run to less than 45 per cent fill is
  merged with its neighbour instead.
- The page is read in a Z: header, then the two panels of the first band, then the
  second band, and so on. The exam box is always the last band, bottom right.

## 3. The eight panel types

Eight types cover everything in this chapter. The implementor picks one and does not
invent a ninth. They are the equivalent of the SmartArt gallery, but drawn to a fixed
grammar so that two pages never disagree about what a box means.

| Type | What it does | Use for |
|---|---|---|
| **Flow** | boxes joined by arrows, left to right | a sequence of statutes, cause to consequence |
| **Fork** | one box splitting into two, with the split labelled | diwani against nizamat, transferred against reserved |
| **Matrix** | rows against criteria, every cell filled | four streams, six pillars, province against centre |
| **Ladder** | rungs read upwards, each rung a power gained | talk, ask, vote, control, money |
| **Ruler** | a line with dated ticks | a movement, a year, a trial |
| **Ledger** | two columns, demand against answer | 1885 to 1947, grievance against statute |
| **Section** | a cut through a structure, layer by layer | the courts, the revenue chain, the cabinet |
| **Tile** | four to six big numbers with a label each | the figures a question turns on |

A panel may combine two types and never three. A fork with a ruler under it is one
panel. A fork, a ladder and a matrix in one frame is three panels and belongs on a
different page.

## 4. The text budget

This is the mechanism that cuts the words without losing a fact.

| Slot | Limit | Rule |
|---|---|---|
| panel title | 6 words | says what is inside; never a riddle, never a question |
| box label | 5 words | a noun phrase, not a clause |
| cell | 12 words | one fact, one number, one name; no semicolon |
| arrow label | 3 words | a verb or a date |
| gutter note | 15 words | the observation that used to be an epigram |
| sentence rail | 20 words, two per page | the only full sentences on the page |
| exam box | 120 words total | the answer as it is written, with marks |

If a fact will not fit in a cell of 12 words, it is two facts and takes two cells. That
is the whole discipline: the panel forces the writer to separate the facts that a
paragraph was holding together.

## 5. The jargon rule

The editor writes for a candidate who must use the technical term in the answer. So
every technical term appears twice on the page: once in the panel where it does its
work, and once in the jargon strip at the bottom left, in this exact form:

```
diwani (the office that collects revenue and decides civil suits)
nizamat (criminal justice, the police and the army: the duty to keep order)
```

Rules: the term in the panel is bold, the gloss is in brackets and lower case, the gloss
is never longer than twelve words, and a term is glossed once on the page where it first
appears and not again. A gloss inside a running sentence is allowed only as the sentence
rail, and then it must be the same gloss, word for word.

The purpose is an answer that reads as: *"The Company took the diwani (the office that
collects revenue and decides civil suits) and left the nizamat (criminal justice, the
police and the army) with the Nawab, so it took the purse and left the duty."* Term,
bracket, consequence. That sentence is worth four marks and the page must make it
constructible.

## 6. Where generated images are allowed

A generated image is a reconstruction, never evidence. Three rules, and they bind every
plate on the page:

1. **No text from the image model, all text from SVG.** The generator cannot spell
   Kheda, and a misspelt name on a printed page is a factual defect. On 26 October 2026
   the editor ruled that text and numbers may be drawn over a generated image, so the
   rule is now exact: the model draws the picture and nothing else, and every letter,
   number, arrow and bracket is SVG laid on top. That keeps the labels editable,
   searchable, spell-checked and translatable, and it lets a generated image act as the
   underlay of a data panel. What remains forbidden is a generated image whose own pixels
   contain words.
2. **Only for the scene panels**: a person, a room, a crowd, an object. Never for a
   number, a statute, a sequence or a comparison, which are drawn.
3. **Three to six words of label** on top, plus name, office, date and clause. The image
   carries the atmosphere; the labels carry the fact.

A page therefore mixes two registers: drawn panels for the argument, and one
photographic reconstruction where a person or a room has to be seen. Section 2.2 needs
none; the plate for 1774 will need one.

## 7. The accounting for one page, measured

The block replaced: the heading, the opening sentence, the four-row table, the diwani
and nizamat paragraph, the famine paragraph and the salt micro-story of section 2.2 of
`01b-company-rule.html`. Counted with the tags stripped, the block is **478 words**.

The page that replaces it carries **24 facts** and **780 words**, in four measured parts:

| Part of the page | Words | Labels | What it is |
|---|---|---|---|
| Header and the four streams | 205 | 32 | diagram |
| The fork, and the price of 1770 | 192 | 46 | diagram |
| Terms, and the sentence rail | 104 | 16 | apparatus |
| Exam box, traps, closing band | 279 | 44 | apparatus |
| **Total** | **780** | **138** | |

Read that honestly, because the editor asked for less text and this page is longer.

- **The diagram is lighter than the prose it replaces.** Header, four streams, fork,
  price, salt and figures come to **397 words for the same 24 facts**, against 478 words
  of prose. The saving is 17 per cent, and it is a saving in sentences: the old block
  held four sentences over 60 words, the new page holds none.
- **The apparatus is new writing and it is not compression.** 383 words of glossary,
  skeleton, traps and closing did not exist before. They are the part that earns marks,
  and on a two-page section they are paid for once, on the first page.

So the rule is not "fewer words". It is: **no paragraph survives on a diagram page, and
the apparatus is written once per section.** A section of three plates carries one
glossary, one skeleton and one trap list, at 383 words against roughly 1,400 words of
prose removed.

## 7.1 The Devanagari rule

The Hindi term for a concept cannot go into a drawn plate on this machine: the exporter
has DejaVu only, and Devanagari renders as empty boxes. The Hindi stays in the HTML text
of the page, in the bracket beside the English term, where it already is. A plate that
prints boxes is worse than a plate with no Hindi at all.

## 8. What the page must pass

1. No panel is under 45 per cent fill, and none is over 100.
2. Every cell is 12 words or fewer and holds one fact.
3. Every panel has a title of six words or fewer that says what is inside.
4. Every technical term used in a panel appears in the jargon strip, and no term is
   glossed twice.
5. Every fact in the replaced block appears somewhere on the page. The fact list is
   written first, from the old text, and ticked off one by one.
6. The exam box asks one question, shows the marks, and its answer is writable in the
   time the marks allow: 10 marks is 200 words and one diagram.
7. No generated image carries text, and no drawn panel carries a sentence longer than
   the rail allows.
8. The page reads in a Z without a caption. A caption adds a source line and nothing
   else.

## 9. The second worked page, and the first realistic one

`polity/audit/prototypes/page-1919.svg` is the same grammar on a full exam station, 3.10,
the Act of 1919. It matters because the revenue page is easy: 478 words, four streams, one
fork. Anybody can panel that. The 1919 page is what the conversion phase will actually ask
for, and it carries ten panels:

| Panel | Type | Content |
|---|---|---|
| What was asked, what was given | ledger | the five demands of 1916 against the five answers of 1919 |
| Dyarchy: the province split | fork | reserved against transferred, with the purse named on the reserved side |
| 205 seats, drawn to scale | ruler | Assembly 145 and Council 60 as bars, with the composition under them |
| Six pillars, 1909 to 1919 | matrix | pillar, baseline, what the Act did, and a status word |
| Terms to use | glossary | six terms, each glossed in twelve words or fewer |
| Write this: ten marks | answer box | the skeleton with marks and words |
| Five traps | trap list | wrong against right |
| The note card, six bullets | handwritten card | the BY HAND layer, on the same page |
| The answer in one line | closing band | the sentence to carry, and the payoff |

The measurements: **848 words on the page against 2,614 words in the old station**, and
every figure carried, including the ones the old prose buried: 47 and 50 subjects, the
composition of both houses, 43 officials among 68 nominated, 17,000 voters, 65 and 70 per
cent elected in 1920.

Three things the page proves that the spec only asserted:

1. **A ledger beats a paragraph for a demand and an answer.** The old station states the
   Lucknow demands as a bulleted list in one section and the answers in another, 300 words
   apart. On the page they are five rows, arrow between.
2. **A ruler shows what a table cannot.** 68 nominated against 137 elected, drawn, is the
   whole failure of 1919 in one look, and no sentence in the station says it that fast.
3. **The handwritten layer belongs on the page, not in an appendix.** The note card sits
   under the answer box, so a candidate sees the same facts twice in the two forms he will
   use them.

The page is a mock, not a scan: text over a generated image is allowed, and the note card
here is drawn type, not handwriting. What it fixes is the layout and the fact coverage.
