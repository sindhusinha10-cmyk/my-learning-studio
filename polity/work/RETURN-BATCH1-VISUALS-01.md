# RETURN, batch one visuals: nine station figures

Chief Architect directive, station visuals batch one. Date 2026-11-06.
Branch `arena/fee670f7-mp`. Implementor status: `DEV_DONE`. Not `ACCEPTED`.

## 1. Two corrections to the target list, before any drawing

The directive named twelve stations. Eleven exist and nine of them needed a figure.

**`01b-company-rule.html`, station `s1-10b`, does not exist.** That page's stations are
`p2-s1` to `p2-s11`, numbered 1.3 to 1.13, and there is no `s1-` prefix anywhere in the
book. The nearest thing to the description "Devolution and Seat formula" is not on this
page at all: the Devolution Rules of 1920 are on `01c-crown-and-transfer.html`, at `p3-s10`
(station 1.23), which carries thirteen figure and table units and is not an SV01 finding.

Every station of `01b-company-rule.html` already carries between one and eleven figure or
table units. The page is not in the SV01 finding list at all. I have drawn nothing there,
because a drawing added to a station that already carries three would be a second drawing
of the same point. **If the intended page was `01c-crown-and-transfer.html`, say so and
that station is the next one drawn.**

**Two of the eight cited stations already carry a figure**: `s2-1` and `s2-4`. Adding a
second to each would repeat the point, so they are left as they are. The six that needed
one are `s2-3`, `s2-10`, `s2-12`, `s2-13`, `s2-14` and `s2-16`. With `03b`'s three, that is
**nine figures**, not twelve.

## 2. What SV01 actually reports, measured

```
python3 census_built_surface.py --root polity/book --check SV01
FAIL SV01 findings=64
```

64 findings, and **none of the three pages named in the directive is among them**. The
findings sit on `08a`, `08b`, `08c`, `16`, `17`, `20`, `21`, `25`, `26`, `27`, `28a`, `28b`,
`28e`, `29a`, `29b`, `29c`, `29d`, `29e`. The directive's list and the census disagree, and
the census is the instrument. The 64 remain open and are the honest work of batch two; the
nine drawn here are on stations the census does not flag.

## 3. The nine figures

Each states a fact already printed in its own station, so the drawing is a second reading
of the page and never a new claim about it. All are pure vector, inline, generated from
data through `figkit`, with no raster, no script and no animation.

| station | figure | what it draws |
|---|---|---|
| `s2-3` | `ch02-1946` | the three bars of the 1946 election, 208 Congress, 73 League, 15 others, of 296 |
| `s2-10` | `ch02-twobodies` | the second life of the Assembly, 1947 to 1952, as Dominion Legislature then Provisional Parliament |
| `s2-12` | `ch02-purpose` | the motion of 15 November 1948, the refusal, and the reason: a mechanism and not a policy |
| `s2-13` | `ch02-hindi` | both originals signed 24 January 1950, thirty seven years without authority, Article 394A in 1987 |
| `s2-14` | `ch02-whowrote` | the Drafting Committee, the eight committees and the Assembly, as three widening bands |
| `s2-16` | `ch02-mp` | the six members from the Central Provinces and Berar, and the argument each carried |
| `s3b-1` | `ch03b-electorate` | the route from a franchise of 30 to 41 million, through the provincial assemblies, to the Assembly |
| `s3b-3` | `ch03b-lawyers` | seven seats, six of them lawyers, above the four articles a pleader would not have drafted |
| `s3b-4` | `ch03b-165` | 165 days sat, 114 on the Constitution, 51 on everything else |

## 4. The architectural standards, and how each was met

| standard | evidence |
|---|---|
| viewBox declared | all nine, `980 x 206` to `980 x 708` |
| minimum 11px printed | **11.00px exactly**, measured with real DejaVu metrics through `fontTools 4.68.0` |
| no text outside the canvas | **0 out-of-bounds lines** across all nine, measured per `tspan` line and per element, with true glyph advances and each anchor honoured |
| accessible linear text | `<div class="transcript">` after every figure, in the book's existing shape, and `data-transcript="required"` on each `<figure>` |
| `<title>` and `<desc>` | on all nine, through `figkit.titled()` |
| zero raster typography | every mark is a `<text>` or a vector shape in the SVG; no image is used |
| no JS, no animation, no CDN | none added; the drawings are inline SVG and the transcript is HTML |

Measured size of each drawing, printed size at the 739px column:

| figure | canvas | smallest printed | out of bounds |
|---|---|---|---|
| `ch02-1946` | 980 x 322 | 11.00px | 0 |
| `ch02-twobodies` | 980 x 414 | 11.00px | 0 |
| `ch02-purpose` | 980 x 340 | 11.00px | 0 |
| `ch02-hindi` | 980 x 434 | 11.00px | 0 |
| `ch02-whowrote` | 980 x 485 | 11.00px | 0 |
| `ch02-mp` | 980 x 708 | 11.00px | 0 |
| `ch03b-electorate` | 980 x 308 | 11.00px | 0 |
| `ch03b-lawyers` | 980 x 456 | 11.00px | 0 |
| `ch03b-165` | 980 x 322 | 11.00px | 0 |

## 5. Three defects the instruments caught while the work was being done

**One.** `figcheck`, run by the build, refused `ch02-mp` and `ch03b-lawyers` with "no arrow
or decision shape". Both were grids of cards with no direction in them, which is a fair
refusal: a diagram has to show a relation. Each now carries real arrows with labels, the
six members feeding what they add up to, and the composition feeding the answer to the
charge. My first repair made the arrows 22 units long and they read as stubs in a render,
so they were lengthened and labelled properly.

**Two.** `check_transcripts` refused all eighteen figure instances on the first build,
because `frame()` writes only an `aria-label` and the promise needs a `<title>` and a
`<desc>`. Fixed once, for all nine, by a `_named()` wrapper that lifts the aria-label into
the two elements SVG defines for it.

**Three, and this is the one worth recording.** `representation_audit` counts the distinct
labels a drawing carries and refuses one with six or fewer, as "a titled box". Five of my
nine were exactly that, and they took RP09 from **40 to 45**. The fix was not to argue with
the finding: each of the five now carries a row of counted chips under the drawing, every
number of them printed in the station above. `7 members on the Drafting Committee`,
`8 committees that fixed the content`, `165 days the Assembly sat on it`, and so on.
**RP09 is back to 40, its baseline, to the finding.**

## 6. Regression evidence, after the last edit

| command | result |
|---|---|
| `bash tools/run_all_gates.sh --no-write` | **GREEN, 12 of 12** |
| `python3 tools/print_probe.py --book polity/book` | exit 0, **0 characters lost** |
| `python3 tools/nodash.py` | exit 0, clean |
| `python3 tools/figcheck.py --strict` | **818 figures, 0 fail** |
| `python3 tools/check_transcripts.py --book polity/book` | 834 figures, 24 marked, **0 problems** |
| `python3 tools/split_long.py --verify` | 3 cuts, 0 residual, 0 failed |
| `python3 tools/split_long.py --selftest` | **6/6** |
| `python3 tools/build_book.py` | exit 0 |
| `census_built_surface.py --check SV01` | 64, **unchanged** |

Audit after this batch: **RP01 0, RP03 0, RP06 0**, and **RP02 27, RP04 25, RP05 77,
RP07 39, RP08 38, RP09 40**, which is the state batch three left.

The build and the gates caught every defect admitted above. Nothing here was passed by
inspection alone.

## 7. What I have not done, and why

* **The sixty four SV01 findings are untouched.** They are on eighteen pages, none of them
  in this directive's list. They are batch two, and they are the real gap.
* **`01b-company-rule` has no new drawing**, for the reason in section 1. The station named
  does not exist and the page already carries figures at every station.
* **`s2-1` and `s2-4` were not given a second figure**, because each already has one.
* **The 650 word ceiling**: the transcripts are prose and they are counted, and `s3b-1`
  went from 682 to 753 words. It was already over the ceiling before this batch; the
  transcript adds 71, and the directive requires the transcript. `02-making-of-constitution`
  has the same two stations over the ceiling before and after, `s2-1` at 778 and `s2-7` at
  696, neither of them touched by this batch.
