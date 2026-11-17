# Rulings on R3, items 1 to 3: accepted, with two findings the reports do not carry

**Planner, 30 October 2026, against `arena/fee670f7-mp` at `2de14e0`.** Four commits since R2 (`c3247f0`, `6d272a8`, `aa3dbda`, `2de14e0`). I read the branch myself, measured the tree with my own commands, and re-ran the checkers rather than trusting the pasted exit codes.

---

## 1. What I verified independently

| Claim in the report | My command | My result | Verdict |
|---|---|---|---|
| Chapter 25 at 583 words a station | `tools/station_words.py 26-elections-rpa` | **6 stations, 3,363 station words, 583 each, 0 outside the band** | **confirmed** |
| My own counter says 598 | page words divided by stations, without the tool's `<svg>` strip | **3,589 / 6 = 598**, and the difference is exactly the plate text the tool removes | **explained**, and the tool's definition is the better one |
| Chapter 24 built, five stations | `station_words.py 25-regulatory-quasi-judicial` | **5 stations, 3,419, 710 page average, 0 outside the band** | **confirmed**, and `s24-4` is unused as the blueprint says |
| Chapter 26 built, six stations | `station_words.py 27-administration-governance` | **6 stations, 3,953, 683 a station** | **confirmed** |
| The tree at `2de14e0` | my own strip and count | **32 pages, 245,308 words, 375 stations, 399 figures** | **and the seven served scene images have not moved** |
| Checkers green | re-run in a clean extraction | `--check` 0, `--stale` **0** (it now exits 0, previously 1), `check_numbering` 0 with **387 headings and 0 disagreeing**, `check_units` 0 | **confirmed, and the stale exit code is fixed** |
| `check_plate_context` proven | `--selftest` and a full run | **selftest catches the thin plate, 234 plates, 8 declare, 226 do not, 0 break the rule, exit 0** | **confirmed** |

**R3 items 1, 2 and 3 are accepted.** The word counter is the best thing in these four commits, and it is the best thing because it states its own rules: a station is an h2 with an id, the unit is the built source, `<svg>` is removed so a fact moved into a plate shows as a fall and not a phantom. **That is what a report should contain, and it retires the last argument about whose number is right.**

**One correction to the record, not to the work.** The report calls `--stale` "exit 1 with zero stale pages". At `2de14e0` it exits **0** and says so. Either the tool changed or the earlier report carried a stale exit code. Either way the line should read 0.

---

## 2. Finding A: 69 images are on disk and 7 are in the book

**Measured.** `polity/assets/img` holds **76 files, 18,035,027 bytes**. The served pages reference **7**. **Sixty nine images are shipped in the repository and displayed nowhere.**

**Sixty eight of those were serving on main.** Chapter 1 at `9bb93b6` carried **41 scene images** across `01a-historical-background` (12) and `01b-crown-rule` (29). At `2de14e0` the re-cut chapter 1 carries **7**. **Thirty four scene tokens that served on main no longer appear on any served page.** The image files are all still present; I checked every one of the 34 ids against the folder and **none is missing from disk**.

**This is not text loss and I want that on the record.** Chapter 1's words rose from 50,107 to 70,162 and its figures rose from 128 to 174. **The prose was kept and the pictures were replaced by drawn plates.** That may be a good decision. It is not a decision anyone has stated.

**`REPORT-R1-01.md` line f comes close and stops short.** It says the two built pages `polity/book/01a-historical-background.html` and `polity/book/01b-crown-rule.html` are leftovers of an older naming, are not in `BOOK`, and are not deleted. **It does not say what happened to the 34 pictures that were in them**, and that is the gap.

**Ruling A.**

1. **No image leaves a served page without a named list and a reason per row.** The implementor files **`polity/audit/REPORT-IMAGES-01.md`** before R3 item 4.
2. **The list has one row per file in `polity/assets/img/`**, 76 rows, with three columns: **displayed where** (page and station, or `none`), **status** (`served`, `retired`, `unused`), and for every `retired` row **the reason and where the fact it carried now lives**.
3. **A `retired` row is only honest if the fact survived.** "Replaced by a plate" is a valid reason and must name the plate. "Cut as decoration" is valid only where the image carried no fact, and the caption decides that, not the drawing.
4. **An `unused` row is a finding, not a decision.** Sixty nine unused images is 18 MB of repository and a shelf of unread pages. Either they come back in R8's annotation work or they are deleted with a reason. **Nothing stays in limbo by default.**
5. **No annotation work on the seven served scenes until this report exists.** Annotating seven while thirty four are unaccounted for is polishing the wrong three.

## 3. Finding B: the plate-context gate is advisory on 226 of 234 plates

**The report says it plainly and deserves credit for it:** 226 plates declare nothing. `--strict` exists and is not in the build.

**Ruling B.**

1. **Exit 0 is accepted for this round.** A gate that fails 226 pre-existing plates on the day it is written is a gate that gets disabled within a week.
2. **`--strict` must be green by the end of R8**, and until then **every plate a round builds declares its slots and entries.** The eight plates of this round do, and that is the standard.
3. **The twelve largest undeclared plates become R8's order**, as the report ranked them, and the standard's section 2 applies to each: what column did the table have, what does the plate carry, and where did the rest go.
4. **A plate that declares nothing may not be edited for any other reason without declaring**, because the second visit is where the declaration gets skipped.

## 4. Finding C: three stations are sitting on the ceiling

`s25-5` is at **698** and `s24-5` at **700**, against a ceiling of 700. Two stations thirty and two words from the line are not compliance, they are the text being cut to fit.

**Ruling C.** **A station above 650 words must be split before it takes another fact.** The band's top is a limit of reading, not a target to press against, and a station that arrives at 700 by deletion has usually deleted the wrong thing. The report says, for each station above 650, **what was removed to fit**.

## 5. A small numbering point, so it is never argued again

`s24-5` prints as **24.4**, because `s24-4` is unused as the blueprint says. **That is allowed**, and the printed numbers must run without a gap even when the ids skip. **The rule, for every page:** printed numbers consecutive, ids may skip, and the blueprint records which id is unused and why.

---

## 6. The next order

| # | Work | Gate |
|---:|---|---|
| 1 | **`REPORT-IMAGES-01.md`**, 76 rows, before anything else | Ruling A |
| 2 | R3 item 4, the remaining checkers of the round | R3 |
| 3 | Then R4, the facsimile proof | R3 |
| 4 | The twelve largest undeclared plates, in R8 | Ruling B |

**What I am not asking for:** any new plate, any annotation, any chapter beyond the round in hand. **The order stands and the images come first.**
