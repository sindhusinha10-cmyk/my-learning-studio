# The remediation orders, as stories: images, current affairs, Prelims, Mains

**Issued by** Auditor 1 for the implementor, `arena/edcf8c4f-mp`, 3 November 2026.
**Executed on** `sindhusinha10-cmyk/mp`, branch **`arena/fee670f7-mp`**, from head **`f7a90ab`**.
**Ruling behind every story** `polity/audit/AUDIT-POLITY-EXAM-IMAGE-02.md`.
**Ledgers** `LEDGER-VISUAL-DENSITY-01.tsv` (355 stations), `MATRIX-CURRENT-COVERAGE-01.tsv` (29 chapters), `LEDGER-QUESTION-PROVENANCE-01.tsv` (24 items), `LEDGER-MAINS-PRODUCTION-01.tsv` (12 answers), all in `polity/audit/`.
**Operating frame** `SPECKIT-OPERATING-MANUAL-01.md`.

---

## 0. What this is, and the one thing it is not

**This is a content and provenance remediation.** It is **not** the twelve gate freeze, which stands at **97 of 100 with `P65` open** on its own track. **Do not redo any green gate work.** A tree can be 100 of 100 on build integrity and still be a book with 144 silent stations and no openable exam paper, and that is what these eight stories are for.

**Measured starting point, all from the built reader surface at `f7a90ab`:**

```
stations in the built book                355
stations with no visual at all            144   40.6 per cent, on 28 pages
chapter pages with zero raster            41   of 44
source figures 14, served figures 800     figures are generated at build time
current affairs rows proposed             163  verified 0
Prelims items 24 (12 UPSC, 12 MPPSC)      labelled MODEL 0, official source 0
official papers in the tree               0
Mains answers 12                          all one template, 4 labels, diagram at the end
```

---

## 1. THE GOLD PILOT FIRST. Nothing else is authorised until this is signed.

### `X-1` The gold pilot, three stations

**Value** a wave is authorised on proof, not on a plan.

**Pick exactly three, from the density ledger `wave = W1` rows:**

| Class | Station | Why |
|---|---|---|
| overloaded | `13-union-legislature`, `s12-5` | a long station with prose and no visual today |
| room or proceeding | `16-supreme-court`, `s15-3` | a court in session, which is a room with an action in it |
| current affairs | `26-elections-rpa`, `s25-24` | already carries `CA-0027`, so the row to station link can be proved both ways |

**Tasks**
- `T-1` for each: one explanatory visual that carries **at least three facts printed on that station and nowhere else in the drawing**
- `T-2` the accessible text or data twin in the page, not in an `aria-label` only
- `T-3` a caption with one falsifiable fact
- `T-4` the image register row, where a raster is used
- `T-5` human read at **desktop 1440, phone 390, print A5**, with the smallest label recorded in rendered px

**AC**
```
python3 tools/census_station_visual.py --station s12-5 s15-3 s25-24   EXIT 0, 3 of 3 close
python3 tools/check_render.py                                         EXIT 0, nothing below 11.00
the three smallest labels printed in rendered px, all 11.00 or more
one proof line per station recording the three widths
```
**NEG** strip the twin from one station and `census_station_visual` must exit 1. Remove one fact from a drawing and the station must fall back to open.

**Stop here and report.** The other 141 do not move until this office signs the three by slug and station.

---

## 2. After the pilot is signed

### `X-2` The station floor, in waves

**Value** no station a candidate reads is silent.

**Tasks** three waves, worst first, and the order is fixed: **W1 first (the 144 with no visual at all)**, then W2 (31 stations under 300 words that do have a visual), then W3 (180 stations over 300 words, check whether the existing visual actually carries station facts or is a generic carrier).

**AC**
```
python3 tools/census_station_visual.py            EXIT 0, 0 stations under the floor
the ledger LEDGER-VISUAL-DENSITY-01.tsv returns with wave, carrier, facts carried,
twin location and proof result filled for every row it touched
```
**NEG** a station whose visual carries no station fact must fail, even though it has a figure.

**Ruling that governs it.** A visual closes the floor only with four things: **three facts printed on that station and nowhere else**, a **text or data twin**, a **caption with a falsifiable fact**, and a **human read at three widths with the smallest label at 11.00 px or more**. A generic tile or repeated carrier does not close it. Rooms, courts, assemblies and proceedings get a **room, process or scene plate**, not an illustration of a principle.

### `X-3` The image ledger, and the ten held files

**Value** every picture a reader sees is named, sourced and licensed, and nothing is deleted before its carrier exists.

**`R-EX-14` supersedes the retirement calls: all ten serve, each wrapped in an SVG overlay.** No file is discarded anywhere in this book, and **no file is deleted at all**: all 76 are on disk, 59 of them marked retired and now marked `available` as the reserve for the silent stations. The overlay contract is eight items and it is in `RULING-EX-14-OVERLAY.md`: text free raster, three station facts, image unit coordinates, shape markers not words, a dateline, an HTML legend as the accessible twin, 11.00 rendered px at the column, no label on a face, and a read at three widths.

**Tasks**
- `T-1` decide each of the ten and record the decision in `REPORT-IMAGES-01.md`
- `T-2` for each served raster, the full register row: file, sha256, station, fact carried, source, holder or creation record, licence, caption, alt text, typography check, built page
- `T-3` deletion only after the replacement carrier is built and proofed, in a later commit
- `T-4` a generated scene is captioned **reconstruction**, with date and event, and never presented as archival evidence or as the face of a named man

**AC**
```
python3 tools/check_images.py                     EXIT 0, 0 unaccounted
every served raster has eleven fields filled
the count of served images reported from the BUILT surface, not the folder
```
**NEG** an unlisted file in the folder must exit 1; a served image with an empty source field must exit 1.

### `X-4` Current affairs: one ledger, six fields, resolution both ways

**Value** a current affairs row becomes evidence and not a note.

**Tasks**
- `T-1` publish the mapping table from the 28 implementor card ids into `CA-REGISTER-01.tsv`, or preserve the ids
- `T-2` open the official source for each row and fill: **date, chapter, station, source locator, opened date, next review date.** Six fields or the row is not verified
- `T-3` `MATRIX-CURRENT-COVERAGE-01.tsv` returns with the two-way resolution: the ledger row names its station and the station names its row
- `T-4` the two chapters with no block on their page, `01` and `03a`, get a block or a written exclusion with its reason in the tool table
- `T-5` Madhya Pradesh stays a separate stream, State source and State station, and no national row closes an MP duty

**AC**
```
python3 tools/check_current_affairs.py            EXIT 0
the matrix shows 0 rows claimed as coverage that are not verified
grep -c 'data-opened=' per block: every verified block carries it
```
**NEG** remove the opened date from one block and it must fail. Delete the block and the page must be reported.

**Rule.** **A year in prose is not coverage.** 163 rows are proposed today and **none** is verified. Do not report 28 placed blocks as current coverage.

### `X-5` Prelims: labels, then the official inventory

**Value** no candidate is told a model item is a previous year question.

**Tasks**
- `T-1` every card prints **MODEL** or **PRACTICE** where a reader sees it, including all 24 ids beginning `P-U` and `P-M`
- `T-2` every card carries: key, reason for the key, reason each distractor fails, trap type, exact station link, revision route
- `T-3` the official inventory: **commission, examination, year, paper, language, file path, sha256, page count, official key status, extraction state**, for UPSC and MPPSC. **`polity/resource` holds coaching compilations only and none of them is a paper**
- `T-4` a disputed key prints the commission position and the objection, both
- `T-5` report **searched with none found** separately from **not searched**

**AC**
```
python3 tools/census_prelims_class.py             EXIT 0, 24 of 24 labelled
official PYQ count printed as 0 until an opened paper changes it
every item inside the ledger has all six fields
```
**NEG** relabel one model item as a PYQ and the census must fail, because the ledger has no paper for it.

### `X-6` Mains: four gold answers, then twenty four

**Value** the lab teaches an answer and is not one template repeated.

**The twelve existing answers are PILOT and stay labelled PILOT.** They are not rebuilt as gold; they are the defect set.

**Stage 1, four gold answers.** One UPSC 15 mark, one UPSC 10 mark, one MPPSC 15 mark, one MPPSC 10 mark Hindi.

**Stage 2, twenty four production answers.** 12 UPSC pattern, 12 MPPSC pattern, **at least 6 Hindi**. Official PYQs take priority the moment `X-5` can open a paper; until then every question is MODEL and says so.

**Per answer, the floor**
- spine states **class, service, year or MODEL, paper, question number where official, marks, word band, time band, language, chapter, station**
- **one pen diagram in a 10 mark answer, two visual devices in a 15 mark answer**
- each device **where the argument turns**, which is before the closing third and not after it
- labels carry **the mechanism, the authority, the sequence or the result**, and four labels at the end closes nothing
- content: direct opening, one section per demand limb, dated evidence or case, counterpoint, State application where the paper requires it, bounded way forward, conclusion returning to the directive word
- **actual transcript word count and target minutes recorded**
- examiner layer: separate typed rubric for **demand, content, evidence, diagram, State use, structure and time**, with **two named improvements and the common errors**, and any indicative mark shows its rubric split
- **Hindi: the first Hindi page is proofed for conjuncts, matras, numerals and mixed English terms before the second is written**, and the proof result is reported by page

**The handwriting standard is already ruled and it is not changing.** `R-EX-09`: **font facsimile, labelled as a font facsimile**, with a complete typed transcript and a separate examiner block. **Never called a scanned copy, an original, or a handwritten original.** The answer is selectable text on ruled paper and the diagram is the image. If the publisher wants genuine ink, that is a new ruling.

**AC**
```
python3 tools/census_mains_floor.py               EXIT 0
every 15 mark answer carries 2 devices, every 10 mark 1
no device starts after 70 per cent of the prose
the ledger LEDGER-MAINS-PRODUCTION-01.tsv returns with tier, language,
diagram count, transcript state and examiner state per row
Hindi proof line per page, printed
```
**NEG** an answer with two devices both after the prose must fail. A 15 mark answer with one device must fail.

### `X-7` The new censuses, written first, and able to fail

**Value** every story above is measured by a tool that has been made to fail.

**Tasks** write, in this order, each with a `--selftest` that seeds a defect: `census_station_visual.py`, `census_prelims_class.py`, `census_mains_floor.py`. Each exits **1** when its population is **zero** and a population was expected.

**AC**
```
three tools exist, each --selftest EXIT 0 with at least three seeded catches
each exits 1 on an empty tree
python3 tools/run_all_gates.sh still EXIT 0
```
**NEG** a census that passes on an empty tree is rejected, whatever else it does.

### `X-8` The report

**AC** report states: **planner base commit, planner return commit, implementor head audited, files changed, counts before and after, open defect IDs, the three pilot stations, the four gold Mains questions.** Image counts are reported **on the built surface**. Prelims counts **by class and service**, official PYQ **0 until a paper is opened**. Mains counts **by service, class, language, marks and tier**. **The only permitted claim is READY FOR AUDIT.**

---

## 3. Order of work, and what may not be done

```
X-1   the three pilot stations        STOP and report. Nothing else moves.
X-2   the station floor in waves      after the pilot is signed
X-3   the image ledger and the ten decisions
X-4   current affairs, six fields per row
X-5   Prelims labels, then the inventory
X-6   four gold answers, then twenty four
X-7   the three censuses, written before or beside what they measure
X-8   the report
```

**May not be done**

1. Authorise a wave before the three pilot stations are signed by slug and station.
2. Count an asset file, a `scenes.html` row or a source token as a served image.
3. Call a register row verified without its six fields.
4. Call a model item a previous year question.
5. Call font output a scan, an original, or a handwritten copy.
6. Place a diagram after the argument.
7. Declare an image accepted without a human read at three widths and the smallest label recorded.
8. Edit a gate in the commit that turns it green, or remove a station from a census to reach green.
9. Claim more than **READY FOR AUDIT**.

## 4. One sentence

**Three stations, one of each class, proved on the built surface at three widths, before a single one of the other 141 moves; then 144 silent stations, ten image decisions, 163 current rows each with six opened fields, 24 items labelled model with an inventory of papers behind them, and four gold answers with their devices at the turn.**
