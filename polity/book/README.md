# The book

A reading book, not the revision site. One chapter per file, numbered sections,
figures only where the argument needs them, typography set for print.

```
python3 tools/build_book.py          # writes index.html and every chapter
python3 tools/build_book.py --check  # verifies the SVGs, writes nothing
```

Open `index.html` in the preview, or `python3 -m http.server 8080 --directory polity`
and go to `/book/`.

## What is here

| File | State |
|---|---|
| `index.html` | title page and contents (built) |
| `01-historical-background.html` | complete: 1773 to 1947 and its transmission to 1950, 26 sections, 11 figures, 11 plates, a 70-row fact register |
| `src/01-historical-background.html` | the editable source of that chapter |

Later chapters are listed in `tools/build_book.py` (`BOOK`) with the state
`planned`; they appear in the contents as "in preparation" and are not linked
until their source file exists.

## How a chapter is written

Source files carry the running text and figure tokens only:

- `<!--FIG:ch01-machine 1.1-->` — a diagram from `tools/figures_all.py`, numbered
- `<!--SCENE:01-i1-->` — a generated illustration; the build numbers it `Plate N`
  in reading order and captions it from `figures_all.FACTS`

The build resolves the tokens, inlines every SVG's styling, checks each SVG with
`tools/figcheck.py`, and writes one self-contained HTML file. No figure is
maintained by hand, and no figure appears twice.

## The shape of an Act

From §1.1 the Acts are written as the same machine, so a reader always knows where
they are:

1. **Input** — the failure the previous Act left, the crisis that forced the issue,
   and (after 1885) the specific Indian demand.
2. **Processing** — one table of the **six pillars**: the trade monopoly, control in
   London, administration in India, the central legislature, the provincial
   legislatures, and revenue with the judiciary. Each row states the *previous*
   baseline, marks the pillar **modified** or **unchanged ✓**, and then gives the new
   mechanism — including the arithmetic, as in the council of 1773 (five votes, two
   allies needed) against the council of 1784 (four votes, one ally and a casting
   vote).
3. **Output** — the new reality, the loophole it left, and the feed-forward into the
   next Act.

**All four parts are written to this template** — §1.1–1.6 (the baseline, 1773, 1781,
1784, 1786, 1793), §1.7–1.9 (1813, 1833, 1853), §1.10–1.13 (1858, 1861, 1892, 1909) and
§1.14–1.18 (1919, Simon and the Round Tables, the Communal Award, 1935, 1947). Each Act
carries the same three stages; what changes is the pillar set, because a firm and a
government are not compared the same way.

## The two rules the book follows

1. **One idea, one figure, one place.** A figure sits in the section whose
   argument it makes; there are no plates of diagrams. This chapter carries 22
   visuals across 26 sections.
2. **The figure explains itself.** Every diagram carries a `WHAT THIS SHOWS` band
   inside its own frame (`figkit.note_band`), so the reader knows what is being
   shown without reading the caption. The caption states the point instead of
   restating the picture.

## Printing

The stylesheet has a print block: A4, 20 mm margins, figures and tables protected
from page breaks, chapter opener on its own page. Use the browser's
<i>Print → Save as PDF</i> and the book comes out paginated. There is no headless
browser in this workspace, so the PDF is produced by the reader's browser rather
than committed here.

## Fact policy

Every fact in chapter 1 is traceable to `polity/corpus/01-laxmikanth.txt`
(pp. 25–35) or `polity/corpus/03-laxmikanth.txt` (the borrowing table). Facts from
the wider historical record carry a `‡` and are named in the closing note.
