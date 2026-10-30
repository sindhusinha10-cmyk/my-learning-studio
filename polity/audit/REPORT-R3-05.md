# R3 items 1 to 4: the stale exit code, the 1783 date, the marker gate, and the eight PLATE markers

```
python3 tools/build_book.py --stale       clean tree 0, one touched page 1
python3 tools/check_markers.py            16 markers before this round, 0 after
eight PLATE markers                       2 served, 6 held: R4, <station>, 0 deleted
```

Two commits, because the order asked for the first two items in one commit and the second two are a
different kind of work: `0e75e6a` for items 1 and 2, `2812c6b` for items 3 and 4. This report is the
third. Nothing was deleted from `polity/assets/img` in either commit, and no page text was rewritten
except what the two expanded pictures carry.

---

## 1. Item 1: the stale gate returns the stale count

`tools/build_book.py` line 521 read `return 1 if fig else 0`, where `fig` is every figure problem on
the tree, the 93 that sit under allowance lines included. So a tree with nothing stale exited 1, and a
tree with one page behind its source exited 1 as well: the code could not tell the two apart. It now
reads:

```python
    if do_stale:
        rows, _ = stale()
        return 1 if rows else 0
```

Proven in both directions, in one commit, with the exit codes taken from the commands and not from a
pipe:

```
python3 tools/build_book.py --stale
  every page in polity/book/ is the page its source builds.
  STALE: 0 page(s) behind or ahead of their own source.                  exit 0

printf '\n<p>a touched page, one line behind its own source</p>\n' \
  >> polity/book/25-regulatory-quasi-judicial.html
python3 tools/build_book.py --stale
  page                                     on disk     built     delta
  25-regulatory-quasi-judicial.html           5324      5315        -9
  STALE: 1 page(s) behind or ahead of their own source.                  exit 1

git restore -- polity/book/25-regulatory-quasi-judicial.html
python3 tools/build_book.py --stale                                      exit 0
```

The touched page was a real one, not a synthetic fixture, and the restore was checked against a copy
taken before the touch. The gate now means what it prints.

## 2. Item 2: the 1783 date, on four unserved files and not two

The wrong date was in five places, on four files:

| file | string | now |
|---|---|---|
| `polity/figures.html` line 1411 | Fox's India Bill is defeated in the Lords on 18 December 1783 | 17 December 1783 |
| `polity/figures.html` line 1643 | a table row dated 18 December 1783, Fox's India Bill passes the Commons and dies in the Lords | 17 December 1783 |
| `polity/scenes.html` line 64 | the caption of 01-p23: was defeated on 18 December, and Pitt took office | 17 December |
| `polity/pages/page-1784.svg` line 16 | Fox's India Bill is defeated in the Lords on 18 December 1783 | 17 December 1783 |
| `polity/pages/page-1793.svg` line 41 | a table row dated 18 December 1783 | 17 December 1783 |

`grep -rn '18 December 1783' polity/figures.html polity/scenes.html polity/pages/*.svg` now returns
nothing. The four files were stale artifacts, not the source of the error: the generators have printed
17 December since the correction, at `tools/build_page_pitt1784.py` line 20,
`tools/build_page_charter1793.py` line 80, `tools/figures_all.py` line 654 and
`tools/figures_plates_ch01.py` line 124. Correcting the artifact aligns it with the tool that writes it,
so a rebuild reproduces the correction rather than reversing it.

Two things were deliberately not done. The book prints the Lords defeat on 17 December 1783 three times,
all of them in 01b, and prints no dismissal date anywhere, so the caption's second clause, that Pitt took office,
still carries no date: the pair the order states, with the ministry dismissed on the 18th, is not in the
book, and printing it would be a fact added without a source opened. And the other `18 December` in
`polity/05-preamble.html` and `polity/archive/03-preamble.html` is the assent of the Forty-second
Amendment in 1976, which is a different fact and is left alone.

## 3. Item 3: a gate for the markers a build leaves behind

`tools/check_markers.py`, new in this commit, fails if `<!--FIG:`, `<!--SCENE:` or `<!--PLATE:` survives
into a built page, and prints page, line and marker. It is wired into `build_book.py --check`, so it
runs on every check, and it is the only gate in the tree that reads the page the build wrote rather than
the source it wrote it from.

```
python3 tools/check_markers.py --selftest
  SELFTEST dirty.html:3 <!--FIG:ch01-machine-->
  SELFTEST dirty.html:4 <!--SCENE:01-p04-buxar-->
  SELFTEST dirty.html:5 <!--PLATE:Plassey-->
  SELFTEST: three markers caught on three lines, a clean page and a prose mention
  passed over                                                          exit 0
```

The selftest page also carries a comment naming FIG: and PLATE: in prose, which the rule passes over,
so the test proves the rule matches a marker and not the words.

Before this commit, on the tree as the auditor has it:

```
python3 tools/check_markers.py
  page                                    line  marker
  01a-trading-company.html                 917  <!--PLATE:Plassey-->
  01b-company-rule.html                    162  <!--PLATE:Buxar 1764-->
  01b-company-rule.html                    614  <!--PLATE:Commons 1772-->
  01c-crown-and-transfer.html              471  <!--PLATE:Meerut 1857-->
  01c-crown-and-transfer.html             4230  <!--PLATE:Jallianwala 1919-->
  01c-crown-and-transfer.html             4671  <!--PLATE:Dandi 1930-->
  01c-crown-and-transfer.html             6293  <!--PLATE:Assembly 1946-->
  01c-crown-and-transfer.html             6941  <!--PLATE:August 1947-->
  read.html                                968  <!--PLATE:Plassey-->   (and seven more)
  MARKERS: 16 unresolved marker(s) in 36 built page(s)                exit 1
```

Sixteen and not eight, because `read.html` embeds the whole book: every marker was in a page and in the
reader. That is the count the gate reports, and both halves matter, since the reader is the surface a
student opens.

Proven the other way as well, after the fix: a marker put back into a built page by hand

```
01b-company-rule.html:185 <!--PLATE:Buxar 1764-->                      exit 1
python3 tools/build_book.py --check
  MARKERS: 1 unresolved marker(s) in the built pages
  book does not check out: 1 problem(s)                               exit 1
```

and after the build, `check_markers` exit 0 and `--check` exit 0.

## 4. Item 4: the eight markers, and what each one is now

The book did not know the kind at all. `resolve()` filled `FIG` and `SCENE` and copied `PLATE` through
untouched, so the marker travelled into the built page and the picture did not. It now fills `PLATE`
through `tools/plates.py`, the renderer the pre-book surface already used, so a plate looks in the book
as it looks there: the picture, its numbered pins, the caption with its reconstruction clause, and the
three facts of what happened, why, and what followed. The stylesheet gained the rules that markup needs.

The page cap decides how many could be taken. The house rule is three generated pictures a page, and
before this round the three chapter pages stood at 2, 2 and 3. So two could be expanded and 01c could
take none, which is why six are held and not six deleted.

| file | station | status | why |
|---|---|---|---|
| `01-s01-plassey.webp` | 01a, `p1-s2` | **served**, Fig 17 | expanded; 01a goes from 2 pictures to 3, which is its cap |
| `01-s03-buxar-1764.webp` | 01b, `p2-s1` | **served**, Fig 1 | expanded; 01b goes from 2 to 3 |
| `01-s02-commons-1772.webp` | 01b, `p2-s2` | **held: R4, p2-s2** | the room is drawn at p2-s3 as the room plate Burgoyne's select committee, 1772, and 01b is at three with Buxar |
| `01-s06-meerut-1857.webp` | 01c, `p3-s2` | **held: R4, p3-s2** | 01c is at three, at p3-s9, p3-s10 and p3-s14 |
| `01-s07-jallianwala-1919.webp` | 01c, `p3-s10` | **held: R4, p3-s10** | the station already prints the served picture `01-p31-jallianwala`; two pictures of one event at one station is the repetition the house forbids. Proposed deleted on that reason |
| `01-s08-assembly-1946.webp` | 01c, `p3-s14` | **held: R4, p3-s14** | the first sitting it shows is drawn at that station as the room plate The Constituent Assembly, 9 December 1946. Proposed deleted on that reason |
| `01-s09-august-1947.webp` | 01c, `p3-s15` | **held: R4, p3-s15** | 01c is at its cap |
| `01-s10-dandi-1930.webp` | 01c, `p3-s11` | **held: R4, p3-s11** | 01c is at its cap |

Each held file has a `to verify as on 31 October 2026` note in the source at its own station, naming the
file, the reason and the held round. Six notes, and the grep that finds them:

```
grep -c 'to verify as on 31 October 2026: the scene plate' polity/book/src/01b-company-rule.html
1
grep -c 'to verify as on 31 October 2026: the scene plate' polity/book/src/01c-crown-and-transfer.html
5
```

No file was deleted, and no marker was removed to make the checker green: the two that were removed
were removed by being drawn, which is the opposite of green-washing.

**Two captions were trimmed before they could print.** The registry's Plassey fact strip said Clive's
3,000 men met a force of about 50,000, and the Buxar strip's pin said six field guns. The book prints
neither number anywhere, and no register carries it, so both are now the words the page and the image
register do carry. A picture may not print a fact the book has not opened a source for, and the cheapest
place to notice that is before the picture goes in.

## 5. A numbering defect this round walked into

Inserting a figure at the top of 01b exposed one that was already there. 01b carried a single
hand-numbered caption, `Fig 34`, on the BY HAND margin sketch at the nineteenth figure position, so the
page printed 18, 34, 19 and nobody's gate looked at the figure sequence:

```
before:  1 2 3 ... 18 34 19 20 ... 33 34 35 36
after:   1 2 3 ... 18 19 20 ... 35 36 37
```

The margin sketches of 01c carry no number at all, fourteen of them, because the caption is printed in
full in the BY HAND block; the 01b sketch now does the same. Printed figure numbers per page now:

```
01a  17 figures, 17 printed, 1 to 17, consecutive
01b  43 figures, 37 printed, 1 to 37, consecutive (6 BY HAND sketches, no number)
01c  116 figures, 100 printed, 1 to 114, NOT consecutive
```

The 01c holes are 79, 87 to 98 and 105, fourteen of them, and they are exactly where the unnumbered
drill thumbnails sit: each thumbnail advances the counter and prints nothing, so the reader sees 78, 80
and 86, 99. This is pre-existing, unchanged at `0e75e6a` and unchanged by this round, and it is a
numbering defect by the same rule that caught the baked 34: printed numbers should run consecutively even
where an element takes no number. It is not fixed here for two reasons that are both the auditor's own:
renumbering 100 printed numbers in a round that was not about numbering is a second renumber, and the fix
belongs in the counter in `build_book.py`, which should not spend a number on a figure that prints no
caption, the way it already does not spend one on 01b's six sketches. **Finding for R4, with the fix, not
a renumber by hand.**

## 6. The image ledger in the vocabulary that now binds, and the one decision I am not taking

The rule is now served, held: round and station, or deleted, and unused may not survive a round unused.
The per-file ledger is REPORT-IMAGES-01, which the auditor accepted; this section does not restate it, it
applies the new vocabulary to it and says which rows the round moved. The report's count was 7 served,
34 retired, 35 unused of 76 files. This round serves two more, so the tree is now:

```
python3 - <<'EOF'
import os
d='polity/assets/img'
print(len(os.listdir(d)), 'files', round(sum(os.path.getsize(os.path.join(d,f)) for f in os.listdir(d))/1e6,2), 'MB')
EOF
76 files 18.03 MB
```

| status | files | bytes | rows |
|---|---|---|---|
| **served** | 9 | 1.84 MB | the report's 7, plus `01-s01-plassey` at 01a p1-s2 and `01-s03-buxar-1764` at 01b p2-s1 |
| **held: R4, station** | 10 | 1.52 MB | 6 markers, each at the station named in section 4; and the 4 `08b-i*`, at the stations in section 7 |
| **proposed deleted at R4** | 57 | 14.67 MB | the report's 34 retired, each of which already carries a reason and the plate that now carries its fact; the 21 ingested jpgs; and the 2 orphans `01-s04` and `01-s05` |

The 69 of the order and 57 here are the same arithmetic on different sets: 69 is 76 minus the 7 that were
served on `main`, and it puts the 34 retired in the same bag as the 35 that never had a station. Retired
is not unused. A file whose token served at a named station and printed a figure number was used, and
REPORT-IMAGES-01 answered it row by row: what it showed, why it left the page, and the plate or the prose
that carries its fact now.

**I am asking for one word rather than taking it.** Deleting fifty-seven files is a publisher's decision,
not a builder's, and the order says in as many words that deleting to make a gate green is not permitted.
Say delete and R4 removes them, one ledger line each, the reason being the line REPORT-IMAGES-01 already
wrote. The other ten are not deleted: six are held to R4 at a station the book already prints, and four
are proposed for placement at stations no raster serves at all. No file in `polity/assets/img` has been
removed by this round, and the two that stopped being unused did so by being printed.

## 7. The picture plan, which is what the next rounds need to agree on

This is the plan the order asks for, in the order it can be built. Each line is one approval.

1. **Place the four `08b-i*` scenes, one per station, in R4.** Every one of these pages prints no raster
   at all today, so the cap of three admits them: `08b-i1`, the Assembly convening on 9 December 1946,
   at chapter 2 `s2-4` The first sitting; `08b-i2`, the queue, at chapter 2 `s2-3` The election of 1946;
   `08b-i3`, the courtroom, at `08b` `s7b-1` Article 14; `08b-i4`, the amendment, at chapter 10 `s9-2`
   The procedure. Each needs what the eight needed this round: a priced caption, pins, and three facts
   whose every number is already on its page.
2. **Delete the fifty-seven files of section 6**, one ledger line each: the 34 retired, each of which
   already has its reason and the plate that replaced it written in REPORT-IMAGES-01; the 21 ingested
   jpgs; and the 2 orphans. This is the only way the new rule can be met for them, and it is the word I
   am asking for in section 6, not a step I am taking.
3. **Decide the 01c cap for the three held scenes.** Meerut, August 1947 and Dandi are each a scene the
   book does not otherwise draw, and 01c is full. Either the cap rises to four for one page, or the three
   go to R8 as drawn plates instead of photographs, which is the better end for two of them: a plate can
   carry slots and entries and be checked, and a raster cannot.
4. **The two duplicates are for deletion when the surface goes.** `01-s07` and `01-s08` duplicate a
   served picture and a drawn plate on the same station. They are held, not deleted, only because
   `polity/scenes.html` and the two pre-book chapter pages still reference them, and retiring that
   surface is a separate act.
5. **The SVG side is unchanged and is R8's.** The twelve largest undeclared plates remain the backfill
   order of REPORT-R3-04, `--strict` stays targeted at the end of R8, and nothing in this round adds a
   plate that declares nothing: the two new pictures are rasters, and `check_plate_context` still counts
   234 plates, 8 of them declared.

## 8. Declared departures, the gates as run, and what is not done

**Departures.** The two expanded pictures carry the registry's caption and pins, so what changed on the
page is a picture, its caption and three facts, not prose. The Buxar marker sits at the head of p2-s1,
above the paragraph that describes the battle; that is where the token was, and moving a token is an
editorial act for R4, so it was left where the author put it. `Bhognadih` stands in print everywhere and
no file was renamed; the file names that differ are the filenames the ledger carries. The four orphan
facts of the images report remain the researcher's, R-38, and are not filled from a caption.

**The gates, at the commit this report sits on, exit codes from the commands.**

```
python3 tools/build_book.py --check         exit 0  (ALLOWED 93 under cap 93; PLATES 234, 8 declare,
                                                     226 do not, 0 break; MARKERS 0)
python3 tools/build_book.py --stale         exit 0  (STALE: 0 page(s))
python3 tools/check_markers.py              exit 0  (no marker in 36 built pages)
python3 tools/check_markers.py --selftest   exit 0
python3 tools/check_numbering.py            exit 0  (387 headings, 387 plain visible numbers, 0 disagree;
                                                     159 references, 144 to a station, 15 decimal
                                                     magnitudes, 0 old label, 0 nowhere)
python3 tools/check_polity.py               exit 0  (40 pages, 774 diagrams)
python3 tools/check_plate_context.py        exit 0  (every plate that declares its slots carries them)
python3 tools/nodash.py                     exit 0
```

The allowance stays at 93 and nothing was spent on it: the two new figures are rasters and trip no
structural check, so expanding a marker bought no line.

**Not done, and next in the order.** R3 item 4, the round's remaining checkers, then R4, the facsimile
proof and the 01c counter fix in section 5. The one thing standing between this report and a clean ledger
is section 6: one word, and the directory has no file in it called unused.
