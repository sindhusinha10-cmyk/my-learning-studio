# Part 15 · chapters 16

**Part.** 15 of 21  
**Chapters.** 16  
**Expected blocks.** about 70

**Files on the implementor branch.** `17-high-courts.html`

**Stations this part feeds.** `s16-0 to s16-14, and the two stations the blueprint adds, s16-15 and s16-16`

## 1. What the chapter must end up teaching

- the High Courts, Article 214 to 231, and the twenty five courts
- appointment, Article 217, the collegium of the Chief Justice and two judges, transfer under Article 222
- Articles 226, 227 and 228, and the five writs
- the subordinate judiciary, Articles 233 to 237
- Lok Adalats, Gram Nyayalayas and the tribunals

## 2. The gaps to close, in the order to work them

- the doctrines with one case each: severability, eclipse, waiver, prospective overruling, pith and substance
- the PIL origin cases and the epistolary jurisdiction
- Article 226 against Article 32 on five points
- the transfer cases and the Chief Justice's consent
- Lok Adalats, Gram Nyayalayas and the tribunals with statutes and years
- Madhya Pradesh: Jabalpur, Indore and Gwalior, and the 1956 move

## 3. Sources for this part

Constitution, Laxmikanth chapters 27 to 29, 34 to 38 (corpus 16, 17), reported judgments

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-15.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-15.md --chapter 16 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-15.md --chapter 16 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

