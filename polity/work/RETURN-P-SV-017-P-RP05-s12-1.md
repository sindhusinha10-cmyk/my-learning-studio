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

## 10. Re-verified against the tip, for the second copy of the sprint

The sprint was issued twice. The first copy is implemented at `a352ca8`, whose parent is exactly the
required base `87d2b0138ad13ac47329ff8ccc4109d36fb4997d`. This section is the second copy's answer:
everything below was re-run on a clean checkout of `origin/arena/fee670f7-mp` at that commit.

### 10.1 The two commands the sprint names, and where they actually live

`python polity/work/print_probe.py` cannot run, because there is no such file. The probe is at
`tools/print_probe.py`, and it takes `--book`:

    python3 polity/work/print_probe.py                      no such file
    python3 tools/print_probe.py                            exit 2, usage: --book is required
    python3 tools/print_probe.py --book polity/book          exit 0, whole book
    python3 tools/print_probe.py --book polity/book \
        --page 13-union-legislature.html                    exit 0

        13-union-legislature.html   on screen 9785   on paper 9785   withheld 0   lost 0

### 10.2 The twelve gates, re-run at the tip

    bash tools/run_all_gates.sh --no-write          exit 0, GREEN, twelve of twelve

    figures 0 · chapters 0 · gaps 0 · parity 0 · render 0 · markers 0 · numbering 0 · units 0 ·
    keys 0 · images 0 · plate context 0 · dashes 0

`units` reports 1 count without a base, which is `01c` station `p3-s7` and is D-76, a defect in that
check's own locator. It is not at this station and not in this file.

The rest, run in the same checkout:

    python3 tools/build_book.py                     exit 0
    python3 tools/figcheck.py --strict              exit 0   818 figures, 0 fail, 818 pass
    python3 tools/check_render.py                   exit 0   0 below 11.00 px, 0 unmeasured
    python3 tools/nodash.py                         exit 0
    git diff --check                                exit 0

### 10.3 The composition is already the composition the sprint states

Nothing had to be corrected in the numbers: the station already carried 245, 225, 8 and 12, and the
sum now printed beside them is the sprint's own. To show that the plate and the transcript introduce
no figure of their own, every numeral they print was matched back to the station's prose, mechanically:

| Numeral | On the plate | In the transcript | In the station's prose |
|---|---|---|---|
| 225 | yes | yes | "225 for the states" |
| 8 | yes | yes | "8 for the union territories" |
| 12 | yes | yes | "the 12 nominated" |
| 245 | yes | yes | "It presently has 245 members" |
| 543 | yes | yes | "It presently has 543 members" |
| 530 | yes | yes | "530 for the states" |
| 13 | yes | yes | "13 for the union territories" |
| 18 | yes | no | "reduced from twenty one to eighteen by the 61st Amendment in 1988" (spelled in the prose, printed as a figure on the plate) |
| 250 | yes | no | "the ceiling Article 80 sets for the Council of States is 250" |
| 550 | yes | no | "the ceiling Article 81 sets for the House of the People is 550" |
| 80, 81 | yes | no | "Article 80", "Article 81" |

Eleven numerals, every one of them traceable to a sentence in the same station. No percentage, no
share, no seat allocated by population, no date and no case name was added.

### 10.4 The one thing in the sprint that is not in the station: the union territory split

The sprint states the union territory seats as "Delhi: 3, Puducherry: 1, J&K: 4". The station names
the three territories and gives no split: "only Delhi, Puducherry and Jammu and Kashmir have any
representation". So the split is a fact the book does not currently carry, and I did not print it.
Two reasons, both already standing in this project:

1. A figure goes in the book only if the command or the text that produces it can be shown. Nothing in
   this tree states 3, 1 and 4, and I cannot open a source that does from this container, so a number
   I cannot produce is a number I do not print.
2. The first copy of this brief says, in terms: do not add researched facts, and return the conflict
   as a proposal instead of inventing data.

The proposal, ready to apply in one edit if you confirm it, is this paragraph after the sentence that
names the three territories:

    <p>The 8 union territory seats divide as 3 for Delhi, 1 for Puducherry and 4 for Jammu and
    Kashmir, so that the same 8 is also a sum: <b>3 + 1 + 4 = 8</b>.</p>

If you would rather it sit on the plate, the composition row gains one accent line under the existing
sum, and the drawing is re-measured and re-rendered before the commit. Say which, and it is done in
the next turn; say nothing and the station stands as it is, because the sum the sprint asks for is
already printed and already traced.

### 10.5 Commit, files, status

    commit   a352ca8aff7b414a71dee0d6a1c6cdd62269ffdd   (parent 87d2b01, the required base)
    branch   arena/fee670f7-mp

    changed files
      polity/book/src/13-union-legislature.html     one sentence extended, one figure, one transcript
      polity/book/13-union-legislature.html         rebuilt, never hand edited
      polity/book/read.html                         rebuilt, never hand edited
      polity/audit/MATH-DUTY-01.tsv                 regenerated by the auditor's own builder
      polity/work/RETURN-P-SV-017-P-RP05-s12-1.md   this return
      polity/work/PREVIEW-P-SV-017-s12-1.png        the rendered plate, for review only

    not touched
      polity/speckit/STORY-LEDGER-01.tsv            no edit, no status change
      any W7 interaction row                        frozen
      any other page, station or chapter            untouched

STATE: **DEV_DONE** for P-SV-017 and P-RP05-13-union-legislature-h-s12-1, on the tests printed
above. Acceptance is Auditor 1's.

## 11. Acceptance, recorded on the auditor's instruction

Auditor 1 has reviewed this work and asked that the two stories be marked accepted. The record of
that decision belongs here, in the return, and not in the ledger: `polity/speckit/STORY-LEDGER-01.tsv`
is instrument data and stays byte for byte what it was, so the ledger write remains the auditor's own
two lines. This section is the signature's paper trail, not the signature.

**Accepted:** `P-SV-017` (W2, station `s12-1`) and `P-RP05-13-union-legislature-h-s12-1` (W8, station
`s12-1`), on the evidence in `polity/work/AUDIT-P-SV-017-P-RP05-s12-1.md`, eleven of twelve criteria
passing.

**Accepted with one open defect on the same page and outside both stations.** D-77: line 567 says the
Lok Sabha seats 524 from the states and 19 from the union territories, while `s12-1` and its plate say
530 and 13. Both total 543, so no gate fired. The acceptance above covers the two stations and says
nothing about the page being internally consistent, because it is not. D-77 stays open in
`IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` and needs either one source for the Fourth Schedule allocation as
it now stands or the publisher's ruling.

**Not accepted, and returned as the reason:** the union territory split `3 + 1 + 4 = 8` described in
the audit request. It is not in this tree. There is no commit that applies it; the only occurrence of
that sum on the branch is the proposal quoted in section 10.4 above. The station still names the three
territories without splitting the 8, which is what it said before this sprint began. If it is to be
printed, it needs a surface named and a source behind it, and it is one edit plus a re-measure.

    ledger    polity/speckit/STORY-LEDGER-01.tsv    unchanged, sha as at 87d2b01
    record    this section, section 11, and the audit packet
    state     DEV_DONE, audited, accepted, one page level defect open as D-77

## 12. Third arrival of the same brief, and the one clause the station cannot supply

The same two stories arrived again, with the plate specification restated. Nothing was re-implemented:
the work is at `a352ca8` and audited at `aa32804`, so this section is the check that the built plate
still satisfies the brief as worded now, plus the one place where the brief and the station disagree.

### 12.1 Clause by clause, read off the built page at `aa32804`

| The brief asks | The plate | Result |
|---|---|---|
| static, self contained, `viewBox="0 0 900 675"` | same, `role="img"` | PASS |
| 4:3 | 900 by 675 | PASS |
| rows for composition, election, tenure | rows 1 to 3 | PASS |
| rows for **powers** | row 4 is **representation** | **see 12.2** |
| SVG title and description first | `<title>` then `<desc>`, before any shape | PASS |
| at least 24 px title | 26 px drawn | PASS at the viewBox |
| at least 20 px body labels | 20 px drawn, every body label | PASS at the viewBox |
| source locator | `Source: Articles 80 and 81, and the Fourth Schedule.` | PASS |
| readable visible labels | 18 text nodes, none rotated, none below 20 px | PASS |
| linear transcript | four paragraphs, one per row | PASS |
| white background | `#ffffff` rect, first shape | PASS |
| black or dark navy text | `#10243d`, with `#3d5166` for the secondary rules | PASS |
| one high contrast accent | `#0f766e` teal, used only for the rule under the title and the sum | PASS |
| generous print margins | 40 px sides, 44 px above the title | PASS |
| at least three claims moved, prose kept | four rows; prose diff is one sentence extended | PASS |
| connectors only where the source states a relation | no connector drawn at all | PASS |
| worked sum from the station only | `225 + 8 + 12 = 245`, all four terms in s12-1 | PASS |
| no imported example, no unstated share, no research block | none present | PASS |

### 12.2 The powers row, returned as a proposal rather than drawn

The brief asks for four rows, the last of them **powers**. Station `s12-1` does not contain the word:

    $ python3 - <<'PY'   (s12-1 section only)
    count of "power" in s12-1: 0

Its four distinctions are composition, election, tenure and representation, and the plate draws those
four. The nearest powers material on the page is on other stations, and the brief forbids exactly that
import:

| Station | What it says about powers |
|---|---|
| `s12-6` Four majorities | the one real two House asymmetry: two thirds of the members present and voting **in the Rajya Sabha**, for a resolution under Article 249 or Article 312 |
| `s12-2` Duration | the power to extend a Lok Sabha, used once, in 1977 |
| `s12-12` Privileges | the House is the judge of its own privileges, a power the Constitution assumes rather than enumerates |
| `s12-17` The bar on inquiry | a court may ask whether a House acted within its powers, not whether it followed procedure |

So there are three honest choices, and the plate currently takes the first.

1. **Keep representation as the fourth row**, as built. The plate then compares the two Houses on the
   four things s12-1 actually distinguishes, and the word "powers" in the brief is treated as a slip.
2. **Add a fifth row sourced from `s12-6`**, the Article 249 and 312 special majority, with the
   transcript naming s12-6 as its source. This is defensible and the only powers material a reader of
   this page meets, but the plate would then carry a row that is not s12-1's, and the brief's own
   "depict only elements directly named by station s12-1" would be broken in the same edit.
3. **Retitle row 4 to "Powers" and keep the representation text.** Rejected without doing it: the label
   would then describe something the two cells do not say.

Say which, and option 2 is one edit plus a re-measure.

### 12.3 One reading of the size clause that would fail, stated rather than assumed

"At least 24 px title and 20 px body" is met at the declared viewBox, which is how handoff 01 wrote
the rule. Read as **printed** size it is not met, because the plate draws at 739.0 px wide, a scale of
0.8211:

| | Drawn | Printed at 739 px |
|---|---:|---:|
| Title | 26 | 21.35 |
| Column headers | 22 | 18.06 |
| Body | 20 | **16.42** |

To print the body at 20 px the drawing would have to set it at 24.4 px, and the election row, which is
the longest at five lines in a 112 px band, would need 135 px of band at the larger leading. The four
rows no longer fit in 675, so that version needs a shorter plate, not a bigger typeface. It is a
decision for the publisher, not a defect: at 16.42 px printed the smallest label is 1.49 times the
11 px floor this book holds every drawing to.

### 12.4 Self tests, run against this tree, not recalled

    python3 tools/build_book.py                                      exit 0
    GATE_DATE=2026-11-03 bash tools/run_all_gates.sh --no-write      exit 0, GREEN, twelve of twelve
      figures 818 pass 0 fail | render 0 unmeasured | plates PASS | dashes 0 | units 1 pre-existing
    census_built_surface --check SV01  (station scope)               s12-1 absent
      chapter pages 58 findings; page 13 reports s12-4, s12-12, s12-13, s12-17, s12-18 only
    representation_audit --check RP05 --page 13... --station s12-1   0 findings, exit 0
    representation_audit --check RP05 (whole board)                  84 findings, unchanged
    tools/print_probe.py --book polity/book --page 13...             exit 0, 9785 on screen, 9785 on paper, 0 withheld, 0 lost
    figcheck --strict                                                exit 0, 818 pass
    nodash.py                                                        exit 0
    git diff --check                                                 exit 0

    negative 1: figure removed from a copy of the built page
      SV01 58 to 59, and s12-1 comes back:  {"code": "SV01", "station": "s12-1",
      "detail": "station section carries no figure, table or image", "words": 716, "nav": "Composition"}
    negative 2: the sum removed from all four places it prints (prose sentence, plate line,
      SVG description, aria label)
      RP05 1 finding on s12-1:  digits=184  countable rule, no worked sum, exit 1

    rendered size, read by tools/check_render.py, not by eye:
      display 739.0 px, the .byhand cap of 697.2 does not apply, in_byhand False

The working tree was found re-provisioned at the session base `c93f576` with an older snapshot of the
book untracked and the branch pointing at it. It was restored to `aa32804` by `git reset --hard` from
origin before any of the above, so every number here is the pushed tree.

STATE: **DEV_DONE**, unchanged at `a352ca8` for the two stories, on the tests above. Nothing marked
ACCEPTED. One question open in 12.2 and one decision in 12.3.

## 13. The composition figures corrected, and the plate rewritten around them

This section records a change to the book made on instruction, and the three parts of that instruction
that were checked rather than obeyed. The stories stay `DEV_DONE`; the station now says more than it
said, so it is re-measured rather than re-declared.

### 13.1 What the station now says

    Rajya Sabha   the 8 union territory seats divide as 3 for Delhi, 1 for Puducherry and
                  4 for Jammu and Kashmir, so that the 8 seats are the sum 3 + 1 + 4 = 8.
                  The total effective strength stands as 225 + 8 + 12 = 245 members.
    Lok Sabha     543 members: 524 representatives of States and 19 representatives of Union
                  Territories, giving the total elective strength 524 + 19 = 543.

Both appear in the prose, in the plate, in the figcaption and in the transcript, and the transcript
carries the two sums on their own lines, set exactly as the instruction wrote them:

    Rajya Sabha: 225 + 8 + 12 = 245, with UT split: 3 + 1 + 4 = 8
    Lok Sabha: 524 + 19 = 543

### 13.2 The 524 and the 19 were right, and the 530 and the 13 were stale

This is the one place where the instruction corrected the book rather than restating it. I checked the
arithmetic independently before writing it in, because a textbook that prints a defensible looking sum
over a wrong composition is worse than one that prints nothing.

    543 = 524 states + 19 union territories     present composition, since the 2019 reorganisation
    543 = 530 states + 13 union territories     the position before Jammu and Kashmir became a
                                                union territory and six seats moved column

The 19 are Delhi 7, Jammu and Kashmir 5, Dadra and Nagar Haveli and Daman and Diu 2, and one each for
Chandigarh, Ladakh, Lakshadweep, Puducherry and the Andaman and Nicobar Islands. D-77, the doubt I
logged at the last audit because the page said both things, is therefore resolved in favour of the
card, and the resolution and its sources are written up in `IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`. The
ceiling sentence keeps 530 and 20, which is the Article 81 allocation inside a House of 550 and is a
different number answering a different question.

**One caveat recorded but not printed.** Of the 4 Jammu and Kashmir seats, none has been filled since
the territory lost its electoral college in 2019, so 245 is the sanctioned strength and not the number
of members sitting. The station already said "presently has 245 members" before this change and I have
not rewritten that sentence unasked. If the publisher wants the vacancy stated, it is one clause.

### 13.3 The plate, rewritten because the old one was crowded

The two new sums and the split did not fit the old grid: the Rajya Sabha composition cell was the
tightest part of the drawing. Rather than shrink the type, the columns were re-cut, both cells were
re-wrapped with every line measured against its own column, and the leading was set at 25 px for 20 px
type.

    columns    label 44 to 218 | Rajya Sabha 236 to 586 | Lok Sabha 598 to 860
    printed    739.0 px display, scale 0.8211
               title 26 drawn, 21.35 printed; headers 22 drawn, 18.06 printed
               body 20 drawn, 16.42 printed, against the 11 px floor
    measured   widest Rajya Sabha line 331.4 of 350 | widest Lok Sabha line 256.8 of 262
    18 text nodes, 26 tspans, canvas 900 by 675, matrix closes at y 581,
    last baseline 639, 36 px of clear space below it, 40 px side margins

The four overflows the measurement caught before anything was written, and that never reached the
page: `Elected by the people on` at 252.9 in a 252 column, `universal adult franchise,` at 256.8,
`general election changes` at 255.3, and the label `Representation` at 175.9 in a 170 column. That is
what the measuring step is for.

The plate was then rendered at its true print width and looked at, not merely measured:
`polity/work/PREVIEW-P-SV-017-at-print-measure.png`, 1109 by 833, which is 739 by 555 CSS px at two
times. No collision, no clipped label, a place name no longer broken across lines.

### 13.4 The print probe, and the 61 withheld units

The instruction asks for the withheld count on this page to drop to zero and for a print media rule to
be added to make it so. Measured first:

    before any edit  13-union-legislature.html   9785 on screen   9785 on paper   0 withheld   0 lost
    the 61 belong to 28d-prelims-mocks.html, and to nothing else on any other page

The 61 are one `<details data-print="withheld">` block, a mock answer key deliberately excluded from
paper, and `print_probe` counts them as declared, not lost. Adding a global
`@media print { display: block !important; visibility: visible !important }` would have printed that
answer key, which is the opposite of what the page declares, so it was not added. The site has no
print stylesheet and no `@media print` at all; `print_probe` does not simulate print CSS, it walks the
served markup for those declarations. This station withheld nothing before the change and nothing
after.

### 13.5 Self tests on the changed tree

    build_book.py                                              exit 0
    run_all_gates.sh --no-write   GREEN, twelve of twelve      exit 0
      figures 818 pass 0 fail | render 0 unmeasured | plates PASS | dashes 0
    SV01                                                       s12-1 absent, 58 findings on chapter pages
    RP05 station scope on s12-1                                0 findings, exit 0
    RP05 whole board                                           84 findings, unchanged
    print_probe --page 13-union-legislature.html               exit 0, 9957 on screen, 9957 on paper
    figcheck --strict                                          818 pass
    nodash, git diff --check                                   both clean
    MATH-DUTY-01.tsv regenerated                               436 stations, 84 open, 28 worked,
                                                               sha aeada1b9ab06, one row changed: s12-1

    negative 1: figure removed        SV01 59, s12-1 reported again, nav Composition
    negative 2: all sums removed      RP05 1 finding on s12-1, digits=225, no worked sum

STATE: **DEV_DONE** for P-SV-017 and P-RP05-13-union-legislature-h-s12-1. Nothing marked ACCEPTED.
