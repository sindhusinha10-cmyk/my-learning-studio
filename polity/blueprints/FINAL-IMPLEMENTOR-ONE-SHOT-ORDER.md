# The one-go order: everything left before a freeze, as stories with commands

**Issued by** Auditor 1 for the CEO and Chief Architect, branch `arena/edcf8c4f-mp`, 2 November 2026.
**Executed by** Implementor 1 on `arena/fee670f7-mp`.
**Operating frame** `polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md`. Every item below is a story, with tasks, acceptance criteria that are commands, and a negative test. **One pass, no halting.** A doubt goes to `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` and the pass continues.

---

## 0. Three corrections to the brief, before a line of it is followed

The order I was asked to issue describes work at a tree that no longer exists. **Read this section first, because following the brief as written would redo five pieces of finished work and skip two pieces that are actually open.**

**Correction 1. Waves 3, 4 and 5 are already built and already verified.** The implementor landed twelve commits ending `c537437`, and this office re-ran all twelve gates on a fresh unpack:

```
figcheck --strict        EXIT=0    818 figures, 0 fail, ceiling = 26, grid test = 4 labels
check_chapter --strict   EXIT=0    29 of 29
coverage_audit --gaps    EXIT=0    TREATED 36
check_parity             EXIT=0    7 rules, and its selftest catches seeded drift
check_render             EXIT=0    392 of 392 at the floor
Appendix A               506 rows, 0 duplicates, spot checked by hand
```

So **wave 3a is done, wave 3b is done for 58 of 64 drawings, wave 3c is done, wave 4 is done for 33 of 36 rows, and wave 5 is done.** The tree is at **87 of 100, CONDITIONAL**, not 53. Reissuing those five waves would cost a day and change nothing.

**Correction 2. `check_chapter.py` already strips comments.** Wave 3c is not outstanding. `tools/check_chapter.py` line 57: `prose = re.sub(r'<!--.*?-->', '', s, flags=re.S)`, with the reason written above it. There is nothing to do here, and the audit that asked for it was reading an older tree.

**Correction 3. The thirty five illustrations are not in this repository.** You report that they were unzipped into `polity/assets/img/`. That directory holds **76 files and the 35 are not among them**: the newest are 21 legacy `.jpg` files committed on 26 October, and every `.webp` in the folder predates this week. Nothing in the tree was added today.

**So step one of the pass is to make the images land, and to say what they are.** The rules for that are story `S-15` below, and they are not decoration: a generated scene enters a book only as a **named reconstruction with a dated caption and a source for every fact the caption states**.

---

## 1. The loop, in nine steps

Runs once per story. Full text in `SPECKIT-OPERATING-MANUAL-01.md`.

| Step | Who | Leaving condition |
|---:|---|---|
| 1 | Architect | the story file exists at `polity/work/stories/S-<n>-<slug>.md` |
| 2 | Auditor 2 | every AC is a command with a threshold, and can fail |
| 3 | Implementor | the test is written first and fails for the right reason |
| 4 | Implementor | subtasks run, one commit each, no gate moves backwards |
| 5 | Implementor | the AC run unpiped, exits pasted into the report |
| 6 | Implementor | **any failing AC is fixed and every AC is re-run from AC-1** |
| 7 | Auditor 2 | re-runs on a fresh unpack, not the working tree |
| 8 | Auditor 2 | ticks `verified`, or returns the story naming the failing AC |
| 9 | Architect | closes the story, opens the next |

**Two rules that decide whether this pass is accepted.**
1. **A gate may not be edited in the commit that turns it green.** A tool change is its own commit with its own reason, reported as a tool change.
2. **A gate that cannot fail is not a gate.** Every checker carries a seeded defect test, a `--selftest`, or an entry in `tools/tests/`.

---

## 2. The stories, in execution order

Seven stories, twenty nine subtasks. `S-12` to `S-18`.

### S-12 · Prove wave 3 rather than repeat it
**Value** the figure gate is trusted because it has been made to fail on purpose.
**Tasks** `T-1` add `tools/tests/test_figcheck.py` with four seeded SVGs: no arrow, a border round a paragraph, a 27 node drawing, a grid with 3 labels. `T-2` add `--selftest` to `figcheck.py` running the same four.
**AC** `python3 tools/figcheck.py --selftest` exits 0 and prints four catches. `python3 tools/figcheck.py --strict` exits 0 with 818 pass. `pytest -q tools/tests/test_figcheck.py` exits 0.
**Negative** a fifth seed with the arrow stripped from a real page must report 1 fail; the test reverts the page.

### S-13 · The six figures that still overflow the page
**Value** the floor is true at the column, not only at the declared width.
**Measured now** 13 figures declare a width over 800 px; 7 sit in a `figure.fig.page` scroll frame; **6 sit in a plain `figure.fig` and render at 7.40 to 8.67 px** at the 739 px column, and print clips them.
**Tasks** `T-1` one line in `figkit`: a drawing whose declared width exceeds 950 px emits `class="fig page"`. `T-2` re-render the 6 on `02-making-of-constitution` and `03a-the-assembly`. `T-3` re-measure.
**AC** `python3 tools/check_render.py` exits 0. A census script counts own-width figures inside a plain `fig` and prints **0**.
**Negative** the census must print 6 before `T-1` and 0 after.

### S-14 · The gap gate tells the truth, and G-35 is written
**Value** the one row that is certified by a tautology stops being certified, and the 2024 judgments reach the page.
**Measured now** `coverage_audit.py` has **no diff** since `df6f15e`. `G-34` is matched by `\b(?:Parliament)\b` (33 hits), `G-35` by `\b(?:Supreme\s+Court)\b` (41 hits), `G-36` by `\b(?:Non[-\s]?constitutional\s+bodies?)\b`. And **`Electoral Bonds` appears 0 times in the whole book, `Sita Soren` 0 times.**
**Tasks** `T-1` every register row carries its own subject phrases; a pattern marked LOOSE may never return TREATED. `T-2` `--selftest` seeds a page with the phrase removed and requires ABSENT. `T-3` `s16-x` and `s16-y` written: the electoral bonds judgment, its date and its article; the Sita Soren judgment and what it overruled; the Article 370 affirmation of December 2023. `T-4` each with a source line.
**AC** `grep -c 'Electoral Bonds' polity/book/src/16-supreme-court.html` at least 3. `grep -c 'Sita Soren'` at least 2. `python3 tools/coverage_audit.py --gaps --strict` exits 0 and prints the three fixed patterns. `python3 tools/coverage_audit.py --selftest` exits 0.
**Negative** with `T-1` reverted, `--selftest` must fail.

### S-15 · The illustrations land, as reconstructions
**Value** the reader sees a named place, and no invented picture is passed off as a photograph.
**Measured now** `polity/assets/img` holds 76 files: **7 served, 10 held, 59 retired or scheduled for deletion**, 21 of them legacy `.jpg` from 26 October. 14 picture references on 4 pages, 0 dead. **The 35 you unzipped are absent.**
**Tasks** `T-1` copy the new files in and `git status` shows them; the 21 legacy `.jpg` are converted or retired, not left unaccounted. `T-2` every file gets a ledger row in `polity/audit/REPORT-IMAGES-01.md`, status `served`, `held: R<n>, <station>`, `retired` or `deleted`. `T-3` each served scene is captioned `Reconstruction` with the date and the event, and carries a source line for every fact the caption states. `T-4` the 10 held files either get a station or are deleted.
**AC** `python3 tools/check_images.py` exits 0 with **0 unaccounted**. Every new file has a ledger row. No served scene is captioned as a photograph or a contemporary image.
**Negative** an unlisted file dropped into the folder must make the gate exit 1.

### S-16 · The instruments can fail
**Value** a green gate that passes on an empty tree stops being counted.
**Measured now** `check_current_affairs` and `check_links` each report "nothing was checked" and exit **0**. `check_keys` reports **0 keyed answers and 0 mains items** while 30 prelims items and 12 mains answers sit in the book. `check_all` names 16 gates and **does not run** `figcheck`, `check_chapter`, `coverage_audit`, `check_parity`, `station_words`, `register_check` or `nodash`.
**Tasks** `T-1` the three gates exit **1** on an empty block, with the message that nothing was checked. `T-2` `check_keys` reads the 30 items and 12 answers and checks every printed key. `T-3` `check_all` runs every gate it names and prints each exit.
**AC** each of the three exits 1 today, and exits 0 only when a block exists. `check_keys` prints a non zero count. `python3 tools/check_all.py` prints a line per gate with its exit, and its verdict is RED while any of them is red.
**Negative** delete a block from one page and the corresponding gate must exit 1.

### S-17 · The four unscored pages and two chapters with no photograph
**Value** no page a reader can reach is outside the scorecard, and the office chapters look like what they are.
**Measured now** `check_chapter --strict` reports 29 of 29 because a nine line change **skipped every page the manifest does not carry**: `01-historical-background`, `01b-crown-rule`, `03-elite-document` (all three orphans, 0 links) and **`04-mains-answer`, which is linked from `polity/index.html`**. The two office chapters carry 3,968 and 3,967 words, **1 SVG and 0 photographs**.
**Tasks** `T-1` the three orphans are deleted, not merely unscored. `T-2` `04-mains-answer` is scored again, or retired and its link removed. `T-3` `01d` and `01e` get sourced, credited photographs, or the requirement is withdrawn in writing by the publisher.
**AC** `python3 tools/check_chapter.py --strict` exits 0 with the four pages either absent from the tree or inside the count. A census prints the picture count of each office chapter.
**Negative** a new orphan dropped into `polity/` must make the chapter gate exit 1.

### S-18 · The twelve gate run, and the report
**Value** one command sequence that anyone can repeat, and a number that is measured.
**Tasks** `T-1` `tools/run_all_gates.sh` runs the twelve gates unpiped, writes each exit to `polity/work/GATE-RUN-<date>.tsv`. `T-2` the report line per story. `T-3` the certificate package.
**AC** the script exits 0 with twelve zeros. `git status` clean. Zero em and en dashes byte verified.
**Negative** the script must print the exit of every gate even when one fails.

---

## 3. The order of execution, and what may not be done

```
S-12  prove figcheck can fail            small
S-13  the six wide drawings              one line in figkit
S-14  the gap patterns, and G-35         the only content story
S-15  the images land, with ledgers      depends on the files being present
S-16  the instruments can fail           four tools
S-17  the unscored pages, the photographs
S-18  the twelve gate run and the report
```

**May not be done in this pass**

1. Edit a gate in the commit that turns it green.
2. Add a line to `figure_allow.tsv`, which is at 12 and may only shrink.
3. Skip a page out of a scorecard to reach green. Delete it or score it.
4. Caption a generated scene as a photograph, a contemporary image, or a portrait of a named man.
5. State a fact that no source was opened for, including a fact read off a caption.
6. Report a number without the command and its unpiped exit beside it.
7. Halt the pass to ask a question. Write it in `IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` and continue.

---

## 4. What a freeze then needs

After `S-18`, if every AC holds: **twelve gates green, four blocks that were at zero now built, and six figures that stop overflowing.** The remaining distance to a certificate is the publisher's own reading, and this office signs on the evidence of the commands, not on the report.

---

## 5. The paste block

```
You are Implementor 1 on branch arena/fee670f7-mp. Read
polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md and then
polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md, and run
stories S-12 to S-18 in that order, in one continuous pass.

Rules, absolute:
- One story, one commit set, one report line. A story is done only when every
  acceptance criterion has been run by you, unpiped, and exits as required.
- Write the failing test first. If a criterion fails, fix it and re-run every
  criterion of that story from the first one, not only the one that failed.
- Tick nothing you have not run. Paste the command and its exit code.
- Never edit a gate in the commit that turns it green. A tool change is its own
  commit, with its own reason, reported as a tool change.
- Never grow an allowance file. Never remove a page from a scorecard to reach
  green: either delete the page or score it.
- A generated image is a reconstruction. It is captioned as one, it carries a
  source for every fact its caption states, and it is never presented as a
  photograph or as the face of a named man.
- Zero em dashes and zero en dashes, byte verified before each commit.
- Do not halt to ask. Write the doubt in polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md
  with its default and continue.

Deliver in this order:
S-12 figcheck --selftest with four seeded defects
S-13 one line in figkit so a drawing over 950 px gets class "fig page"; then the
     six on 02-making-of-constitution and 03a-the-assembly re-measured at 739
S-14 gap rows matched by their own phrases; LOOSE single word patterns refused;
     coverage_audit --selftest; then s16-x and s16-y written for the electoral
     bonds judgment, Sita Soren, and the December 2023 Article 370 affirmation,
     each with a source line
S-15 the illustrations ingested, every file with a ledger row, every served scene
     captioned as a reconstruction with its sources
S-16 check_current_affairs, check_links and check_keys exit 1 on an empty block;
     check_keys reads the 30 prelims items and 12 mains answers; check_all runs
     every gate it names
S-17 the three orphans deleted; 04-mains-answer scored or retired; 01d and 01e
     given sourced, credited photographs or the requirement withdrawn in writing
S-18 tools/run_all_gates.sh, twelve gates unpiped, the gate run written to a tsv

At the end, print for each story its state and for each gate its exit code, and
post the report as a comment on PR #1.
```

---

## 6. One sentence

**The tree is at 87 and not 53, three of the five waves in the brief are already built and verified, `check_chapter` already strips comments, and the thirty five illustrations are not in the repository; so the pass to run is the seven stories above, of which one lands the images, one writes the two judgments the gap gate currently certifies with a single word, one repairs three gates that cannot fail, and one deletes the pages nobody scores.**
