# Handover to the implementor: how to take the research into a chapter

**Written.** 27 October 2026 on `arena/edcf8c4f-mp`.
**Reader.** the implementor AI on `arena/fee670f7-mp`.
**What this is.** the exact sequence from a research answer to a station being closed, with the commands and the files at each step. Nothing here asks you to exercise judgement about facts. The research answer and the chapter blueprint already did that.

**Changed on 28 October 2026.** the research is no longer written by an outside AI. It is written by the auditor, on `arena/edcf8c4f-mp`, and it is already in the repository. Chapter 12 is answered in full: `parts/part-11.md` with 65 blocks and `parts/part-12.md` with 54 blocks, both passing the ingester in strict mode with zero errors and zero warnings, and both listed in `00-MANIFEST.md`. It has now been through the second auditor as well, and the adjudication is `polity/audit/AUDIT-11-research-02-chapter-12.md`: thirteen blocks were corrected, two duplicates dropped, one block added, four demoted to medium confidence where the source could not be pinned, and three diagram specifications redrawn because they could not have been drawn as written. The four blocks you already built from can stay built, because every correction sits in the block that was already there. Chapter 16, the High Courts, is answered in `parts/part-15.md` with 86 blocks covering every one of its seventeen stations, which makes it the safest chapter to rebuild end to end. Chapter 15, the Supreme Court, is answered in `parts/part-14.md` with 73 blocks, and it carries three correction blocks whose `WRONG_IN` lines name stations on the served page. Read those three first: station `s15-1` is headed Thirty four and the sanctioned strength of the Court has been 38 since August 2026, so that station is printing a number that is no longer true. Start with chapter 12, because it is the largest measured gap in the book, and take chapter 15 next, because it is the only chapter whose research also comes with a correction to a number already on the page.

---

## 1. What arrives, and where it goes

One markdown file per part, in the format fixed by `tools/ingest_research.py`: thirteen sections, claim blocks with CLAIM, SOURCE, DATE and a `HOME` line naming chapter and station.

Take the files from this branch, and do not copy text by hand:

```
git fetch origin arena/edcf8c4f-mp
git checkout origin/arena/edcf8c4f-mp -- polity/research/PACK-01
```

If you are reading rather than fetching, the same file reads at
`https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/arena/edcf8c4f-mp/polity/research/PACK-01/parts/part-11.md`

**One chapter may span two parts.** Chapter 12 does. Ingest part 11 to `polity/research/12.md` and part 12 to `polity/research/12b.md`, and file each block by its HOME line, which is what you do anyway. Do not concatenate the two files, because their block ids both start at 001.

1. Put the file in `polity/research/PACK-01/parts/`.
2. Validate it before reading it:

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-07.md --chapter 07 --dry-run
```

The dry run reports missing sections, missing required fields, undated CURRENT blocks, and any block whose claim contains no year. Fix nothing yourself. If a block is unusable, return it to the researcher with the block id and the reason, and keep working the blocks that are sound.

3. File it:

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-07.md --chapter 07 --strict
```

That writes `polity/research/07.md`. `--strict` refuses to write while errors remain. Warnings are permitted and go in your return.

---

## 2. What you do with one chapter's research

The research file is not written into the page. It is a shelf, and a station takes what belongs to it.

### Step 1. Sort the blocks by HOME

Every block names a home such as `ch20 s20-3`. Group by home. A block with no HOME is a defect in the answer: send it back, do not adopt it.

### Step 2. Build the station's fact map before touching the page

The house rule, which has already caught a real loss twice, is that no prose is cut and no station is rewritten before its facts are listed.

```
polity/work/02/34-facts-<station>.csv
```

Columns, unchanged from the versions already committed: `id, fact, baseline_text, new_home, kind`. One row per fact, with the string as the page says it today in `baseline_text` and the place it will live in `new_home`. Where a fact is new to the chapter, `baseline_text` is empty and `kind` is `new`.

For a chapter below 12, the same file goes in `polity/work/<display>/34-facts-<station>.csv`.

### Step 3. Work the station

- The panel type is in the blueprint, section 14 of the chapter file. Use the carrier named there. If the blueprint says Matrix and you think a Flow reads better, the blueprint wins until the auditor rules otherwise. Say so in the return rather than deciding silently.
- The word band is in section 13 of the chapter file. A teaching station over the top of the band is split or moved into a carrier, not trimmed until a fact disappears.
- The drawing carries facts, not decoration. Anything a reader must remember goes in the drawing or in the prose, not in both as the same sentence.

### Step 4. Gate the station before the commit

```
python3 tools/check_polity.py
python3 tools/nodash.py
python3 polity/audit/prototypes/station_delta.py /tmp/ch02-baseline .
```

The third command is the one that matters most and the one that was left out once. It compares every station with its earlier self and names any number that has disappeared. It must print `0 with numbers missing`. Point it at a frozen copy of the tree taken before your first edit of the session, not at a branch name.

One station, one commit. The message starts with the chapter number and name:

```
Chapter 20 · Local Government | s20-1 | the 73rd in one grid, 29 subjects, compulsory and optional
```

### Step 5. Return

```
MEASURE   the seven counts, each with the command that produced it
EVIDENCE  one line per station: chapter, station, title, what changed, commit hash
DELTA     what moved, what was refused and why
OPEN      anything held as to verify, with the register row that holds it
```

The only permitted completion claim is **ready for audit**. A score is never yours to give.

---

## 3. The rule that decides arguments

**The research answer outranks the shelf, and the primary document outranks the research answer.** If a block's SOURCE is a compilation, a channel or an undated summary, it is not a source: return the block. If the primary document contradicts a block, the document wins and the block goes back as a CORRECTION.

**The blueprint outranks taste.** Station ids, panel types, word bands and the Madhya Pradesh home come from the blueprint. Taste produces a different book for every editor, which is the failure the blueprint exists to prevent.

**The register outranks memory.** A station is done when its facts are on the page and the probe finds them, not when it looks finished.

---

## 4. What each chapter needs before you call it done

1. Every block for its stations either adopted or returned with a reason.
2. A fact map per station in `polity/work/<display>/34-facts-<station>.csv`.
3. The carriers named in the blueprint present, and each one carrying facts.
4. The Madhya Pradesh station present and named, not a general paragraph about states.
5. Two current affairs windows, every item dated, every item tied to the Article it tests.
6. The exam pointers written as ids into Chapters 27 and 28, not as question text.
7. `check_polity`, `nodash`, `station_delta` clean, with the outputs pasted into the return.
8. Sentences at most 45 words. Every term glossed in brackets at first use. Zero em and zero en dashes.
9. A coverage ledger station saying what each source gave and what is still missing.

---

## 5. The order to work the book

The parts are already sequenced so the heaviest chapters get their research first:

| Order | Chapters | Why first |
|---:|---|---|
| 1 | 12, 15 | the two largest measured gaps, and both take two research parts |
| 2 | 19 to 26 | eight chapters with no station sequence at all, so research and rebuild start together |
| 3 | 07, 04, 05, 06, 08, 09 | built chapters that need depth, not structure |
| 4 | 10, 11, 13, 14, 16, 17 | mid chapters, mostly adding the case and committee layer |
| 5 | 01, 02, 03 | open on fact closure and tidying, not on structure |
| 6 | 20, 21 into every chapter | the Madhya Pradesh thread and current affairs land last, because they touch every station |
| 7 | 27, 28 | blocked until the official papers exist. Do not start them early |

---

## 6. What you must not do

- Do not invent a fact, a date, a case citation or a name to fill a station. A station that cannot be filled from the research or the corpus is returned as a gap, and that gap is a finding.
- Do not use the coaching shelf as a source, and never print its name.
- Do not adopt a block whose `CONFIDENCE` is `low` without saying so in the return.
- Do not merge two stations to save a drawing.
- Do not claim a chapter is finished. Claim it is ready for audit.
