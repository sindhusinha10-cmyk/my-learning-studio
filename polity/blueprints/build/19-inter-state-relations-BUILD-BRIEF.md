# Build brief · chapter 19, Inter-State Relations

**Written.** 29 October 2026 on `arena/edcf8c4f-mp`, for the implementor on its own branch.
**Why a build brief and not a blueprint.** the blueprint says what the chapter should be. This says, station by station, which block pays for which sentence and which plate, so that the page cannot be built from memory. Chapter 19 is the first chapter to get one, because it is the first chapter in the build order that still has **no book file at all**.

**What exists today.** `polity/20-inter-state-relations.html`, 1,745 words, 5 stations with word ids and no `data-num`, 2 figures. `polity/src/` holds a second copy of the same page. The chapter has never been in `polity/book/`, so it is not in the reader and a candidate cannot reach it.

**What the research is.** 28 blocks in `parts/part-16.md`, at `s19-0` to `s19-4`, all strict clean. The counts below are the map's counts and they are the test.

**One conflict to settle before you start, and the research wins.** The blueprint proposes a 6th station, `s19-5`, for the Madhya Pradesh ledger, and puts full faith and credit at `s19-4`. The research does the opposite: full faith and credit is at **`s19-3`**, and **`s19-4`** carries the State and the region. **Build 5 stations, not 6, and follow the research.** The Madhya Pradesh material sits in `s19-4` beside the Central Zonal Council meeting, which is where a reader meets the State anyway.

---

## 1. The five stations

### `s19-0` · the board · 2 blocks · Tile

**Blocks.** `F-035` Article 131, the Supreme Court as the first and exclusive forum, and the one exception the article itself makes for a dispute referred to an outside authority by agreement. `F-036` Part XI in 3 parts, with Articles 245 to 255 legislative, 256 to 263 administrative, and the financial relations in Part XII, which is why a question on inter-State relations can arrive from 1 of 3 chapters.

**Plate.** a tile board of 5 relations, each tile carrying the Article that gives it: 131 for a dispute, 261 for full faith and credit, 262 for water, 263 for the Council, 258 and 258A for the delegation of functions.

**Trap killed.** Article 131 is not an appeal and not a review: it is an original suit, and the Court is the first forum, not the last.

### `s19-1` · water, the ladder · 9 blocks · Ladder

This is the heaviest station in the chapter and the one the examinations live on.

**Blocks, in the order the ladder runs.** `F-037` the Inter-State River Water Disputes Act 1956 and the 1 year limit on constituting a tribunal. `F-038` section 6A, inserted in 2002, and the Cauvery Management Board it was meant to create. `F-039` the 7 tribunals a reader should be able to name, each with its year. `F-040` the Cauvery final award of 5 February 2007 and the 740 TMC dependable yield. `F-041` the 6 year gap to the Gazette notification on 19 February 2013. `F-042` what Article 262(2) actually buys: the bar on the Supreme Court and every other court, so the remedy is a modified award and not a fresh suit. `V-005` the text of Article 262. `J-006` the Supreme Court's modification of the Cauvery award on 16 February 2018, and the 14.75 TMC it cut for Bengaluru. `C-005` the Mahanadi tribunal of 2018, the most recent.

**Plate.** a ladder: a State's request, the tribunal within 1 year, the award, the scheme under section 6A, the reference back, and the Gazette.

**Trap killed.** the tribunal is a statutory body under a law made under Article 262, not a constitutional court, and its award binds only once it is published and a scheme is framed.

### `s19-2` · the Council and the zones · 10 blocks · Tile

**Blocks.** `F-043` the Presidential order of 28 May 1990 and the Sarkaria recommendation, with the point that Article 263 is discretionary and a body of the kind was not set up for 40 years. `F-044` who sits on it. `F-045` 11 sittings in 36 years, the 11th on 16 July 2016 after a 10 year gap. `F-046` the standing committee of 1996. `F-047` the secretariat of 1991 and its double duty for the Zonal Councils from 1 April 2011. `F-048` the 5 Zonal Councils under sections 15 to 22 of the States Reorganisation Act 1956, which makes them statutory and not constitutional. `F-049` who chairs them. `F-050` the North Eastern Council of 1971, which is not a Zonal Council. `V-006` the text of Article 263. `C-004` the reconstitution of November 2024.

**Plate.** 2 columns: the constitutional body on the left, the 6 statutory bodies on the right, each with its year and its chair.

**Trap killed.** the Inter-State Council is not a court and cannot decide a dispute; the Zonal Councils are advisory, and neither has ever made an order that binds a State.

### `s19-3` · faith and credit, and the 3 articles nobody teaches · 4 blocks · Flow

**Blocks.** `F-051` Article 261, full faith and credit and the law that gives it effect. `V-007` Article 261(1) in its own words. `F-052` Articles 258 and 258A, the 2 delegation articles, with 258A added in 1956. `F-053` Article 260, the odd one out, which is about territory outside India and appears here only because it sits between the others.

**Plate.** a flow: a judgment, a State, the recognition it must give, and the statute that supplies the procedure.

**Trap killed.** full faith and credit is not a power of the Union to make a State enforce another State's order; the article leaves the manner of proof and the effect to a law of Parliament.

### `s19-4` · the State and the region · 2 blocks · Ledger

**Blocks.** `M-003` the Narmada Water Disputes Tribunal, constituted in 1969 with Madhya Pradesh, Gujarat, Maharashtra and Rajasthan, award in December 1979, with the State's share and the height of the dam in the block. `C-006` the 25th Central Zonal Council meeting at Varanasi on 24 June 2025, with Madhya Pradesh, Chhattisgarh, Uttar Pradesh and Uttarakhand attending.

**Plate.** a ledger of the State's own inter-State business: the tribunal it is party to, the zone it sits in, the neighbours it shares a river with, and what each has produced.

**Trap killed.** the Narmada tribunal is 1 of the 7 in `F-039`, and the page must cross-reference rather than describe it twice.

## 2. What happens to the old page's 5 ids

| old id | heading today | becomes | note |
|---|---|---|---|
| `water` | Water disputes under Article 262 | `s19-1` | the prose is expanded into the ladder, not rewritten |
| `jurisdiction` | Original and exclusive jurisdiction under Article 131 | `s19-0` | becomes the board's first tile |
| `coordination` | Instruments of coordination | `s19-2` | the Council and the zones, split into 2 columns |
| `river` | Four disputes of record | `s19-1` | merged into the ladder; the 4 disputes keep their years and are checked against `F-039` |
| (new) | none | `s19-3` | faith and credit and the 3 articles nobody teaches |
| (new) | none | `s19-4` | the State and the region |
| `quiz` | Questions and answers | **retired** | the items go to chapter 27 with their official source, because a chapter does not carry its own key |

**No prose survives that a block does not pay for.** The old page's 1,745 words were written from a plan; expect about half of them to have no block behind them, and delete those rather than keep them for tone.

## 3. The tests, before the commit

```
python3 polity/research/station_counts.py --check        # the map against the HOME lines
python3 polity/research/check_pack.py
python3 - <<'PY'
b = open('polity/book/20-inter-state-relations.html','rb').read()
print(b.count(b'\xe2\x80\x94'), b.count(b'\xe2\x80\x93'))
PY
```

Then the count test, station by station, which after this chapter is the pair to write into the commit message:

| station | blocks | served |
|---|---:|---:|
| `s19-0` | 2 | 2 |
| `s19-1` | 9 | 9 |
| `s19-2` | 10 | 10 |
| `s19-3` | 4 | 4 |
| `s19-4` | 2 | 2 |
| **total** | **27** | **27** |

The chapter has 28 blocks in all: the 28th is at `s19-4`'s neighbour in part 16, which belongs to chapter 17, and the page does not borrow it.

## 4. The 4 things this chapter is examined on, from the State's own papers

The MPPSC register (`00-MPPSC-PYQ-REGISTER.md`) carries the State's questions from 1990 to 2025 and no row in it is about Article 262 or 263, which is itself a finding: **this chapter pays in the UPSC paper and in the State paper's general knowledge, not in the State's polity section.** Build it for the UPSC pattern, a 2 mark factual question and a 10 mark institutional one, and do not pad it with State detail that the register shows the State does not ask.

## 5. What is still missing from the research, and what the page does without

- The number of references made to the Inter-State Council since 1990, which is the only measure of whether it works. Not in any source on the shelf.
- The current status of the Mahanadi tribunal's award, which was reserved in 2023 and is not in the pack. Print "to verify" and the date.
- Madhya Pradesh's share of the Narmada waters as a percentage of the total, which `M-003` carries only in part. Print what the block carries and mark the rest.
