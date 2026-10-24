# Chapter 19 · the figures, audited as files

The complaint was that the images had not been generated. This is the audit that answers it: what
each figure is, where it exists, and whether it would paint.

Everything below was produced by two new tools, so it can be re-run rather than believed.

- `tools/figureaudit.py` parses every drawing in the built site as XML and checks the things that make
  a drawing invisible: well-formedness, the svg namespace, a viewBox with no fixed width, the inline
  full-width style, every `url(#id)` resolving inside its own block, text inside the drawing, and an
  aria-label. **Current state: 450 drawings on 35 pages, 0 with a fault.**
- `tools/render_figures.py` rasterises a page's drawings to PNG at 1:1 and builds a contact sheet.
  Chapter 19's sixteen are written to `polity/work/preview/19-centre-state-relations/` and the sheet
  to `polity/figures/19-centre-state-relations.png`.

## 1. Where the images actually are

| Place | What it holds | Chapter 19 count |
|---|---|---|
| `polity/19-centre-state-relations.html` | the built site page, the one a reader opens | 16 inline drawings |
| `polity/book/19-centre-state-relations.html` | the same page inside the book build | 16 |
| `polity/book/read.html` | the whole course as one document | all 16 in the chapter's span |
| `polity/figures.html` | the gallery, every figure in the course on one page | 16 |
| `polity/book/src/19-centre-state-relations.html` | **the source**, with `<!--FIG:key-->` markers | 0, by design |

The last row is where the confusion came from. The source file is an input to the build: it carries
sixteen markers and no drawings, because the drawings live in `tools/figures_all.py` and are stamped
in by the builder. Anyone who opens the source sees a figureless chapter, and the chapter is not
figureless. A `README.md` now sits in `book/src/` saying so.

The other cause was real and is fixed. Forty four drawings in the site, including the legacy stubs of
chapters 20 to 27 and their entries in the shared gallery page, carried no width rule. Opened without
`assets/notes.css` they fell back to the browser's default replaced size of 300 × 150 pixels. The
build now stamps `display:block;width:100%;height:auto` on every svg root in `inline_svg.py`, so the
sizing travels with the drawing and the audit is clean.

## 2. The sixteen, as files

| Fig | Key | Layout | Kind | Canvas | Text runs | PNG | File |
|---:|---|---|---|---|---|---:|---|
| 1 | `ch19-three` | stack | figure | 980 × 601 | 19 | 65 KB | `01.png` |
| 2 | `ch19-lists` | bars | figure | 980 × 540 | 18 | 34 KB | `02.png` |
| 3 | `ch19-repugnancy` | tree | figure | 980 × 520 | 18 | 48 KB | `03.png` |
| 4 | `ch19-instruments` | demand | plate | 980 × 671 | 45 | 106 KB | `04.png` |
| 5 | `ch19-command` | flow | figure | 980 × 274 | 13 | 32 KB | `05.png` |
| 6 | `ch19-money` | actors | figure | 980 × 398 | 22 | 52 KB | `06.png` |
| 7 | `ch19-devolution` | bars | figure | 980 × 484 | 16 | 41 KB | `07.png` |
| 8 | `ch19-criteria` | delta | plate | 980 × 526 | 24 | 55 KB | `08.png` |
| 9 | `ch19-gst` | flow | figure | 980 × 338 | 19 | 48 KB | `09.png` |
| 10 | `ch19-bench-mohit` | bench | figure | 980 × 617 | 19 | 66 KB | `10.png` |
| 11 | `ch19-bench-wb` | bench | figure | 980 × 674 | 21 | 70 KB | `11.png` |
| 12 | `ch19-story` | story | figure | 980 × 348 | 22 | 41 KB | `12.png` |
| 13 | `ch19-timeline` | timeline | figure | 980 × 483 | 20 | 53 KB | `13.png` |
| 14 | `ch19-chain` | cascade | plate | 980 × 488 | 52 | 86 KB | `14.png` |
| 15 | `ch19-mp` | stat | figure | 980 × 418 | 20 | 45 KB | `15.png` |
| 16 | `ch19-ca` | timeline | figure | 980 × 501 | 21 | 63 KB | `16.png` |

The contact sheet at `polity/figures/19-centre-state-relations.png` is 1,916 × 2,284 and holds all
sixteen in reading order.

## 3. What the audit found, and what it does not claim

Found and fixed: the forty four unsized drawings (above), and the earlier layout faults recorded in
`00-BLUEPRINT.md` section 7, which were found by rendering rather than by counting.

Not claimed: that a rasteriser is a browser. `resvg_py` is a different engine from Chrome, so the PNG
proves the drawing is well-formed, complete and correctly sized; it does not prove that a particular
browser will lay the page out identically. The inline style and the namespace check are the two
things that make the difference between painting and not painting, and both are checked on every
build now.

Not claimed: that sixteen is the right number. The blueprint asked for fourteen and the chapter
needed sixteen; the argument for each extra one is in `00-BLUEPRINT.md` section 6.
