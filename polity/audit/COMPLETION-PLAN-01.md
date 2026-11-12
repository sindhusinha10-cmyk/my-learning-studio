# The plan to complete chapter 01

Chapter 01 at `6cfbdb6`: **78 of 100, Conditional Pass.** This is the shortest route to
a Pass and the order in which the work should be taken. Nothing here changes the
chapter; it tells the implementor what to build and in what sequence, and it tells the
editor what to expect at the end of each round.

---

## 1. Where the chapter actually stands

| Measure | Now | At Pass |
|---|---|---|
| Stations (sections) | 43: `p1-s1` to `p1-s2`, `p2-s1` to `p2-s10`, `p3-s1` to `p3-s31` | 45, with the 1600 charter and the 1950 Constitution as dossiers |
| Words inside the stations | 66,850 | about 46,000, with no fact lost |
| Prose paragraphs | 557 | 0 on a converted page |
| Paragraphs over the 45 word ceiling | **285** | 0 |
| Paragraphs over 90 words | **120** | 0 |
| Figures | 145, of which 67 are declared plates | one plate or panel page per station, minimum |
| Tables | 61 | the same facts, as panels |
| Clarity flags, scan v2 | **214** | below 60 |
| Probe register | **92 of 241 open** | below 20 |
| BY HAND blocks | **0 of 43** | **43 of 43** |
| Dossiers missing | 1600 charter, 1950 Constitution | both present |

The three numbers that matter: 285 paragraphs over the ceiling, 214 clarity flags, and
zero handwritten blocks. Everything in this plan is aimed at those three.

## 2. What "complete" means

Chapter 01 is complete when all ten are true.

1. Every one of the 45 stations is a panel spread: 4 to 6 panels a page, no paragraph
   over 20 words on the page.
2. Every station ends with a BY HAND block: margin sketch, note card, answer skeleton.
3. Every one of the 15 acts, plus 1600 and 1950, has the same dossier shape.
4. Every technical term appears twice: in the panel, and in the section glossary with a
   bracket gloss of twelve words or fewer.
5. 92 open probes closed, or each one refused in writing with a reason.
6. Clarity below 60 flags on scan v2, with zero cells holding a semicolon chain.
7. All 12 drawings of the bank appear at least twice, and the drill page closes each
   part.
8. Plates P25 to P27 carry the four graft articles with icons and diagrams.
9. Three gates green, zero dash codepoints, no generated image containing words.
10. My audit scores 90 or above, and the publication gate in the charter is satisfied.

## 3. The seven phases

Each phase is one or more rounds. A round is one dispatch to the implementor and one
audit by me. No round starts until the previous round's acceptance is signed.

### Phase 0, the tail. One round.

The two sentences over 45 words in 3.20, the three riddle headings ("Revenue: four
streams, one of them invisible", "The Act of 1786: a Governor-General sets his price",
"The second test: the ladder of self-government, in eight stages"). Then prose editing
stops for good, because after this phase every station is rebuilt rather than patched.

**Acceptance:** SENT45 zero, riddle headings zero, gates green.

### Phase 1, the handwritten system. Six rounds of seven stations.

This comes first, not because it is easy but because it is the product. Forty three
stations, three artifacts each: a sketch drawable in 45 seconds from the bank of 12, a
note card of six bullets and sixty words, a skeleton with the marks totalled.

Order by exam weight, not by page order:

| Round | Stations | Why first |
|---|---|---|
| 1 | p3-s10 (1919), p3-s13 (1935), p3-s14 (1947), p3-s20 (graft 361), p3-s17 (the ladder), p3-s18 (emergency), p3-s31 (the eight stages) | carries the largest share of GS-II marks |
| 2 | p2-s6 (1784), p2-s7 (the category by category table), p2-s9 (Saint Helena), p2-s10 (twelve men in a room), p3-s2 (1858), p3-s9 (seat arithmetic), p3-s21 (eight one-line answers) | the pillars and the arithmetic |
| 3 | p3-s6 (movements), p3-s8 (three risings), p3-s11 (Lahore 1928), p3-s23 (Flag Satyagraha), p3-s24 (a statute outliving the Raj), p3-s26, p3-s27 | the movement register |
| 4 | p2-s1 to p2-s5, p3-s1, p3-s3 | the opening of both parts |
| 5 | p3-s4, p3-s5, p3-s7, p3-s12, p3-s15, p3-s16, p3-s19 | the middle statutes |
| 6 | p3-s22, p3-s25, p3-s28, p3-s29, p3-s30, p1-s1, p1-s2 | prelims, verdicts, and part 1 |

**Acceptance per round:** seven blocks, each with all three artifacts, the marks in each
skeleton totalling the question's marks, and no sketch using more than eight words of
label.

### Phase 2, the page conversion. Nine rounds of five stations.

The forty five stations become panel spreads on the grammar of
`polity/prompts/ch01-page-system.md`, with the worked page
`polity/audit/prototypes/page-revenue-1772.svg` as the model. This is also where the 150
clause-chain cells die, because a cell becomes a panel or a tile.

Order: part 3 first (31 stations, six rounds), then part 2 (10 stations, two rounds),
then part 1 (2 stations), then the two new dossiers (1600, 1950).

**Acceptance per station:** the fact list written from the old text, every fact ticked on
the page, no paragraph over 20 words, cells at 12 words or fewer, one glossary and one
exam box per section, clarity flags for that section under 5.

**The counting rule** that keeps this honest: the two new dossiers count as stations, so
43 becomes 45, and the section numbering in the HTML must be renumbered in one pass at
the end, not per station.

### Phase 3, the graft plates. One round.

P25 to P27: the four graft articles with icons, image underlay where a scene helps, SVG
labels on top, and the per-pillar delta rail that the brief requires. This is the chest
of the chapter and it is still drawn the thinnest.

### Phase 4, the coverage rows. Three rounds.

Sixteen movement probes, fourteen women, seven Madhya Pradesh. Each is a row in a
ledger, not a paragraph: the peasant and tribal risings as sheets (Eka, Ghadar, Kakori,
Rampa), the women as dated rows (Kasturba, Kamaladevi, Amrit Kaur, Hansa Mehta, Sucheta
Kripalani, Durgabai, Bhikaiji Cama, Hazrat Mahal), and the MP rows (Mhow 1923, Gadar,
jungle satyagraha, Tambe's ministry, Sunderlal).

**Acceptance:** the probe register below 20 open, and every remaining open probe refused
in writing.

### Phase 5, the drill and the index. One round.

The three drill pages (twelve drawings to each part), the coverage page regenerated, the
figure map and the plate register rebuilt so no plate is orphaned or duplicated.

### Phase 6, the final audit. Two rounds.

Mine: full rubric, gates, probes, clarity, fact loss, plate grammar. Then one fix round
for what I find. A Pass is 90 or above and cannot be issued with a gate closed or a
publication condition unmet.

## 4. The rounds, in a table

| Phase | Rounds | Stations touched | Deliverable |
|---|---|---|---|
| 0 | 1 | 3 | tail cleared |
| 1 | 6 | 43 | 43 BY HAND blocks |
| 2 | 9 | 45 | 45 panel spreads |
| 3 | 1 | the graft | P25 to P27 |
| 4 | 3 | coverage | ledgers closed |
| 5 | 1 | all | drill pages and registers |
| 6 | 2 | all | verdict |

**Twenty three rounds.** At two rounds a day, two working weeks. At one a day, four.
The variable is not the plan; it is whether each round is audited before the next starts.

## 5. What I do at every round

Four instruments, all already built and all reproducible by the editor:

```
python3 polity/audit/prototypes/clarity_scan.py <tree>    flags, scan v2
python3 polity/audit/prototypes/missed_facts.py <tree>    241 probes, open count
python3 tools/check_polity.py                              39 pages, diagrams, clean
perl -CSD -ne 'print if /[\x{2014}\x{2013}]/' <files>      dashes
```

plus a read of five pages chosen at random, because none of the four instruments can see
a sentence that is true, sourced and unreadable. That is how the revenue heading survived
eleven rounds.

## 6. Three risks, and the guard for each

1. **Apparatus bloat.** The worked page is 780 words against a 478 word block, because a
   glossary, an exam box and a trap list were added. Guard: apparatus once per section,
   never per page, and the accounting is published with each page.
2. **Metric gaming.** A lower clarity count can be bought by shortening cells and losing
   facts. Guard: the fact list is written before the page and ticked after, and the probe
   register is read on every round.
3. **Converting only the easy stations.** The big ones are the hard ones. Guard: the
   phase order is by exam weight, so the hardest are converted first, while attention is
   highest.

## 7. What we will not do

No new chapters. No rewriting of sourced text. No deletion of a fact to make a page fit.
No generated image with words in its pixels. No verdict above a closed gate.
