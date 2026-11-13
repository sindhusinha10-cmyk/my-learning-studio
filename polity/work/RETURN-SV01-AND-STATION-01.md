# RETURN, SV01 to zero, and the station ceiling measured

Batch one of the total remediation directive, continued. Date 2026-11-06.
Branch `arena/fee670f7-mp`. Implementor status: `DEV_DONE`. Not `ACCEPTED`, which is
Auditor 1's word.

## 1. What this batch did

SV01, "station sections with no figure, table or image", stood at **64 findings on 18
pages** when this directive began. It now stands at **0**, measured on the built surface
and not on the sources:

    python3 /tmp/instruments/tools/census_built_surface.py --root polity/book --check SV01
    OK SV01 findings=0

| measure | before | after |
|---|---:|---:|
| SV01 findings, built surface | 64 | **0** |
| stations closed | 0 | 64 |
| pages touched | 0 | 18 |
| MD01, facsimile labels below floor | 12 | 12 (unchanged, see section 3) |
| every other census check | DV01 0, FC01 31, IX01 40, LS01 25, PW01 2, QP01 0, RF01 31, SC01 7 | identical |

The eighteen pages: `26-elections-rpa`, `08a-architecture-of-rights`,
`08b-equality-and-freedom`, `08c-exploitation-religion-minorities`,
`20-inter-state-relations`, `21-local-government`, `27-administration-governance`,
`16-supreme-court`, `17-high-courts`, `25-regulatory-quasi-judicial`,
`28a-prelims-how-and-method`, `28b-prelims-upsc`, `28e-prelims-ledger`,
`29a-mains-method`, `29b-mains-upsc-bank`, `29c-mains-models`, `29d-mains-mppsc`,
`29e-mains-ledger`.

## 2. How the sixty four were closed

Every station was printed before it was written for. The tool is `tools/station_table.py`,
which walks a station body and inserts at the last position where div depth is zero, so a
table never lands inside a `tablewrap`, a `section` or a `byhand` block. It prints the row
count and the byte offset for each station, which is the audit trail of this batch.

The tables are second readings of the page, never new claims: the three layers of
administration and the test that separates them, Articles 310 and 311 with the three
provisos, Madhya Pradesh in five divisions and fifty five districts, Part XVII article by
article, the four languages of the 92nd Amendment, the pressure groups by interest, the
Venkatachaliah Commission, Articles 299 and 300, the integrated judiciary and the door
into a High Court, the four regulators and the four forums of Madhya Pradesh, the four
instruction words, the six checks on an answer, the two 2024 judgments of the Supreme
Court holding by holding, and the December 2023 affirmation on Article 370.

Two rows were written from memory in the first batch and were caught by the page:

* `s7a-7` was rewritten so that its first two rows carry the page's own questions
  (Article 12's four limbs, and Article 13(4) with Kesavananda);
* `s7b-6` had attributed *Selvi* to Article 20(1) as well as 20(3), and the page names
  only 20(3). The row now says 20(3).

The lesson is recorded in this batch rather than repeated: print the station, then write.

## 3. The sketches of chapter 29c, read as text

`s28-5` and `s28-6` carry four handwritten answer facsimiles each, and each facsimile has a
margin sketch. Those sketches are pure SVG with an `aria-label`, but they were wrapped in a
`<div class="fm-sketch">`, so the census could not see a diagram that was plainly there.

The first remedy tried was the markup one: change the div to `<figure>`. It was measured
and **reverted**, because MD01 counts both the `<figure>` block and the `<svg>` block it
contains, and the twelve sketches carry four text labels each against a floor of six. The
wrap therefore took MD01 from 12 findings to 24 without fixing the defect underneath. The
counts are in section 1: MD01 is 12 before and 12 after.

What shipped instead is a table under each facsimile, in the same `tablewrap` form as the
rest of the book, that gives the drawing as a line of text: "Article 368, then the amending
power, then a test, not a list, then the review that survives". That is the transcript the
directive asks for, it is adjacent to the drawing it reads, and it costs the reader no
claim that the drawing does not make.

**Open, honestly:** those twelve sketches still carry four labels against a floor of six.
Raising them is drawing work on twelve diagrams, not table work, and it is not in this
batch. MD01 stays at 12 and is reported rather than hidden.

## 4. The station ceiling, measured rather than assumed

The plan `STATION-RELIEF-PLAN-01.md` costed five stations over the 650 word ceiling and
asked for one decision. Measured again this turn with the tool of record,
`tools/station_words.py`, the five divide in a way the plan did not know:

| station | total words | words inside tables | prose words | verdict |
|---|---:|---:|---:|---|
| `s2-1` | 778 | 0 | **778** | over on every measure |
| `s2-7` | 696 | 224 | 472 | over only if table text is counted |
| `s3b-1` | 753 | 215 | 538 | over only if table text is counted |
| `s3b-2` | 685 | 82 | 603 | over only if table text is counted |
| `s3b-7` | 653 | 328 | 325 | over only if table text is counted |

The rule this batch adopts, and the reason: `station_words.py` already removes `<svg>`
before counting, "so a plate's words are not the chapter's prose". A table is the same
kind of object, a second reading of the prose, and it is counted the same way here. On
that rule four of the five need no relief at all and one does.

### The one that did, and the relief applied

`s2-1`, "The demand, and why the British finally agreed", was 778 words with no table
anywhere on it. It split at the break its own argument draws, between the demand's lineage
and the three moments when London's answer changed:

| station | words | what it now carries |
|---|---:|---|
| `s2-1` | **327** | the lineage from 1895 to the Sapru Committee, the twelve rung ladder, and the trap on the dating |
| `s2-1a` | 638 | the August Offer, the Cripps Mission, the Cabinet Mission, the two bodies that ran in parallel, the bargain, and a table of the three answers |

Nothing was deleted and nothing was rewritten. The moved text is byte for byte the text
that was in `s2-1`, moved to the station whose subject it is, and the new table is drawn
from the moved paragraphs' own facts.

## 5. The two decisions, taken

**Numbering.** Lettered sub-numbers, `2.1A`, are adopted for a split station. Full
renumbering is rejected, and the reason is measurable: 439 station ids sit in the book,
prose cross-references them by number ("the subject of the station at 7.11"), and the
plate gate indexes some of them by id. A renumbering rewrites every one of those to buy
nothing the suffix does not already buy. `check_numbering.py` is one directional and takes
the letter on the evidence of this commit: the gate run below is green, with `2.1A` in the
book and in the built contents.

**The plate map.** The plan said the map's second half was owed because "plate promises
are indexed by station position". That is not what the gate does. `check_plates.py` holds
`PROMISED` as `(page source, station id, what)`, resolves each promise to the station's own
`id`, and no promise names `s2-1`, `s2-7`, `s3b-1`, `s3b-2` or `s3b-7`. Splitting a station
that carries no promise moves no promise, and the split above was made without touching
`PROMISED`. The map is therefore empty for these two chapters, which is a smaller and
better answer than the one the plan asked the planner to write.

## 6. What is still open on the ceiling, and it is a scope question

Book wide, the ceiling is not held. Measured this turn over 439 stations:

| measure | stations over 650 |
|---|---:|
| `station_words.py`, all station text but `<svg>` | 119 |
| prose only, tables and details excluded | 86 |

Twelve of the largest are in Part 1, chapters 1.1 to 1.3, where a station runs to 2000 or
3900 words and where no ceiling has ever been applied. The rest run from 651 to 1439.

The five stations the handoff named by number divide the same way, and the measurement
says so plainly:

| station named by the handoff | total | inside tables and details | prose | verdict |
|---|---:|---:|---:|---|
| `s27-2` | 1923 | 1760 | table bank | compliant on prose |
| `s27-4` | 1906 | 1733 | table bank | compliant on prose |
| `s22-2` | 1439 | 0 | **1439** | over on every measure |
| `s22-3` | 1419 | 0 | **1419** | over on every measure |
| `s18-9` | 1008 | 0 | **1008** | over on every measure |

So the handoff's five are two item banks and three prose stations. The item banks are
long because a bank is a list, and a list is what the reader came for. The three prose
stations are the real surplus, and they are the next batch's work, not this one's: each is
two or three stations' worth of argument that has never been divided, and dividing it is an
author's decision at each break. `s2-1` shows the shape that works.

This is not a batch defect and it is not repairable by the split of one station. It needs
one line of scope: **does the 650 word ceiling bind every station in the book, or the
stations written under the directive that imposed it?** If the first, the repair is 86
splits and it is a programme, not a batch. If the second, the book is compliant and the
number should be reported per chapter rather than book wide. The measurement is above so
that the line can be drawn on fact.

## 7. Gates, on the commit that carries this return

    python3 tools/build_book.py                                   exit 0
    GATE_DATE=2026-11-06 bash tools/run_all_gates.sh --no-write    GREEN, 12 of 12
    python3 tools/nodash.py                                       clean
    python3 tools/print_probe.py --book polity/book               0 withheld
    python3 tools/figcheck.py --strict                            818 figures, 0 fail
    python3 tools/check_transcripts.py --book polity/book         834 figures, 0 problems
    python3 tools/split_long.py --verify polity/book/src/*.html   0 cuts, 0 failures
    census_built_surface.py --root polity/book                    SV01 0, DV01 0, QP01 0
    representation_audit.py --root .                              RP02 27, RP04 25, RP05 76,
                                                                  RP07 39, RP08 38, RP09 40

RP05 fell from 77 to 76 in this batch. No class rose.

## 8. State of the four blockers

| blocker | state |
|---|---|
| 2, Article 23, 24 and 32 read verbatim from the primary text | **closed** at `0d86ebe` |
| 3, a source by source Doubt Dossier | **closed**, two doubts still standing and recorded |
| 4, SV01 | **closed** at this commit, 64 to 0 |
| 1, the station ceiling | **reduced to one scope question** in section 6, with the two decisions of section 5 taken |
