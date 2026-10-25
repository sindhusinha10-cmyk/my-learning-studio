# These are sources, not pages

Every file in this directory is an input to the build. A chapter here is prose plus markers:

    <!--FIG:ch19-three-->       a drawing, substituted from tools/figures_all.py
    <!--SCENE:ch19-plate-1-->   an illustrated plate, from the scenes registry
    {{...}}                     a shared block, from the tables in tools/build_polity.py

**There are no pictures in this directory, and that is correct.** If you open one of these files
expecting to see the diagrams you will find sixteen HTML comments instead, and conclude that the
figures were never made. They were.

Where the rendered pages are:

| File | What it is |
|---|---|
| `polity/<slug>.html` | the built chapter page, with every drawing inline |
| `polity/book/<slug>.html` | the same chapter in the book build |
| `polity/book/read.html` | the whole course as one scrolling document |
| `polity/figures.html` | every figure in the course on one page |
| `polity/scenes.html` | every illustrated plate on one page |

To rebuild: `python3 tools/build_polity.py && python3 tools/build_book.py`.

To check that the drawings would actually paint, and to get them out as image files:

    python3 tools/figureaudit.py                 # every page, XML and sizing checks
    python3 tools/render_figures.py 19-centre-state-relations --sheet polity/figures/ch19.png

The second command writes one PNG per figure plus a contact sheet, so the figures exist as images and
not only as markup.

A room is the layout for a negotiation: who sat there, what each of them wanted, what each would not
give, and what came out of it. The rooms currently in the course are collected as one image at
`polity/figures/01-rooms.png`. Each Act in chapter 1 also opens with an HTML band (`.actband` in
`polity/assets/notes.css`) that gives its number in the series, the years it ran, the one fact worth
remembering and the statute that replaced it, so the reader can see where one enactment ends.

Every figure on a page carries one number, `Fig 1` to `Fig n`, in the order it appears. Drawings and
photographs share the sequence, because to a reader they are both figures; the old `Plate 2` beside
`Fig 6` was a puzzle with no answer. To put chosen drawings on one sheet as a PNG:

    PYTHONPATH=/tmp/vp python3 tools/figure_sheet.py polity/figures/01-rooms.png \
        ch01-room1784 ch01-room1931 --title="THE ROOMS"
