# Plate plan: how to draw a figure that carries facts and wastes no space

Written for the architect and implementor AI. Companion to
`PROMPT-01-revision.md`. The prototype plate is at
`polity/audit/prototypes/charter-1600-v2.svg` (build script beside it), and it
demonstrates the grammar on section 1.1, the charter of 1600.

---

## 1. The rule that replaces "diagram or paragraph"

The house rule in `polity/TEACHING-SYSTEM.md` says a figure must show a
relationship, and that a box of bullets is a table in disguise. That rule is
right and it is not the problem. The problem the editor found in section 1.1 is
different: the paragraph carries facts that the figure does not, so the figure
adds a picture and no information, and both are printed.

The rule to adopt:

> **A plate replaces prose. It does not illustrate it.** Every fact inside the
> plate's subject is printed on the plate, and the paragraphs it replaces are
> deleted, not summarised beside it. A plate that carries fewer than twelve
> particulars is a decoration and becomes a table or a sentence.

Twelve is the floor because a 980 by 800 plate holds about 1,100 characters of
label text, and a label averaging ninety characters carries twelve particulars.

---

## 2. The four bands

The prototype is one plate of four horizontal bands. The bands are a grammar, so
the same page can be built for any section.

| Band | Height | What it holds | Why it earns the space |
|---|---|---|---|
| 1. The clause | 110px | the operative words, quoted, plus the five numbers of the instrument as a number row | The exam asks for the words, not the summary |
| 2. The map or the chart | 250px | geography with dated pins, or an authority chart with named arrows | Trade, jurisdiction and federal spread are all spatial, and prose cannot show a route |
| 3. The register | 165px | three columns of actors, each with a name and a fact | Replaces the "who existed" paragraphs |
| 4. The ruler | 160px | a dated sequence with a consequence clause under each date | Replaces the causal narrative paragraph |

Any section can be rebuilt on this frame:

| Section | Band 1 | Band 2 | Band 3 | Band 4 |
|---|---|---|---|---|
| 1.1, charter 1600 | the grant clause, quoted | world map, the two boundaries, four ports | deed, corporation, licence | 1600 to 1773 |
| 1773, Regulating Act | the four operative sections | map: three presidencies and the six to nine month order time | Governor-General, council of four, Supreme Court | 1772 to 1781 |
| 1784, double government | the two boards | authority chart: Crown, Board, Directors, Governor-General, with arrows marked appoints and directs | who lost what | 1784 to 1793 |
| 1861, councils | the composition clause | chamber diagram, nominated against official seats | the portfolio holders | 1861 to 1892 |
| 1919, dyarchy | the reserved and transferred lists | the fork: money on one side, responsibility on the other | Governor, ministers, councillors | 1917 to 1929 |
| 1935, the lists | section 100 | the three columns 59, 54, 36 against 97, 66, 47 | the safeguards | 1935 to 1950 |

---

## 3. Building it so it cannot waste space

**Place first, measure second.** Every text node must be measured as it is
placed, and a collision must fail the build. The prototype does this: the
`text()` helper records each label's box and prints a collision line to stderr.
A plate that prints a collision does not ship.

**Three tests before a plate is accepted.**

1. **The no-empty-region test.** Cover any 120 by 120 patch of the plate. If
   nothing is lost, that patch is waste and the plate is redrawn. The prototype
   spends its empty Pacific on the port legend, which is why the legend sits
   there.
2. **The particulars test.** Count the dated or numbered facts on the plate.
   Twelve is the floor. The prototype carries thirty one.
3. **The replacement test.** The prose the plate replaces is deleted. If any
   sentence survives beside the plate, the plate is duplicating it.

**One home per fact.** A fact lives on exactly one plate or table in the chapter.
Cross-reference by plate number, never repeat.

---

## 4. Maps and photographs: what may go in, and how

Two different things, with two different rules.

### 4.1 Drawn maps

No legal problem, and no download at build time. The prototype draws the world
from Natural Earth 1:110m land, public domain, via the world-atlas package,
simplified with Douglas-Peucker and projected to equirectangular inside the
build script. The result is 17 KB of path data, is print safe at A4, and carries
the two boundaries the charter names.

This is the answer to the editor's first point: the Cape of Good Hope and the
Strait of Magellan should be **drawn as boundaries on a map, with the granted
seas shaded**, not illustrated with a photograph. A photograph of a cape tells
the reader nothing a line at 18 degrees east does not tell him better, and it
cannot be printed in a black and white workbook.

Where a map is warranted: the charter's seas, the three presidencies and the
sailing time to London, the spread of the 1857 risings, the Central Provinces
and Berar at three dates, the princely states at 1947, the linguistic
reorganisation of 1956.

### 4.2 Photographs and paintings

Allowed only where the subject is a person or an event, and only from a source
whose licence permits reuse. The order of preference:

1. **Public domain, out of copyright.** Any work published before 1930, and
   British official photographs taken before 1957, are the safe core. The
   sources to name in the credit line: the British Library, the National
   Portrait Gallery, Wikimedia Commons (check the file page, not the article),
   and the Imperial War Museum for the war years.
2. **Government of India material** released under the Government Open Data
   licence, for post 1947 figures.
3. **Generated illustration, marked as such.** The chapter already does this and
   the convention is right: a generated scene carries the word Reconstruction
   in its caption and is never presented as a photograph of the event.

Rules that apply to all three:

- The credit line names the archive and the licence, in the caption, in one
  clause: `Photograph: British Library, public domain.`
- No image may enter the book without that line. An unattributed photograph is
  a defect of the same class as a dash.
- Nothing from a coaching site, a channel, or a search result thumbnail. The
  file must come from the archive page.
- Nothing under a licence that forbids commercial use or requires payment.

I can search and fetch archive images for any figure the architect nominates.
The architect should nominate, in the plate plan, which figures need a
photograph rather than a drawing, and I will return the file with its licence
line. Twelve to twenty such images for the whole chapter is the right number.
Every other figure should be drawn.

---

## 5. What to do with the 138 existing figures

Do not redraw them one by one. Sort them into four piles by the tests in
section 3.

| Pile | Test result | Action |
|---|---|---|
| A | carries twelve or more particulars and no prose duplicate | keep, renumber, and check the collision test |
| B | carries fewer than twelve particulars | demote to a table row or fold into a neighbouring plate |
| C | duplicates a fact that has its home elsewhere | delete, with a merge receipt |
| D | is a photograph without a licence line | keep the subject, replace the file, add the credit |

The nine duplicate clusters listed in `PROMPT-01-revision.md` are pile C. The
plates captioned "before and after" are pile B unless they carry numbers, and
most of them do not.

---

## 6. Deliverable for the architect

A plate register at `polity/work/01/25-plate-register.csv`, one row per figure:

```
plate_id, section, band_layout, particulars_count, facts_covered, prose_deleted,
image_needed, licence, status
```

`prose_deleted` is the section and paragraph range that the plate replaces. A
plate with an empty `prose_deleted` is pile B by definition, and the builder
should refuse it.

The prototype in this folder is the reference for band layout, label measuring,
and the collision test. It is an audit artefact: copy the geometry, not the
file.
