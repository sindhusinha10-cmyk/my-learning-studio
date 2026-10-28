# Part 03 · chapters 02

**Part.** 03 of 21  
**Chapters.** 02  
**Expected blocks.** about 60

**Files on the implementor branch.** `02-making-of-constitution.html`

**Stations this part feeds.** `s2-0 to s2-18`

## 1. What the chapter must end up teaching

- the demand for a constituent assembly, 1895 to 1946
- the Cabinet Mission design and the arithmetic of 299
- the first sitting of 9 December 1946
- the Objectives Resolution
- the committees, their chairs and the Drafting seven
- the eleven sessions and the days sat
- the three readings and the dates
- adoption, signature and commencement

## 2. The gaps to close, in the order to work them

- every fact the chapter 02 register still marks absent, listed verbatim at the end of this section
- Frank Anthony as temporary deputy chairman at the first sitting, if any official record supports it
- the exact wording of the Objectives Resolution clauses
- the Central Provinces and Berar members of the Assembly

> The register for this chapter is on the implementor branch at `polity/work/02/29-missed-facts.csv`. Its rows are the authoritative list for this part: every row whose status is `absent` must come back as either a FACT block or a written gap. The first few are already named in section 2 above.

## 3. Sources for this part

CAD volumes I, II and XII where available; Laxmikanth chapter 2 (corpus 02); Austin

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-03.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-03.md --chapter 02 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-03.md --chapter 02 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

