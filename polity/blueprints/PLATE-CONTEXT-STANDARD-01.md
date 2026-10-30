# Plate context standard 01: a plate carries the story, not only the measurement

**Written 30 October 2026, after the publisher's note on the six pressures page.** The note, in its own words: *the image should have basic understanding of what these struggles were and important people in these struggles and its result as well; in the same way any other images or SVG we have, we want most of the info there; I like this image frankly, it just needs more contextual details.*

**That note is correct, and the numbers say why.** The six pressures plate carried **69 text nodes and 1,747 characters**. The two tables it was drawn from carry **four columns each**, and the plate reproduced **three of one and two of the other**. Twelve organisations, **39 named people**, twelve statements of what each organisation did: all of it in the chapter, none of it on the plate. A plate that shows less than the table it replaces is not a summary, it is a loss.

**This standard is now the rule for every plate in the book, old and new.** It applies to what is already built, not only to what comes next.

---

## 1. The five slots

Every entry on a plate carries five things. Which of them are mandatory depends on the kind of plate, and the table in section 3 sets that out.

| Slot | What it is | Example, from the page |
|---|---|---|
| **WHAT** | What this was, in one or two plain lines, in words a reader who has never heard of it can follow | "Regulation XII of 5 September 1805 taxed pilgrims at Puri, Gaya and Allahabad, two to ten rupees by the payer's means." |
| **WHO** | The people named in the record, named here. If the record names nobody, say so in those words, and never invent a name to fill the slot | "T K Madhavan, K P Kesava Menon, K Kelappan, and Periyar, who came from the Tamil country to join it." |
| **WHAT IT PRODUCED** | The result, in a clause that says what changed and when | "Three of the four roads in 1925, the diversionary roads in November 1925, all temple roads in Travancore in 1928, and the temples by the Proclamation of 12 November 1936." |
| **THE NUMBER** | The one figure that decides the entry, printed, not implied | "35 years", "12 years", "none" |
| **WHY IT MATTERS HERE** | The link to the chapter's own argument, or to 1950. One line. This is the slot most often missing and it is the one an examiner asks for | "Revenue, not religion. It is the first place where a statute is undone by the moral position another statute forced." |

**A row may not be complete on four slots and silent on WHO.** Where the record names people, dropping them is the single largest loss a plate makes, because names are what a candidate is asked to produce.

## 2. The rule that decides whether a plate may replace a table

**A plate may not carry fewer facts than the table it replaces, and no column may vanish without a line in the report saying where its facts went.**

The test is mechanical, and it is cheap: for each table the plate replaces, list its columns; for each column, say **drawn**, **moved into the footer**, or **not carried, and why**. A column that is simply absent is the defect this standard exists to stop.

**Built example.** The twelve organisation table has four columns. Version 1 of the plate printed two. Version 2 prints four. **The two columns recovered carry 39 named people.**

## 3. What each kind of plate carries

| Plate kind | Mandatory slots | Optional | Note |
|---|---|---|---|
| **Timeline or lag** | WHAT, WHO, RESULT, NUMBER | WHY | The lag stays the headline and the context sits on the same row |
| **Register or roster** | NAME, DATE, WHO, WHAT IT DID | WHY | This is the table the plate most often guts, and the one with the most names |
| **Flow or process** | WHAT EACH STEP DOES, WHO ACTS, WHAT COMES OUT | the number of days or the article | A step drawn as a box with a verb in it has not said who does it |
| **Count or seat plate** | THE NUMBER, WHAT IT COUNTS, THE ARITHMETIC LINE | the human comparison | A seat grid with no arithmetic sentence is a picture of a number, not a count |
| **Room or structure** | WHAT EACH PART IS, WHAT IT DOES, ONE EXAMPLE | the article number | The user's earlier instruction stands: every person is introduced before acting |
| **Map or place plate** | THE NAMED PLACE, WHAT HAPPENED THERE, THE YEAR | who | Named places are shown, not only named |

## 4. How to fit it without shrinking the type

**The type floor does not move to make room. The plate grows.** Both measured on the six pressures page:

| | Version 1 | Version 2 |
|---|---:|---:|
| Text nodes | 69 | **181** |
| Characters of text | 1,747 | **7,837** |
| Fields per pressure row | 5 | **8** |
| Fields per organisation | 2 | **4** |
| Canvas height | 1,754 | **2,257** |
| Smallest type | unchanged | **unchanged** |

**Four ways to pay for the words, in the order to try them:**
1. **The row grows in height.** A row that carried three short items in 150 units has room for six in 210, and the page gets taller. A tall page is not a defect; a page that needs a magnifying glass is.
2. **The page takes a second column** where entries are short. The twelve organisations sit in two columns of six, which costs nothing and reads faster.
3. **The plate becomes two plates**, split by what they answer, with the second one carrying the roster. One complete visible deliverable per plate is a rule about *completeness*, not about *one page*.
4. **Prose above the plate shrinks**, because the facts now sit in the plate. This is the only way the change reduces reading time, and it is the way the publisher asked for: facts in the drawing, prose cut.

**Never:** a smaller font, a narrower margin, an abbreviation the reader has to decode, or a footnote key that sends the eye to the bottom for a fact that belongs on the row.

## 5. The checker

**`tools/check_plate_context.py`, written in R3, proven on a deliberately thin plate, and run on every build.**
1. It reads the plate's own entry data, which every figkit layout already receives, and for each entry it asserts the mandatory slots for that plate kind are non empty.
2. For a plate that does not go through figkit, it reads the built page, finds `data-slots` on the figure element if present, and checks the declared count against the entries. **A plate that cannot declare its entries fails**, and that is the point: a hand drawn plate with no data is a plate nobody can check.
3. It reports, per plate: entries, slots filled, names carried, and the count of names in the source table that the plate does not carry. **The last number is a warning, not a failure**, because some names belong in prose. But a plate carrying zero of fourteen names is a finding, not a choice.

## 6. What this standard does not license

- **It does not license new facts.** Every word on the six pressures page is in the chapter already. A plate may not become the first place a fact appears, because a plate's facts must be traceable to a block.
- **It does not license repetition of prose.** If a sentence is already above the plate, the plate may hold the fact and the prose keeps the argument. What it may not do is restate the plate.
- **It does not slow down a sketch.** The 45 second rule governs hand drawn sketches, not data plates. A sketch stays a sketch.
- **It does not license a longer reading time for the book as a whole.** The words move from prose to plate, and prose shrinks by at least as much.
- **It does not overrule the 11 rendered px floor, the 980 canvas, the fact ledger or the no dash rule.**

## 7. Where it binds

| Where | What changes |
|---|---|
| Every plate built from now on | the five slots, per section 3 |
| Every plate already built | audited against section 2, and a thin plate is filed as a finding with the columns it dropped |
| `R3-checkers.md` | `check_plate_context.py` is added to the round, proven on a thin plate |
| `R8-backfill.md` | the backfill may carry names into existing plates, which is the cheapest fix in the book |
| The whole book measurement | the scorecard gains a column: **facts carried against facts in the tables the plate replaced** |
| `28-handwritten-rule.md` | the model page diagrams carry WHAT and WHO where a person acts, and the marks do not change |

## 8. The demonstration, and where to find it

- **`polity/audit/prototypes/build_page_lag2.py`** builds **`page-lag-2.svg`**, the six pressures with all five slots, keeping the lag as the headline.
- **The comparison is the argument:** 69 text nodes to 181, 1,747 characters to 7,837, 39 named people carried, height 1,754 to 2,257, **and not one pixel of type smaller**.
- **The build is not the book.** The plate reaches a served page only through `tools/figures_all.py` with a figure slug and an allowance line, which is R3 and R8 work. This file is the specification and the proof that it fits.
