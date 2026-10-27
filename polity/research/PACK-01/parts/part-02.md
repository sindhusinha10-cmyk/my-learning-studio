# Part 02 · chapters 01

**Part.** 02 of 21  
**Chapters.** 01  
**Expected blocks.** about 80

**Files on the implementor branch.** `01b-company-rule.html`, `01c-crown-and-transfer.html`

**Stations this part feeds.** `p2-s5 to p2-s10`, `p3-s1 to p3-s31`

> This is the heaviest part of chapter 01. If the answer runs past 9,000 words, stop at the 1935 Act and return the rest as part 2b.

## 1. What the chapter must end up teaching

- Pitt's India Act 1784 and double government
- the Charter Acts 1793, 1813, 1833, 1853
- the 1857 rising and the Government of India Act 1858
- the Councils Acts 1861 to 1909
- dyarchy under the Act of 1919
- provincial autonomy under the Act of 1935
- the transfers of power, 1940 to 1947
- Madhya Pradesh: 1818, 1842, 1920, 1956, 2000

## 2. The gaps to close, in the order to work them

- the Permanent Settlement of 1793 and the zamindari and ryotwari systems
- the Vellore mutiny of 1806 as the warning before 1857
- Mangal Pandey, Barrackpore, 29 March 1857
- the siege of Delhi and John Nicholson
- the Peel Commission on the army, 1859
- the Indian Contract Act 1872 and the Specific Relief Act 1877
- Dharasana, May 1930, and Sarojini Naidu
- the three lists of 1935 and their counts
- the August Offer, 1940
- the interim government, September 1946
- Eka or Eki, 1921
- the Sagar and Narmada territories, 1818

> The register for this chapter is on the implementor branch at `polity/work/01/29-missed-facts.csv`. Its rows are the authoritative list for this part: every row whose status is `absent` must come back as either a FACT block or a written gap. The first few are already named in section 2 above.

## 3. Sources for this part

Laxmikanth chapter 1, Subramanian, and for the 1935 lists the Act itself. Verify every Central Provinces date before return

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-02.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-02.md --chapter 01 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-02.md --chapter 01 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

