# Part 14 · chapters 15

**Part.** 14 of 21  
**Chapters.** 15  
**Expected blocks.** about 55

**Files on the implementor branch.** `16-supreme-court.html`

**Stations this part feeds.** `s15-0 to s15-5`, `s15-8 to s15-12`

## 1. What the chapter must end up teaching

- the Court's place
- judges, the collegium and the memorandum of procedure
- qualification, tenure and removal
- the acting, ad hoc and retired judges
- independence: salaries, contempt and the NJAC year

## 2. The gaps to close, in the order to work them

- the three Judges cases and NJAC with citations
- the memorandum of procedure as it stands, dated
- the removal procedure and the judges motion in fact
- the seat and the record of the Court
- Madhya Pradesh matters and the state as litigant

## 3. Sources for this part

Constitution, Laxmikanth chapters 26 and 27 (corpus 16), reported judgments

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-14.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-14.md --chapter 15 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-14.md --chapter 15 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

