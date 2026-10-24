# Chapter 1 · what the shelf contains, what the chapter now carries, and which form each fact takes

Turn 26 report. Three questions, three sections: the coverage audit against every readable
shared book, the visual form chosen for each class of fact, and the method for putting text
inside a picture.

---

## 1. The coverage audit

**What was measured.** `tools/audit_books.py` parses every PDF and DOCX in `polity/resource/`,
pulls out every sentence that names an instrument (a year, an Act, a committee, a scheme), and
asks whether chapter 1 carries the number or the proper name the sentence turned on. It writes
`polity/work/01/14-book-audit.md` with a per book table and a per instrument table.

| Quantity | Number |
| --- | --- |
| Files on the shelf | 36 (32 PDFs, 2 sub folders, 2 DOCX) |
| Readable, with a text layer | 25 |
| Unreadable | 11 |
| Sentences naming an instrument | 1,310 |
| Carried by chapter 1 | 1,085 |
| Carried | **83%** |

**Per book, best to worst.**

| Book | Carried |
| --- | --- |
| Disha, Ghatna Chakra | 86% |
| Laxmikanth, 8th edition | 85% |
| Sampoorna (first half) | 82% |
| Vision, Indian Polity 2021 | 80% |
| Subramanian | 78% |
| Sampoorna (second half) | 70% |
| CivilsDaily | 60% |
| PW Udaan | 58% |
| PW Mindmap | 17% |

**Per instrument, weakest first.** 1786 (50%), 1947 (75%), 1935 (82%), 1919 (83%), 1858 (84%),
1909 (85%), 1892 (100%), 1853 (100%), 1813 (100%), 1793 (100%).

**The method's limit, stated plainly.** It matches numbers and proper names, so it can find an
omission and cannot find an error. It also cannot tell a fact about the Act from a fact about
something else that happens to be on the same page. Two hundred and twenty five passages were
read by hand for that reason, and the rest of this section is what the reading found.

### 1.1 Genuine gaps, and what was done

| Gap | Source that flagged it | Action |
| --- | --- | --- |
| The Company's ships reached India in **1608**, eight years after the charter | Laxmikanth, Vision | Added to §1.1 with the 1600 charter, and the distinction stated as an exam point |
| The presiding officer of the central chamber was called the **President** until 1947 | Laxmikanth, Subramanian | Added as §4.4a in the change trail |
| **Lord Ripon's resolution of 1882**, the **Royal Commission on Decentralisation** (1907, report 1909) and local self government becoming a **transferred subject in 1919** | Subramanian, Vision, Ghatna Chakra | Added as §5.6a in the change trail; Ripon's resolution is also named in 1B §5.7 |
| **Criminal Tribes Act 1871**, consolidated 1924, repealed August 1949, communities denotified **31 August 1952**, replaced by the Habitual Offenders Act 1952 | Ghatna Chakra, PW Udaan | New subsection in 1B before the current affairs windows, tied to Article 372 and Article 15 |
| Peasant and temple entry movements that touched the statutes: pilgrim tax (1805 to 1840), indigo (1859), Pabna (1873), Deccan (1875), Vaikom (1924) | Ghatna Chakra, Disha, Sampoorna | **New section 1.12B**, with two figures and a table of movement to instrument |
| **Chamber of Princes**, the **Radcliffe** award detail, the **1943 Wavell offer** | Laxmikanth, Vision | Chamber of Princes and the 1943 offer sit in §1.18; Radcliffe's line and the two boundary awards sit in §1.18 and the MP subsection. Left as they are, both already carried |

**Two facts were checked against the record before being written**, because the shelf
disagrees with itself. The Royal Commission on Decentralisation was appointed on 12 September
1907 under C E H Hobhouse (a minority of sources say December 1907, and a few name Primrose),
and reported in February 1909. The Criminal Tribes Act received assent on 12 October 1871; the
repeal is August 1949 and the denotification, under the Ayyangar Committee's recommendation,
is 31 August 1952, observed as Vimukti Diwas.

### 1.2 Passages that looked like gaps and were not

Four classes, all of them noise:

1. **Marketing strings.** Phone numbers and publisher lines ("8468022022", "student notes")
   parse as years and ranks.
2. **Post 1947 material.** First cabinet, Sikkim, state reorganisation, prime ministerial
   trivia. Chapter 1 stops at the graft, so a miss here is correct.
3. **Chapter and page numbers.** "1919.18" and "11.1" are the layout of the source, not a
   date.
4. **Content that is in the book but in the other half.** The audit reads one page at a time;
   several "misses" in 1A are carried in 1B and vice versa.

### 1.3 The shelf itself

Eleven files cannot be read by any parser: D D Basu (both volumes), Vision Governance 2021,
the handwritten notes, Khan Sir, Raj Holkar (no text layer), and Vision Parts 1 to 4, which are
encrypted. Those have to be read by eye. This is why the audit is reported as "25 readable
books" and never as "the whole shelf".

---

## 2. Which form for which fact

The rule behind the table is simple: **a form is chosen by the shape of the relation, not by
the look of the page.** Sequence gets a timeline. Cause gets a chain. Structure gets a stack.
Comparison gets a matrix. Magnitude gets a bar chart with an axis. A person or an office gets
an actors diagram. A number is never drawn as a shape unless the number is the point.

### 2.1 By category

| Category | Sub category | Form | Why this form |
| --- | --- | --- | --- |
| **The instrument** (14 Acts) | passage, provisions | **system patch**: input, processing, output | each Act answers a problem, so the three stages are the Act's own logic |
| | six fixed pillars | **six column matrix** | pillars are constant, so the reader compares down a column |
| | change from the previous Act | **delta plate** with green ticks | zero change is the commonest and most examinable finding |
| | seat and voting arithmetic | **number strip inside the matrix** | the arithmetic is the argument |
| **Categories of change** | the six ledgers (1858 to 1950) | **ledger table plus rung map** | categories are rows, phases are columns |
| | progress per category | **heat map** | sixteen categories by fifteen instruments reads at a glance |
| | reform size per Act | **bar chart** | the point is the size, so draw the size |
| **The event** | revolt, movement, session, mission | **story plate**, a chain of four or five stages | the reader needs cause, outcome and consequence on one surface |
| | a large event with many turns | **several plates**, one per turning point | never more than five stages; split rather than shrink |
| | a demand and its answer | **chain with a lag label** | the lag is the finding, so the arrow carries the years |
| **The comparison** | which crisis lifted the country to which rung | **ladder** | the rung is a threshold, and the ladder shows the height |
| | before and after a single Act | **delta** | two columns, one axis, difference called out |
| | nine columns by fifteen rows | **wide grid table** with a pan affordance | beyond six columns a diagram lies |
| **Numbers that are facts** | years on the statute book | **bar chart with an axis** (`ch01-lifespan`) | the rhythm is the insight: twenty years is one charter renewal |
| | seats, franchise, revenue | **table**, not chart | the reader needs the exact figure, not a proportion |
| **The examination** | forty items, twelve questions | plain text with keys naming sections | a drawing here would slow the reader down |
| **Madhya Pradesh** | two ancestries | **map plus two column plate** | geography is the organising fact |
| **Current affairs** | two windows | **timeline, one per window** | the window boundary is didactic |

### 2.2 By fact type, with the figure that now carries it

| Fact type | Example in chapter 1 | Figure |
| --- | --- | --- |
| An office created | Governor-General, council, Supreme Court, 1773 | `ch01_1773` (flow) |
| A machine and its distance | three presidencies and London | `ch01_machine` (actors) |
| A chain of statutes | 1793 to 1853 | `ch01_charter` (timeline) |
| A structure of two levels | dyarchy, 1919 | `ch01_dyarchy` (stack) |
| A transfer of subjects | federal, provincial, concurrent, 1935 | `ch01_transfer` (matrix) |
| Money and the centre | 1935 and the reserve powers | `ch01_money` (flow) |
| A ladder of crises | 1765 to 1947 | `ch01_rungmap` (ladder) |
| Progress per category | sixteen categories by fifteen Acts | `ch01_pillarheat` (heat map) |
| Size of reform | fifteen Acts | `ch01_legisize` (bars) |
| A cause with three links | 1857 to the Act of 1858 | `ch01-1857` (**plate**, new) |
| A demand and its smallest answer | Congress 1885 to the Act of 1892 | `ch01-congress` (**plate**, new) |
| A statute that produced a movement | Rowlatt 1919 to Simon 1927 | `ch01-rowlatt` (**plate**, new) |
| A mission that failed into a dominion | 1942 to 1947 | `ch01-quit` (**plate**, new) |
| Village pressure and two statutes | indigo, Pabna, Deccan | `ch01-peasant` (**plate**, new) |
| Eight demands the statutes answered | 1805 to 1936 | `ch01-movement` (timeline, new) |
| The rhythm of legislation | years each settlement lasted | `ch01_lifespan` (bar chart, new) |

Seven figures were added this turn. Four are plates, one is a timeline, one a bar chart, and
one a chain of movements to statutes. The chapter now carries **185 diagrams across 34 pages**.

---

## 3. How the picture and the text are built together

### 3.1 The four layers of a plate

Every narrative plate is one function in `tools/figures_all.py` calling `figkit.cascade`, and
every plate carries the same four layers.

1. **The title line, outside the drawing.** One sentence that states the argument, not the
   topic: "From a cartridge to a statute in eighteen months", not "The Revolt of 1857".
2. **The stage card, inside the drawing.** A date in the act's own colour, a heading of two
   lines at most, then the event in no more than seven lines of eleven point text. Each card is
   one turning point, never two.
3. **The arrow, which carries the cause.** The arrow between two cards is drawn in the colour
   of consequence and the caption under the row says what the arrow means: *each arrow is the
   reason the next event followed*. This is the layer that turns a timeline into an explanation.
4. **The note band, inside the drawing.** The last strip answers the three questions the
   request named: why it happened, what came of it, and what followed. It is written as an
   argument, in the present tense, and it never repeats the cards.

### 3.2 The splitting rule

An event is split when either condition holds.

* **More than five stages.** 1857 to 1858 is five. Quit India to the transfer of power is
  five. A sixth stage means the event is two events, and the second one gets its own plate.
* **A stage needs more than twenty five words.** That stage is being used to explain, and
  explanation belongs in the note band or in the prose below, not in the card.

The split is always at a **turning point**, that is, at a point after which the previous
explanation no longer holds. 1857 splits at the suppression, because after it the question
stops being "how do we reform the Company" and becomes "should the Company exist".

### 3.3 The code, in one block

```python
svg, _ = F.cascade([
    ('1600 to 1856', 'Doctrine of lapse and annexation', 'Satara, Jhansi, Nagpur and Awadh …', 'amber'),
    ('Jan 1857',     'The cartridge and the rumour',     'New Enfield cartridges …',            'crimson'),
    ('10 May 1857',  'Meerut, then Delhi',               'The garrison rises …',                'crimson'),
    ('1857 to 1858', 'Suppression, and a reckoning',     'The Company retakes the cities …',    'indigo'),
    ('2 Aug 1858',   'The Government of India Act',      'The Company is abolished …',          'green'),
], 'From a cartridge to a statute in eighteen months', aria, note='The Act of 1858 answered …')
```

The tone sequence is fixed, because colour is part of the sentence: **amber** is the pressure,
**crimson** is the rupture, **indigo** is the reckoning, **green** is the instrument. A reader
who learns the sequence once can read every plate in the course without the caption.

### 3.4 The contract

`tools/figcheck.py` holds diagrams to twenty two text nodes, at least one arrow, an aria label
of forty characters, and eleven point type. A plate is the single declared exception: it is
marked `data-kind="plate"` at the root and held to sixty, because its prose is the point. That
marker is how the build stays clean without weakening the rule for diagrams.

---

## 4. What is still open

1. Seven shelf files need OCR before they can be audited at all: D D Basu (two volumes),
   Vision Governance 2021, Vision Parts 1 to 4, and the handwritten notes.
2. The 1935 seat totals of 635 and 1,585 still want a primary source. Both figures are in the
   chapter with the discrepancy stated, not resolved.
3. The demand ledger of 1892 is a Company phase table. It has not yet been rebuilt for the
   Crown phase.
4. Hindi glosses are on the prose and not yet on the fourteen cards.
5. The audit script matches names and numbers only. A second pass that matches *claims* (a
   sentence asserting a relation) would be a different tool and has not been written.
