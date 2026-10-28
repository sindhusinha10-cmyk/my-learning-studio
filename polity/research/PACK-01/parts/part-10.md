# Part 10 · chapters 10, 11

**Part.** 10 of 21  
**Chapters.** 10, 11  
**Expected blocks.** about 60

**Files on the implementor branch.** `11-system-of-government.html`, `12-union-executive.html`

**Stations this part feeds.** `s10-0 to s10-10`, `s11-0 to s11-13`

## 1. What the chapter must end up teaching

- the parliamentary form and its marks
- the presidential and federal alternatives
- the five offices of the Union executive
- the election arithmetic and the value of a vote
- the veto, the ordinance and the pardon

## 2. The gaps to close, in the order to work them

- the value of a vote worked for one state on the 1971 population
- the three vetoes and when each applies
- the ordinance numbers and the re-promulgation case of 2017
- Article 72 and 161 compared
- the cabinet committees and what each decides

## 3. Sources for this part

Constitution, Laxmikanth chapters 13, 14, 18 to 22 (corpus 11, 12)

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-10.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-10.md --chapter 10 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-10.md --chapter 10 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

