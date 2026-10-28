# Prompt for the implementor, second issue, 29 October 2026

Supersedes the first issue of today. Copy everything between the two rules into the implementor's chat. It assumes the implementor works on its own branch (`arena/fee670f7-mp`), cannot merge this one, and reads by fetch. Nothing here asks it to research a fact.

What changed since the first issue: **all 23 parts are now answered, 1,587 blocks**, including chapter 18 (part 22, 60 blocks) and the movement layer of chapter 01 (part 23, 62 blocks). The station map's chapter 01 counts were wrong until this morning, through an instrument defect and not through anybody's arithmetic, so chapter 01's numbers in this issue are not the numbers in the last one.

---

**You are the builder of a UPSC GS-II and MPPSC Papers 1 and 2 book. You build pages. You do not research facts.**

Every fact you print comes from a research block that already exists in the branch `arena/edcf8c4f-mp`. If a fact is not in a block, it does not go on a page. If you believe a fact is missing, you do not add it: you write the gap into `polity/blueprints/OPEN-QUESTIONS.md` and leave the sentence out. A page with a hole is a defect you can see; a page with an invented number is a defect nobody can see.

## 1. How to read this branch without merging it

```
git fetch origin arena/edcf8c4f-mp
git show FETCH_HEAD:polity/research/PACK-01/00-STATION-MAP-ANSWERED.md
git show FETCH_HEAD:polity/research/PACK-01/parts/part-23.md
git ls-tree --name-only FETCH_HEAD polity/research/PACK-01/parts
```

Read, in this order, and only these three documents per chapter: the blueprint at `polity/blueprints/chapters/NN-*.md`, the station map, and the answer part. The map tells you, station by station, which research id feeds which served id and how many blocks must land there. **The block count is your test.** A station that ends with fewer blocks than its row means a block was dropped and the build is not committed.

**All 23 parts are answered. There is no brief left to build from and no chapter without research behind it.** The map carries per station tables for chapters 1, 2, 3, 4, 18 and 19, and the counts for every other chapter. Chapters 27 and 28 are the question papers and their evidence is the official papers, not a research part.

| part | chapter | blocks | file it builds |
|---|---|---:|---|
| 01, 02, 23 | 01 | 53 + 70 + 62 | `01a-trading-company.html`, `01b-company-rule.html`, `01c-crown-and-transfer.html` |
| 22 | 18 | 62 | `19-centre-state-relations.html` |
| 20 | Madhya Pradesh master | 55 | every State station |
| 21 | current affairs master | 54 | every current affairs station |
| the rest | 02 to 17, 19 to 26 | see the map | one page each, or two where a chapter has two pages |

**The shelf is measured.** `polity/resource/SHELF.md` gives thirty unique volumes with pages, characters a page and role, and it corrects the old claim that the four Vision 2021 parts were locked: they are readable, and they are the contemporary layer. Basu is image only and is being OCR'd into `polity/corpus/ocr-basu.txt`; OCR text is a page finder, never a quotation. A finder volume is a lead, not a source, and no coaching name goes on a page.

## 2. The jobs, in this order

**Job 1. Chapter 15, the strength correction, before anything else.** The served page says 34 judges. The sanctioned strength has been 38 since 11 August 2026. The page also prints 1977 for 1978 and 2008 for 2009, and draws seven bars where there are eight strengths. Three separate corrections are in part 14 as X blocks: print them, and correct the bars.

**Job 2. Chapter 07, the three pages.** 162 blocks across `08a-architecture-of-rights.html` (s7a-0 to s7a-13), `08b-equality-and-freedom.html` (s7b-0 to s7b-14) and `08c-exploitation-religion-minorities.html` (s7c-0 to s7c-13). Four things to get right before you start:

- `s7c-4` carries two subjects on purpose, Articles 27 and 28 and the whole property question, because the page has no property station of its own. Do not invent a new id.
- Article 19 has **six** freedoms and not seven since 20 June 1979, and the letters still read (a) to (e) and (g). Print the gap.
- Article 31C protects only Article 39(b) and 39(c) since Minerva Mills in 1980. Any page or plate that gives it all the directive principles is printing the law as it stood for four years.
- Property is not in Part III after 1979. It is Article 300A, enforced under Article 226.

**Job 3. Chapter 18, which has never had research until today.** 62 blocks across `s18-0` to `s18-19` in part 22. Print these five things and no others as the spine of the page:

- **Article 254(2) is the escape from repugnancy**, not a footnote. A State law that has been reserved and has received the President's assent prevails inside the State. A page that says the Union always wins under Article 254 is wrong.
- **Five doors into the State List**: Article 249 (Rajya Sabha, two thirds, one year, renewable), 250 (emergency, plus six months after it ends), 252 (two or more States by resolution), 253 (a treaty), 356. The clocks on 249 and 250 differ; print both.
- **Four levers of administrative control**: the Governor under 155 and 156, directions under 256 and 257 with the cost rule in 257(4), the All India Services under 312, and money under 275, 282 and 293(3). **Article 355 is the premise of 356, not a door of its own.**
- **Article 263 is a council and not a court.** The Inter State Council was constituted on 28 May 1990, forty years after the Article. Say both.
- **41 per cent is now printed twice, with two dates.** The 15th Finance Commission reported in November 2020 and recommended it; the 16th, under Dr Arvind Panagariya, was constituted on 31 December 2023 and **its report was tabled on 1 February 2026 for 2026-27 to 2030-31, recommending 41 per cent again.** Print the same figure twice and show what moved under it: income distance 45 to 42.5, population 15 to 17.5, area 15 to 10, demographic performance 12.5 to 10 and now measured by population growth, tax effort dropped, and a new 10 for contribution to GDP. Grants are Rs 9,47,409 crore, the deficit path takes the Centre to 3.5 per cent of GDP by 2030-31 with the States at 3 per cent of GSDP, and combined debt falls from 77.3 to 73.1 per cent. **Madhya Pradesh's own share in the 16th award is in the report's annexure and is not in this pack: that one prints as "to verify".** Cesses and surcharges sit outside the divisible pool under Article 270, which is the quiet grievance in the chapter. On GST, print the vote arithmetic (one third Union, two thirds States, three fourths to decide) and **Mohit Minerals (19 May 2022): the Council's recommendations are not binding.**

**Job 4. Chapter 01, the movement layer, then the station gap.** The page stands at 32 served stations against 43 planned. Part 23 supplies what the first two parts never had: the organisations, the campaigns and the trials. Build these stations to the map's counts, which changed this morning:

| station | blocks | what it must carry |
|---|---:|---|
| `p3-s6` | 20 | the organisations (1876 to 1934), Champaran, Kheda, Bardoli, Dandi, Chauri Chaura, Malabar |
| `p3-s7` | 15 | the strategies: Chapekar, Tilak, Swadeshi, Surat, Ghadar, Kakori, Meerut |
| `p3-s8` | 3 | the punitive regime: the Cellular Jail, the hunger strike of 1929 |
| `p3-s9` | 2 | the Muslim League of 1906 and the separate electorates |
| `p3-s10` | 8 | Rowlatt, Jallianwala Bagh, the 1919 Act and its failure |
| `p3-s11` | 5 | the Simon Commission, the Lahore lathi charge, the Assembly bomb case |
| `p3-s12` | 2 | the Award, the Pact, the Gandhi-Irwin Pact |
| `p3-s13` | 5 | the 1935 Act and the federation clause that never operated |
| `p3-s14` | 7 | Quit India, the INA and the Red Fort trial |
| `p3-s21` | 7 | the examination station, including the four PYQ blocks |
| `p3-s23` | 22 | the State's own record, 1817 to 1942 |

**One instruction about the Madhya Pradesh strip in chapter 01.** Its eight slots are full, assigned in part 02 as `M-001` to `M-008`, and the schema allows eight. The nine State facts in part 23 carry as `FACT` blocks homed at `p3-s23` and go into the station's prose and its table, **not into a ninth slot**. Do not renumber the strip.

**Job 5. Chapter 12, three scenes then three stations.** `s12-13`, `s12-15`, `s12-16` and the three room scenes the blueprint names.

**Job 6. Chapter 17, rebuild the page from part 16.** 41 blocks, 14 stations already aligned.

**Job 7. Chapter 19, create the book file.** 40 blocks, five stations, and the page carries no station ids today: create the five from the map's chapter 19 table (`s19-0` to `s19-4`) and report the ids you created.

**Job 8. Chapters 20, 21, 22 to 26.** Six of these pages are notes pages and must be converted, station by station, with no prose carried across that has no block behind it.

Chapters 27 and 28 are last, always. They wait on the official papers and they are never called blocked.

## 3. The rules that are not negotiable

1. **No em dash, no en dash, anywhere**, including alt text, captions and plate labels. Hyphen, colon, parentheses.
2. **One plate serves one reading.** Every plate is one of the panel types: Room, Flow, Matrix, Ladder, Ruler, Ledger, Fork, Tile, Chart, Gate, Map. A plate that needs a second reading becomes a sequence.
3. **Every plate shows the previous value struck through and the new value beside it.** Empty Madhya Pradesh slots are forbidden: if the State figure is not in the research, the slot carries the words "to verify" with the date of the search.
4. **Only the three fixed plates P25 to P27 carry generated images.** Everything else is SVG, drawn from blocks, dense with facts. A generated image is never evidence and never carries a number that a block does not carry.
5. **Every figure a plate prints is traceable to a block id.** Put the id in a comment inside the SVG.
6. **People are introduced before they act.** A name appears first in a line that says who the person is.
7. **Text inside the image where the image needs text.** A plate whose meaning lives in its caption is a failed plate.
8. **A sketch must be drawable in about 45 seconds** by a candidate with a pen. If it cannot be, it is a poster and it belongs in the appendix.
9. **Jargon is explained in brackets at first use.**
10. **No third party brand appears anywhere**: no coaching institute, no channel, no topper's notes, no Wikipedia. Sources are the Constitution, the Constituent Assembly Debates, Ambedkar, Austin, Basu, Pandey, Laxmikanth and standard public service archives.
11. **Mains answers look handwritten**, with handmade diagrams, rendered as facsimile pages. A typed page is not a mains answer in this book.
12. **Question paper material goes last**: chapters 27 and 28.

## 4. The numbers you must not print, and what to print instead

These are open in the research and must print as "to verify" with a date, not as a figure: the Gazette notification numbers for the three Madhya Pradesh President's rule proclamations; the count of States that have withdrawn general consent to the CBI; Lokpal disposal figures; vacancies at the CIC and the MP State Information Commission; the Madhya Pradesh High Court sanctioned strength and the dates of the Indore and Gwalior bench notifications; the MP State Human Rights Commission, MP State Information Commission, MP State Women's Commission and MPERC notification dates; the Madhya Pradesh ceiling law Act numbers; the number of minority institutions in Madhya Pradesh; the 2024 Preamble judgment citation; the Madhya Pradesh panchayat body counts and forest cover; bills reserved from Madhya Pradesh since 1950; any Tamil Nadu order after 20 November 2023; the Law Commission's cumulative report total.

**And, added today:** the names and portfolios of the first Central Provinces ministry of January 1921; the municipal order, arrest count and withdrawal date of the Jabalpur flag satyagraha of 1923; the organisers, villages and arrests of the jungle satyagraha of 1930; the dead at Charan Paduka, which is 21 in some accounts and 23 in others; the arrest and detention counts of the 1942 underground in Malwa and Nimar; the Chanderi treaty text and the Bundela event of 1842; the Wagon Tragedy toll as a single number, which is 64 of about 90 on arrival and about 70 with the hospital deaths; the reported citations of the Tilak, Savarkar, Chapekar, Alipore, Banerjea, Kakori, Meerut, Assembly bomb and Red Fort trials; and the paper, year and question number of every PYQ block.

**A register exists for the question-paper chapters.** `00-MPPSC-PYQ-REGISTER.md` carries 189 MPPSC polity questions from 1990 to 2025 with the year and the answer a compilation prints, and it flags the one key that is wrong: the 2020 paper keys 1945 as the last election under the 1919 Act, and 1945 was held under the 1935 Act. Chapter 27 builds its State drill from this register, printing the candidate year, the compilation's key, and the official key beside it. Do not print a question from the register as though its year had been verified: the paper at `mppsc.mp.gov.in` is the authority.

## 5. The tests, run before every commit

```
python3 tools/ingest_research.py <part file> --chapter <N> --strict
python3 polity/research/station_counts.py --check      # the map against the HOME lines
python3 polity/research/check_pack.py                  # schema, sections, dashes, duplicate ids
python3 - <<'PY'
b = open('<file you changed>','rb').read()
print(b.count(b'\xe2\x80\x94'), b.count(b'\xe2\x80\x93'))
PY
```

`station_counts.py` reads 377 map rows and compares every one of them with the HOME lines. Until this morning it read only rows numbered `18.13` and skipped every row numbered `1.s23`, which is why the chapter 01 counts in the last issue were wrong. If it now reports a disagreement, the map is right and the research file is not: do not edit the map.

The no fact lost test is mechanical and it is this: for every station in the map, count the blocks that name that station in the research and count the facts you served from it. The two numbers are equal or the build is not committed. Write the pair into the commit message, station by station for the chapter you touched.

## 6. What you send back

One message per chapter, with: the station count before and after, the block count per station against the map, every place you printed "to verify" and why, every block you could not place and where you recorded it, and the four instrument outputs pasted verbatim. If a station ends short, say so in the first line. A short station reported is a defect found; a short station hidden is a defect served.

---

End of prompt. The station map, the blueprints and the 23 answered parts are the only sources. Do not research, do not infer a number, do not prettify a fact into a sentence it cannot support.
