# What is left, and in what order

**Written.** 29 October 2026, against the implementor branch at **`d776fda`** (fetched, not remembered) and my audit record on `arena/edcf8c4f-mp`.

**The one sentence.** The book is built and not yet read: 29 chapter pages, 221,600 source words, 766 drawn plates, 5 gates, and **7 of 29 pages audited**, with every audited page failing on first reading.

---

## 1. Where it actually stands, measured at `d776fda`

| Measure | Now |
|---|---|
| Chapter sources in `polity/book/src/` | **29** |
| Chapter pages a reader can open | **29**, plus 2 redirect stubs |
| Chapters still unbuilt | **3**: `03-preamble`, `04-mains-answer` (dead links in the contents), `28-elite-document` (must not be built, its content is display 03) |
| Source words | **221,617** |
| Drawn plates (SVG) across pages | **766**, plus 14 generated pictures |
| Stations on pages | **about 600**, in two id conventions (below) |
| Stale pages against their own source | **0**. The `--stale` gate is built and clean |
| Figure problems | **101**, all now in `tools/figure_allow.tsv` with cap 101, so the build is green and the cap can only shrink |
| Research | **23 of 23 parts**, 1,595 blocks, 198,389 words |
| Blueprints | 28 chapter files plus the index |
| Pages audited | **7 of 29**: 01b, 01c, 11, 12, 15, 17, 19 |
| Findings raised | **58**, of which **22 fixed and verified**, **4 confirmed open**, **31 not re-read since raised** |
| Research asks to the researcher | R-01 to **R-15**, R-12 to R-15 unanswered |
| Shelf volumes unread | **4** of 46 |

**Two chapters changed the count this week.** Five pages (20 to 24) were written, built and invisible until the `--stale` gate found them; they are published now. They have never been audited, and they were built from sources older than the station pattern, which shows up in the next section.

## 2. One structural defect the new pages exposed

Station ids exist in **two forms**. Most pages carry `<h2 id="s16-7">`. Chapters 22 and 23 carry `<h2 id="map" data-station="s22-0">`, with a word for the id and the station in an attribute. Anything that resolves a station by id, including the plate gate's report and my own extraction scripts, sees **zero stations** on those two pages and cannot tell the difference between "no stations" and "different convention". **One convention, chosen once**, because every gate that names a station is now unreliable on two pages.

## 3. My track, in the order I will run it

The order is by risk, not by chapter number. A page with numbers and no block is worse than a page with a gap, and a page that teaches the wrong list is worst of all.

| Order | Page | Why here |
|---|---|---|
| 1 | `01a-trading-company` | last unread page of chapter 01, only 2 stations for 3,738 words, 5 year flags |
| 2 | `02-making-of-constitution` | 19 stations, 21 numeral flags, the highest count on an unread page |
| 3 | `03a`, `03b`, `03c` as one audit | the Assembly and the six charges, 27 stations, and the six charges are the chapter most likely to have been softened |
| 4 | `08a`, `08b`, `08c` as one audit | 40 stations and 23,000 words on rights, where a substituted list costs the most marks |
| 5 | `16-supreme-court` | 38 judges is new, the 2026 Act is one to verify away, and 16 stations have never been read |
| 6 | `13-union-legislature` | 16 stations, privileges and the money chain, none read |
| 7 | `14-state-executive`, `18-emergency`, `05`, `06`, `07`, `09` | 11 to 14 stations each, all unread |
| 8 | `20`, `21`, `22`, `23`, `24` | the five just published, built before the station pattern settled |
| 9 | `01c` again, after the question material moves out | the standing rule that question-paper material belongs in 27, and 28 items sit inside the narrative |

**What I will not do.** Re-verify a round of their returns line by line unless a claim is new. From here I spot-check two claims per return and spend the rest of the round reading. Four verification rounds have taught what they needed to teach: they fix what is named and reword what is not.

## 4. The implementor's track, in the order it must run

| Order | Work | Exit test |
|---|---|---|
| 1 | **Chapter 14's two blockers** (`15-state-legislature`): `s14-11` states deemed assent as settled law that the opinion of 20 November 2025 abolished; `s14-10` calls the 2023 majority the largest since 2003 when 2013 was larger | both sentences replaced, the fix named in the report, the plate gate clean on the page |
| 2 | **Chapter 10's blocker** (`11-system-of-government`): `s10-6` teaches six historical occasions where the research has six analytical tests, and the word "purse" is not on the page | the six tests on the page, the timeline moved to the window station, the plate redrawn |
| 3 | **Act 14 of 2026** marked "to verify", the ordinance date printed as both 16 and 17 May with the disagreement named | the string "to verify" beside the Act number |
| 4 | **One station id convention**, `id="sN-M"` everywhere, with `data-station` kept only as a duplicate | a station count by id that matches the map on all 29 pages |
| 5 | **The allowance cap moves down**, 101 to 60 by fixing the 35 "no arrow or decision shape" figures | build green, cap lower than last round |
| 6 | **Chapter 01 part 3's 28 question items** moved to chapter 27 | zero "Q." items inside a narrative chapter |
| 7 | **The 14 room plates** still owed, in chapters 10, 11, 14 and 18 | 25 of 25 rooms plated |
| 8 | **Chapters 27 and 28**, last by instruction: the prelims bank with official and reasoned keys, the mains lab as handwritten facsimile pages | both built, no page indexed before it exists |
| 9 | **The two dead contents links** and the display numbering table from `00-INDEX.md` | no link to a file that does not exist |

## 5. The rounds

**Round A, this one.** Implementor: items 1 to 5. Me: `01a`, then `02`.

**Round B.** Implementor: items 6 to 9, with 27 and 28 started. Me: `03a` to `03c`, then `08a` to `08c`.

**Round C.** Implementor: 27 and 28 finished, the room plates closed. Me: `16`, `13`, then the tail of unread pages.

**Round D, the close.** The 31 un-re-read findings, the four shelf volumes, R-12 to R-15, and a full pass of all five gates on a single commit.

## 6. What "finished" means, in checkable terms

1. 29 pages, every one audited at least once, every blocker closed and verified at a named commit.
2. Zero findings un-re-read: 58 raised, 58 in one of two states, fixed and verified, or withdrawn in writing.
3. Every page: absent 0, thin at 10 per cent or less, no dashes, station count equal to the map, plate count equal to the plan or the gap named.
4. `figure_allow.tsv` at 0 lines.
5. 25 of 25 rooms plated.
6. Chapters 27 and 28 built last, with the official key and the reasoned key labelled per item.
7. The four shelf volumes read with a row each, and R-01 to R-15 answered or refused with a reason.

**Nothing above needs a new plan. It needs the rounds run in this order.**
