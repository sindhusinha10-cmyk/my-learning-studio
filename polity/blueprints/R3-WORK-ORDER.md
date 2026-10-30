# R3 work order: the numbered items, and what "R3 item 4" means

**Planner, 30 October 2026. This file is the authority for the round.** If a chat message and this file disagree, **this file wins**, and if this file and a ruling disagree, the ruling wins and this file is corrected in the same commit.

**Why this file exists.** The implementor asked a fair question: *"R3 item 4 is not defined anywhere in the repo."* **That is my defect, not theirs.** The items were listed in a chat prompt and in `RULINGS-R3-02.md` section 4 as prose, and a phrase like "R3 item 4's remaining checkers" is not an instruction. **From this commit, every round item has a number, an owner, a command and an acceptance test, and the number is stable.**

**Baseline for this order:** implementor `53d576e`, measured by the planner on a clean `git archive`. **Every number below is the planner's own, and each carries its command.**

---

## 0. The four standing gates, and the answer to "which four checkers"

**The question was "which four checkers do you mean".** The answer is: **not the four in the round's list, and nothing new is being asked for here. These are the four gates that already exist in `tools/` and that no round has ever reported on.** They are `check_plates.py`, `check_units.py`, `check_chapter.py`, `check_keys.py`.

**Measured by the planner at `53d576e`, unpiped, with the exit code read from the process and not from a pipe:**

| Gate | Exit | What it says |
|---|---:|---|
| `python3 tools/check_plates.py` | **1** | 0 plates under budget, 0 drawn and unused, **14 stations promised a Room or Hub plate and without one** |
| `python3 tools/check_units.py` | **0** | **19 counts without a base on 32 pages**, most of them pairs the tool reads as separate |
| `python3 tools/check_chapter.py` | **0** | per chapter, the missing pattern elements, listed and not failing |
| `python3 tools/check_keys.py` | **0** | **0 keyed answers checked**, so it proves nothing yet and it is not wrong |

### Item 0.1, `check_plates.py`: exit 1 is a real backlog and it is not silenced

**The 14 are:** `11-system-of-government` `s10-0`, `s10-7`, `s10-8`; `12-union-executive` `s11-3`, `s11-5`, `s11-11`; `15-state-legislature` `s14-1`; and seven more the tool prints.

**Ruling.** Each of the 14 is resolved **one of three ways, and the choice is recorded per station**:
1. **the plate is drawn** in R8, with its slug and its allowance line taken out of an existing one;
2. **the promise is withdrawn** in the chapter blueprint, with a reason, because a station that has no room does not need a Room plate, and a blueprint promise that nobody intends to keep is a false gate;
3. **deferred to R8 by name**, which is not a resolution and may be used only if the station is on the chapter 01 surgery list.

**`check_plates.py` is not wired into `--check` until it is green.** Wire a red gate and the gate gets disabled within a week, which is the argument the plate context round already accepted.

### Item 0.2, `check_units.py`: fix what one round can, classify the rest

**The 19 are not 19 defects.** The sample shows the tool's own reading: *"read together, these are the count and its base"*. **Ruling:** the round fixes **every row the tool prints as "the only count of its class in this station, and no base word within a sentence of it"**, which is the class that is genuinely a defect, and **records every "read together" row as explained with one line in the report.** Then the count is a number with a meaning instead of 19.

### Item 0.3, `check_chapter.py`: a report, not a gate

**It exits 0 by design and lists what each chapter lacks.** **Ruling: wire it into `--check` as a printed table**, not as a failure, so every build report carries the missing pattern elements without anyone asking. **Those lines are the R8 work list**, and they are the same seven flags `IMPROVEMENT-ANALYSIS-01.md` scores.

### Item 0.4, `check_keys.py`: a counter, and it must say "0 checked" out loud

**0 keyed answers exist, so a green exit means nothing.** **Ruling:** every report line for this gate reads **`0 keyed answers checked`**, never "pass". It becomes a gate the day chapter 27 prints its first item.

---

## 1. Items complete and accepted

| Item | Commit | What was checked | Ruling |
|---|---|---|---|
| **1. `--stale` in both directions, and the 1783 date** | `0e75e6a` | the gate now returns the stale count; the wrong date was on four unserved files and is corrected | **accepted**, and the detail is in `53d576e` |
| **2. `check_markers.py`, and the eight `<!--PLATE:-->` markers** | `2812c6b` | the gate is wired into `build_book.py --check` at line 588; **no built page carries a marker**; **2 source markers remain**, `01a` `<!--PLATE:Plassey-->` and `01b` `<!--PLATE:Buxar 1764-->` | **accepted with one condition**: the two remaining markers are answered in **item 3.2** below, and the source may not keep a marker that no build expands |

**Verified by the planner at `53d576e`:** `grep -rl 'PLATE:' polity/book/*.html` returns **nothing**, and `grep -rn 'PLATE:' polity/book/src` returns **two**.

---

## 2. The round's remaining items, numbered

### Item 3.1. The elite document rows, four files

**Measured.** Still present at `53d576e`:

| File | Line | The row |
|---|---:|---|
| `tools/build_book.py` | 131 | `('28-elite-document', '28', '“An Elite Document”?', 'planned', ...)` |
| `tools/build_polity.py` | 152 | `('28', 'elite-document', '“An Elite Document”?', 'M6', ...)` |
| `tools/chapter_data_c.py` | 197 | `ch('28', 'elite-document', ...)` |
| `tools/make_prompts.py` | 54 | `'28': 'Constituent Assembly criticism elite'` |

**Do.** Delete the two planned rows and correct the two other carriers so display **28 is the Mains Answer Lab** and the elite document is display **03**, which already exists as `03-elite-document`.
**Then add the general check to `check_numbering.py`:** **a `planned` row may not hold a display number another chapter already owns**, and the build fails when it does. The bug is worth more than its fix.

### Item 3.2. The two remaining `<!--PLATE:-->` markers

**Do.** Each becomes one of three things, and the report says which: a `<!--FIG:slug-->` with a figkit layout **and an allowance line taken out of an existing one**; a `<!--SCENE:id-->` over an existing image; or deleted with a reason. **Deleting them to make the source tidy is not permitted**, and **no allowance line may be added**: the cap stays **93**.

### Item 4.1. `check_render.py`, and the figures below the floor

**The rule is fixed.** `rendered = font size x display width / viewBox width`. At a **980 display** and a 980 viewBox the two are equal, so the check is arithmetic. **Floor 11.00 rendered px. Computed, never eyeballed.**

**What it must measure:** every `<text>` inside every `<figure>` on a **built** page, against that figure's own `viewBox` and the display width its page sets, and it prints page, figure slug, label and computed size.

**The order of the rewrite, by count descending, measured by the planner:**

| Chapter | Below floor |
|---|---:|
| 11 Union Executive | **13 of 13** |
| 23 Non-Constitutional Bodies | **13 of 16** |
| 10 System of Government | **9 of 10** |
| 7 Fundamental Rights (08a, 08b, 08c) | **17 of 17 across three pages** |
| 22 Constitutional Bodies | **6 of 6** |
| rest | 13 |

**Ruling: the checker lands this round. The rewrites do not.** The rewrites are R8, in the order above, and the round that lands the checker reports the count and nothing else. **A round does not get to invent a tool and then spend it.**

### Item 4.2, NEW, asked by the implementor and granted: printed figure numbers must run consecutively

**This is a good catch and it is accepted as a gate.** Measured on `polity/book/01c-crown-and-transfer.html` at `53d576e`: **116 figures on the page, 100 numbered, and 14 holes: 79, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98 and 105.**

**Do.** A gate inside `check_render.py` or beside it that **fails** when, on any built page, the printed `Fig N` sequence has **a hole, a duplicate, or a figure with no number**. A hole means a figure was removed and the rest were not renumbered, which is exactly how a reader loses their place.

**Acceptance:** the 14 holes on `01c` are closed in the same commit, the count is printed, and the gate is wired into `--check`.

### Item 5. The allowance ledger, ordinals to slugs

**Why it is urgent and not tidy:** when chapter 02's duplicate was deleted, three keys moved (figure 3 gone, 6 became 5, 10 became 9) and **no plate moved**.
**Do.** Migrate `tools/figure_allow.tsv` keys from `(slug, ordinal, problem)` to `(slug, figure slug, problem)`, with **a row diff in the report**, and **93 lines before and after**. If a figure has no slug, it gains one in `figures_all.py` in the same commit.

### Item 6. `check_annot.py`

**Per `INTERACTIVE-SVG-SPEC-01.md` section 6:** six fields per pin, unique ids, the key covering every pin and no others, every source line a chapter reference or `to verify`, **the floor computed as `11 x canvas_width / 980`**, no `<script>` in the SVG, a resolvable image href, and **a run with every script stripped still carrying each pin's label and each key row**.

**Proven on a pin with its source line removed.** There is no annotated page in the book yet, so the proof is on `polity/audit/prototypes/scene-nandakumar.html` and its data table. **The round does not annotate a new scene.**

### Item 7. `check_plate_context.py --strict`, new plates only

**Do.** Wire `--strict` so that **every plate a round builds** must declare its slots and entries, while the **226 undeclared** stay counted and named and do not fail the build. **`--strict` overall is green by the end of R8**, not now.

### Item 8. `tools/book_status.py` and `GENERATED-STATUS-01.md`

**Do.** One generated file at `polity/audit/GENERATED-STATUS-01.md`, regenerated by one command, carrying per chapter: pages, stations, station words, median, figures, figures below the floor, plates declared, scene tokens, `to verify` count, and **the commit it measured**. **It is generated, committed and never hand edited**, and from that commit **no report may quote a status number that is not in it.**

### Item 9, NEW, the publisher's rule: `check_selfcontained.py`

**Per `SELF-CONTAINMENT-STANDARD-01.md` section 4:** every abbreviation of three to six capitals expanded in brackets within 140 characters of its **first use on that page**; no bare `Article N` or `section N` standing as a whole sentence; every SVG figure carrying a caption of fifteen words or more **and** a text key or data twin inside the same figure; a cross reference sitting in a paragraph that also says the thing.
**The starting number, measured: 120 distinct abbreviations across 32 pages, 12 expanded, 10 per cent.** The report prints used, expanded, and the share, per chapter.
**Proven on a deliberately broken page.**

### Item 10, NEW, asked by the implementor and granted: the image ledger gate

**Accepted, and it is the right shape.** Two rules, both mechanical:
1. **Every file in `polity/assets/img` has a status row** in `polity/audit/REPORT-IMAGES-01.md`, and the values are **`served`, `held: <round>, <station>`, `retired`, `deleted`**. A file with no row **fails**.
2. **Every page reference resolves.** Every `<img src>` and every `SCENE:` id on a built page names a file that exists, **resolved from that page's own directory**, which is the same rule `check_fonts.py` uses and the same trap: the book sits one level down and the site does not.

**Acceptance:** the gate fails on a file moved out of the folder with its row untouched, **proven**, and the 35 unused are now `held` with a round and a station, or `deleted`.

---

## 3. The open items of `REPORT-IMAGES-01`, which the implementor asked about

**Their question:** what to do about items 3, 4 and 5 of that report. **The answer, one line each.**

| Report item | Ruling |
|---|---|
| **The 35 unused: 21 ingested jpgs, 4 `08b-i*`, 10 `01-s*`** | **25 are `held: R8`**: 21 for chapter 02's scenes at `s2-*`, 4 for `08b` at `s7b-*`. **8 of the `01-s*` are displayed only on the older unserved surface** and get tokens in the book or the surface is deleted with them. **2 are deleted with a reason.** All 35 rows are settled in item 10's commit, and none stays `unused` |
| **The four details that live nowhere** | **They are research, not a build.** Opened as **R-38** for the researcher: the Penal Code as submitted in 1837, March 1931, the ratification of the Gandhi-Irwin Pact, Patel as president in 1931. **Nothing is printed from a caption.** The Penal Code goes first |
| **The Bhognadih spelling** | **`Bhognadih` stands**, because the page prints it and the caption was the error. **A file name need not match a printed place name.** No change |

---

## 4. The order, the gates and what is not in this round

| Order | Item | Round gate |
|---:|---|---|
| 1 | 0.1 to 0.4, the four standing gates reported, `check_units` fixes, `check_chapter` wired as a table | report |
| 2 | 3.1 elite rows and the numbering check, 3.2 the two markers | build green |
| 3 | 4.1 `check_render.py`, 4.2 the figure number gate with the 14 holes closed | build green |
| 4 | 5 the ledger to slugs, 93 before and after | build green |
| 5 | 6 `check_annot.py`, 7 `--strict` for new plates, 9 `check_selfcontained.py` | each proven on a broken sample |
| 6 | 8 `book_status.py` generating the status file, 10 the image ledger gate with all 35 rows settled | build green |

**Not in this round, and a report that does them is a report that skipped the round:** any new plate or allowance line, any annotation of a served scene, any chapter edit beyond the two markers, chapter 01's surgery, chapters 27 and 28 beyond their proofs, and any rewrite of the 71 figures below the floor.

## 5. The report form for this round

**The eight lines of `rounds/00-INDEX.md`, plus, in this order:**
1. **the four standing gates, each with its exit code read from the process and not from a pipe**, and the classification of the 19 unit counts;
2. **the two markers and what each became**;
3. **the figure number gate, with the 14 holes named and closed**;
4. **the ledger, 93 before and 93 after, with the row diff**;
5. **each new checker, with the broken sample it caught and the exit code**;
6. **the status file's path and the commit it measured**.

**Every number carries its command.** A report line reading `exit 0` beside a check the reader cannot reproduce is a defect in the report before it is a defect in the tree.
