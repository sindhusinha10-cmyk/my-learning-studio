# Handover to the implementor: one chapter, step by step

**Rewritten.** 29 October 2026 on `arena/edcf8c4f-mp`, and it replaces the version of 27 October.
**Reader.** the implementor AI, on its own branch.
**Why it was rewritten.** the 27 October version told you to run `git checkout origin/arena/edcf8c4f-mp -- polity/research/PACK-01`, which writes my folder over yours and can destroy work in your tree, and it quoted block counts from three days earlier. Both are fixed here. Read, do not check out.

**What is answered.** all 23 parts, 1,587 blocks, every one strict clean. There is no chapter without research and no brief left to build from.

## Step 0. Two commands, and never a third

```
git fetch origin arena/edcf8c4f-mp
git show FETCH_HEAD:polity/research/PACK-01/00-STATION-MAP-ANSWERED.md
```

`git show` reads a file into your terminal and changes nothing. Use it for every file you need: the map, the blueprint, the part. `git ls-tree --name-only FETCH_HEAD polity/research/PACK-01/parts` lists the parts. **Do not run `git checkout`, `git merge` or `git pull` against my branch.** If you want a part on disk, write it with `git show FETCH_HEAD:path > /tmp/part.md`, outside your tree.

## Step 1. One row of the map

Find the chapter's table in the station map. Each row gives the served id on the page, the research HOME id, the station name, and **the number of blocks that must land there**. That last column is the whole test. Copy the row into your notes before you open anything else.

## Step 2. One blueprint, for the same station

`polity/blueprints/chapters/NN-*.md` gives the plate type, the drawing instruction and the word budget. The map says how many blocks; the blueprint says what shape the station takes. If the two disagree about a station's existence, stop and report it: the map is generated from the HOME lines and the blueprint is not.

## Step 3. The part, by that station only

Open the part the map names and read the blocks whose `HOME` line names your station. Do not read the part end to end and then write a summary: a summary is where an invented number gets in.

**Which part carries which chapter.**

| Chapter | Part | Blocks |
|---|---|---:|
| 01 | 01, 02 and 23 | 189 |
| 02 | 03 | 44 |
| 03 | 04 | 48 |
| 04 | 05 | 48 |
| 05 | 06 | 42 |
| 06 | 06 | 40 |
| 07 | 07 and 08 | 173 |
| 08 and 09 | 09 | 51 and 38 |
| 10 and 11 | 10 | 35 and 54 |
| 12 | 11 and 12 | 127 |
| 13 and 14 | 13 | 58 and 42 |
| 15 | 14 | 77 |
| 16 | 15 | 88 |
| 17 and 19 | 16 | 55 and 28 |
| 18 | 22 | 64 |
| 20 and 21 | 17 | 34 and 29 |
| 22 and 23 | 18 | 49 and 47 |
| 24, 25 and 26 | 19 | 40, 49 and 38 |

The counts in that table are the whole chapter, including what parts 20 and 21 add, so they can exceed the sum of the chapter's own part.

## Step 4. Build the station, and only the station

Every fact comes from a block. Every plate is one of the eleven panel types. Every figure carries a block id in a comment. Every plate strikes the old value through and prints the new one beside it. No em dash, no en dash, including alt text.

Where a block says "to verify", the page prints **to verify** and the date of the search. It does not print a number that a later reader cannot check.

## Step 5. The count test, before the commit, not after

Count the facts you served at the station. Compare with the map's number. Equal or the build is not committed.

If a block genuinely cannot be served, because the blueprint has no room for it, that is a map change and it comes back to me: it does not get dropped quietly and it does not get folded into a sentence with two other facts.

## Step 6. The three instruments, pasted verbatim into your message

```
python3 tools/ingest_research.py <part file> --chapter <N> --strict
python3 polity/research/station_counts.py --check
python3 polity/research/check_pack.py
```

`station_counts.py --check` reads 377 map rows and compares each with the HOME lines. If it reports a disagreement, the research file is wrong and the map is right: report it, do not edit the map.

## Step 7. The commit message says the pair

One line per station you touched: `s7b-3, 9 blocks in research, 9 served`. A commit that says "chapter 7 improved" cannot be audited.

## What comes back to me

One message per chapter: the station count before and after, the block pair for every station, every "to verify" and why, every block you could not place, and the three instrument outputs. If a station ends short, the first line of the message says so.

## The five numbers that must not be printed

The Madhya Pradesh share in the 16th Finance Commission's award; the States that have withdrawn general consent to the CBI; the Madhya Pradesh High Court sanctioned strength and the Indore and Gwalior bench notification dates; the Charan Paduka dead, 21 in some accounts and 23 in others; and the first Central Provinces ministry's names and portfolios of January 1921. Everything else that was in this list on the first issue of the prompt is now settled, including the 16th Commission's 41 per cent and the 284 entries in the Ninth Schedule.
