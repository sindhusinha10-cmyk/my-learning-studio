# Chapter 1 — the image plan, second pass

Written after the reader's verdict: the Stage A / Stage B / Stage C blocks were unreadable.
Three complaints, and each one is answered by a different part of this plan.

| The complaint | What was wrong | Where it is answered |
|---|---|---|
| "the heading itself is very small" | `.stage` was 10.5 px of grey letterspaced capitals, smaller than body text | §1 of this plan: the stage is now a 17 px heading with a filled letter badge, in A / B / C colours |
| "no proper categories, sub categories, just long long paragraphs" | Stage A was one 90 word paragraph containing three failures and one absence | §2: every Stage A becomes a `ul.defects` of labelled cards; every Stage C becomes `ul.results` |
| "no proper shape and smartart representation" | the only shape in the section was a table | §3: one master plate that draws the frame as three chevrons, one worked example, and one plate per Act where an Act deserves its own |

## 1. The visual grammar of the chapter

Six kinds, in a fixed order of authority. A drawing carries relations; a picture carries an event;
neither carries a fact the caption does not repeat.

| Layer | Kind | Size on the page | How many the chapter should have |
|---|---|---|---|
| Frame | process plate, three chevrons | full width | 1 (`ch01-ipo`) |
| Act | dossier card, in the page: band, stage heading, defects, pillar table, results | full width, repeated | 15 |
| Part | timeline or cascade, five instruments on one axis | full width | 4 |
| Argument | storyboard, six panels | full width | 1 (`ch01-story-survival`) |
| Comparison | matrix, heat map, ledger | full width | 6 |
| Scene | generated picture, no text inside | full width | 15 |

## 2. The act dossier, as it now reads

    Act 4 of 15 · 1784 → 1786                        [ band: the fact, and what replaced it ]
    ─────────────────────────────────────────────────────────────────────────────────────
    [A] INPUT      what had failed
    ┌ 1 ────────────────────────────────────────────────────────────────────────────────┐
    │ DEFECT 1 · ONE BODY, TWO OFFICES                                                   │
    │ The Company was a commercial corporation and a territorial sovereign, and each      │
    │ function corrupted the other.                                                       │
    └────────────────────────────────────────────────────────────────────────────────────┘
    ┌ 2 ─────────────────────────────────────────────────────────────────────────────────┐
    ...
    [B] PROCESSING the six pillars after the Act        [ the pillar table, unchanged ]
    [C] OUTPUT     what followed, and what it cost      [ results, numbered cards ]

Rules: three to four cards in Stage A, two to four in Stage C, never a card longer than 45 words,
the label in small caps and the claim in bold, the sentence that follows in roman. Authored by
hand, because the categories are the argument and cannot be split by a rule.

## 3. Where the chapter has a section and no drawing

Nine sections of this chapter carry 1,000 words or more and no visual at all. In priority order:

| Section | Words | Drawing it needs | Key it would be built as | Status |
|---|---:|---|---|---|
| 1.3 Amending Act 1781 | 964 | the Court and the Governor-General before and after the Act | — | merged into the 1773 and 1781 rooms and the two courtroom plates |
| 1.4 Pitt's India Act 1784 | 1,691 | the double government split into Board and Directors, with the patronage line drawn | `ch01-room1784` | built (earlier turn) |
| 1.8 Charter Act 1833 | 1,256 | the Act as five firsts, each with the clause that makes it first | `ch01-room1833` | built |
| 1.11 Councils Act 1861 | 933 | the portfolio system: how an executive council becomes a cabinet in everything but name | `ch01-room1861` | built |
| 1.21 The examination | 1,773 | the four ways the examiner disguises an Act | `ch01-examtrap` | built |
| 1.9b the map, second half | 584 | already carried by 1.31 | — | covered |
| 1.24 to 1.29 (CA, lexicon, recall, exam hall, memory hall) | 7,409 | these are practice pages; a drawing in each would be decoration | — | no drawing by rule |

## 4. Pictures

Eleven scenes exist. The chapter has events that are still unseen, and four of them matter:

| Proposal | Event | Scene prompt, no text inside the picture | Where |
|---|---|---|---|
| `01-i12` | The Ilbert Bill agitation, 1883 | A Calcutta town hall at night, a crowded meeting, one speaker at a lectern, handbills, gaslight, no legible writing | 1.12b |
| `01-i13` | The Rowlatt satyagraha, April 1919 | A North Indian city street at a hartal: shutters down, a tram standing still, a small group walking with hands raised, no legible slogans | 1.14 |
| `01-i14` | The Simla Conference, June 1945 | A hill station verandah in late afternoon, a long table, twenty one chairs, several empty, aides standing back, no text | 1.18 |
| `01-i15` | The Cabinet Mission, March 1946 | A crowded Delhi press room, three British ministers at a table, flash bulbs, a map on an easel, no text | 1.18 |

A picture is generated only where a reader has to see an event. Where the point is a relation, the
drawing is an SVG, because a generated image cannot count, cannot rank and cannot be audited.

## 5. Order of work

1. `ch01-ipo` — done, placed at 1.1.
2. Stage headings and the defect and result components — done, 42 headings converted.
3. Stage A and Stage C restructured by hand, three Acts done (1773, 1781, 1784), eleven to go.
4. The four quiet sections given their plates: 1781, 1784, 1833, 1861, and the examiner's matrix.
5. The four new scenes, if the reader wants photographs as well as drawings.
6. The same grammar written into `polity/work/00-VISUAL-GSD.md` so chapters 2 to 27 inherit it.

## 6. What was built, 26 October 2026

Thirty new drawings for chapter 1, all placed and all registered, plus the frame plate.

| Group | Count | Keys |
|---|---:|---|
| Rooms, one per instrument | 14 | 1773, 1793, 1813, 1833, 1853, 1858, 1861, 1892, 1909, 1919, 1927, 1935, 1945, 1947 |
| Courtrooms, both parties | 6 | Nandakumar 1775, Cossijurah 1779, Hastings 1788, Tilak 1908, Bhagat Singh 1930, INA 1945 |
| Argument plates | 10 | charter to diwani, patronage, the money of 1765, the dual government, the famine, the tea clause, the seats chart, the examiner's matrix, 1917 to 1935, the proclamation of 1858 |
| Frame | 1 | `ch01-ipo` |

Every room carries the same four things, which is what the reader asked for: who sat there with
post, what each wanted, what each would not give, and what the room produced. Every bench carries
both parties, the question at the bar, the holding and the consequence. Neither invents a quotation
or a number; each caption states the fact and its section.

The palette is matte: slate blue, burnt sienna, bottle green, oxblood, old gold and taupe, on a warm
paper, with plate titles in a serif. Bright primaries are gone from both the drawings and the page.

Still open, in order: the eleven remaining Stage A and Stage C blocks of chapter 1; the same
treatment for chapters 2 to 27; and four generated scenes if photographs are wanted as well as
drawings.
