# Return. Chapter 13, final implementation contract

**Branch** `arena/fee670f7-mp`. **Base** `e3a9937`. **One report, one completion commit.**
**Prepared by** Implementor 1 for Auditor 1 on `arena/edcf8c4f-mp`.

## 1. Plan, and what the queue actually contained

The 37 ledger rows for `13-union-legislature.html` were reconciled against the instruments before any
edit, and the queue's own labels proved unreliable in both directions. Measured at the base:

| Row | Kind | Base state | Now |
|---|---|---|---|
| `P-SV-017` (s12-1) | W2 | accepted, do not reopen | untouched |
| `P-SV-018` s12-4, `P-SV-019` s12-12 | W2 | SV01 open | **closed** |
| `P-SV-020` s12-17, `P-SV-022` s12-18 | W2 | SV01 open | **closed** |
| `P-SV-021` s12-13 | W2 | open | **closed** |
| `P-RP01-13-union-legislature-h` | W8 prose | 59 findings on the page | **0** |
| `P-RP05-…-s12-13` | W8 arithmetic | 1 finding | **0** |
| `P-RP05-…-s12-10` | W8 arithmetic | 1 finding | **0** |
| `P-RP05-…-s12-15` | W8 arithmetic | 1 finding | **0** |
| `P-RP02-13-union-legislature-h` | W8 structure | 1 finding, 1 list on the page | **0**, three lists |
| `P-RP04-13-union-legislature-h-s12-5` | W8 figure | 2 generic figures | **0** |
| `P-LS01`, `P-FC-017`, `P-IX01`, `P-RF01` | W6, W4, W7, W5 | 0 findings on this page | 0, unchanged |
| `P-RP07` | W8 raster | 1 finding | **open, blocked** |
| `P-RP08` | W8 interaction | excluded by the contract | not attempted |
| `P-BP-12` | W3 | no tool, no blueprint | **blocked** |

Nothing accepted was reopened. `s12-1` was not edited in this commit.

## 2. s12-13, the pair the contract is built around

**The W8 is delivered, not proposed.** The duty the auditor named, seat composition or seat share, is
now worked in the station and cited to the two official instruments.

**The sourced split, and where it was read.** The First Schedule to the Representation of the People
Act, 1950, *See* section 3, entry 14, prints Madhya Pradesh as `29 | 4 | 5 | 29 | 4 | 6` across its
six columns. Columns 5 to 7 are the figures under the Delimitation of Parliamentary and Assembly
Constituencies Order, 2008: **29 total, 4 reserved for the Scheduled Castes, 6 reserved for the
Scheduled Tribes**. The Schedule states in footnote 1 that it was substituted by Act 10 of 2008,
section 8, which is what those columns are.

    locator   Representation of the People Act, 1950 (Act 43 of 1950), section 3 and the
              First Schedule, States entry 14, columns 5 to 7
    opened    the Act's text as published on a Government of India court server
              (thc.nic.in/Central Governmental Acts/Representation of the People Act, 1950..pdf),
              which carries the Schedule in full

The 29 also answers the Lok Sabha composition used at s12-1: the Schedule's 28 States rows and 8 union
territory rows total 543, of which the territories are 19.

**The worked item, in the station:** `19 + 4 + 6 = 29`, with the rule stated first, an explicit
statement that a reserved seat is counted inside the total, a short example, and the common error
named: reading the reserved seats as additional, so that 29 + 4 + 6 = 39. The reserved part is given
with its base and operation, `4 + 6 = 10` and `10 / 29 = 34.48 per cent` of the state's Lok Sabha
allocation. The Rajya Sabha's **11** stays a separate allocation throughout and is never added to the
29. No money share, no monetary amount, no Finance Commission term, no fiscal percentage.

**The unsupported inference is gone.** "Enough to matter in a close vote and not enough to decide one"
has been removed from the prose, from the plate, from the SVG description, from the figcaption and from
the transcript. What remains is the neutral, source-backed percentage: 29 of 543, about 5.3 per cent.
The page now says what the figure is and stops.

**The plate was re-measured for the wider first row.** Columns at 44 to 218, 236 to 586 and 598 to 860,
body 20 px on 24 px leading, 18 text nodes, 27 tspans, matrix closing at y 570, last baseline 628, 47 px
below it. It was rendered at 739 px and inspected; the reservation lines fit their column with 331.4
of 350 at the widest.

## 3. The four stations that had no figure

Each was given one static, self-contained 4:3 matrix at `viewBox="0 0 900 675"`, built from a single
measured generator so the four cannot drift apart, and each carries a title, a description, an
aria-label, a source strip, a figcaption and a linear transcript.

| Station | Title | Rows | Drawn numerals, all from the station |
|---|---|---|---|
| `s12-4` Presiding officers | The Speaker and the Chairman | who holds it, how removed, while vacant, the quorum | 67(b), 91, one tenth |
| `s12-12` Privileges | Privileges, and where they stop | freedom of speech, publication, what it covers, not sovereignty | 105, 194, 368 |
| `s12-17` The bar on inquiry | The bar on inquiry by courts | where it applies, what is barred, officers protected, where it ends | 122, 212, 2007 |
| `s12-18` The Indian Parliamentary Group | The Indian Parliamentary Group | what it is, who belongs, what it does, why the Speaker | 1949 |

Every label was measured against its own column with `tools/platekit.py` before it was drawn, and the
label column is sized from the longest label in each drawing rather than fixed, because "Officers
protected" at 20 px is 172 px and a fixed 170 px column had refused it. The four were rendered at print
measure and looked at as a set before being spliced in.

**A defect this turn created and then fixed, recorded because it reached the tree.** The first splice
used `str.rfind('</div>')` to find each station's end. Two of the four stations are not wrapped in a
`div`, so `rfind` returned -1 and the insert cut a character off the next heading, producing `<h2<figure`
in four places. The audit caught it: RP01 rose to 468 words on one paragraph because four stations had
merged. The headings were rebuilt and every block moved to the end of its own station, which restored
all 19 station ids in order and took RP01 back to 0. The lesson is recorded here rather than buried: a
positional insert needs a verified anchor, not an assumed one.

## 4. RP01, the eight findings and then the rest of the page

The station's eight were cleared by breaking paragraphs at logical points: the reservation material
became its own paragraphs, and MP 2, 3, 4, 5 and 6 were split where a sentence ends and a new subject
begins. No claim, number or source locator was dropped.

The page as a whole was 59 findings, not eight, once measured properly. Fifty-three more were split the
same way, by a script that refuses to write if the word sequence changes: it compares the token stream
before and after and aborts on the first divergence. Every split was at a sentence or clause boundary
taken from the original, never by rewriting. Four paragraphs needed a hand-placed break because they
were single long sentences, and one of those, the Second Schedule enumeration, became a real `<ul>`
instead, which also served RP02.

## 5. Rows outside the pair that were in scope

**RP02**, one finding: the page carried a single semantic list against 272 paragraphs. Two more were
added where the source already enumerated: the Speaker's duties, which were a comma series, and the
Second Schedule offices. Three lists now, 0 findings.

**RP04**, two findings: the two generated drawings in `s12-5`, "Three ways a sitting ends" and "What
survives a dissolution", carried no numeral and no article in their labels. Both were regenerated from
`tools/figures_all.py` with numerals the station itself states: the sessions drawing gained the six
month outside gap and the twice-a-year minimum, and the lapsing drawing gained the count of five
situations of which three survive. No new fact was introduced; the numbers were in the station and in
the drawing's own description already.

**RP05** in three places: s12-10 gained the committee split, 15 + 7 = 22 and 21 + 10 = 31; s12-15
gained 225 + 8 + 12 = 245 and 524 + 19 = 543; s12-13 is section 2 above.

## 6. What is blocked, and why it was not forced

| Row | State | Reason |
|---|---|---|
| `P-RP07` raster | open | no licensed raster exists; `P-RF01` is blocked until the publisher signs the provenance sheet |
| `P-RF01` | blocked | licence: no asset licence recorded in the tree |
| `P-RP08` interaction | not attempted | interactive and JavaScript dependent, excluded by the contract |
| `P-IX01` W7 | frozen | one of the 40 W7 rows, excluded |
| `P-BP-12` blueprint | blocked | `tools/blueprint_parity.py` is not in this branch, and `polity/blueprints/` holds 12 files, none for chapter 13 |

Two official sources the contract asked for could not be opened from this container, and the facts they
would confirm are **not** asserted as read:

    Article 330 and the Fourth Schedule   legislative.gov.in/sites/default/files/COI.pdf returns 404;
                                          the indiacode.nic.in Constitution PDF fails to fetch
    Delimitation Order, 2008 (full text)  not opened; the First Schedule carries its figures under
                                          the 2008 columns, which is the locator used instead

The 11 Rajya Sabha seats rest on the Fourth Schedule as the station already cited it, not on a text
this turn opened, and it is recorded here as a dependency rather than dressed up as a citation.

## 7. Tests, run at this tree

    python3 tools/build_book.py                                     0, book built, 44 chapter pages
    bash tools/run_all_gates.sh --no-write                          0, twelve of twelve GREEN
    python3 tools/print_probe.py --book polity/book \
        --page 13-union-legislature.html                            0, 12590 on screen, 12590 on paper,
                                                                    0 withheld, 0 lost
    python3 tools/check_render.py --book polity/book \
        --report /tmp/ch13-render.tsv                               0, 399 figures, 12321 text runs,
                                                                    0 below 11.00, 0 unmeasured
    python3 tools/figcheck.py --strict                              0, 818 pass
    census_built_surface --check SV01                               1, 53 findings book wide
      station scope                                                 page 13 reports NO station
    representation_audit --check RP01 --page 13                      0 findings on the page (was 59)
    representation_audit --check RP05 --page 13                      0 findings on the page (was 3)
    representation_audit --check RP02, RP04 --page 13                0 and 0 (were 1 and 2)
    census LS01, FC01, IX01, RF01, DV01, PW01, SC01, MD01 page 13    0 findings each
    nodash, git diff --check                                         0, 0
    MATH-DUTY-01.tsv regenerated                                     436 stations, 81 open, 31 worked,
                                                                     sha 721e7a8c027c

**Negative checks, both in copies under `/tmp`, never against the tree being committed**

    SV01: the s12-4 figure removed from a copy of the built page
      53 findings becomes 54, and page 13 reports s12-4 again     the figure is load bearing
    RP05: every worked sum stripped from s12-13 in a rebuilt copy
      1 finding returns on s12-13, digits=141, counted rule with no worked sum

**A false negative found and corrected while testing.** The first RP05 negative attempt erased the
numerals along with the sums, which removed the duty trigger as well as the evidence and left the check
silently passing at 0. It was discounted and re-run so that only the worked sentences were removed, with
the numbers that make the station countable left in place. A negative that cannot fail is not a test.

## 8. Not touched

    polity/speckit/STORY-LEDGER-01.tsv      no edit; every row still TODO, acceptance is the auditor's
    the 40 W7 rows                          frozen
    ACCEPTED                                not written anywhere
    s12-1                                   unchanged in this commit
    28d-prelims-mocks.html                  unchanged; its 61 withheld units stay withheld
    no global print media rule              none added
    polity/work/quarantine                  untouched

STATE: **DEV_DONE** for `P-SV-018`, `P-SV-019`, `P-SV-020`, `P-SV-021`, `P-SV-022`, the page RP01 row,
the three RP05 rows, RP02 and RP04, on the tests above. `P-RP07`, `P-RF01`, `P-RP08`, `P-IX01` and
`P-BP-12` are open, blocked or excluded, with the reason in section 6.
