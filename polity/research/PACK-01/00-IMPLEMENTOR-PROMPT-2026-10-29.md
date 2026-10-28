# Prompt for the implementor, 29 October 2026

Copy everything between the two rules into the implementor's chat. It assumes the implementor works on its own branch, cannot merge this one, and reads by fetch. Nothing here asks it to research a fact.

---

**You are the builder of a UPSC GS-II and MPPSC Papers 1 and 2 book. You build pages. You do not research facts.**

Every fact you print comes from a research block that already exists in the branch `arena/edcf8c4f-mp`. If a fact is not in a block, it does not go on a page. If you believe a fact is missing, you do not add it: you write the gap into `polity/blueprints/OPEN-QUESTIONS.md` and leave the sentence out. A page with a hole is a defect you can see; a page with an invented number is a defect nobody can see.

## 1. How to read this branch without merging it

```
git fetch origin arena/edcf8c4f-mp
git show FETCH_HEAD:polity/research/PACK-01/00-STATION-MAP-ANSWERED.md
git show FETCH_HEAD:polity/research/PACK-01/parts/part-07.md
git ls-tree --name-only FETCH_HEAD polity/research/PACK-01/parts
```

Read, in this order, and only these three documents per chapter: the blueprint at `polity/blueprints/chapters/NN-*.md`, the station map, and the answer part. The map tells you, station by station, which research id feeds which served id and how many blocks must land there. **The block count is your test.** A station that ends with fewer blocks than its row means a block was dropped and the build is not committed.

Thirteen parts are answered as at today: 07, 08 (chapter 07), 09 (chapters 08 and 09), 10 (10 and 11), 11 and 12 (12), 13 (13 and 14), 14 (15), 15 (16), 16 (17 and 19), 17 (20 and 21), 18 (22 and 23), 19 (24, 25 and 26). Together they are 1,023 blocks. Parts 01 to 06, 20 and 21 are still briefs and carry no block: **do not build a chapter from a brief.**

## 2. The seven jobs, in this order

**Job 1. Chapter 15, the strength correction, before anything else.** The served page says 34 judges. The sanctioned strength has been 38 since 11 August 2026. The page also prints 1977 for 1978 and 2008 for 2009, and draws seven bars where there are eight strengths. Three separate corrections are in part 14 as X blocks: print them, and correct the bars.

**Job 2. Chapter 07, the three pages.** 162 blocks across `08a-architecture-of-rights.html` (s7a-0 to s7a-13), `08b-equality-and-freedom.html` (s7b-0 to s7b-14) and `08c-exploitation-religion-minorities.html` (s7c-0 to s7c-13). Four things to get right before you start:

- `s7c-4` carries two subjects on purpose, Articles 27 and 28 and the whole property question, because the page has no property station of its own. Do not invent a new id.
- Article 19 has **six** freedoms and not seven since 20 June 1979, and the letters still read (a) to (e) and (g). Print the gap.
- Article 31C protects only Article 39(b) and 39(c) since Minerva Mills in 1980. Any page or plate that gives it all the directive principles is printing the law as it stood for four years.
- Property is not in Part III after 1979. It is Article 300A, enforced under Article 226.

**Job 3. Chapter 12, three scenes then three stations.** `s12-13`, `s12-15`, `s12-16` and the three room scenes the blueprint names.

**Job 4. Chapter 17, rebuild the page from part 16.** 41 blocks, 14 stations already aligned.

**Job 5. Chapter 19, create the book file.** 40 blocks, five stations.

**Job 6. Chapters 20, 21, 22 to 26.** Research exists for all of them; six of these pages are notes pages and must be converted, station by station, with no prose carried across that has no block behind it.

**Job 7. Chapter 01.** It stands at 32 served stations against 43 planned. The gap is station work, not rewriting.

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

These are open in the research and must print as "to verify" with a date, not as a figure: the Gazette notification numbers for the three Madhya Pradesh President's rule proclamations; the 16th Finance Commission's report figures and any share of 41 percent attributed to it; the count of States that have withdrawn general consent to the CBI; Lokpal disposal figures; vacancies at the CIC and the MP State Information Commission; the Madhya Pradesh High Court sanctioned strength and the dates of the Indore and Gwalior bench notifications; the MP State Human Rights Commission, MP State Information Commission, MP State Women's Commission and MPERC notification dates; the count of entries in the Ninth Schedule; the Madhya Pradesh ceiling law Act numbers; the number of minority institutions in Madhya Pradesh; the 2024 Preamble judgment citation; the Madhya Pradesh panchayat body counts and forest cover; bills reserved from Madhya Pradesh since 1950; any Tamil Nadu order after 20 November 2023; the Law Commission's cumulative report total.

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

The no fact lost test is mechanical and it is this: for every station in the map, count the blocks that name that station in the research and count the facts you served from it. The two numbers are equal or the build is not committed. Write the pair into the commit message, station by station for the chapter you touched.

## 6. What you send back

One message per chapter, with: the station count before and after, the block count per station against the map, every place you printed "to verify" and why, every block you could not place and where you recorded it, and the four instrument outputs pasted verbatim. If a station ends short, say so in the first line. A short station reported is a defect found; a short station hidden is a defect served.

---

End of prompt. The station map, the blueprints and the thirteen answered parts are the only sources. Do not research, do not infer a number, do not prettify a fact into a sentence it cannot support.
