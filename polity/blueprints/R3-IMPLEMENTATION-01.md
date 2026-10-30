# R3 implementation: how each item is actually built

**Planner, 1 November 2026. This is the build sheet for `R3-WORK-ORDER.md`. The work order says what and why. This file says how, in what order, with what output, and what to do when a gate is red.**
**Baseline: implementor branch `arena/fee670f7-mp` at `53d576e`. Confirm the baseline first: `git rev-parse --short HEAD` must print `53d576e` or say so in the report.**
**One round, one commit, one report. Six work sessions, in the order of section 1.**

## 0. House rules for every tool in this round

**Every new tool follows the same shape, because a tool that differs from the others is a tool nobody runs.**

```
python3 tools/check_<name>.py                    # whole book, exit 1 on a failure
python3 tools/check_<name>.py --book polity/book # explicit root
python3 tools/check_<name>.py --report X.tsv     # machine readable rows
python3 tools/check_<name>.py --selftest         # prove the rule on a page built to trip it
```

- **Exit 0 means clean, exit 1 means a failure was found, exit 2 means the tool could not run.** Never exit 0 when the tool could not read the book.
- **Every failure line prints: page, station or slug, the label, and the computed number.** A line that says only "FAIL" is not a line.
- **The report's numbers come from these tools, not from memory.** Every number in the R3 report carries the command that produced it.
- **No piping.** An exit code is read from the process.

**The `--check` wiring.** `tools/build_book.py --check` calls each gate and prints one line per gate. `build_book.py:588` already shows the pattern with `check_markers`. Wire a gate into `--check` **only when it is green**, per item 0.1's ruling.

## 1. The order, because six of these depend on each other

| Session | Items | Why in this order |
|---|---|---|
| **1** | 3.1, 3.2 | both are source edits, no measurement, and they clear the way for `check_numbering` |
| **2** | 4.1 `check_render.py` | everything downstream measures figures through it |
| **3** | 4.2 numbering gate, item 5 ledger to slugs | both need `check_render`'s figure walk |
| **4** | 6 `check_annot`, 7 `--strict`, 10 image ledger gate | three gates that share the "declares itself" idea |
| **5** | 9 `check_selfcontained`, 8 `book_status` | the status file quotes the other tools, so it is built last |
| **6** | 0.1 to 0.4 the four standing gates, then the report | the four are read against a book that has already changed |

## 2. Item 3.1, the elite document rows

**Files and exact edits, on `53d576e`:**

| File | Line | Action |
|---|---:|---|
| `tools/build_book.py` | 131 | **delete the tuple** that plans `28-elite-document` |
| `tools/build_polity.py` | 152 | **delete the row** that plans `28`, `elite-document` |
| `tools/chapter_data_c.py` | 197 | **correct** the `ch('28', 'elite-document', ...)` call so display 28 is the mains lab, not the elite document |
| `tools/make_prompts.py` | 54 | **correct** the `'28': 'Constituent Assembly criticism elite'` label |

**Then the general rule, which matters more than the four edits.** In `tools/check_numbering.py` add:

```
For every row with status 'planned' in the build tables:
    if its display number is owned by any chapter that is not planned:
        FAIL "<file>:<line> plans display <n> for '<slug>' but <owner> already owns display <n>"
    if two rows claim the same display number:
        FAIL "<a> and <b> both claim display <n>"
```

**Acceptance:** `python3 tools/check_numbering.py` exits 0 after the edit, **and exits 1 when one of the deleted rows is put back**, which is the selftest to write into the report. The number 28 appears exactly once in the build tables and it is the mains lab.

## 3. Item 3.2, the two dead markers

**Measured at `53d576e`:** `01a-trading-company.html:275` carries `<!--PLATE:Plassey-->` and `01b-company-rule.html:14` carries `<!--PLATE:Buxar 1764-->`.

**Both are deleted, and here is the reason the report must print:** each page **already carries a drawn figure that holds the event**. `01a` has three figures and 17 mentions of Plassey, `01b` has three figures and 9 of Buxar. **A second plate of the same event is repetition, and the marker was a promise nobody intended to keep.**

**The do:**
1. Delete the two marker lines.
2. In the report, name **which existing figure on that page carries the event, by its printed number and caption**, so the deletion is proved and not asserted.
3. **Add no allowance line.** The cap is 93 and it may only fall.
4. **Run `python3 tools/check_markers.py` unpiped**, and print its exit code: it must go from 2 markers to 0.

**If, and only if, the round finds that no existing figure on the page actually carries the event, the marker becomes a `<!--FIG:slug-->` with a figkit layout, and then an allowance line must be retired from the same page.** The report says which line was retired.

## 4. Item 4.1, `tools/check_render.py`

**The rule:** `rendered px = font size x display width / viewBox width`, floor **11.00**, computed.

**Inputs and parsing, in this order:**

1. **Display width.** Read it from the page's stylesheet or the `svg` rules the page sets. The book's convention is a 980 display; where a page sets its own, take the page's value and print it. If no width is set for a figure, **use 980 and mark the line `assumed 980`**, because an unmeasured figure is a defect even when it passes.
2. **The figure's own viewBox.** Take `viewBox` from the `<svg>` inside the `<figure>`, not from the `<figure>`. **A nested `<svg>` is measured against its own viewBox**, and the report prints the nesting depth.
3. **Every `<text>`.** Take the `font-size` from the attribute, else from a `style=` on the same element, else from the nearest ancestor `<g>` in the same svg, else the svg's default. **An inherited size that cannot be resolved is a failure line, not a pass.**
4. **`preserveAspectRatio`.** If it is not the default, the scale is not the width ratio and the tool prints `unscored: preserveAspectRatio` and counts it as a failure to measure, never as a pass.

**Output line, exactly:**

```
BELOW FLOOR  page=11-system-of-government  figure=s10-3  label="CHIEF SECRETARY"  size=9.4  display=980  viewBox=1200
```

**Summary block at the end:**

```
check_render.py: 234 figures, 392 text runs, 71 below 11.00, 0 unmeasured, exit 1
```

**Selftest:** a fixture page `tools/fixtures/render-two-sizes.html` with one 14 px text and one 9 px text, and the tool must report exactly one line.

**Not in this item:** the rewrites. The tool reports 71 and stops. **Rewrites are R8 in the order 11 (13), 23 (13), 10 (9), 7 (17), 22 (6), rest.**

## 5. Item 4.2, printed figure numbers

**Same tool, a second gate.**

1. For every built page, take the printed labels matching `Fig\s+(\d+)`, in document order.
2. **Fail on a hole:** the sequence must be `1..n` with no gap.
3. **Fail on a duplicate.**
4. **Fail on a `<figure>` that carries no printed number**, where the page numbers any figure at all.

**The 14 holes on `01c-crown-and-transfer.html` are closed by renumbering the figures in document order from 1 to the last**, which prints 116 numbers for 116 figures. The 16 figures that carried no number gain one.

**Acceptance:** `python3 tools/check_render.py --figures` exits 0, the report prints `116 figures, numbers 1 to 116, 0 holes, 0 duplicates, 0 unnumbered`, and the gate is wired into `--check`.

## 6. Item 5, `tools/figure_allow.tsv` from ordinals to slugs

**Today the key is `(page, ordinal, problem)`**, 93 data rows after a 4 line comment header, for example:

```
02-making-of-constitution	2	smallest font	the smallest line is the label "YEAR" at 10.4px; ...
```

**The new key is `(page, figure slug, problem)`.** Two ordinals can point at different figures after any deletion, which is how chapter 02's three keys silently moved.

**The migration, as a committed script `tools/migrate_allow.py`:**

1. Read each old row.
2. Open the built page, take the Nth `<figure>` in document order, and read its slug from `data-slug`; if it has none, look the figure up in `figures_all.py` by its plan key and take the slug there; if it has neither, **stop and print the row**, because a figure with no identity is the defect being fixed.
3. Write the new row with the same problem and the same reason text.
4. **Assert 93 rows before and 93 after**, and write `tools/allow-diff.tsv` with `old key, new key` for every row.
5. Commit the new ledger, the diff, and the script.

**Acceptance:** `wc -l` of the data rows is 93 before and after, the diff has 93 lines, the report prints the **three chapter 02 rows that would have moved** and shows they no longer can.

## 7. Item 6, `tools/check_annot.py`

**Six fields per pin, and nothing less:** `id`, `x` and `y` as percentages, `label`, `source` (a chapter reference or `to verify`), and a `key` row. The pins live in one data table, per `INTERACTIVE-SVG-SPEC-01.md` section 6, which is the `PINS` table in `tools/figures_all.py`.

**Checks, in order:**

1. every pin has all six fields and no extra field;
2. ids are unique across the page;
3. **the static key covers every pin and names no pin that does not exist**;
4. every `source` is a chapter reference or the literal `to verify`;
5. **the label floor is `11 x canvas_width / 980`**, computed;
6. no `<script>` inside the `svg` element itself;
7. every image `href` resolves from the page's own directory;
8. **the stripped run:** re-render with every script removed, and **every pin's label and every key row must still be present in the static output.** This is the check that the plate is the artefact and the panel only repeats it.

**Proven on:** `polity/audit/prototypes/scene-nandakumar.html` and its data table. **Remove one pin's source line in a copy and the tool must fail on check 4**, and the report shows that failure. **This round annotates no new scene.**

## 8. Item 7, `--strict` for new plates only

**`tools/check_plate_context.py` already has `--strict`, and it fails on all 226 undeclared plates.** That is why it is not wired.

**Do:** add `--since <sha>`.

- The tool takes the plate slugs **built or changed since that sha** from `git diff --name-only <sha> -- polity/book/src`.
- Under `--since`, **only plates on those pages must declare their slots**, and the 226 stay counted in the summary line.
- `python3 tools/check_plate_context.py --strict --since 53d576e` must **exit 0 today**, because this round builds no plate.
- Wire it into `--check` as `--strict --since <the round's baseline>`, and the baseline is bumped by each round's report.

**Acceptance:** green today, and a red proof: add a plate with no declaration to a scratch copy and see it fail.

## 9. Item 8, `tools/book_status.py`

**One command, one file, never hand edited:** `python3 tools/book_status.py > polity/audit/GENERATED-STATUS-01.md`.

**Columns, per chapter:** display number, pages, stations, total station words, median station words, figures, figures below the floor, plates declared, scene tokens, `to verify` count.

**Header, always:** the commit measured (`git rev-parse --short HEAD`), the date, and the command.

**It imports the canonical counters and re-implements none of them:** `station_words.py` for stations and words, `check_render.py` for the floor, `check_plate_context.py` for declarations, `image_register.py` for scene tokens, `check_selfcontained.py` for abbreviations. **If a counter disagrees with one of those tools, the tool wins and this file is corrected.**

**The rule that gives it teeth:** from this commit, **no report may quote a status number that is not in `GENERATED-STATUS-01.md`.**

## 10. Item 9, `tools/check_selfcontained.py`

**Four checks, and each has a false positive rule, because a gate that cries wolf is turned off.**

| Check | Algorithm | False positive rule |
|---|---|---|
| **1. abbreviation expanded at first use** | find every token matching `\b[A-Z]{3,6}\b` in the page's text, skip roman numerals and figure labels, take the **first** occurrence, and look for a bracket `(...)` within **140 characters after it** that contains a word of 4 or more letters starting with the same first letter, or the same letters spaced | a token that appears only inside `svg` text is skipped and counted separately |
| **2. no bare reference as a whole sentence** | split into sentences; fail when a sentence is only `Article <n>`, `Section <n>`, `Article <n>(<m>)`, or `the Article` | a sentence inside a table cell used as a heading is skipped |
| **3. every SVG figure carries words** | for each figure holding an svg: a caption of **15 words or more**, and a text key or `<desc>` of **20 words or more** inside the same figure | a figure whose caption is a quotation is skipped and counted |
| **4. a cross reference is restated** | a `see chapter N` or `see station X` must sit in a paragraph that also names the thing, inside the same paragraph | an entry in a table of contents is skipped |

**Output:** per chapter, `used, expanded, share`, plus the failure lines. **The starting number, measured: 120 distinct abbreviations across 32 pages, 12 expanded, 10 per cent.**

**Proven on a deliberately broken page:** `tools/fixtures/selfcontain-unexpanded.html` with three abbreviations, one expanded, one bare `Article 21.` sentence and one svg with no caption. **The tool must report exactly four failures**, and the report shows them.

## 11. Item 10, `tools/check_images.py`, the image ledger gate

**Two mechanical rules.**

1. **Every file in `polity/assets/img` has exactly one row in `polity/audit/REPORT-IMAGES-01.md`**, and the status is one of `served`, `held: <round>, <station>`, `retired`, `deleted`. **A file with no row fails. A row with no file fails unless the status is `deleted`.**
2. **Every reference resolves from the page's own directory.** Collect every `<img src>` and every `SCENE:` id on every built page; map a scene id to its file through `image_register.py`; resolve relative to the built page's directory, **not the site root**, which is the trap `check_fonts.py` already documents.

**Failure lines:**

```
NO ROW       file=polity/assets/img/scene-plassey.jpg
MISSING FILE status=served row=scene-plassey.jpg resolved=polity/assets/img/scene-plassey.jpg
BROKEN SRC   page=03c-the-legacy  src=../assets/img/x.jpg  resolved=polity/assets/img/x.jpg
BAD STATUS   row=scene-buxar.jpg  status="kept"   expected one of served, held, retired, deleted
```

**Proof, and the report must show it:** move one file out of `polity/assets/img` with its row untouched, run the gate, see `MISSING FILE`, put it back, run again, see green.

**Acceptance:** green after the 57 rows change to `retired, deletion scheduled: end of R8` and the 10 become `held: R8, <station>`, **with no file moved**.

## 12. The four standing gates, read last, on the changed book

Each is run **unpiped**, and the exit code is printed:

| Gate | Report line |
|---|---|
| `python3 tools/check_plates.py` | exit code, and the 14 stations **each with its resolution**, drawn in R8 / promise withdrawn with the reason / deferred with the round |
| `python3 tools/check_units.py` | exit code, rows fixed, rows explained, the count |
| `python3 tools/check_chapter.py` | exit code, and the printed table kept as the R8 work list |
| `python3 tools/check_keys.py` | **`0 keyed answers checked`**, and never the word pass |

**`check_plates.py` is not wired into `--check` this round.** It is red, and a red gate wired in is a gate that gets switched off.

## 13. What R3 is done means, in nine lines

1. `check_numbering.py` exits 0, **and exits 1 with an elite row restored**.
2. `check_markers.py` exits 0, down from 2 markers.
3. `check_render.py` prints **234 figures, 71 below the floor, 0 unmeasured**, exit 1, and **the 71 are not rewritten**.
4. `check_render.py --figures` exits 0 on every page, **and `01c` prints 116 numbers with no hole**.
5. `figure_allow.tsv` has **93 rows before and after**, the diff has 93 lines, and **no key can move when a figure is deleted**.
6. `check_annot.py` exits 0 on the prototype, **and fails when a pin's source line is removed**.
7. `check_plate_context.py --strict --since 53d576e` exits 0, and the 226 are still counted.
8. `book_status.py` writes `GENERATED-STATUS-01.md` in one command, **carrying the commit it measured**, and `check_selfcontained.py` reports **120 used, 12 expanded, 10 per cent**.
9. `check_images.py` exits 0 with **9 served, 10 held, 57 retired**, **0 files moved**.

**The report is the eight lines in `rounds/00-INDEX.md` plus these nine, and every number carries its command.**

## 14. The five things R3 must not do, because each has already been tried

1. **Do not rewrite a figure** to make the floor green. The checker lands, the rewrites are R8.
2. **Do not add an allowance line.** 93, and only down.
3. **Do not annotate a served scene.** The proof is the unserved prototype.
4. **Do not wire a red gate into `--check`.**
5. **Do not delete a marker to tidy a source.** A deletion without the figure that carries the event named in the report is not a resolution.
