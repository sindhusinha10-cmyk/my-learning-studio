# R3 item 3: the checker, proven on a thin plate, and the eight plates of this round brought up to it

```
python3 tools/check_plate_context.py --selftest
SELFTEST thin plate: declared and never printed: WHO, PRODUCED
SELFTEST full plate: clean
SELFTEST: the rule catches a thin plate and passes a complete one        exit 0

python3 tools/check_plate_context.py
PLATE CONTEXT: 234 plate(s) on 31 page(s); 8 declare their slots and entries, 226 do not
  ... eight rows, every one clean ...
PLATES: every plate that declares its slots carries them                 exit 0
```

The standard's section 5 asks for three things in R3: a checker, a proof of it on a deliberately thin
plate, and a run on every build. All three exist in this commit. What the sweep found is the second half
of this report, and it is not flattering: **226 of the book's 234 plates declare nothing**, and eight of
them are the ones this round built.

---

## 1. The checker, and the four rules it enforces

`tools/check_plate_context.py`, new in this commit.

1. **A declared slot must be printed.** A plate declares `data-slots` and `data-entries`; for every slot it
   declares, the checker looks for the words that slot is printed with on the plates of this book, and a
   slot that is declared and never printed **fails**. That is the defect worth failing a build for: a
   label that promises a column the drawing does not have.
2. **A declared slot must run the length of the plate.** A slot printed once on a plate of nine entries is
   a header, not a column, so a slot with fewer mentions than entries fails. `NAME`, `DATE`, `NUMBER`,
   `INSTRUMENT` and `WHY HERE` are exempt, because those are printed once per row by construction.
3. **The mandatory slots, by kind.** Section 3 fixes the mandatory slots per kind of plate. Where a layout
   is not one of the standard's six kinds, the checker holds it to two, **WHAT** and **WHO**, because
   section 1 says a row may not be complete on four slots and silent on WHO.
4. **A plate that declares nothing is counted, named and printed, and is not a build break.** 226 plates
   predate the standard and the standard files them as findings for R8, not as reasons to stop a build.
   `--strict` turns them into a failure, so the number can be driven to zero without changing the rule.

**The proof.** `--selftest` runs the rule on a plate built to be thin: two rows, `data-slots="WHAT, WHO,
PRODUCED"`, and only WHAT printed. It reports `declared and never printed: WHO, PRODUCED`, and then runs
the same rule on the same plate with WHO and PRODUCED added and reports `clean`. A checker that passes
everything is not a checker, so the self test asserting both directions is the point of it.

**On every build.** `tools/build_book.py --check` now calls the same `scan()` and prints the line
`PLATES: 234 plate(s), 8 declare their slots, 226 do not; 0 break the rule`. A plate that declares a slot
it does not carry makes `--check` exit 1, so the rule cannot be skipped by not running the tool.

---

## 2. What running it found in this round's own plates

Eight plates, four failures, all of them real and none of them a matter of taste.

| Plate | Declared | Finding |
|---|---|---|
| `ch25-state` | `NUMBER, WHAT, INSTRUMENT, ARITHMETIC` | **the four are column headers, not slots**: the rows printed the number, the count, the instrument and the arithmetic with no label, so `WHAT` appeared twice and `ARITHMETIC` five times for six entries |
| `ch26-services` | `WHAT, WHO` | **WHO was declared and never printed**: the matrix had a column for the text and a column for what it put in place, and no line saying who acts |
| `ch26-delivery` | `WHAT, WHO, PRODUCED` | the step text carried no WHAT label, so two mentions for four steps |
| `ch24-tribunals` | `WHAT, WHO, NUMBER` | the five tribunal rows were three unlabelled columns, so each slot was mentioned once for five rows |

That is the finding this item was meant to produce, and it is worth stating plainly: **three of the four
plates were built in this round and described in the last two reports as carrying the five slots, and the
checker showed that on three of them the slots were carried in the sense a reader can see and not in the
sense a machine can count.** Both statements were true and only one of them was verifiable. The fix was to
print the labels, not to relax the rule.

**What changed, plate by plate.**

* `ch25-state`: every row now prints **WHAT**, **INSTRUMENT** and **ARITHMETIC** before its value, and the
  row heights were re-measured on the labelled strings, which is the rule learned in item 1 and broken
  again here for one build. Nodes 35, unchanged; the header splits into two so neither part runs into the
  other.
* `ch24-tribunals`: the five tribunal rows now print **WHAT IT DECIDES** and **WHO HEARS THE APPEAL**, and
  the tribunal's name stays unlabelled because the row is the name. The declared entries fell from 9 to 5
  when the count stopped including the four matrix rows above, which carry their own labels in the left
  column of a two column comparison rather than in a per row slot. Nodes 66.
* `ch26-services`: every row now prints **WHO** under the text of the provision, with the four answers the
  pack supports: the Council of States and Parliament, Parliament and the Union, the State government and
  the Central Government, and the Council of States and the High Courts. Nodes 59.
* `ch26-delivery`: every step prints **WHAT** before its text, beside the **WHO ACTS** and **PRODUCED**
  that were already there. Nodes 54.

**Smallest type after the fix: 11.0px on all eight. No font size moved, no row was dropped, and the
canvas grew where the labels needed a line.**

---

## 3. The sweep: what is left, and why it is not in this commit

The standard of this item is a rule about **every** plate in the book, and the honest number after this
commit is **8 of 234**. The other 226 are named in `polity/audit/plate-context-R3.md`, one line each, with
their kind and their node count, so the backfill has a work list and not a description.

| Measure | Number |
|---|---:|
| plates in the built book | 234 |
| declare their slots and entries | **8** |
| declare nothing | **226** |
| break the rule among those that declare | **0** |
| median text nodes of an undeclared plate | 25 |
| undeclared plates under 25 nodes | 110 |

**Why the 226 are not converted in this commit.** The standard's section 1 asks for five slots per entry
and section 2 asks for a column test against the table a plate replaced. Declaring the slots on a plate
that does not carry them would be the exact defect the checker exists to catch, and R3 has three commits
in it already. What is done here is the part the standard asked R3 to do: the checker, the proof, the run
on every build, and the round's own plates made true.

**The list, in the order a backfill should take it.** The twelve largest undeclared plates carry most of
the words that are missing and the fewest of the names:

| Plate | Nodes | What it is |
|---|---:|---|
| `01b-company-rule`, `acts_ladder` | 152 | the fifteen Acts ladder, the biggest plate in the book |
| `23-constitutional-bodies`, `matrix` | 86 | the constitutional bodies on one grid |
| `01b-company-rule`, `storyboard` | 77 | the Company rule sequence |
| `01c-crown-and-transfer`, `storyboard` | 74 | the Crown sequence |
| `01c-crown-and-transfer`, `storyboard` | 73 | the transfer of power |
| `01a-trading-company`, `storyboard` | 69 | 1600 to 1757 |
| `02-making-of-constitution`, `seats` | 68 | 389 seats, 296 filled, 207 in the room |
| `01b-company-rule`, `ch01_ipo` | 67 | the first public issue |
| `01c-crown-and-transfer`, `ch01_rungmap` | 59 | the rungs of self government |
| `01c-crown-and-transfer`, `demand` | 58 | the demand ledger |

The other 214 are shorter and are mostly three to eight box flows, rooms and cascades. The highest value
per hour is in the top twelve, and the reason is in the standard's own finding: names are the slot a plate
drops first and the one a candidate is asked to produce.

---

## 4. Section 2, read first, as the item requires

The item says section 2 is read before the work, and it is the section that decides whether a plate may
replace a table. It is quoted here so the next round does not have to reopen the file:

> **A plate may not carry fewer facts than the table it replaces, and no column may vanish without a line
> in the report saying where its facts went.** The test is mechanical: for each table the plate replaces,
> list its columns; for each column, say **drawn**, **moved into the footer**, or **not carried, and why**.

The six plates of chapters 24 and 26 have that test printed per column in `REPORT-R3-02.md` and
`REPORT-R3-03.md`, and the two of chapter 25 in `REPORT-R3-01.md`. **The 226 have not been through it**,
and that is the finding this section produces: the standard's section 2 is a rule about a plate against
the table it replaced, and for most of the book nobody has yet written down which table that was. The
backfill cannot be done by adding labels to a drawing; it needs the source table for each, and for the
plates of chapters 01 to 03 the source is a printed page in the research pack and not a table in a
blueprint. That is why the backfill is R8 work with R8's budget and not a fourth commit in R3.

---

## 5. The eight lines

**1. Round.** R3, item 3. New: `tools/check_plate_context.py`, `polity/audit/plate-context-R3.md` (the per plate table), this report. Edited: `tools/build_book.py` (the check now calls the plate rule), `tools/figures_ch24.py`, `tools/figures_ch25.py`, `tools/figures_ch26.py` (labels and slot declarations), and the three built pages. One commit, parent `aa3dbda`.

**2. State, re-run.** 32 chapters, 387 stations, 392 figures, **234 plates** on 31 pages, 93 allowance lines. Numbering: headings 387, disagreeing 0, references 159 with 0 pointing nowhere.

**3. Stations.** Unchanged. `25-regulatory-quasi-judicial` 5, `26-elections-rpa` 6, `27-administration-governance` 6, and every one still inside 350 to 700:

```
python3 tools/station_words.py 25-regulatory-quasi-judicial --min 350 --max 700   3419, 0 outside
python3 tools/station_words.py 26-elections-rpa --min 350 --max 700               3363, 0 outside
python3 tools/station_words.py 27-administration-governance --min 350 --max 700   3953, 0 outside
```

**4. Produced.** A checker with a self test, a per plate audit table, and four plates repaired to the labels they claimed.

**5. Checkers, run unpiped.**

```
python3 tools/check_plate_context.py --selftest                  exit 0   catches the thin plate, passes the full one
python3 tools/check_plate_context.py                             exit 0   8 declared, 226 undeclared, 0 breaking
python3 tools/build_book.py                                      exit 0   book built
python3 tools/build_book.py --check                              exit 0   PLATES: 234, 8 declare, 0 break the rule
python3 tools/build_book.py --stale                              exit 1   0 page(s) stale
python3 tools/check_units.py                                     exit 0   19 count(s) without a base on 32 page(s)
python3 tools/check_numbering.py                                 exit 0   SWEEP: labels, blueprints and references agree
python3 tools/check_polity.py                                    exit 0   checked 40 pages, 774 diagrams, all clean
python3 tools/nodash.py                                          exit 0   no dashes on the served surfaces
```

**6. `tools/figure_allow.tsv`: 93 before, 93 after, none added.**

**7. Numbers the plan states that this tree contradicts.** One, and it is the whole of item 3.

**The standard says "every plate in the book, old and new", and the tree has 234 plates of which 8 meet it.**
The plan's `R3-checkers.md` row assumes a checker plus a sweep is a round; measured, the sweep is 226
conversions, each needing the source table for its column test, and the source for most of them is a
printed page in the research pack rather than a table in a blueprint. The item as specified cannot be
closed in one commit, and this report says so rather than closing it on a technicality by declaring slots
on plates that do not carry them.

**8. Dashes.** 0 em and 0 en in each file this commit touches and in this report.

---

## 6. What item 3 needs next, so the next round starts with a list

1. **The top twelve**, in the order of section 3 above, each with its source table identified and its
   columns tested.
2. **A `data-slots` line on every plate that already carries the slots**, which is cheap and honest, and
   will move the count from 8 to perhaps 40 without drawing anything.
3. **The source table for each plate recorded beside it**, because section 2's test cannot be run on a
   plate whose replaced table nobody wrote down. That is a data job before it is a drawing job.
4. **`--strict` turned on in `build_book.py` at the end**, so the rule stops being a report and becomes a
   gate, which is the only way the number stays at 234 of 234 once it gets there.
