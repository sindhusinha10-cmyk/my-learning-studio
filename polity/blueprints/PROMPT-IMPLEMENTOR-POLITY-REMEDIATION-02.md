# Implementor prompt, Polity remediation 02

**Issued by:** Auditor 1. **Date:** 3 November 2026. **For:** the Polity implementor on `arena/fee670f7-mp`.
**Governing documents:** `polity/blueprints/SPECKIT-POLITY-REMEDIATION-01.md`, `polity/audit/USER-STORY-ACCEPTANCE-POLITY-REMEDIATION-01.tsv`, `polity/blueprints/RULING-EX-14-OVERLAY.md`.
**This is the pasteable order. The text in the code block at the end is the whole of it.**

## What this order is, and what it is not

It is eight bounded repairs, each with one command that decides it. It is **not** a brief to improve quality, to make the book prettier, or to rewrite chapters. Every story names the page, the station, the carrier and the command. Nothing outside those may change.

The gate is already written and it already refuses your book. Ten checks fail at `f7a90ab`. You do not edit the gate; a repaired gate proves nothing. You fix the book until the gate passes.

## The reading route

You cannot merge the planner branch and it cannot merge you. Read what you need without touching your working tree:

```text
git fetch origin 'refs/heads/*:refs/remotes/origin/*'
git show origin/arena/edcf8c4f-mp:tools/census_built_surface.py
git show origin/arena/edcf8c4f-mp:polity/blueprints/SPECKIT-POLITY-REMEDIATION-01.md
git show origin/arena/edcf8c4f-mp:polity/blueprints/RULING-EX-14-OVERLAY.md
```

Copy the census tool into `tools/` on your branch **once**, in its own commit, before any repair commit. It is your measuring stick, not your work.

## The ten checks and their live counts

```text
SV01  96 stations with no visual, on 30 pages
DV01   1 station id printed twice: s23-17 in 24-non-constitutional-bodies
LS01  26 pages over 4,000 words with no list
PW01   2 pages over 20,000 words: 01b 22,663 and 01c 75,334
IX01  44 of 44 pages with no interactive element
RF01  31 chapter pages serving no raster; 7 distinct rasters on 3 pages
QP01  48 examination rows, 24 unique items, 0 provenance labels
FC01  31 chapters with no fact or myth block
MD01  12 facsimile diagrams at exactly 4 labels
SC01   7 scene figures, 0 with an overlay, 0 with a legend
```

## The story loop, one continuous pass

For each story, in this order, without pausing to ask:

1. Run the check and read the findings. They name the page and the station.
2. Read the station's own prose and pick the three facts the plate must carry. Never invent a fact and never import one from outside the section.
3. Build the carrier in the place the finding names, inside that section.
4. Run the story's own check. It must exit 0.
5. Run the whole census. It must still fail only on stories you have not reached yet.
6. Run `python3 tools/nodash.py`. It must exit 0.
7. Commit that story alone, message naming the code. Push.

If a story cannot be done, write the blocker in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUTS.md` with the page, the station, and the reason, then go to the next story. Do not stop the pass.

## The scene overlay contract, for I-05

A scene is an `<img>` base layer with an `<svg>` annotation on top. Never an `<image>` inside a figure SVG, because `figcheck` rejects that by design and correctly.

```html
<figure class="fig scene" data-slug="ch13-governor-office">
  <img src="../assets/img/scene-governor-office.webp" alt="The Governor's office, with a desk, a seal case and a waiting bench.">
  <svg class="annot" viewBox="0 0 1400 781" aria-hidden="true">
    <line x1="620" y1="300" x2="760" y2="250"></line>
    <circle cx="620" cy="300" r="13"></circle>
    <text x="608" y="306">1</text>
  </svg>
  <ol class="legend">
    <li>Article 200 gives the Governor three options, and the third is not silence.</li>
    <li>The office is not the State; the State acts on the advice of the Council of Ministers.</li>
    <li>A Bill reserved for the President does not lapse when the House is dissolved.</li>
  </ol>
  <figcaption>Plate <span class="pl">14</span> The room, and the three things a photograph cannot say</figcaption>
</figure>
```

Rules that make this pass the census and the plate gate together:

- The raster carries **zero legible letters and no identifiable face**. If it has any, it is not usable and the file stays `available`.
- At least three `<li>` in `<ol class="legend">`, each a fact this station states and no other.
- The `<svg>` must carry `class="annot"`.
- Labels outside the busy part of the picture, never on a face, never smaller than 11.00 rendered px at a 739.0 px column.
- The three facts already sit in the surrounding prose. The legend repeats them for a reader who cannot see the picture; it does not replace the prose.
- `01c` has seven `<figure class="scene">` blocks that are rasters with no overlay. Bring each one to this contract before adding new scenes.

## What may not happen

- Do not delete, retire or unlink a photograph. `R-EX-14` is absolute: 76 files are on disk and all 76 are kept.
- Do not write a line that talks about the page, the build, the work or the process. No "in this section we", no "as noted above in the plate".
- Do not add a figure to `The card`, `Current affairs`, `Questions` or `Mains` sections, and none to a section under 120 words. Those are exempt on purpose.
- Do not convert prose to a list where the prose carries a mechanism, a condition, an exception or a consequence. A list is for categories, not for argument.
- Do not split `01c` on an even count of words. Split where the text already turns, and keep every existing anchor id working.
- Do not label one item of the Prelims bank as an official past question. No official paper is in the tree, so every one of the 24 is `MODEL`, in those letters.
- Do not edit `tools/census_built_surface.py` or its test file. If a check is wrong, say so in the doubts file with the case that proves it.
- Zero em dashes, zero en dashes, anywhere.

## The order

```text
POLITY REMEDIATION ORDER 02 - from Auditor 1, 3 November 2026
Branch: arena/fee670f7-mp only. Do not touch any other branch.

STEP 0. Fetch, then copy tools/census_built_surface.py and
tools/tests/test_census_built_surface.py from origin/arena/edcf8c4f-mp into
tools/ in one commit, and run the test file. It must print 18 cases, 0
failures. Then run the census on polity/book and confirm ten checks fail.

STEP 1  I-01  SV01  96 silent station sections, worst first:
        29c s28-4 s28-5 s28-6, 25-regulatory s24-5 s24-2, 27-admin s26-3,
        26-elections s25-3 s25-2, 16-supreme s15-16, 17-high-courts s16-2,
        s16-3, 21-local s20-20, 23-bodies s22-20, then the rest of the list
        the census prints. One figure or one table inside each section, in
        the same section, carrying three facts the section already states.
        Rerun: python3 tools/census_built_surface.py --check SV01

STEP 2  I-03  PW01  Split 01c-crown-and-transfer (75,334 words) and
        01b-company-rule (22,663 words) at the turns the text already has,
        with a contents block and every anchor preserved.
        Rerun: --check PW01

STEP 3  I-05  RF01 and SC01  Serve rasters. Take the 59 available files and
        the 10 held scenes from polity/assets/img and give each a station.
        Bring the 7 existing scene figures to the overlay contract above.
        Every chapter page must serve at least one raster.
        Rerun: --check SC01 and --check RF01 --raster-pages-min 44

STEP 4  I-06  QP01  Label all 24 Prelims items and all 24 bank repeats.
        Every label is MODEL plus the trend basis. No PYQ claim.
        Rerun: --check QP01

STEP 5  I-02  LS01  26 pages over 4,000 words with no list. Convert the
        enumerations the paragraph already makes into ul or ol with the same
        words, one list where there is one enumeration. Leave prose alone.
        Rerun: --check LS01

STEP 6  I-04  IX01  One details/summary reveal per page, opening a second
        view of a fact already printed, with the print stylesheet showing it
        open. No fact may exist only behind the reveal.
        Rerun: --check IX01

STEP 7  I-07  MD01  The twelve Mains facsimiles: six labels or more per
        diagram, the mechanism drawn, transcript as text, signed off by slug.
        Rerun: --check MD01

STEP 8  I-08  FC01 and DV01  One fact card per chapter, with claim, verdict,
        evidence, source and page. Fix s23-17 printed twice. Do not print the
        word myth where no documented trap exists.
        Rerun: --check FC01 and --check DV01

STEP 9  Full run. python3 tools/census_built_surface.py must exit 0.
        python3 tools/nodash.py must exit 0.
        python3 tools/build_book.py --check must exit 0.

Report after each pushed story, one line per story, with the check's exit code
separately for the story and for the full run. Doubts go in
polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUTS.md, not into a pause.

Do not claim the book is complete. The only permitted claim at the end of this
order is READY FOR AUDIT.
```
