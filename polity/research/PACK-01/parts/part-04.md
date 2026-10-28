# Part 04 · chapters 03

**Part.** 04 of 21  
**Chapters.** 03  
**Expected blocks.** about 60

**Files on the implementor branch.** `03a-the-assembly.html`, `03b-the-charges.html`, `03c-the-legacy.html`

**Stations this part feeds.** `s3a-0 to s3a-8`, `s3b-0 to s3b-10`, `s3c-0 to s3c-6`

## 1. What the chapter must end up teaching

- who was in the room and who was not
- the six charges, each tested against evidence
- the borrowed features, eleven sources
- the defeated amendments
- the salient features of the Constitution as its own station

## 2. The gaps to close, in the order to work them

- the salient-features layer of Laxmikanth chapter 4, which the chapter scores 34 percent on
- the eleven borrowed sources with the exact clause each gave
- the divisions on the defeated amendments: mover, date, ayes and noes
- the strength of the Assembly by province and community on 31 December 1947

## 3. Sources for this part

Laxmikanth chapters 3 and 4, CAD, Austin, and the borrowed-features specification already in the repo

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-04.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-04.md --chapter 03 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-04.md --chapter 03 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

