# Seeing the numbers · a plan for visual notes

> Superseded as the working plan by `00-VISUAL-GSD.md`, which keeps the grammar set out here and
> adds the chapter by chapter register. This document stays as the record of how the grammar was
> argued and what it was meant to fix.

Written after the observation that chapters 1A and 1B are full of seat arithmetic in prose and
tables, and that a reader who wants to know who could outvote whom has to rebuild the room in his
head. The same is true, in different forms, of every chapter in the course.

The plan has four parts: a single data file that holds every composition, a small grammar of
figures that draws from it, a rule that no number appears in prose that is not in the data file,
and a schedule that says which figure goes where and in what order.

---

## 1. What is wrong now, measured

| Symptom | Where it shows |
|---|---|
| Seat counts live in prose, in tables and in figures separately | 1B holds **419 table rows** and **16 figures** for nine instruments; the 1919 chamber appears as a table at one point and as a figure nowhere |
| The reader cannot see the room | 145 seats, 375 seats, 260 seats, 1,585 seats: each is a number, never a shape |
| A demand and the Act's answer are never put side by side | the Lucknow Pact of 1916 sits in a list of five demands; the 1919 seats that answered it sit 40 lines later in a different table |
| Composition figures are only used twice in the whole course | `seats`-like grids exist nowhere; the 207-dot room in 3A is the only one |
| Colour carries no consistent meaning | five tones are reused for unrelated categories across chapters |

The last point matters more than it looks. If indigo means "elected" in one figure and "princely
state" in the next, the reader has to relearn the legend every time.

## 2. The data file: one record per body, with its source

`tools/seat_data.py` holds one dict per legislative body of every instrument, and every record
carries its **source**. Nothing can be drawn that is not recorded, and nothing can be recorded
without a citation, which means the visual programme also closes the validation problem from the
last audit.

```python
BODIES = {
  'central-1909': dict(
      name='Imperial Legislative Council, 1909',
      act='Indian Councils Act, 1909',
      total=60, rows=1, cols=40,
      groups=[('nominated, official', 28, 'official'),
              ('nominated, non-official', 5, 'official'),
              ('elected, general', 27, 'general')],
      note='5 Muslim seats inside the 27, elected on a separate Muslim franchise',
      source='1B §1909, table "Sixty seats, three readings"; Morley-Minto regulations'),
  'assembly-1919': ..., 'council-1919': ...,
  'assembly-1935': ..., 'council-1935': ...,
  'provinces-1935': ..., 'assembly-1946': ..., 'assembly-1950': ...,
  'lok-sabha': ..., 'rajya-sabha': ..., 'sc': ..., 'mp-assembly': ...,
}
```

**Categories are a closed list**, so that a colour always means the same thing:

| Category | Colour | Meaning |
|---|---|---|
| `official` | crimson | holds office, answers to the executive |
| `nominated` | slate | appointed, not elected |
| `general` | indigo | elected on a general roll |
| `reserved` | green | elected on a communal or reserved seat |
| `special` | gold | landholders, chambers of commerce, universities |
| `absent` | outline only | seats created but never filled |

`absent` is the most useful of the six. It is the idiom for the 125 princely seats of 1935, for the
93 seats of 1946, and for the 42 seats of the Lok Sabha that no one contested in 1952. A seat
drawn as an empty outline says in one mark what a paragraph can only assert.

## 3. The grammar: five figures, each answering one question

| Layout | The question it answers | Where it is used |
|---|---|---|
| **seats** (built) | who was in the room, and could the government be outvoted? | every Act 1861 to 1935, the Assembly of 1946, both Houses today, the state assemblies |
| **demand** (built) | what did a group ask for, and what did the statute do? | the Lucknow Pact, the Poona Pact, the Nehru Report, the Cabinet Mission, the language settlement, the CAA debates, the 42nd Amendment |
| **funnel** | who could vote in this election? | franchise in 1909, 1919, 1935, 1946, 1952, and today |
| **shift** | how did the same chamber change between two Acts? | 1909 against 1919, 1919 against 1935, 1935 against 1950 |
| **chain** | which body was carved out of which? | 1858 to 1947, and the Constituent Assembly's own genealogy |

Two of the five are written and rendered. `seats` and `demand` are the workhorses and they cover
about three quarters of the need.

**Rules for legibility**, to be enforced in `figkit`, because a picture that needs a video to
explain it has failed:

1. **One question per figure**, stated in its title as a question or a claim, never as a label.
2. **Five categories at most.** Six is a table, not a picture.
3. **Counts in the legend, always.** A reader should never have to count squares.
4. **Colour never carries the only signal.** Every category also has a text label and a count, so
   the figure survives being printed in grey and being read by a colour blind reader.
5. **The caption states the answer**, not the subject: "the government's 41 seats could not be
   outvoted", not "the chamber of 1919".
6. **Nothing below 11px**, no more than 22 text nodes outside a plate, and a note inside the frame
   saying what the reader is looking at. These are the rules `figcheck` already enforces.
7. **A figure sits within two screens of the paragraph that needs it.** The failure in 1B is not
   the absence of a figure but the distance between the demand list and the seat table.

## 4. What gets drawn, chapter by chapter

Ordered by how much the chapter is currently carried by prose numbers.

| Chapter | Figures to add | The question each answers |
|---|---|---|
| **1A Company rule** | 1 seat board, 1 demand plate | who sat in the Governor-General's council after 1773, 1784 and 1833; what the Charter Act petitioners asked and what they got |
| **1B Crown rule** | 3 built already (1909 not yet), then 2 more | the 1909 council of 60; the 1919 Assembly and Council side by side; 1935's 375, 260 and 1,585; a franchise funnel from 1909 to 1937 |
| **2 Making** | 2 | the 389 seats before and after Partition (extend the existing plate); the committee tree of twenty two |
| **3A Assembly** | 2 | the room of 1946 with its 93 empty princely seats; the provincial quota against the seats actually filled |
| **8 rights** | 3 | which right binds whom (the existing matrix), the writ funnel, the Article 19 restriction grid |
| **13 Union legislature** | 3 | the Lok Sabha's 543 with 84 and 47 reserved; the Rajya Sabha's 245 with 233 elected and 12 nominated; the money bill route |
| **15 State legislature** | 2 | the Vidhan Sabha of 230 in MP with its 35 and 47; the council question, six states |
| **16 Supreme Court** | 2 | the court of 34 with the collegium's five; the appellate routes |
| **19 Centre and state** | 2 | the three lists at 100, 61 and 52 items; the money flow to the states |
| **26 Elections** | 2 | the electorate from 1952 to 2024, a funnel; the 543 seats by state as a board |

That is about **twenty two figures** across the written and unwritten chapters, of which three are
already built and rendered.

## 5. The one change that makes the prose better too

If the seat boards are drawn from `seat_data.py`, the prose stops needing to recite numbers.
A paragraph can say "the government's nominated 41 could not be outvoted" and point at the board,
and the table that used to carry all eight categories can be cut to the four that are argued about.
The chapter gets **shorter and clearer at the same time**, which is the outcome the reader is
actually asking for: a page that can be understood without a forty minute video.

Applied to 1B alone, the estimate is that three tables of 12 rows each become one board and three
sentences, and the reader gains the ability to see the shift from 41 against 104 to 250 against 125.

## 6. Sequence

| Step | Work | Why first |
|---|---|---|
| 1 | `seat_data.py` with 1A, 1B, 2, 3A, 13, 15, 22 records | without it every figure is hand-fed and drifts |
| 2 | finish the 1B set: 1909 board, 1919 pair, a `shift` layout, a `funnel` | 1B has the most numbers and the most to gain |
| 3 | 3A's empty hundred: the 93 unfilled princely seats | it is the chapter's central argument, currently a sentence |
| 4 | 13 and 15 boards, as the templates for every later "composition" chapter | they are short chapters and the pattern transfers |
| 5 | colour and legend audit across all old figures | so indigo means elected everywhere |
| 6 | render every chapter's figures to a contact sheet before it is committed | nobody has yet looked at a figure the way a reader sees it |

## 7. Decisions I need

**Q1 · Scope.** (a) Apply the seat grammar to every chapter that has composition data, about
twenty two figures. (b) Apply it only to 1A, 1B, 2 and 3A, the four chapters where numbers carry the
argument. (c) Only where a chapter is being rewritten anyway.
*Recommendation: (b) now, then (a) as each chapter's turn comes.* It proves the grammar where the
payoff is largest without freezing the rest of the queue.

**Q2 · The tables.** (a) Keep every table and add the board beside it. (b) Cut a table once its
board is drawn, keeping only the rows that are argued about. (c) Keep tables only in the 1B
appendix.
*Recommendation: (b).* This is where the clarity gain actually comes from, and it is the change
that makes the pages shorter.

**Q3 · Colour.** (a) Six fixed categories as above, used identically in every chapter. (b) Chapter
specific palettes. (c) Two-tone figures with labels doing the work.
*Recommendation: (a), with (c) as the print fallback.* A reader learns the key once and it holds
for twenty nine chapters.

**Q4 · The empty-seat idiom.** (a) Outline blocks for seats that were created and never filled.
(b) A separate annotation. (c) Nothing.
*Recommendation: (a).* It is the cheapest way to make the 1935 federation and the 1946 princely
seats visible, and both are examinable distinctions.

---

## 8. What is already built

`figkit.seats()` and `figkit.demand()` are written, pass `figcheck`, and have been rendered and
looked at. Three prototypes are in chapter 1B now: the Assembly of 1919 seat by seat, the 375 of
1935 with the 125 princely seats marked, and the five Lucknow demands against the five answers of
1919. They are the test of the grammar: if they read well in the built page, the rest is data entry
and layout work rather than design.
