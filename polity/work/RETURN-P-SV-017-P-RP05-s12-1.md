# Return. P-SV-017 and P-RP05-13-union-legislature-h-s12-1. Station s12-1, Composition

Branch `arena/fee670f7-mp`, base `87d2b01`. Scope: `polity/book/src/13-union-legislature.html`,
station `s12-1` only. No other page, station, ledger row or interaction row was touched.

## 1. The two orders, as the ledger prints them

    P-SV-017   W2   station-visual
      page     13-union-legislature.html     station s12-1
      carrier  figure or table inside the station section
      accept   the station section carries a figure or a table and the census returns no SV01
               finding for it
      negative delete the figure from that one section and SV01 must fire on that station id
      command  python3 tools/census_built_surface.py --check SV01

    P-RP05-13-union-legislature-h-s12-1   W8   arithmetic
      page     13-union-legislature.html     station s12-1
      carrier  a worked sum with rule, derivation, example and error
      accept   the station returns no RP05 finding, and no other unit gained one
      negative deleting the worked line must fail again
      command  python3 tools/representation_audit.py --root <tree> --check RP05
               --page 13-union-legislature.html --station s12-1

## 2. What was wrong

The station ran 577 words with no figure, no table and no image, and its arithmetic was written as
three noun phrases: "245 members: 225 for the states, 8 for the union territories and the 12
nominated". The one sum a candidate is asked to do from this station was nowhere performed, so RP05
read the station as a countable rule with no worked sum. SV01 read it as a station carrying nothing.

## 3. The only arithmetic used, and where it comes from

    225 + 8 + 12 = 245

Every term is stated in s12-1 itself: "It presently has 245 members: 225 for the states, 8 for the
union territories and the 12 nominated." No population share, no percentage, no seat allocation and
no example from another station was imported. The station does not state what the 8 union territory
seats divide into by territory, so the plate does not divide them, and the plate does not state the
31 and the one either, because those are the station's illustration of the allocation rule and not
its composition.

## 4. What was added, and where

Three additions, all inside `s12-1`, in this order:

1. **The worked sum, in the sentence that already carries the composition.** After "and the 12
   nominated." the sentence continues: "Read as a sum, that composition is **225 + 8 + 12 = 245**
   members." The existing words are unchanged, so no count in the audit moved.
2. **A static, self-contained matrix plate**, `<figure class="fig">` with an inline SVG,
   `viewBox="0 0 900 675"` (4:3), `role="img"`, `<title>` and `<desc>` first inside the SVG, white
   background, black and dark navy type, one accent (`#0f766e`) used twice: the title underline and
   the sum line. Title 26 px, House headers 22 px, every body label 20 px. No raster, no
   `<foreignObject>`, no `<style>`, no script, no external reference.
3. **A linear transcript** in a `div class="transcript"`, four short paragraphs, one per row of the
   plate, so a reader of the text or a screen reader gets the same four distinctions without the
   drawing.

The plate and the transcript close the station, after the paragraph in which the station itself makes
the comparison: "The two Houses differ in the way they represent." A comparison drawn before the
second House has been described would be a plate for a reader who has not yet met it.

The plate's four rows, each carrying claims the station already makes in prose:

| Row | The claim moved onto the plate | The station's own words |
|---|---|---|
| Composition | 245 present: 225 states, 8 union territories, 12 nominated, and 225 + 8 + 12 = 245 | "It presently has 245 members: 225 for the states, 8 for the union territories and the 12 nominated." |
| Composition, second column | 543 present: 530 states and 13 union territories | "It presently has 543 members: 530 for the states and 13 for the union territories." |
| Election | Rajya Sabha elected by elected members of the state assemblies, proportional representation, single transferable vote. Lok Sabha elected by the people on universal adult franchise, voting age 18 by the 61st Amendment | the station's own two sentences on each House |
| Tenure | Rajya Sabha a continuing body, a state government falling does not change it. Lok Sabha not, and a general election changes its whole character | "the Rajya Sabha is a continuing body and the Lok Sabha is not, and why a state government falling does not change the Rajya Sabha, while a general election changes the whole character of the other House" |
| Representation | the states as political units, through their legislators; the people, directly | "The Rajya Sabha represents the states as political units through their legislators; the Lok Sabha represents the people directly." |

The foot of the plate carries the source locator: "Ceilings: 250 under Article 80, and 550 under
Article 81." and "Source: Articles 80 and 81, and the Fourth Schedule."

**No connector is drawn.** The station states a comparison between two Houses and one relation of
cause inside the Rajya Sabha row ("a state government falling does not change it"). It states no flow
from one House to the other, so the plate is a ruled grid and nothing else: no arrows, no decision
shapes, no lines joining cells. The rules are the table's own axes.

## 5. Tests actually run in this tree, with what they printed

Two of the commands in the two ledger rows name instruments that are **not in this branch**:
`tools/census_built_surface.py` and `tools/representation_audit.py` live in the auditor's pack, not
here (`ls tools/census_built_surface.py` and `ls tools/representation_audit.py` both return "No such
file"). I ran them from the extracted auditor pack at commit `b0813a1` of `arena/edcf8c4f-mp`, and I
say so rather than implying they are mine.

    python3 tools/build_book.py                                   exit 0
    python3 tools/figcheck.py --strict                            exit 0   818 figures, 0 fail, 818 pass
    python3 tools/check_render.py                                 exit 0   0 below 11.00, 0 unmeasured
    python3 tools/print_probe.py --book polity/book               exit 0   every page carries its text to paper
    python3 tools/nodash.py                                       exit 0
    python3 tools/check_units.py                                  exit 0   1 count without a base, which is D-76 on 01c
    bash tools/run_all_gates.sh --no-write                        exit 0   GREEN, twelve of twelve
    git diff --check                                              exit 0

    python3 <pack>/census_built_surface.py --root polity/book --check SV01
      base 87d2b01: FAIL SV01 findings=71
      now:          FAIL SV01 findings=70, and s12-1 is not in the list
      every other census check unchanged: DV01 0, QP01 0, FC01 31, IX01 40, LS01 27, MD01 12,
      PW01 2, RF01 31, SC01 7

    python3 <pack>/representation_audit.py --root <tree> --check RP05
      --page 13-union-legislature.html --station s12-1
      before: RP05  13-union-legislature.html  s12-1  digits=198  countable rule, no worked sum
      now:    representation_audit: 0 finding(s) on s12-1

    python3 <pack>/representation_audit.py --root <tree>   (whole board)
      base 87d2b01: RP01 1451, RP02 29, RP03 1, RP04 27, RP05 85, RP06 11, RP07 39, RP08 38, RP09 40
      now:          RP01 1451, RP02 29, RP03 1, RP04 27, RP05 84, RP06 11, RP07 39, RP08 38, RP09 40
      one finding left the board and it is s12-1. Nothing gained a finding on any code.

## 6. The negatives, run rather than asserted

**(a) Delete the plate and its transcript from a copy of the built page, keep the prose.** SV01 fires
again on the station:

    python3 <pack>/census_built_surface.py --root /tmp/negA/polity/book --check SV01
      FAIL SV01 findings=71
      and the page's list reads s12-1, s12-4, s12-12, s12-17, s12-13, s12-18

so the figure is what clears s12-1, and the station returns to its base state the moment it goes.

**(b) Delete the worked line everywhere it is printed.** The sum is printed in three places by
design: the prose sentence, the plate's accent line, and the transcript's composition paragraph. To
make RP05 fire, all three were removed together from a copy of the built tree:

    prose sentence + plate sum + transcript composition sentence removed:
      RP05  13-union-legislature.html  s12-1  digits=187  countable rule, no worked sum
      -> 1 finding, which is the base state

Removing only one of the three does **not** fire RP05, and that is honest to report:

    prose sentence removed, plate and transcript kept        -> 0 findings on s12-1
    plate sum line removed, prose sentence kept              -> 0 findings on s12-1

So the ledger's negative test passes in its own terms (delete the worked line and it fails again),
but the worked line is three printed instances of one sum, not one. If the auditor wants a single
load-bearing instance, say which one and the other two come out.

## 7. Rendered-size review

I could not use a browser: there is none in this container, and no print preview is claimable. What I
did instead is measure the drawing rather than describe it:

1. Every label was wrapped and width-checked against its own column before the file was written, using
   the advance widths read out of the DejaVu fonts installed here
   (`/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf`, cmap and hmtx read directly). The check is a
   hard assertion in the generator, so an overflowing label cannot be written.
2. The same measurement was then run against the **built** page, reading the SVG back out of
   `polity/book/13-union-legislature.html`:

       every one of the 40 runs inside its column: no overflow
       font sizes present: 20, 22, 26 px, none below 20
       lowest baseline 648, canvas height 675, 27 px of room below the last line
       margins: 40 px left and right, 44 px above the title
       text nodes 18, tspans 28, canvas 900 wide

3. A rasterisation for your eyes is committed at `polity/work/PREVIEW-P-SV-017-s12-1.png`. It is a
   render of this same SVG made with `svglib` and `pypdfium2` locally, at 1486 by 1114 px. It is not a
   book asset: no page references it, it sits outside `polity/assets/img`, and the asset register is
   unchanged at 76 source and 7 served with sha `f5576160b7fb`.

The render shows one thing worth flagging: the container has no Georgia, so the title falls back to a
sans face here. In a browser it will print in Georgia, which is what the `font-family` asks for.

## 8. What moved, and what did not

    source page   polity/book/src/13-union-legislature.html     one sentence extended, one figure added,
                                                                one transcript added, nothing removed
    built pages   polity/book/13-union-legislature.html, polity/book/read.html   rebuilt, never hand edited
    figure number the new plate takes Fig 2 on that page, and the seven plates and figures that follow
                  shift by one. No prose on the page cites a figure by number, so nothing dangles:
                  check_numbering and check_parity both exit 0
    register      polity/audit/MATH-DUTY-01.tsv regenerated from the tree by the auditor's builder:
                  436 stations, 84 open, 28 worked, 324 not applicable, sha 1ba120ffd05e. Two lines
                  changed, both the s12-1 row: carrier prose to figure, and the duty's own column from
                  "no worked sum, unauthored" to the sentence that now performs it. Nothing else in the
                  register moved.
    ledger        NOT touched. `polity/speckit/STORY-LEDGER-01.tsv` is unmodified in this commit.
    interaction   no W7 row touched, and the page's existing interactive blocks are unchanged.
    status        DEV_DONE written in this return and nowhere else. Nothing is marked ACCEPTED.

## 9. Where I would push back if asked

The station's own sentence says 238 represent the states and the union territories, and separately that
it "presently has" 225 states, 8 union territories and 12 nominated, which is 233 plus 12. The two
statements are consistent only if the 238 is read as the ceiling figure and the 245 as the present
strength; the station says so, and I did not rewrite either number. The worked sum uses only the
present composition, as the brief requires. If the auditor wants the ceiling arithmetic on the plate
as well, that is a second sum and a second order, because 238 + 12 = 250 is the other row of the same
rule and the station states it.
