# Part 20 · chapters 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26

**Part.** 20 of 21  
**Chapters.** 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26  
**Expected blocks.** about 90

**Files on the implementor branch.** `every chapter file`

**Stations this part feeds.** `the Madhya Pradesh station of every chapter, MP-1 to MP-8`

> This part writes one answer file, `mp-master.md`, ingested with --chapter mp. Every block carries a HOME line naming chapter and station, because one file feeds twenty six chapters.

## 1. What the chapter must end up teaching

- one Madhya Pradesh thread across the book: the state's formation, its institutions, its courts, its panchayats, its elections and its administration

## 2. The gaps to close, in the order to work them

- 1956: the state formed from the Central Provinces and Berar, Madhya Bharat, Vindhya Pradesh and Bhopal
- 2000: Chhattisgarh carved out, with the districts named
- the state's High Court at Jabalpur and its benches
- the state's Legislative Assembly and its Council question
- the Governor's record and the state's floor tests
- the state's panchayat and urban local body elections
- the state's Finance Commission awards and its share of the divisible pool
- the state's scheduled areas and tribal districts
- the state's election turnout and its commission
- the state's administrative cadre and district administration

## 3. Sources for this part

the state gazetteer, the state government's own publications, the Election Commission of India's state reports, and the Census. One Madhya Pradesh reference book is still missing from the shelf and is item 6 on the acquisition list

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-20.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-20.md --chapter 01 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-20.md --chapter 01 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

