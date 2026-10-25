# Chapter 01: stage report, against the master brief

Branch `arena/fee670f7-mp`, rebased onto `arena/edcf8c4f-mp` at `0ea0279` so that the four
working papers named in part 2 of the brief are present. The working papers now exist: the
plan, the 1773 delta prototype with its builder, the two pillar views, and the decision
record. They are read, and their grammar is copied into `tools/platekit.py` rather than their
files into the chapter.

Every number below was measured on the tree.

## Stage 1, the shelf and the register

| Item | State | Evidence |
| --- | --- | --- |
| Shelf manifest, a row per volume | **done** | `27-shelf-read.md`, 42 volumes: 8 Tier 1, 31 Tier 2, 3 Tier 3. `tools/shelf.py` opens every file and records pages, text layer and the pages on which each of the chapter's 32 terms occurs |
| Fact register, 900 rows or more | **done** | `20-fact-register.csv`, 1,136 rows, `fact_register.py --check` finds every one on its page |
| Event register planned | **done** | `28-event-register.csv`, 38 event pages with the seven fields, split 13 station and 25 movement |

Three findings from the shelf that matter more than the count:

1. **Two of the citable volumes cannot be read by machine.** Both Basu printings are scans
   with no text layer. They are recorded as scanned, and the OCR extract in
   `work/01/ocr/dd-basu-248.txt` is what was searched. A Basu citation from this copy is a
   citation of the page, not of a search.
2. **J. N. Pandey is the Hindi edition in a legacy font encoding.** The extracted text is
   mojibake: a search for "Regulating Act" finds nothing in a book that discusses it. The
   volume is recorded as unreadable by machine rather than as empty.
3. **The Vision and PW compendia carry the movements thinly.** Four of the volumes contain
   no chapter-01 term at all beyond the 1935 Act, which is why the movements in the chapter
   have to be built from the statutes and the event pages rather than from the compendia.

## Stage 2, receipts and reconciliation

| Item | State | Evidence |
| --- | --- | --- |
| Merge receipts | **done** | `21-merge-receipts.md`, seven receipts: the two tables moved to 1B, the famine rewrite, the caption correction, the three orphaned files, the renderer change |
| Reconciliation, dropped zero | **done** | `22-reconciliation.md`: retained 1,078, relocated 20, reworded 1, added 37, **dropped 0** |

## Stage 3, the five ledgers

| Ledger | Rows | State |
| --- | ---: | --- |
| A, the instruments | 19 | `24-ledger-a-instruments.csv`, from the charter of 1600 to the Constitution of 1950 |
| B, movements and demands | 38 | `24-ledger-b-movements.csv` |
| C, women | 11 | `24-ledger-c-women.csv`, all eleven names with a date |
| D, Madhya Pradesh | 13 | `24-ledger-d-madhya-pradesh.csv`, twelve of the brief's rows plus the States Reorganisation |
| E, exclusions | 12 | `23-exclusions.md`, one reason each, and the chapter that owns the material |

Every row carries an `evidence` column produced by `tools/verify_rows.py`, which searches
all 42 volumes of the shelf and records the first page on which the row's own key occurs.
The order of authority is the brief's: the 8th edition Laxmikanth first, then the later
Basu, then the rest of Tier 1. A row found only in a compendium is marked with the double
dagger and named in the list below, which is the treatment the brief prescribes: a
compendium may prompt a search, never settle one.

**Rows not found in a Tier 1 volume** are listed in `29-flagged.md`. They fall into three
groups, and each group has a different remedy:

- the **national movement** rows (Rowlatt, Jallianwala, Khilafat, Non-Cooperation, Chauri
  Chaura, Dandi, Dharasana, the RIN mutiny), which Laxmikanth's chapter 1 does not carry
  because his book is about the Constitution and not about the movement;
- the **Madhya Pradesh** rows, which no UPSC polity volume carries at all, because they are
  state-syllabus material;
- five **women** rows, of the same kind.

These are not facts to drop. They are facts whose authority has to be a statute, a
gazetteer, a district record or the Assembly Debates, and the brief's part 8 already
requires an event page for each of them. The question at the end of this report asks how the
auditor wants that authority cited.

## What the brief's six stage gates now read

| Gate | State |
| --- | --- |
| 1. Manifest has every volume, register has 900 rows or more | **passed**, 42 volumes, 1,136 rows |
| 2. Dropped equals zero | **passed** |
| 3. Every ledger row resolves to a live section | **not yet**: the ledgers exist, the sections that must carry them do not. This is stage 4 and 5 work, and it is the bulk of what remains |
| 4. Each station passes its four checks, deltas carry seven columns | **not started** |
| 5. The registers and apparatus, counts match the plan | **partly**: event register and image register exist; the movement register, the MP register, the battle summary, the two pillar views, the master grid and the pen drill are not built as pages |
| 6. Images and repairs | **partly**: 51 of 51 images carry a clause, dimensions and lazy loading; the four text defects are fixed; the ten duplicate clusters are not merged |

## The acceptance list, run

| # | Test | Result |
| --- | --- | --- |
| 1 | `python3 tools/nodash.py` | **pass**: no dashes on the seven surfaces, and the guard now also caught and cleared 33 dashes that arrived with chapter 03 on the rebase |
| 2 | `python3 tools/check_polity.py` | **pass**: 36 pages, 578 diagrams, all clean. It also caught a duplicate `id="charge1"` in chapter 03, now fixed, and a stray `08-fundamental-rights.html` with no manifest entry, now removed |
| 3 | `python3 tools/platekit.py --test` | **pass**: 7 checks |
| 4 | Reconciliation dropped | **pass**: 0 |
| 5 | Every act carries a pillar delta | **fail**: no delta plate is built yet; the 1773 prototype is the model and the data for the other fourteen is not written |
| 6 | No empty MP slot, twelve MP rows | **pass on the register** (13 rows), **fail on the chapter**: the rows are not placed in the text yet |
| 7 | Every event page has seven fields and a picture | **pass at the register** (38 rows, all seven fields, a picture line each), **fail at the page** |
| 8 | Shelf manifest has a row per volume | **pass**: 42 of 42 |
| 9 | Every Tier 2 fact traced or flagged | **pass**: every row carries an evidence cell, and the unt raced ones are flagged |
| 10 | Every image has a register row and a clause | **pass**: 51 of 51 |
| 11 | Every plate passes particulars and replacement tests | **not applicable yet**: no plate of the twenty four is built |
| 12 | The three chair references agree, no stray figure | **pass** |
| 13 | The eleven women and the twelve MP rows appear with a date | **fail**: they are in the ledgers, not yet in the chapter |

## Questions batched, as part 19 asks

1. **The 1773 proposal column.** The prototype draws it from the recorded debate, not from
   the bill's text, because the bill as introduced is not in the shelf and the debate is.
   Confirm that a proposal attributed to a named speaker in the debate, with the speaker
   named on the plate, is acceptable in a column headed "proposed in the bill or on the
   floor".
2. **The 1858 station at 1,500 words.** Part 9 assumes it; the length rule elsewhere is 550
   to 900. Confirm, since the station carries seven subsections and three MP rows.
3. **Authority for the movement and MP rows.** They are in no Tier 1 volume. Name the
   authority the auditor will accept: the statute where a statute followed, the district
   gazetteer for the MP events, and the Debates for the Assembly, or something else.
