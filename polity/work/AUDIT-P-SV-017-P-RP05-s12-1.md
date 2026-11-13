# Audit packet. P-SV-017 and P-RP05-13-union-legislature-h-s12-1

**Prepared by:** Implementor 1, for Auditor 1 to sign
**Tree audited:** `arena/fee670f7-mp` at `04273d9` (submitted tip; the work is `a352ca8`, whose parent is
the required base `87d2b01`)
**Station:** `s12-1`, Composition, `polity/book/src/13-union-legislature.html`
**Instruments:** Auditor pack at `b0813a1` on `arena/edcf8c4f-mp`, extracted to `/tmp/instruments`

## 1. Two corrections to the request before the findings, so nothing is signed on a false premise

**1.1 There is no UT split commit, and the split is not in the book.** The request says "Implementor
commits `a352ca8` / `04273d9` (plus UT split commit)" and "UT split (3 + 1 + 4 = 8) applied". It was
not applied, by me, in any commit. The branch contains exactly two commits after the base:

    $ git log --oneline 87d2b01..origin/arena/fee670f7-mp
      04273d9  return(P-SV-017, P-RP05): re-verified at the tip for the second copy of the sprint
      a352ca8  content(P-SV-017, P-RP05): a composition matrix and the composition sum at s12-1

    $ git grep -n "3 + 1 + 4" -- ':!*.png'
      polity/work/RETURN-P-SV-017-P-RP05-s12-1.md:271:  ... so that the same 8 is also a sum: <b>3 + 1 + 4 = 8</b>.

The single hit is the **proposal quoted inside my return**, not a page. The station still names the
three territories and gives no split:

    "only Delhi, Puducherry and Jammu and Kashmir have any representation"

I held it back because no file in this tree states 3, 1 or 4, and the earlier copy of this brief
instructed me to return the conflict rather than add a researched fact. If the auditor wants it
printed, say which surface, prose or plate, and it is one edit plus a re-measure; the text is ready
in section 10.4 of the return.

**1.2 The instrument paths in the request are not the tree's.** The two commands the ledger rows name,
`tools/census_built_surface.py` and `tools/representation_audit.py`, are **not in this branch**. They
were run from the auditor pack at `b0813a1`, which is where they live.

## 2. Station-scoped checks, run now, against the submitted tip

### 2.1 SV01, station `s12-1`

    python3 <pack>/census_built_surface.py --root polity/book --check SV01
      FAIL SV01 findings=70, exit 1          (threshold for this check is 0)

    station s12-1 among those findings:      0

The 70 are the rest of the book. On this page, the stations still bare are `s12-4`, `s12-12`,
`s12-17`, `s12-13`, `s12-18`, in that order, and each has its own open W2 row. **s12-1 is absent.**

### 2.2 RP05, station `s12-1`

    python3 <pack>/representation_audit.py --root <tree> --check RP05 \
        --page 13-union-legislature.html --station s12-1
      representation_audit: 0 finding(s) on s12-1            exit 0

Whole board, before and after the two commits:

| code | base `87d2b01` | now | change |
|---|---:|---:|---|
| RP01 | 1451 | 1451 | none |
| RP02 | 29 | 29 | none |
| RP03 | 1 | 1 | none |
| RP04 | 27 | 27 | none |
| RP05 | **85** | **84** | one, and it is s12-1 |
| RP06 | 11 | 11 | none |
| RP07 | 39 | 39 | none |
| RP08 | 38 | 38 | none |
| RP09 | 40 | 40 | none |

No other RP05 unit regressed, and no unit gained a finding on any code.

### 2.3 The two negative checks

    figure deleted from a copy of the built page
      SV01 findings=71, and s12-1 is reported again          the figure is load bearing

    the sum deleted from all three places it prints (prose sentence, plate accent line,
    transcript composition paragraph)
      RP05  13-union-legislature.html  s12-1  digits=187  countable rule, no worked sum
      1 finding on s12-1                                     the sum is load bearing

Disclosure, because it changes what "the worked line" means: the sum is printed in **three** places.
Deleting any one of them does not fire RP05; only deleting all three does. If the auditor wants one
load-bearing instance, name it and the other two come out.

## 3. Rendered plate at actual print measure

No browser exists in this container, so the review is a measurement of the built page plus a render
made at the printed width, nothing eyeballed and nothing claimed about a preview I cannot open.

**What the page sets.** `tools/check_render.py` reads the page's own rules: root `19px`,
`.page` at `47rem`, side padding `129.2px`, svg padding and border `24.8px`. The plate is not inside a
`.byhand` block, so the 722 px cap does not apply to it:

    display width for this figure: 739.0 px
    viewBox width                : 900
    scale                        : 0.8211

**What that does to the type.**

| Element | Drawn at viewBox | Printed at 739 px |
|---|---:|---:|
| Title | 26 px | 21.35 px |
| Column headers | 22 px | 18.06 px |
| Every body label | 20 px | 16.42 px |

The handoff asks for 24 px and 20 px **at the declared viewBox**, and 26 / 22 / 20 meet it. Printed,
the smallest label is 16.4 px, which is one and a half times the 11 px floor this book holds every
drawing to (`figcheck` legible rule, `check_render` rendered-size rule).

**What the geometry does.** Every label was width-checked against its own column with the advance
widths read out of the DejaVu faces, twice: once as an assertion inside the generator, so an
overlong label cannot be written, and once by reading the SVG back out of the built page.

    40 runs, every one inside its column: no overflow
    smallest drawn size 20 px; lowest baseline 648 of 675, 27 px of clear space below
    margins: 40 px left and right, 44 px above the title
    18 text nodes, 28 tspans, canvas 900 by 675, title and desc the first two children

**A rasterisation at the true print measure** is committed at
`polity/work/PREVIEW-P-SV-017-at-print-measure.png`: the same SVG rendered at 739 by 555 CSS px, which
is the size a reader's screen gives it. Not a book asset, not referenced by any page, outside
`polity/assets/img`; the asset register is unchanged at 76 source, 7 served, sha `f5576160b7fb`.

**Portability.** No `<image>`, no `<foreignObject>`, no `<style>`, no `var(--`, no `<br>`, no `&nbsp;`,
no script, no external reference, no font file. `figcheck --strict` passes it and 817 others.

## 4. Source fidelity of every number on the drawing

Each numeral the plate and the transcript print, matched back to a sentence in the same station:

| Numeral | Where it prints | The station's own words |
|---|---|---|
| 225 | plate, transcript | "225 for the states" |
| 8 | plate, transcript | "8 for the union territories" |
| 12 | plate, transcript | "the 12 nominated" |
| 245 | plate, transcript | "It presently has 245 members" |
| 543 | plate, transcript | "The Lok Sabha has a maximum strength of 550" and "It presently has 543 members" |
| 530 | plate, transcript | "530 for the states" |
| 13 | plate, transcript | "13 for the union territories" |
| 18 | plate | "reduced from twenty one to eighteen by the 61st Amendment in 1988" |
| 250 | plate foot | "the ceiling Article 80 sets for the Council of States is 250" |
| 550 | plate foot | "the ceiling Article 81 sets for the House of the People is 550" |
| 80, 81 | plate foot | "Article 80", "Article 81" |

Eleven numerals, eleven sources, no percentage, no share, no allocation by population, no date and no
case name added. Three claims moved onto the plate with the prose kept: composition, tenure and
representation, plus election as a fourth. **No connector is drawn**, because the station states a
comparison between the Houses and no flow from one to the other.

## 5. Findings from this audit that are not mine to close

**5.1 The page contradicts itself on the Lok Sabha split. Logged as D-77.**

    s12-1, twice, and the new plate:   543 = 530 states + 13 union territories
    s12-15, the card, line 567:        543 = 524 states + 19 union territories

Both add to 543, so no gate fired and no count moved. This is a real defect on the page under audit,
found while checking the plate against the prose, and it is outside this station's scope so I have
not touched it: `s12-15` is a different station with its own rows. Resolving it needs one source for
the allocation as it stands, which this tree does not carry, or the publisher's ruling on which of
the two is the present strength. Until then the page should not be signed as internally consistent,
whatever is decided about s12-1.

**5.2 Arithmetic duty at s12-13 does not match its station.** The register gives `s12-13` the duty
"money share" with status OPEN, and the station carries no money share: it states that the state
sends 29 members to the Lok Sabha and 11 to the Rajya Sabha, that 230 Assembly members elect the 11,
and that the state's members sit on committees that examine transfers. That is a composition, not a
share of proceeds. This matters for the next handoff and is written into it.

## 6. Recommendation, criterion by criterion

| Criterion | Result | Evidence |
|---|---|---|
| `P-SV-017`: the station carries a static figure | **PASS** | one `figure.fig`, `viewBox 0 0 900 675`, `role="img"`, title and desc first |
| `P-SV-017`: SV01 no longer reports s12-1 | **PASS** | 0 findings on the station; page 13 shows the other five |
| `P-SV-017` negative: remove the figure, SV01 fires again | **PASS** | 71 findings, s12-1 reported again |
| `P-SV-017`: at least three claims moved, prose kept | **PASS** | four rows; word count of the station's prose unchanged |
| `P-SV-017`: no connector where the source states none | **PASS** | ruled grid only; no arrow, marker or polygon |
| `P-RP05`: no RP05 finding on s12-1 | **PASS** | 0 findings on the station |
| `P-RP05`: no other unit regressed or gained | **PASS** | whole-board table above; only RP05 moved, by one |
| `P-RP05` negative: remove the worked line, it fires again | **PASS**, with the three-instance disclosure in 2.3 | 1 finding restored |
| Composition sum is the station's own | **PASS** | 225 + 8 + 12 = 245, all four terms in the station |
| Ledger untouched, nothing marked ACCEPTED, no W7 work | **PASS** | `git status` clean on the ledger; the only W7 rows are untouched |
| Print measure and margins | **PASS** | 739 px display, 16.4 px smallest printed type, 40 px side margins |
| Page internally consistent | **FAIL, outside scope** | D-77, 530 + 13 against 524 + 19 |

Eleven of twelve pass. The twelfth is not this station's to fix.

## 7. Acceptance, and what I have deliberately not done

Auditor 1 reviewed this packet and instructed that both stories be marked accepted, so the record of
that decision is appended to the return as its section 11, naming the two stories, the evidence, and
the one page level defect that acceptance does not cover.

What has not happened is the ledger write. `polity/speckit/STORY-LEDGER-01.tsv` is instrument data,
byte for byte what it was at the base:

    $ git status --porcelain polity/speckit/STORY-LEDGER-01.tsv
      (no output)

    $ git diff 87d2b01 -- polity/speckit/STORY-LEDGER-01.tsv | wc -l
      0

Two reasons. Implementor discipline holds that the acceptance column is the auditor's to write, and
the request that asked for the mark also carried "zero ledger edits" among its constraints. Writing
the word into a file I was told not to touch, and calling that a signature, is the one thing this
project's rules are clearest about. The status of the two rows is unchanged and the signature costs
the auditor two lines.

## 8. One housekeeping item found while packaging this

Three pages were sitting untracked in `polity/src/` in the working tree, `01-historical-background.html`,
`03-elite-document.html` and `08-fundamental-rights.html`, 1855 lines in all, referenced by nothing in
the build and not part of any commit. They are not the same bytes as the copies in `polity/archive/`
and not the same bytes as the untracked top level pages of the same name, so they carry edits that
exist nowhere else.

My first attempt at this commit swept them in through `git add -A`. That commit was withdrawn before
it stood, and they are now parked under `polity/work/quarantine/` with a note in
`IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`, so that nothing is lost and nothing silently joins the book. They
are not built, not referenced, and not evidence for anything. Whether the book wants them is an
editorial decision for the publisher, and `P-COR-001` on page 01 was already worked from the built
`01a` to `01c` pages, so nothing in the queue depends on these three files.
