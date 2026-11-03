# Return. P-SV-021 and P-RP05-13-union-legislature-h-s12-13

**Branch** `arena/fee670f7-mp`. **Base** `2a3d2b8`, the tree handoff 02 is measured against.
**Page** `polity/book/src/13-union-legislature.html`, station `s12-13`, Madhya Pradesh in Parliament.
**W2** `P-SV-021` **DEV_DONE**. **W8** `P-RP05-13-union-legislature-h-s12-13` returned as a
**proposal**, row left open.

## 1. Pre-flight first, and what it found

Handoff 02 step 1 says to list every sum the station actually states before writing anything. It
states one quantity and one share:

    MP 8    "Twenty nine members out of 543 is about 5.3 per cent of the House. That is enough
             to matter in a close vote and not enough to decide one."
    MP 1    "sends 29 members to the Lok Sabha and 11 to the Rajya Sabha"
    MP 1    "filled by the 230 members of the state Assembly"

There is **no money share**. The words the register's duty needs are not there in the sense it needs
them: "money" occurs once, in "the state and the money bill", immediately followed by the statement
that the state **has no money bill of its own in the Union sense**. "Transfer" occurs three times, all
of it inside "the single transferable vote", a phrase about election method and not about fiscal
transfers. There is no divisible pool, no Finance Commission figure, no rupee amount, no percentage of
central taxes.

So the W8 duty the ledger registers, "money share", is not in this station, and building it would have
meant importing the Finance Commission material from another station. That is the conflict handoff 02
told me to return rather than resolve, and it is returned in section 4.

## 2. What the W2 delivers

One static, self contained 4:3 matrix at the end of the station, after MP 8, where it summarises what
the station has just walked through rather than arriving before it.

| Criterion | Value |
|---|---|
| viewBox | `0 0 900 675` |
| role, aria-label | `role="img"`, label states the four rows and the relation in one sentence |
| title and desc | both first, before any shape |
| title drawn | 26 px |
| body drawn | 20 px, 24 px leading |
| printed size | 739.0 px display, scale 0.8211, so title 21.35 and body **16.42 px** against an 11 px floor |
| text nodes | 18, at a ceiling of 26 |
| tspans | 25, every one carrying its own `x`, `y`, `font-family` and `font-size` |
| ground | `#ffffff` |
| type | `#10243d`, secondary `#3d5166` |
| accent | `#0f766e`, one use, a rule under the consequence column header |
| margins | 40 px sides, 44 px above the title, 47 px below the last baseline |
| connectors | none, because the station states a list of particulars and no relation between them |
| transcript | four paragraphs, one per row, carrying the same text as the plate |

**The four rows and where each comes from**

| Row | What the plate says | The station's own words |
|---|---|---|
| The seats | 29 to the Lok Sabha, 11 to the Rajya Sabha | MP 1, "sends 29 members to the Lok Sabha and 11 to the Rajya Sabha" |
| The seats, consequence | 29 out of 543 is about 5.3 per cent, enough to matter in a close vote, not to decide one | MP 8, verbatim in substance |
| The eleven | filled by the 230 Assembly members, by proportional representation with the single transferable vote | MP 1 |
| The eleven, consequence | elections held whenever a term expires | MP 1, "in elections held whenever a term expires" |
| A money bill | none of its own in the Union sense; the Appropriation Bill passed by the Assembly on the Governor's recommendation | MP 2 |
| A money bill, consequence | its stake is the Union budget, the demands for grants and the standing committees | MP 2 |
| One House | no Legislative Council and no analogue of the Rajya Sabha | MP 3 |
| One House, consequence | no second chamber to disagree with, no joint sitting, all procedural authority with the presiding officer | MP 3 |

Every numeral on the drawing, traced: **29**, **11**, **230**, **543** and **5.3** all appear in the
station's own sentences above. Nothing else is printed. No date, no case name, no article number that
the station does not itself cite.

## 3. Rendered, then looked at, not only measured

The drawing was rendered at its true print width and inspected before it was spliced into the page,
which is how a defect was caught that the geometry check could not see. The first version carried an
accent underline under the first line of the seats cell, sized from the bold advance table while the
text beside it is regular, so the rule ran a few pixels long and crossed the column rule into the next
cell. It was removed, and the accent moved to a rule under the consequence column header where it
marks something. The committed preview is
`polity/work/PREVIEW-P-SV-021-at-print-measure.png`, 1109 by 833, which is 739 by 555 at two times.

## 4. The W8 conflict, returned as a proposal

The ledger row `P-RP05-13-union-legislature-h-s12-13` registers the duty **money share**. The station
carries a **seat share**. They are not the same test, and the difference is not cosmetic:

    money share   the proportion of a divisible pool, its base, the body that fixes it, the
                  vertical and horizontal split
    seat share    allotted seats divided by total seats, here 29 of 543, about 5.3 per cent

The station can support the second and does not contain the first. Three ways forward, for the
publisher:

1. **Leave the row open as a money share and do not work it here.** Correct if the ledger's duty is
   deliberate and the station is simply the wrong carrier. Nothing more is written.
2. **Amend the row's duty to seat share and work it in the station's own sentence.** MP 8 already
   holds the whole calculation, 29 of 543, about 5.3 per cent, and a worked line would need nothing
   imported. This is the outcome I would recommend, and it is a ledger change, so it is the auditor's
   to make and not mine.
3. **Import a Finance Commission worked sum from another station.** Refused. It would put a number on
   this page that this station never states, which is the one thing handoff 02 forbids most plainly.

**A consequence that must be declared, because I caused it.** `polity/audit/MATH-DUTY-01.tsv` is
generated, and generating it after this change moves the `s12-13` row's duty from **money share** to
**seat share and reservation**, because the builder derives the duty from the station's text and the
new transcript makes the seat share explicit. The register and the ledger now disagree about this
station, and the disagreement is real rather than an artefact: the register has re-derived what the
station actually does, and the ledger still carries what it was assumed to do. One of them should be
changed by the auditor, and whichever way it is settled, the row stays open in this return.

## 5. Self tests, run at this tree

    python3 tools/build_book.py                                    0
    GATE_DATE=2026-11-03 bash tools/run_all_gates.sh --no-write    0, twelve of twelve GREEN
      figures 818 pass, 0 fail | render 0 unmeasured | plates PASS | dashes 0 | units 1 pre-existing
    census_built_surface --check SV01                              1, 57 findings
      station scope: s12-13 ABSENT, down from 58 findings at the base
      page 13 still open: s12-4, s12-12, s12-17, s12-18
    representation_audit --check RP05 --station s12-13             1, digits=95, as proposed
    representation_audit --check RP05 whole board                  84, unchanged, no new unit
    print_probe --page 13-union-legislature.html                   0, 10484 on screen, 10484 on paper,
                                                                   0 withheld, 0 lost
    figcheck --strict                                              0, 818
    check_render --book polity/book                                0, no UNMEASURED
    nodash, git diff --check                                       both clean
    MATH-DUTY-01.tsv regenerated                                   436 stations, 84 open, 28 worked,
                                                                   sha 45a3f824247f, one row changed

    negative, W2: figure removed from a copy of the built page
      SV01 57 to 58, and s12-13 is reported again:
      {"code": "SV01", "station": "s12-13", "detail": "station section carries no figure, table or
       image", "words": 662, "nav": "Madhya Pradesh"}

    negative, W8: not run against a worked line, because no worked line was written.

## 6. Not touched

    polity/speckit/STORY-LEDGER-01.tsv        no edit, P-SV-021 stays TODO, the W8 row stays open
    the 40 W7 interaction rows                frozen
    ACCEPTED                                  not written, not earned by an implementor
    s12-1                                     unchanged in this commit
    the withheld block on 28d                   untouched, per the ruling in handoff 02
    polity/work/quarantine                    untouched

STATE: **DEV_DONE** for `P-SV-021`, on the tests above. `P-RP05-13-union-legislature-h-s12-13` is
**open**, with the conflict in section 4 for the auditor to settle.
