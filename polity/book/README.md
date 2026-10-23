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
| `01-historical-background.html` | complete: 1773 to 1947 and its transmission to 1950, 26 sections, 11 figures, 10 plates, a 70-row fact register |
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

## The two rules the book follows

1. **One idea, one figure, one place.** A figure sits in the section whose
   argument it makes; there are no plates of diagrams. This chapter carries 21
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
