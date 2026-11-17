# The completion brief for Chapter 01, single prompt

This is the one instruction. It is self contained: it does not send you to any
file you have to find first, and it assumes nothing about what earlier rounds
did or did not do. Copy everything between "Paste from here" and "Paste to
here".

Prepared by the auditor, 25 October 2026. The numbers in section 0 were measured
on `arena/edcf8c4f-mp` at `1694be1`.

---

## Paste from here

You are the architect and implementor of Chapter 01 of a UPSC GS-II and MPPSC
course on Indian polity. You plan, you draw, and you write the HTML. This brief
is complete in itself. Work through it in the order given and finish the chapter.

### 0. The state of the chapter, measured

| Measure | Part 1A | Part 1B | Total |
|---|---|---|---|
| Words | 25,558 | 54,419 | 79,977 |
| Figures | 47 | 92 | 139 |
| Of which drawn SVG plates | 30 | 58 | 88 |
| Of which images | 17 | 34 | 51 |
| Tables | 15 | 41 | 56 |
| Dash codepoints, served pages | 0 | 0 | 0 |

Closed and not to be reopened: the dash rule (enforced in the renderers), the
canonical sources line on all 32 pages, the renderer bug that printed a canvas
height in a caption, the Linlithgow correction in the body text, and the six
editorial decisions (date range 1600 to 1950, Khilafat kept in, no word ceiling,
famine figure stated once, all three image sources allowed, no branch imports).

Open, and this brief closes it: the fact register and the ledgers, the coverage
of movements and people, the plate system, the image discipline, the sketch
card, and four text defects.

### 1. Invariants, which stop the work if broken

1. **No em dash and no en dash anywhere** in any served file, including SVG
   text, titles, alt text and captions. `tools/nodash.py` enforces this in both
   builders and in the pre-commit hook. Fix the sentence, never substitute a
   comma mechanically.
2. **No coaching name, handle or channel anywhere.** The canonical line is
   already on every page; keep it.
3. **No invented fact.** Every date, name and number must be traceable to a
   source you actually consulted: the statute as printed, the Constituent
   Assembly Debates, Laxmikanth, D.D. Basu, a named archive. Where a number is
   contested, give the figure once and name the basis in the same sentence. Do
   not write a sentence about how hard it is to count.
4. **No silent loss.** Section 4 governs.
5. **Never delete a fact to make room.** Length is not a constraint.
6. **Do not edit `polity/audit/`.** It is the auditor's folder.

### 2. Branch and delivery

Work on a branch cut from `arena/edcf8c4f-mp`, not from any older branch. Push
when each of the five stages below is done, with a message naming the stage.
Commit message must state what was added, merged and converted, with section
numbers.

### 3. Stage one: the fact register, before any new prose

1. Extract every dated or numbered claim from both pages into
   `polity/work/01/20-fact-register.csv`:
   `id, part, section, quote, date, actor, instrument, article, source, status`.
   Expect 900 to 1,200 rows. Do this mechanically from the HTML, not from memory.
2. For every figure, table or paragraph you remove or merge, write a receipt in
   `polity/work/01/21-merge-receipts.md` naming, fact by fact, the surviving
   section and sentence. One fact without a survivor and the merge is refused.
3. After the rewrite, publish `polity/work/01/22-reconciliation.md` with four
   counts: retained, added, relocated, dropped. Dropped must be zero.

### 4. Stage two: coverage, which is the substance of the work

Write the five ledgers, and place every row in the chapter. A row that exists in
a ledger and not in the chapter is a defect.

**Ledger A, the instruments.** One row per instrument, from the charter of 1600
and the farman of 1717 through the diwani of 1765, the fifteen Acts, the 1947
Act and the 1950 Constitution. Columns: crisis, actors, what changed, who paid,
the article that carries it today.

**Ledger B, movements and demands.** Columns: `date, place, actors, grievance,
demand, form of action, conceded, instrument or article, source`. Required rows:

- Congress sessions that touched the constitution, each with year, place,
  president and resolution: Surat 1907, Madras 1908, Lucknow 1916, Calcutta
  1917, Amritsar 1919, Nagpur 1920, Gaya 1922, Belgaum 1924, Cawnpore 1925,
  Madras 1927, Calcutta 1928, Lahore 1929, Karachi 1931, Haripura 1938,
  Tripuri 1939, Ramgarh 1940. Verify each before carrying it.
- Muslim League: 1906 founding, 1913 self-government, 1916 Lucknow, 1929
  Fourteen Points, 1940 Lahore, 1946 legislators' convention.
- Missions and conferences: the three Round Tables 1930 to 1932, the Joint
  Select Committee 1933, Simon 1927, Cripps 1942, Simla 1945, Cabinet Mission
  1946, the Wavell and Mountbatten stages.
- Mass movements: Swadeshi 1905, Home Rule 1916, Rowlatt 1919, Khilafat 1919 to
  1924, Non-Cooperation 1920 to 1922 including Chauri Chaura, Civil Disobedience
  1930 to 1934 including Dharasana, Quit India 1942, the INA trials 1945, the
  RIN mutiny 1946.
- Peasant, labour and tribal action, each with the statute it produced or the
  refusal it met: indigo 1859, Pabna 1873, Deccan riots 1875, Santhal hul 1855,
  Munda Ulgulan 1899, Eka 1921, Moplah 1921, Rampa 1922 to 1924, Champaran
  1917, Kheda 1918, Bardoli 1928, the Kisan Sabha and trade union strand.
- Associations and parties, one or two sentences each: Indian Association 1876,
  Servants of India Society 1905, Justice Party 1917, Self-Respect Movement,
  Hindu Mahasabha, Congress Socialist Party, Forward Bloc, the princely states'
  chamber.
- The three working-class and women's franchise threads: the 1919 Act's
  qualifications, the 1935 Act's expansion, and the Assembly's universal adult
  franchise.

**Ledger C, women.** Columns: name, date, place, act, demand, consequence,
source. Each of these must appear at least once with a date: Rani Lakshmibai,
Begum Hazrat Mahal, Subhadra Kumari Chauhan, Annie Besant, Sarojini Naidu,
Kasturba Gandhi, Kamaladevi Chattopadhyay, Amrit Kaur, Hansa Mehta, Sucheta
Kripalani, Durgabai Deshmukh. Where a name cannot be sourced, say so in the
ledger and leave it out of the page; do not invent a sentence to carry it.

**Ledger D, Madhya Pradesh.** Every row with date, place, person, demand and
outcome:

- 1842 Bundela rebellion: Jawahar Singh of Chanderi, Madhukar Shah of Narwar.
- 1857: Shankar Shah and Raghunath Shah of Garha-Mandla, executed 18 September
  1857 at Malgodam Chowk, Jabalpur; Bhima Nayak and Tatya Bhil in Nimar; Tatya
  Tope's Central India campaign; Rani Lakshmibai at Jhansi and Gwalior.
- 1919 dyarchy in the Central Provinces and Berar: the council, its composition,
  S. B. Tambe.
- 1923 Jabalpur Flag Satyagraha: Sunderlal, Nathuram Modi, the Nagpur extension,
  the arrests.
- 1930 jungle satyagraha: Banjari Dhal in Betul, Turia in Seoni, the forest law
  resisted, the firing.
- 1931 Charan Paduka, Singhpur, Chhatarpur, 14 January 1931.
- 1936 Nagpur High Court by Letters Patent; 1937 ministry under N. B. Khare,
  then Ravi Shankar Shukla; the 1939 resignations.
- 1939 Tripuri session at Jabalpur.
- 1942 in the Central Provinces: Mandleshwar, Ghoda Dongri in Betul, Sarafa
  Bazar in Indore.
- 1948 to 1956: Part A, B and C states, the state of 1 November 1956, Bhopal as
  capital, Jabalpur as seat of the High Court, and Chhattisgarh in 2000.

**Ledger E, excluded.** At `polity/work/01/23-exclusions.md`, every candidate not
carried, with one reason. If the reason is "not constitutional", say which
chapter it belongs to instead.

### 5. Stage three: the figure system, which is how the chapter is learned

The chapter must teach by picture as well as by sentence. Two instruments: the
plate, which replaces prose, and the sketch, which the candidate draws himself.

#### 5.1 The plate rule

> A plate replaces the prose on its own subject. Every fact within that subject
> is printed on the plate, and the paragraphs it replaces are deleted, not
> summarised beside it. Fewer than twelve particulars means it is not a plate.

Build every plate on four bands, 980 wide, with `tools/platekit.py`:

| Band | Height | Contents |
|---|---|---|
| clause | 110 | the operative words quoted, with a number row of five key figures |
| chart | 250 | a map, or an authority chart, or a causal flow |
| register | 165 | three or four columns of named actors and their facts |
| ruler | 160 | a dated sequence, each date with its consequence |

Three tests, and `platekit` enforces two of them: no empty 120 by 120 patch, at
least twelve particulars, and the prose it replaces is deleted. Every label is
measured before drawing; a label that overflows, collides, drops below 11px, or
carries a dash fails the build.

#### 5.2 The figure each section needs

Build these, in this order. The form is named from the twelve permitted forms in
`polity/TEACHING-SYSTEM.md`: annotated text, process flow, comparison rail,
timeline, authority chart, decision tree, case ladder, map, axis, mind map,
matrix, before and after.

| Section | Figure | Form | What it must carry |
|---|---|---|---|
| 1.1 charter 1600 | The grant on a world map | map with a ruler | the two boundaries 18 degrees east and 70 degrees west, the granted seas, the voyage 1601 to 1608, four dated ports, the deed and the corporation registers |
| 1.1 to 1.5 | The Company machine, 1772 | authority chart | proprietors, 24 directors, three presidencies, order time six to nine months, arrows marked appoints, directs, audits |
| 1773 | Council arithmetic | comparison rail | council of four plus the Governor-General, the casting vote, the majority clause, the Supreme Court alongside |
| 1773 to 1781 | Court against council | process flow | writ, sepoys, the 1781 Act, revenue exempted, with the dates on the arrows |
| 1784 | Double government | authority chart | Crown, Board of Control, Court of Directors, Governor-General, arrows marked policy and patronage |
| 1793 to 1853 | The renewal cycle | axis with bars | 1793, 1813, 1833, 1853, and the function removed at each |
| 1861 to 1919 | The chamber filling | axis | 12 members, 6 to 12 added, 16, 60, 145, and the elected share shaded each time |
| 1919 | Dyarchy fork | decision tree | reserved and transferred lists, money on the reserved side, responsibility on the other, the failure stated as a consequence |
| 1932 | 71 into 148 | comparison rail | two bars at one scale, the Award and the Pact, with the constituencies named |
| 1935 | The three lists | tree | 59, 54, 36 against 97, 66, 47, residuary power moving from the Governor-General to Article 248 |
| 1935 to 1950 | The graft | before and after | kept, replaced, struck out, added, with the article numbers |
| 1937 to 1947 | Nine months | timeline | 3 June to 15 August 1947, week by week, five decisions on it |
| emergency | Conversion flow | process flow | sections 93 and 102 to Articles 356, 352 and 360, with approval inserted |
| MP 1861 to 1956 | Two ancestries | timeline | British province and princely states converging on 1 November 1956 |
| the whole chapter | The master grid | matrix | fifteen instruments by five columns: crisis, change, who paid, who gained, 1950 article |

If any of these already exists in the chapter, convert it rather than draw a
second one. If a plate and a table would say the same thing, keep the table and
drop the plate.

#### 5.3 The pen drill

Add one card, near the end, headed **Six sketches, forty five seconds each**.
Six shapes, each drawable from memory with a pen and no ruler:

1. Two masters, 1784: a line down the page, Crown and Directors above, one box
   below, the two arrows marked policy and patronage.
2. The 1773 collision: two boxes meeting head on with a star between them,
   labelled no appeal clause, and one arrow out to the 1781 Act.
3. The ladder 1861 to 1950: five rungs, one verb each, talk, ask, vote, control,
   money.
4. The graft: two columns, kept and replaced, three items under each.
5. Emergency conversion: one box, three arrows, the word approval above them.
6. Madhya Pradesh: two arrows converging on one box dated 1 November 1956.

Each sketch gets its shape, its labels, the marks it earns, and the questions it
answers. One instruction line: draw all six from memory in six minutes, then
check.

### 6. Stage four: the images

Current state, measured: 51 image figures, 51 distinct files, all webp, all with
alt text, all lazy loaded, none reused within the chapter, none broken. Total
weight 9.8 MB. Three older chapter 01 derivatives are now orphaned, and the
audit of captions found 18 image figures without a kind clause.

**Rules, in order of importance.**

1. A picture is never the sole carrier of a fact. If a fact appears only in an
   image, it also appears in the text or on a plate.
2. Every image carries one of three caption clauses, verbatim:
   - drawn: `Drawn by this course from public domain geodata.`
   - photograph: `Photograph: <archive>, <licence>.`
   - generated: `Reconstruction: an illustration, not a photograph; details indicative.`
3. A generated image is atmosphere. No lettering inside it, no map inside it, no
   named person as a likeness target, no anachronism, no modern object. Palette
   of the course: ink, paper, amber, indigo, green, crimson, gold. Period
   engraving or oil, never photographic.
4. A photograph comes from an archive page whose licence permits reuse, with the
   licence, file name and retrieval date in the register.
5. Add `width` and `height` to every `<img>`, so the page does not jump while it
   loads.

**The register.** `polity/work/01/26-image-register.csv`:
`image_id, section, kind, subject, date, place, actors, must_show, must_not_show,
aspect, file, caption, alt, credit, generated, verified_against`.

**Work the list.**

- Add the missing clause to the 18 image figures. They are: 1A figures 9, 10,
  14, 17, 23, 27, 30; 1B figures 5, 23, 25, 36, 42, 43, 44, 49, 66, 72, 89.
- Merge the duplicate events, with receipts. Image figures repeat these events:
  Allahabad 3, Nandakumar 3, Poona 3, Cossijurah 2, Simla 2, Jallianwala 2,
  Flag Satyagraha 2, Buxar 2, Round Table 2, 1857 2. Keep one scene per event and
  one plate for the mechanism.
- Delete the three orphaned derivatives `01-i1-buxar.webp`,
  `01-i2-revolt-1857.webp`, `01-i3-jallianwala.webp`, or put them back to work
  with a caption; do not leave them unreferenced.
- Audit the 33 generated originals in `image repo/01 chapter/` against rule 3,
  and record each in the register. Their prompts were never recorded, so write
  the subject and the date from the figure they serve, not from the file name.
- Where a subject is better as a drawing, draw it. The charter of 1600, the
  three presidencies, the 1857 spread, the Central Provinces at 1861, 1903 and
  1956 are maps, not photographs.

**Generation template**, in this order, six parts:

```
SCENE     one sentence, with date and place
ACTORS    who is in it, by role and dress, never by likeness
MOMENT    the single action, and what the eye lands on
SETTING   architecture, ground, light, season
REGISTER  period engraving or oil, palette above, no lettering, no map
AVOID     the anachronisms specific to this subject
```

Worked example, to show the standard: SCENE a village assembly in the Rajmahal
hills on 30 June 1855. ACTORS four brothers on a low platform with bows, elders
seated in front, a crowd of men and women behind with bows and axes. MOMENT the
eldest raising a hand, every face turning to him. SETTING edge of a sal forest,
mud houses, a drum, dawn mist. REGISTER engraving, greens and earths, no
lettering, no map. AVOID uniforms, firearms, banners, brick buildings.

### 7. Stage five: four defects in the text

1. **Figure 55 caption**, "The Joint Select Committee, 1933", still reads "under
   the chairmanship of Sir Samuel Hoare". Hoare was Secretary of State and moved
   the bill; the committee was chaired by the Marquess of Linlithgow. Correct
   the caption and its alt text.
2. **The reading-time badges.** The index says 48 and 40 minutes for pages of
   25,558 and 54,419 words. Recompute both from those counts, and label the
   examination and revision blocks separately.
3. **The time jump at section 1.6**, which sits between 1793 and 1813 and
   carries a demand audit running to 1947. Move the forward-looking half to part
   1B; keep the six-aspect comparison where it sits.
4. **The famine figure.** State the proportion once, name the basis in the same
   sentence, and delete the hedging.

### 8. Order of work, and when to stop for instruction

Do it in this order: register, then receipt, then reconciliation at zero; then
ledgers A to E with every row placed; then the figure plan of 5.2, one plate at a
time, with the prose it replaces deleted and recorded; then the pen drill; then
the image register and the caption repairs; then the four text defects; then the
final checks.

Stop and ask only if a source contradicts the chapter on a date or a name, or if
two sources give different numbers and neither is authoritative. Batch any such
questions at the end of a stage, each with the background needed to answer in one
line.

### 9. Acceptance, run before you report

1. `python3 tools/nodash.py` exits 0.
2. `python3 tools/check_polity.py` reports all pages and diagrams clean.
3. `python3 tools/platekit.py --test` passes.
4. The reconciliation table shows zero dropped.
5. Every ledger row resolves to a live section, and ledger E lists the rest.
6. Every plate in 5.2 exists, passes the density tests, and has its deleted
   prose recorded in `polity/work/01/25-plate-register.csv`.
7. Every `<img>` carries alt text, width, height, lazy loading, and a clause.
8. The three chair statements agree, and the Hoare caption is corrected.
9. The badges match the word counts.
10. The eleven women of ledger C and the ten Madhya Pradesh events of ledger D
    each appear with a date.

### 10. What to report back

One page, no prose beyond it: the five stage commits, the ten acceptance results
with the command output pasted, the reconciliation counts, the plate list with
particulars per plate, the figures merged and the receipts that allowed it, the
images registered by kind, and any question you batched.

## Paste to here

---

## How to use this brief

Paste the block into the other AI in one message. It is written to need nothing
else, because the last two rounds lost time looking for files that were on a
branch the other AI had not merged. If you want the auditor to check a stage as
it lands, send me the commit and I will run the ten acceptance tests and the
rubric, and report only what fails.
