# Ruling `R-EX-14`: keep every image, and put an SVG round it

**Auditor 1, `arena/edcf8c4f-mp`, 3 November 2026. Supersedes the retirement calls in `R-EX-02` and `R-EX-03` and rewrites story `X-3`.**
**Publisher's instruction** if an image exists, do not discard it; wrap it in an SVG and plan a better representation.

---

## 1. The instruction is right and this office got it wrong

I decided five serve and five retire. **Three of those retirements were wrong**, and the reason is simple: I was trading a photograph of a real scene for a diagram of a principle, when the book can carry both.

**And nothing has been deleted.** Measured on the tree:

```
files in polity/assets/img            76   55 webp and 21 jpg
marked retired or scheduled           59
marked held                           10
marked served                          7
files actually deleted                 0
```

**All 76 files are still on disk.** So this is not a rescue, it is a decision that costs nothing to reverse.

## 2. What the wrap is, and why it costs no gate

A scene is served as a **figure with two layers**:

```html
<figure class="fig scene" data-slug="ch01-assembly-1946">
  <div class="scene-wrap">
    <img src="../../assets/img/01-s08-assembly-1946.webp"
         alt="The Constituent Assembly in session in the Constitution Hall, 9 December 1946">
    <svg class="annot" viewBox="0 0 1400 781" role="img"
         aria-label="...the facts this overlay carries...">
      <!-- callout markers, leader lines, a legend and a dateline -->
    </svg>
  </div>
  <figcaption>
    <span class="fignum">Plate 14</span>
    <b>The Assembly, 9 December 1946</b>, with the four things the picture cannot say.
    Reconstruction. <span class="src">Sources: ...</span>
  </figcaption>
</figure>
```

`figure.fig svg { width: 100% }` already makes the overlay scale with the image when the wrapper is `position: relative` and the SVG is `position: absolute; inset: 0`. **No layout rule changes.**

**`figcheck` bans `<image>` inside a figure SVG.** That ban stays, because it exists to stop text being baked into a picture where no gate and no screen reader can reach it. **An overlay adds no `<image>`; it adds `<text>`, `<line>` and `<circle>` on top of an `<img>`.** The ban is untouched and the overlay passes it.

## 3. The overlay contract, eight items

An overlay closes the standard only when all eight hold.

1. **The raster is text free.** No legible word in the picture, because a word in a picture is a word no gate can check. `01-s08-assembly-1946` passes: the walls, benches and figures carry no readable text.
2. **At least three facts on the overlay are printed on that station and nowhere else**, and each one is a date, a number, a name or an article.
3. **Coordinates are in the image's own units**, `viewBox` equal to the pixel size, so a marker sits on the same bench at 1400 px and at 390 px.
4. **The marker is a shape, not a word.** A numbered disc or a bracket, with its label placed outside the figure's busy area, or in the caption's legend.
5. **A dateline strip** across the bottom or top: the date, the place, and the body that met.
6. **A legend in HTML below the figure**, which is the accessible twin: every marker number with its fact, as text. A screen reader gets the facts without the picture.
7. **The smallest overlay label is 11.00 rendered px or more at the page column**, measured, and **no label sits on a face**.
8. **A person has read it at 1440, 390 and print**, and recorded the smallest label.

**A picture with a decorative border and no fact is not an overlay.** A callout that restates what the caption already says is not a fact.

## 4. What each of the ten held files becomes

| File | Was | Now |
|---|---|---|
| `01-s02-commons-1772.webp` | serve or retire | **serve with overlay**: the Commons in 1772, the committees, the Regulating Act route |
| `01-s06-meerut-1857.webp` | retire | **serve with overlay**: the sequence from 10 May 1857 to the Act of 1858 |
| `01-s07-jallianwala-1919.webp` | serve | **serve with overlay**: 13 April 1919, the Bagh, the two inquiries, the withdrawal |
| `01-s08-assembly-1946.webp` | serve | **serve with overlay**: 9 December 1946, the 207 present, the nine women, the League benches empty |
| `01-s09-august-1947.webp` | serve | **serve with overlay**: 15 August 1947, the transfer, the two dominions |
| `01-s10-dandi-1930.webp` | serve | **serve with overlay**: 12 March 1930, 240 miles, 24 days, the salt law |
| `08b-i1-constituent-assembly.webp` | serve | **serve with overlay**: the Assembly's composition |
| `08b-i2-the-queue.webp` | retire | **serve with overlay**: Article 15(4) and Article 16(4), the two ceilings |
| `08b-i3-the-courtroom.webp` | serve | **serve with overlay**: Article 21, the claim, the objection, the case |
| `08b-i4-the-amendment.webp` | retire | **serve with overlay**: Article 368, the three routes and the basic structure limit |

**Ten of ten serve. Zero retire.** The three reversals are mine to own: a queue and an amendment route are exactly the pictures a callout can turn into an argument, and my earlier answer threw away the only human element on those stations.

## 5. The 59 already marked retired come back into play

They are all still on disk. **The disposition changes from `retired` to `available`**, and a scene is promoted when a station needs it and its raster is text free.

**This is not a licence to serve all 59.** A scene is promoted on the same eight items as any other, and a station that already carries a plate does not take a picture as decoration.

## 6. The ledger changes

`REPORT-IMAGES-01.md` keeps its four statuses and gains four columns: **overlay slug, station, facts carried, proof result.** The status `available` joins `served`, `held`, `retired`, `deleted`, so a file that is kept but not yet placed is not counted as served and is not deleted either.

## 7. What this does to the counts in the ruling of 3 November

```
served rasters, before                     7 of 76
served rasters, after the ten are wrapped  17 of 76
stations carrying a raster, before          3 of 44 pages
stations carrying a raster, after          13 of 44 pages, ten stations
stations with no visual at all, before     144 of 355
stations with no visual, after the ten      134 of 355
```

**The 59 available files are the reserve for the 134.** That is the whole point of the instruction: the pictures already exist, and the SVG is what makes them carry information.

## 8. One sentence

**All 76 files are still on disk, the three retirements I ordered were wrong because a callout turns a queue and a route into an argument, and a figure with the raster as its base layer and an SVG overlay on top of it closes the standard with no gate changed: three station facts, a dateline, a legend in HTML as the accessible twin, no label on a face, and eleven point zero rendered pixels at the column.**
