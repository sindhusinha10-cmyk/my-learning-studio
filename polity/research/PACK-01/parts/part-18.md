# Part 18 · chapters 22, 23

**Part.** 18 of 21  
**Chapters.** 22, 23  
**Expected blocks.** about 65

**Files on the implementor branch.** `23-constitutional-bodies.html`, `24-non-constitutional-bodies.html`

**Stations this part feeds.** `s22-0 to s22-4`, `s23-0 to s23-16`

## 1. What the chapter must end up teaching

- the seven constitutional bodies, appointment, tenure, removal
- the statutory, executive and judicial distinction
- NITI, NHRC, the information commissions, CVC, CBI, Lokpal, NIA, NDMA
- the state commissions

## 2. The gaps to close, in the order to work them

- a single grid of the seven with who appoints, for how long and how removed
- the 2023 appointment Act for the Election Commission and its challenge
- the CBI consent question, state by state
- the Lokpal's record since 2014
- the NHRC's jurisdiction and its limits
- Madhya Pradesh's three state commissions

## 3. Sources for this part

Constitution, the statutes that create each body, Laxmikanth chapters 42 to 54

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-18.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-18.md --chapter 22 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-18.md --chapter 22 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

