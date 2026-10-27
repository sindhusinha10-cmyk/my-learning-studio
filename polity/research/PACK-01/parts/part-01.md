# Part 01 · chapters 01

**Part.** 01 of 21  
**Chapters.** 01  
**Expected blocks.** about 60

**Files on the implementor branch.** `01a-trading-company.html`, `01b-company-rule.html`

**Stations this part feeds.** `p1-s1`, `p1-s2`, `p2-s1 to p2-s4`

## 1. What the chapter must end up teaching

- the charter of 1600 and what a monopoly is
- the presidencies and the trade before 1757
- Plassey, Buxar and the grant of diwani
- the Regulating Act 1773 and the Council of four
- the Amending Act 1781 and the Supreme Court at Calcutta

## 2. The gaps to close, in the order to work them

- 1609 charter made perpetual
- Sir Thomas Roe embassy to Jahangir, 1615
- Bombay to the Company in 1668 for ten pounds a year
- 1670 charter, the right to coin money and command troops
- Job Charnock at Calcutta, 1690
- Siraj ud Daula and the sack of Calcutta, June 1756
- the Black Hole story, and how it was used politically
- assent of the Regulating Act, 10 June 1773
- the four councillors: Clavering, Monson, Barwell, Francis
- the appeal to the Privy Council above 1,000 pagodas
- the Francis duel of 1779
- the Amending Act indemnifying Impey, 1781

> The register for this chapter is on the implementor branch at `polity/work/01/29-missed-facts.csv`. Its rows are the authoritative list for this part: every row whose status is `absent` must come back as either a FACT block or a written gap. The first few are already named in section 2 above.

## 3. Sources for this part

Laxmikanth chapters 1 and 2 (corpus 01), Subramanian, and the statute itself where a section number is claimed

The coaching shelf may be read to find a primary document. It is never the SOURCE, and its name never appears on a served page.

## 4. What to return

One answer file, `part-01.md`, in the format fixed by the master contract: thirteen sections, claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, CONFIDENCE and HOME.

Every block carries `HOME: ch<display> s<station>`, because the implementor files each fact into a station and must not have to guess.

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-01.md --chapter 01 --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/part-01.md --chapter 01 --strict
```

## 5. Do not

- Do not return a summary instead of the file.
- Do not state a fact without a source, or a fact without a number as a FACT block.
- Do not use the word recently, or any other undated time reference.
- Do not name a coaching compilation, a channel or a topper's notes as a source.
- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap into GAPS AND SOURCES and say what would settle it.
- Do not use an em dash or an en dash anywhere.

