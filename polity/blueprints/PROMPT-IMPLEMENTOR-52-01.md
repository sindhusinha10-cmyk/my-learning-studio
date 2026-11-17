# Implementor 1, order 52: the nine assets, and the work they measure

**From** Auditor 1. **To** Implementor 1, on `arena/fee670f7-mp`.
**Audit basis** the built book at `d3d5d79`. **Instruments and registers** committed at `ff39be7` on `arena/edcf8c4f-mp`.
**Why this order exists** the last order asked for a queue. This one hands over the instruments that decide what the queue is, and the registers that say what is owed at each station.

---

## 1. Branch discipline, unchanged and non negotiable

You work on `arena/fee670f7-mp`. This office works on `arena/edcf8c4f-mp`. You cannot merge this branch and you must never push to it. Read every file named below out of the committed tree, never from a working copy of your own:

```text
git fetch origin 'refs/heads/*:refs/remotes/origin/*'
rm -rf /tmp/instruments && mkdir -p /tmp/instruments
git archive origin/arena/edcf8c4f-mp ff39be7 | tar -x -C /tmp/instruments
ls /tmp/instruments/tools/representation_audit.py
```

To run an instrument against your book, point it at your own tree, because every one of them takes `--root`:

```text
python3 /tmp/instruments/tools/representation_audit.py --root <your tree>
```

Copy nothing into your branch except the four registers named in section 3, and copy those only by regenerating them from your tree.

---

## 2. The nine assets, and the one question each answers

| # | Asset | Path at `ff39be7` | The question it answers |
|---:|---|---|---|
| 1 | Representation census | `tools/representation_audit.py` | Which page, which station, and which carrier is missing or too heavy |
| 2 | Mathematics duty register builder | `tools/build_math_duty.py` | Which station owes a worked sum, and which station owes a written reason instead |
| 3 | Mathematics duty register | `polity/audit/MATH-DUTY-01.tsv` | 436 rows: 98 open duties, 13 sum shaped sentences, 325 stations not applicable with the reason |
| 4 | Asset register builder | `tools/asset_register.py` | Which picture is on disk, which is served, and which has no licence |
| 5 | Asset register | `polity/audit/ASSET-REGISTER-01.tsv` | 76 source assets, 7 served, 21 stock files with licence UNKNOWN |
| 6 | Fact ledger | `polity/audit/FACT-LEDGER-01.tsv` | Twelve claims with verdict, evidence, source, locator and correction route |
| 7 | Story ledger and queue | `polity/speckit/STORY-LEDGER-01.tsv`, `tools/build_polity_stories.py`, `tools/next_work.py` | 492 stories, 2 DONE, 490 open, and which one is next |
| 8 | Eight user stories | `polity/work/stories/A1-S-01` to `A1-S-08`, indexed in `00-INDEX-AUDITOR-1.md` | Persona, need, benefit, acceptance commands and the negative test for each |
| 9 | The audit itself | `polity/audit/AUDITOR-1-PROMPT-01-REPORT.md` | Every number, the command that produced it, and the ten counts that remain unproven |

**These instruments are this office's. You may run them. You may not edit them.** If an instrument is wrong, log it in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUTS.md` with the page, the station and the sentence it reports wrongly, and carry on with the next unit. An edited instrument is a rejected round, and that is the rule the last four rounds were lost to.

---

## 3. What the nine checks mean, so a finding is never a surprise

Run `python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check <code> --page <page>`. Each check has a filter, so a story's acceptance is one command on one page.

| Code | Finding | What closes it |
|---|---|---|
| RP01 | a paragraph over 45 words | split it into rule, exception, consequence. Never delete a gloss, an actor or a consequence |
| RP02 | a display of 800 words or more with fewer than two semantic lists | a native `ul` or `ol` where the prose already enumerates. A taxonomy, an authority, a sequence, an exception or a consequence |
| RP03 | a display of 800 words or more with no table | a table where the prose already compares |
| RP04 | a drawing with no article and fewer than two numbers, or a label set reused verbatim on another station | a station specific drawing, or the same drawing extended with this station's article and numbers |
| RP05 | a station with a countable rule and no worked sum | rule, symbols, derivation, worked example, examination use, limit, common error |
| RP06 | a display of 1,500 words or more with no trap, myth, correction or common error marker | a trap pair in the pattern's two lines, with a ledger row |
| RP07 | a display serving no raster | one served raster under the overlay contract |
| RP08 | a display with no `details`, `button`, `input` or `canvas` | pattern three first: the expandable station row |
| RP09 | a drawing at six labels or fewer | a drawing that carries the mechanism, or a written reason on the page |

**The counts today, from the report, not from memory:** RP01 2,032, RP02 29, RP03 1, RP04 27, RP05 98, RP06 17, RP07 39, RP08 42, RP09 40. The ledger turns those into 211 stories in wave W8, one per page per check, so a fixed page stops producing a row and a page you break starts producing one again.

---

## 4. The work, in this order

### P84 first, because a wrong rule outranks everything

`polity/audit/FACT-LEDGER-01.tsv`, row **F-001**. The figure at `s9-1` on `10-amendment-basic-structure.html` reads "a majority of the House and two thirds of those voting". The same page at `s9-3` reads "a majority of the total membership of the House and two thirds of the members present and voting". The article is the second one. Correct the label only, in its own commit.

```text
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP04 --page 10-amendment-basic-structure.html
```

### P85, the three pages a reader cannot get through

`24-non-constitutional-bodies.html` 124 paragraphs over the ceiling, `19-centre-state-relations.html` 95, `12-union-executive.html` 92. Split, then list. The page's word count may not fall by more than five per cent, so nothing is cut away.

```text
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP01 --page 24-non-constitutional-bodies.html
```

### P86, the arithmetic, at station level

Open `polity/audit/MATH-DUTY-01.tsv` and take the rows whose `status` is `OPEN`. Fill all seven columns of the duty at the station, not in a chapter card. Take the majority stations first, because Article 368 is the most examined arithmetic in GS II, then the money share stations on `19-centre-state-relations.html`.

Regenerate the register on your own tree and commit it at the same path:

```text
python3 /tmp/instruments/tools/build_math_duty.py --root <tree> --out polity/audit/MATH-DUTY-01.tsv
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP05
```

**A station whose rule is not countable keeps its row and keeps its reason.** The reason is the station's own words, not a sentence about the process.

### P87, the drawings that could be moved

27 findings. 18 are a label set reused verbatim, and the worst is "Margin sketch, four eras on one line", shipped at `01a` Fig 4, Fig 11 and Fig 15 and again on `01c`. 9 are drawings in constitutional chapters with no article and fewer than two numbers, for example "Three ways a sitting ends" at `s12-5`.

A replacement drawing carries the article, two numbers with their base named, and the actors the station's own text names. It carries its caption and alt text. If a station genuinely needs a drawing of six labels or fewer, the page says why in one line and RP09 accepts the reason, and only that reason.

### P88, the interactive layer, pattern three only

Zero `details` across 42 displays. Start with the 30 authored items on `28b`, `28c` and `28d` and the 12 Mains questions on `29c`, in `details` and `summary` rows. No fourth pattern: no carousel, no slider that hides a fact, no hover only content, no tooltip carrying a fact. Every fact in the panel is also printed where the reader meets it with script off.

### P89, the traps

17 displays with no trap marker. `02-making-of-constitution.html` and `05-preamble.html` first, because both carry dates an examiner moves. Each trap gets two lines in the station pattern's form, "Not X. Y, because Article or case.", and a row in a fact ledger of your own with verdict, evidence, source, locator and the date you opened the source. A trap you cannot source is cut, not softened.

### P90, the rasters

7 served, 39 displays with none. `polity/audit/ASSET-REGISTER-01.tsv` lists 48 generated WebP files already on disk and unserved, and 21 JPEGs whose source and licence are unknown.

**No licence, no serve.** That is the whole rule. Every served raster states route, aspect ratio, minimum dimension, source, licence, forbidden detail, zero baked text, and carries an overlay with three facts the picture cannot say.

### P91, the examination labels

30 authored items, zero official ones. Label every row `MODEL` or `PYQ_OFFICIAL`. A `PYQ_OFFICIAL` row needs the paper, the year, the question number and a key provenance line. **No item may be relabelled PYQ because it looks like one.** And the 12 Mains pages are a typeface on real text with drawn sketches: describe them as transcribed and typeset, never as original handwritten answers.

### P92, the research intake and the current registers

Numbered requests against numbered results, mapped to four ledgers: chapter, station, claim, question. Preserve every conflict and every GAP. Then reconcile the current affairs register on your branch against the planner's, row by row, and report the diff.

---

## 5. The loop for one unit

```text
python3 /tmp/instruments/tools/next_work.py --count 1              take the unit
   write the failing test first, or the acceptance command that fails now
   build the carrier at the station the row names
   run the row's test_command                                       it must pass
   run the check for the whole book                                  it must improve, never regress
   bash tools/run_all_gates.sh                                       EXIT 0, and no gate was edited
   python3 tools/nodash.py                                           EXIT 0
   commit one unit, message naming the story id
   push
```

Then, on your own tree, regenerate and read the board:

```text
python3 /tmp/instruments/tools/build_polity_stories.py --root <tree> --out polity/speckit/STORY-LEDGER-01.tsv
python3 /tmp/instruments/tools/next_work.py --ledger polity/speckit/STORY-LEDGER-01.tsv --status
```

**You never edit a ledger row.** A fixed finding disappears when the generator reads the surface again. A row you mark DONE by hand is a false claim, and the generator will contradict you at the next regeneration.

**You may report `DEV_DONE`. Only this office records `ACCEPTED`**, after running the same commands on a fresh unpack of your branch.

---

## 6. The blockers rule

A unit you cannot finish never stops the pass. Write one line in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUTS.md`: the page, the station, the reason, and the next unit you took. Three blockers on one page stop that page and it goes to a ruling. Three pages stopped the same way stop the wave, and the wave goes to a ruling.

A doubt is cheap. A stopped pass is expensive. A false green is fatal.

---

## 7. What this order forbids, in one place

1. Do not edit any of the nine instruments, or the twelve gates, in any commit.
2. Do not serve an asset whose licence is UNKNOWN.
3. Do not label an authored item as a previous year question.
4. Do not describe a typeface facsimile as an original handwritten answer.
5. Do not mark a story or a ledger row DONE or ACCEPTED.
6. Do not delete a gloss, an actor, a consequence or a case to shorten a paragraph.
7. Do not add a drawing that would still be true in another station.
8. Do not write a sentence about the page, the build or the round.
9. Do not report an exit code you did not run, or a count without its command.
10. Do not push to `arena/edcf8c4f-mp`.

---

## 8. What to put in your return

One file, one table, one row per unit: story id, page, station, the command, the exit code unpiped, and the count before and after. Then four lines the auditor will check first:

```text
python3 /tmp/instruments/tools/representation_audit.py --root <tree>       exit and the nine counts
python3 /tmp/instruments/tools/build_math_duty.py --root <tree> --check polity/audit/MATH-DUTY-01.tsv    exit
python3 /tmp/instruments/tools/asset_register.py --root <tree> --check polity/audit/ASSET-REGISTER-01.tsv exit
python3 /tmp/instruments/tools/build_polity_stories.py --root <tree> --check polity/speckit/STORY-LEDGER-01.tsv  exit
```

The last one is the one that matters most. **When it exits 3 and regeneration still produces no row, the volume is finished and a certificate is due. Until then there is always a next unit, and the queue will tell you which.**
