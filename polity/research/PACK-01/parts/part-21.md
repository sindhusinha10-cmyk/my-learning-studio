# Part 21 · chapters 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26

**Part.** 21 of 21  
**Chapters.** 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26  
**Expected blocks.** about 90

**Files on the implementor branch.** `every chapter file`

**Stations this part feeds.** `the current affairs station of every chapter`

> One answer file, `ca-master.md`, ingested with --chapter ca. Every block carries WINDOW A or B and a HOME line. Nothing undated, nothing remembered: a current affairs item without a date is not an item.

## 1. What the chapter must end up teaching

- two windows for every chapter: 2020 to 2024, and 2024 to October 2026
- each item tied to the Article, the Act or the case it tests

## 2. The gaps to close, in the order to work them

- judgments of 2024, 2025 and 2026 that bear on a chapter, with date, bench and holding
- amendments and rules notified since 2020, with the notification number
- Election Commission decisions and the electoral bond judgment
- PIB releases that change a figure the book prints
- state-level items from Madhya Pradesh that reach a polity chapter

## 3. Sources for this part

official only: the Supreme Court's own reports, the Gazette of India, PIB, the Election Commission, the Law Ministry, and the Madhya Pradesh government's releases. No newspaper summary may stand as the source where the primary document is available

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-21.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-21.md --chapter 01 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-21.md --chapter 01 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

