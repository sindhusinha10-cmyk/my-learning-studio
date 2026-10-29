# Room plates and hub plates: the drawing that teaches the room instead of the story

**Written.** 29 October 2026, on `arena/edcf8c4f-mp`.
**Why.** The direction from the publisher, in his words: the pictures are telling the story and not carrying the information, and what an examination needs is the courtroom, the committee room, the assembly, the hub where an authority meets an instrument. This file is the standard for that, the measured failure it replaces, and one plate specified to the label.

---

## 1. What is wrong now, measured, not asserted

| Measure | Result |
|---|---|
| `<figure>` elements in the built book | 304 |
| of those, drawn as SVG | 263 |
| of those, a **generated picture** | **41** |
| chapters carrying a generated picture | **3**, all of them chapter 01 |
| median number of text labels in an SVG plate | 19 |
| SVG plates with fewer than 8 labels | 1 |
| SVG plates with no numeral at all | 9 |

So the SVG plates are already information rich and the complaint is not about them. **The complaint is about the 41 pictures**, and it is correct on every one of them. I looked at the largest: the trial of Nandakumar, 1775, which is a fine piece of drawing in which a grotesque judge, a turbaned defendant, two lawyers and a gallery appear, and from which **a candidate can learn nothing**. It does not say which court it was, what the charge was, what the plea was, who the judges were, what the verdict was, what statute created the court, what statute answered the verdict, or what the case did to the Constitution of 1950. Every one of those is examinable and every one of them is in the text of the same station.

A picture that repeats the mood of the paragraph beside it costs a page and returns nothing. **A drawing of the room, with the doors, the bench, the bar table and the two statutes on the walls, returns the case.**

## 2. The two drawing types this replaces them with

### 2.1 The Room plate

For any proceeding: a trial, a committee, a deputation, a conference, an assembly sitting, a floor test.

**Grammar.** Four zones on one landscape plate, left to right, and the reader's eye walks the procedure:

1. **The room**, drawn in plan or three-quarter, with the furniture labelled by its function and not by its ornament: the bench, the bar table, the witness box, the dock, the gallery, the door the order came through. Between four and seven labels.
2. **The actors**, one small card each, name, office, and the one thing that office could do in that room. Never a portrait. Five to nine cards.
3. **The question**, one box in the middle, in the words the law uses: the charge, the reference, the resolution, the motion.
4. **The output and the consequence**, one column at the right: what the room decided, then the instrument or judgment that answered it, then the article or Act that carries it into 1950.

**Label budget.** Between 24 and 40 real SVG text labels, at least 6 numerals, at least 4 dates, at least 3 article or Act identifiers. Text as SVG text, never baked into a picture.

**The 45 second strip.** Beside every Room plate, the hand strip the standing brief already requires: four boxes, the room, the question, the answer, the statute that followed. Drawable with a pen.

### 2.2 The Hub plate

For any authority or body whose examinable content is "who appoints it, from what, how long, and what it can do".

**Grammar.** A centre node for the body, four spokes, each spoke a fact class, each spoke carrying its numerals:

- **in** · composition and appointment, with the article and the numbers;
- **clock** · tenure, retirement, removal, with the article and the years;
- **out** · the powers, each with the article and the limit on it;
- **after** · what a court or an amendment did to it, with the case and the year.

**Label budget.** 18 to 30 labels, 8 or more numerals, every article number present.

## 3. The standing rules that do not change

1. **No word, no number and no name inside a generated picture.** It may stay as atmosphere beside a Room or Hub plate, three per chapter at the most, captioned as a reconstruction and never offered as evidence.
2. **Every fact on the plate is also in the prose beside it.** The plate is a second route to the same fact, not the only route.
3. **Struck-through old value, new value beside**, wherever a value has changed.
4. **No empty Madhya Pradesh slot.** Where a chapter has a State station, the plate carries the State's own number.
5. **No third party attribution on a plate**, and no coaching logo anywhere.

## 4. The 41 pictures, disposed of

Twelve of them are pictures of a **room where a decision was taken**, and those are the ones where the information is being wasted. They are to be rebuilt as Room or Hub plates on the same station, and the picture may stay beside the plate.

| Picture | Station subject | Rebuild as |
|---|---|---|
| `01-p13-nandakumar` | trial of Nandakumar, 1775 | **Room plate**, specified in section 5 below |
| `01-i11-cossijurah`, `01-p02-cossijurah` | the Cossijurah standoff, 1779 | Room plate: two authorities in one district, the writ and the troops, and the 1781 Act that drew the line |
| `01-p19-select-committee` | Burgoyne's Select Committee, 1772 | Room plate: the committee, the evidence, the report, and what the 1773 Act took from it |
| `01-p11-hoare-committee` | Joint Select Committee, 1933 | Room plate: 1933 in, the 1935 Act out, and the three lists on the table |
| `01-p30-1935-bill` | the Government of India Bill | Room plate: both Houses, the committee stage, the passage, the date |
| `01-p23-house-of-lords` | Fox's India Bill, December 1783 | Room plate: the Lords, the defeat, the dissolution, the 1784 Act |
| `01-p03-assembly-first-sitting` | 9 December 1946 | Room plate: 207 present of 389, the chair, the objectives motion, and the 299 that remained |
| `01-p07-assembly-adoption` | 26 November 1949 | Room plate: the adoption, the 284 who signed, and the articles that came into force on 26 January 1950 |
| `01-p08-simla-deputation`, `01-i10-simla-deputation` | 1906 | Room plate: one table, the deputation's demands in a list, the Viceroy's answer, and the 1909 Act |
| `01-p25-poona-pact`, `01-i7-poona-pact`, `01-p21-communal-award-talks` | 1932 | Room plate: the Award's 71 with a separate electorate, the Pact's 148 with a joint electorate, and the seats arithmetic on one plate |
| `01-p09-simon-commission`, `01-i6-simon-boycott` | 1927 to 1929 | Hub plate: seven members, zero Indians, the report's three findings, the 1935 Act |
| `01-p15-cripps`, `01-p24-cabinet-mission` | 1942 and 1946 | Room plate each: the offer, the clause each party refused, and the instrument it produced or failed to produce |

The other twenty-nine are scenes of a battle, a rising, a movement, a famine, a crowd or a person, and the argument for a picture there is legitimate: they are atmosphere, they are captioned as reconstruction, and no fact depends on them. **They stay, capped at three per chapter page, and the cap is the enforcement.** Chapter 01's third page currently carries **29 pictures in 31 stations**, which is why that page reads as an illustrated history rather than a constitutional chapter.

## 5. One plate, specified to the label

`01c-crown-and-transfer.html`, the station that carries the trial of Nandakumar, replacing the picture at `01-p13-nandakumar`. This is the script the implementor draws from.

**Plate name.** `The court the statute built: Calcutta, 1774 to 1781`.

**Zone 1, the room, left third.** A plan of the Supreme Court room at Calcutta. Labels, and these only: `THE BENCH`, `BAR TABLE`, `THE DOCK`, `THE GALLERY`, `THE REGISTRAR`, `WITNESS BOX`. Under the plan, one line: `A court created by an Act of Parliament, sitting in a town governed by a Council created by the same Act.`

**Zone 2, the actors, top centre.** Six cards, each with a name, an office and that office's power in this room:

- `ELIJAH IMPEY · Chief Justice · appointed under the letters patent of 26 March 1774`
- `JOHN HYDE · puisne judge` and `ROBERT CHAMBERS · puisne judge`, one card each or one card reading `three puisne judges` with both names
- `MAHARAJA NANDAKUMAR · the accused · a charge of forgery of a bond`
- `WARREN HASTINGS · Governor-General · not a party, and the reason the case was political`
- `THE COUNCIL AT FORT WILLIAM · claimed its own privilege over its servants`

**Zone 3, the question, centre.** One box, two lines: `Did a court created by Parliament in 1773 have jurisdiction over the servants and the revenue of a Company that Parliament had also made a sovereign?`

**Zone 4, the output and the consequence, right third.** A column of four dated blocks:

1. `1775 · NANDAKUMAR IS CONVICTED AND HANGED` (the day in August 1775 is to verify)
2. `1779 · COSSIJURAH · the Court's writ is answered with troops`
3. `1781 · THE ACT OF SETTLEMENT · revenue matters removed from the Court, the Governor-General and Council protected, and appeals to the King in Council`
4. `1950 · ARTICLES 214 TO 237 · the same question is settled by a single hierarchy of courts and by Article 246's lists`

**Footer strip, bottom.** Four boxes, hand drawable: `THE STATUTE`, `THE COURT`, `THE COLLISION`, `THE AMENDMENT THAT ANSWERED IT`.

**Numerals on the plate, minimum.** 1773, 1774, 1775, 1779, 1781, 1950, and the article numbers 214, 246. Nine labels carry a date or a number.

**What it teaches that the picture does not.** The Regulating Act of 1773 created both the government and the court in the same session of Parliament, gave each a power, and gave neither a rule for the other. Everything after it, the Amending Act of 1781, the Charter Acts, and the High Courts under Article 214, is a repair of one sentence: **a statute that builds two authorities in one territory must say which one wins.** That is a sentence a candidate can write in an answer, and it is a sentence the picture cannot say.

## 6. The plates that are missing altogether, and they are the same kind

Four audits have found **14 stations whose planned plate was never drawn**: three in chapter 11, six in chapter 14, three in chapter 10, two in chapter 18. Every one of them is a Room or Hub plate by subject: the two clocks of the two Houses, the four levers through the Governor's desk, the five doors into the State List, the floor test at Bhopal, the committee room of the Madhya Pradesh Assembly. They are named in the audits by station id, and they are to be drawn to this standard, not to a story standard.

## 7. This is his decision, so it is written as one

The publisher's direction of 29 October 2026 is recorded here as a standing instruction and it governs every plate drawn from now on:

> The picture must show the courtroom, the committee room, the assembly, or the hub where an authority meets its instrument, and it must carry the articles, the dates and the numbers that the examination asks for. A picture that only carries the mood is not a plate.

If that reading of the instruction is wrong, the correction costs one line, and this file is the place it goes.
