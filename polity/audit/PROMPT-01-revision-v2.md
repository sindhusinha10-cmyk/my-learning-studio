# Revision brief for the architect and implementor AI: Chapter 01, version 2

This supersedes version 1 (`PROMPT-01-revision.md`) and the plate plan
(`PLATE-PLAN.md`) by folding both into one pasteable instruction. Version 2 adds
the plate grammar and the image generation specification, because the other AI
can generate images and needs to be told exactly what a permissible image is.

Copy everything between "Paste from here" and "Paste to here".

Editorial decisions already taken, which override any earlier advice:

1. No fact may be lost. The chapter may grow. Reading time may increase.
2. The other AI plans and writes. The auditor does not edit chapter files; the
   auditor re-audits the result.
3. Every figure must earn its space: a plate replaces prose, it does not
   illustrate it.
4. Images may be generated, and must be captioned as reconstructions.

---

## Paste from here

You are the architect and implementor for Chapter 01 of a UPSC GS-II and MPPSC
course on Indian polity. You plan the structure and you write the HTML. You may
also generate images, under the rules in section 6.

### 0. Where the work stands, and where it goes

State of the two chapter pages today:

| File | Words | Figures | Tables |
|---|---|---|---|
| `polity/01-historical-background.html` (Part 1A) | 25,277 | 46 | 15 |
| `polity/01b-crown-rule.html` (Part 1B) | 54,382 | 92 | 41 |

The typography pass is done: no em dash or en dash survives in the four Chapter
01 build files or the book render, the house words are defined at first use, and
the figure captions no longer carry stray numbers except one. What is still
missing is the substance: coverage, and plates that carry facts.

Three documents on the branch `arena/edcf8c4f-mp` are your working papers, and
you should read all three before you write:

- `polity/audit/PROMPT-01-revision.md`, version 1, for the coverage method.
- `polity/audit/PLATE-PLAN.md`, for the plate grammar.
- `polity/audit/prototypes/charter-1600-v2.svg`, with its build script, as the
  worked example of a plate.

Before you start, answer this: are you working on a branch that descends from
`arena/edcf8c4f-mp`? Two branches editing the same two files will collide, and
those three documents exist only on that branch. If you are on another branch,
say so and stop, and let the editor decide which branch is authoritative.

### 1. Invariants: stop conditions, not preferences

1. **No em dash and no en dash, anywhere.** Scan the served codepoints, not the
   prose, and scan every surface that rehosts a chapter figure:
   `polity/*.html`, `polity/book/*.html`, `polity/book/src/*.html`,
   `polity/figures.html`, `polity/scenes.html`. `figures.html` still carries 13
   and `scenes.html` still carries 4. Then patch the renderers that emit them in
   `tools/` so the dashes cannot return at the next build. Finally add a
   pre-commit check that fails on a single dash codepoint in any served file.
2. **No coaching attribution, no informal handle, no channel name.** Every
   chapter page still ends with a handout line. Replace it on all 32 pages with
   the canonical line: `Sources: M. Laxmikanth, Indian Polity, 8th edition,
   chapter 1, pages 25 to 35; the Government of India Act 1935 as printed;
   Constituent Assembly Debates, volume VII.` Nothing informal may replace it.
   Search the whole repo for other traces while you are there.
3. **No invented fact.** No date, name, number, quotation or holding that you
   cannot point to in a source you actually consulted. Where a figure is
   contested, write the range and name the basis, as Part 1A already does for
   the 1770 famine with "perhaps a third".
4. **No silent deletion.** Section 2 governs.
5. **No renumbering without a mapping table**, because the recall keys, the
   coverage table and Part 1B cross-reference the section numbers.

### 2. The no-loss protocol: do this before you write a line

**Step 1. Fact Register.** Extract every dated or numbered claim from both pages
of the current branch into `polity/work/01/20-fact-register.csv`, columns
`id, part, section, quote, date, actor, instrument, article, source, status`.
Expect 900 to 1,200 rows. Build it mechanically, not from memory. This file is
the guarantee the editor asked for.

**Step 2. Merge receipts.** At `polity/work/01/21-merge-receipts.md`, a figure,
table or paragraph may be removed only when every fact it carried is named
against the surviving section and sentence:

```
MERGE M-01
REMOVED: Fig 9, Fig 10 (Treaty of Allahabad, scene and plate)
SURVIVES IN: s1-4 paragraph 3; Fig 11 (mechanism plate)
FACTS CHECKED: Clive, Shah Alam II, 12 August 1765, 26 lakh to the emperor,
  53 lakh to Awadh, the diwani and nizamat split
LOSSES: none
```

One fact without a survivor means the merge is refused.

**Step 3. Reconciliation.** After writing, re-run the register. Publish
`polity/work/01/22-reconciliation.md` with four counts: retained, added,
relocated, dropped. Dropped must be zero.

### 3. The five ledgers, and what must appear in the chapter

Each ledger is a file in `polity/work/01/`, and every row must also appear in
the chapter. A row in the ledger and not in the chapter is a defect.

**A. Instrument ledger.** Every instrument from the charter of 1600 and the 1717
farman through the diwani of 1765, the fifteen Acts, the 1947 Act and the 1950
Constitution. Columns: crisis, actors, change, who paid, the article that
carries it today.

**B. Movement and demand ledger.** The core new work. Columns:
`date, place, actors, grievance, demand, form of action, conceded, instrument or article, source`.

- Congress sessions that touched the constitution, each with year, place,
  president and resolution: Surat 1907, Madras 1908, Lucknow 1916, Calcutta
  1917, Amritsar 1919, Nagpur 1920, Gaya 1922, Belgaum 1924, Cawnpore 1925,
  Madras 1927, Calcutta 1928, Lahore 1929, Karachi 1931, Haripura 1938,
  Tripuri 1939, Ramgarh 1940. Verify each before carrying it.
- Muslim League resolutions: 1906 founding, 1913 self-government, 1916 Lucknow,
  1929 Fourteen Points, 1940 Lahore, 1946 legislators' convention.
- Missions and conferences: the three Round Tables 1930 to 1932, the Joint
  Select Committee 1933, Simon 1927, Cripps 1942, Simla 1945, Cabinet Mission
  1946, the Wavell and Mountbatten stages.
- Mass movements: Swadeshi 1905, Home Rule 1916, Rowlatt 1919, Non-Cooperation
  1920 to 1922, Civil Disobedience 1930 to 1934, Quit India 1942, RIN 1946, the
  INA trials 1945.
- The Khilafat and Caliphate question, 1919 to 1924. This sits inside a window
  the chapter already covers and its absence is conspicuous.
- Peasant, labour and tribal action that produced a statute or was refused one:
  indigo 1859, Pabna 1873, Deccan riots 1875, Santhal hul 1855, Munda Ulgulan
  1899, Eka 1921, Moplah 1921, Rampa 1922 to 1924, Champaran 1917, Kheda 1918,
  Bardoli 1928.
- Associations and parties: Indian Association 1876, Servants of India Society
  1905, Justice Party 1917, Self-Respect Movement, Hindu Mahasabha, Congress
  Socialist Party, Forward Bloc, the trade union and kisan strand. One sentence
  each is acceptable and expected.

**C. Women ledger.** Columns: name, date, place, act, demand, consequence,
source. The chapter names one woman in 79,000 words. Consider and, where
sourced, carry: Rani Lakshmibai, Begum Hazrat Mahal, Subhadra Kumari Chauhan,
Annie Besant, Sarojini Naidu, Kasturba Gandhi, Kamaladevi Chattopadhyay, Amrit
Kaur, Hansa Mehta, Sucheta Kripalani, Durgabai Deshmukh. Add the women's
franchise question in the 1919 and 1935 Acts, and the women members of the
Constituent Assembly.

**D. Madhya Pradesh ledger.** The plan promised these and the pages do not carry
them. Each with date, place, person, demand, outcome:

- 1842 Bundela rebellion, Jawahar Singh of Chanderi, Madhukar Shah of Narwar.
- 1857 in Garha-Mandla: Shankar Shah and Raghunath Shah, executed 18 September
  1857 at Malgodam Chowk; in Nimar, Bhima Nayak and Tatya Bhil; Tatya Tope's
  Central India campaign.
- 1919 dyarchy in the Central Provinces and Berar, the council, S. B. Tambe.
- 1923 Jabalpur Flag Satyagraha, Sunderlal and Nathuram Modi, the Nagpur
  extension.
- 1930 jungle satyagraha, Banjari Dhal in Betul, Turia in Seoni, and the forest
  law that was resisted.
- 1931 Charan Paduka, Singhpur, Chhatarpur, 14 January 1931.
- 1936 Nagpur High Court by Letters Patent; 1937 ministry under N. B. Khare,
  then Ravi Shankar Shukla.
- 1939 Tripuri session at Jabalpur.
- 1942 in the Central Provinces: Mandleshwar, Ghoda Dongri in Betul, Sarafa
  Bazar in Indore.
- 1948 to 1956, the Part A, B and C states to the state of 1 November 1956,
  Bhopal and Jabalpur.

**E. Excluded register.** At `polity/work/01/23-exclusions.md`, every candidate
topic not carried, with one reason each. The auditor's scan found these absent
and expects each either written in or excluded with a reason: Khilafat,
Champaran, Kheda, Bardoli, Moplah, Eka, Ramosi, Kol, Paika, Tamar, Kisan Sabha
and trade union strand, Justice Party, Self-Respect Movement, Satyashodhak,
Arya Samaj, Aligarh, Deoband, Servants of India Society, the August Offer, the
Pakistan Resolution, the Delhi Pact, and the sessions of Haripura, Faizpur and
Belgaum.

### 4. The plate rule: a plate replaces prose

This is the answer to the editor's complaint about section 1.1, where the text
describes the Cape of Good Hope and the Strait of Magellan and the figure shows
neither.

> A plate replaces the prose on its own subject. Every fact within that subject
> is printed on the plate, and the paragraphs the plate replaces are deleted,
> not summarised beside it. A plate carrying fewer than twelve particulars is a
> decoration and becomes a table or a sentence.

**The four bands.** Build every plate on this frame, 980 wide:

| Band | Height | Contents |
|---|---|---|
| 1. The clause | 110 | the operative words quoted, plus a number row of the instrument's five key figures |
| 2. The map or chart | 250 | geography with dated pins, or an authority chart with named arrows |
| 3. The register | 165 | three columns of actors, each a name and a fact |
| 4. The ruler | 160 | a dated sequence, each date with a consequence clause |

The worked example is `polity/audit/prototypes/charter-1600-v2.svg`: the quoted
grant, the world map with the granted seas shaded between 18 degrees east and
70 degrees west, the voyage of 1601 to 1608, four dated ports, three registers
(deed, corporation, licence), and a ruler from 1600 to 1773 with the
twenty-year renewals beside it. Thirty one particulars where the text needed
about 900 words.

Apply the frame section by section. Suggested first six:

| Section | Band 1 | Band 2 | Band 3 | Band 4 |
|---|---|---|---|---|
| 1773 | the four operative sections | map of three presidencies and the six to nine month order time | Governor-General, council of four, Supreme Court | 1772 to 1781 |
| 1784 | the two boards | authority chart with arrows marked appoints, directs, removes | who lost what | 1784 to 1793 |
| 1861 | the composition clause | the chamber, nominated against official seats | the portfolio holders | 1861 to 1892 |
| 1919 | the reserved and transferred lists | the fork, money one side, responsibility the other | Governor, ministers, councillors | 1917 to 1929 |
| 1935 | section 100 | the three columns 59, 54, 36 against 97, 66, 47 | the safeguards | 1935 to 1950 |
| 1947 | the operative clauses | the nine months, week by week | the five decisions | 3 June to 15 August 1947 |

**Three tests, and the build must enforce two of them.**

1. **No empty region.** Cover any 120 by 120 patch. If nothing is lost, that
   patch is waste and the plate is redrawn.
2. **Particulars.** Count the dated or numbered facts. Twelve is the floor.
3. **Replacement.** The prose the plate replaces is deleted from the page.

**Measure every label as you place it.** The prototype's `text()` helper records
each label's bounding box and prints a collision line; a plate that prints a
collision does not ship. Three text nodes in Part 1B already overflow their
viewBox by 394, 17 and 6 points, which is the failure this catches.

**Reduce before you redraw.** Sort the 138 existing figures into four piles and
only then work:

| Pile | Test | Action |
|---|---|---|
| A | twelve or more particulars, no prose duplicate | keep, renumber, run the tests |
| B | fewer than twelve | demote into a table row or a neighbouring plate |
| C | duplicates a fact homed elsewhere | delete with a merge receipt |
| D | photograph or generated scene without a licence or reconstruction line | keep the subject, fix the record |

These clusters are confirmed duplicates and are pile C unless a receipt shows
otherwise: Allahabad 1765 (figures 9, 10, 11, 12), Cossijurah (26, 28, 30),
Simla 1906 (24, 25, 26), Jallianwala (34, 35, 36), Poona Pact (47, 48, 49, 50),
Flag Satyagraha (84, 89), 1857 general (4, 5, 85), "which category finished
when" (70 and 81 are the same plate twice), and the ladder and the line, which
appear in both halves and should be printed once and cross-referenced.

**Deliverable:** `polity/work/01/25-plate-register.csv`, one row per figure:
`plate_id, section, band_layout, particulars_count, facts_covered, prose_deleted, image_needed, licence, status`.
`prose_deleted` is the section and paragraph range the plate replaces. A plate
with an empty `prose_deleted` is pile B by definition and the builder should
refuse it.

### 5. What must be fixed in the text, not the plates

1. **The three chairmen.** The body text says the White Paper went to a Joint
   Select Committee "under the chairmanship of the Marquess of Linlithgow",
   which is right. The 1935 plate says "Lord Lothian, chairman of the Joint
   Select Committee", and the 1933 figure says "under the chairmanship of Sir
   Samuel Hoare". The Parliamentary record is clear: the Committee was appointed
   in March 1933, sat through 1934, and was chaired by Linlithgow; Hoare, as
   Secretary of State, moved the bill; Lothian chaired a separate committee on
   financial relations. Correct the two wrong statements and cite the authority.
2. **The Cossijurah caption.** It still reads "a writ against Raja Nandakumar's
   estate at Cossijurah". Nandakumar was hanged in 1775; the Cossijurah case is
   1779 and concerns the zamindar of Cossijurah, as the body text says. Correct
   the caption and the `alt` text.
3. **The stray figure.** The plate index entry for figure 83 still ends with
   "470.0". Delete it.
4. **The reading-time badges.** The index card promises 48 and 40 minutes for
   pages of 25,000 and 54,000 words. Do not cut content to fit the badge.
   Recompute from the final word count and label the long reference blocks
   separately.
5. **One date range.** Four are in circulation: 1757 to 1950 in the editor's
   brief, 1773 to 1858 on the index card, 1600 to 1853 in Part 1A's own opening,
   1858 to 1950 in Part 1B. Propose one and apply it to the card, both titles,
   the breadcrumbs, the book render and the closing page of Part 1A. Do not
   change it without approval.
6. **The single time jump.** Section 1.6 sits between 1793 and 1813 and carries a
   demand audit that runs to 1947. Move the forward-looking part to Part 1B.

### 6. Images: the full specification

The chapter may use three kinds of picture. Each has its own rule, and the
caption must say which kind the reader is looking at.

**Kind 1, the drawn map or diagram.** No licence problem, prints in one colour,
carries the facts. This is the default. Build every map from a public domain
geodata set, as the prototype does from Natural Earth 1:110m land, simplified
and projected in the build script. Where a map is warranted: the charter's seas,
the three presidencies and the sailing time, the spread of the 1857 risings, the
Central Provinces at 1861, 1903 and 1956, the princely states at 1947.

**Kind 2, the archival photograph or painting.** Only from a source whose
licence permits reuse, and only with a credit line. Preference order: public
domain works published before 1930; British official photographs before 1957;
Government of India material under the open data licence. Sources to name: the
British Library, the National Portrait Gallery, Wikimedia Commons (the file
page, not the article), the Imperial War Museum. Twelve to twenty such images
for the whole chapter is the right number. Nominate them in the plate register
and the auditor will fetch each one with its licence line.

**Kind 3, the generated image.** Permitted, with the rules below. This kind is
atmosphere, not evidence: it may show a scene, a crowd, a room, a building, an
object. It may never be the only carrier of a fact.

#### 6.1 The house visual language for generated images

Use one language across the chapter, so that a reader recognises a plate before
reading its caption.

- **Register:** period illustration, engraving or oil, not photography. A
  reader must never think he is looking at a photograph of the event.
- **Palette,** taken from the figure grammar so that pictures and plates agree:
  ink `#23211e`, paper `#fdfcf8`, amber `#96603f`, indigo `#33475b`, green
  `#3e5a4c`, crimson `#74383c`, gold `#8b7434`.
- **Composition:** a single moment, one action, a foreground figure or object,
  and a background that survives being printed at A4 in one colour. Keep the
  lower quarter calm, so a caption set beneath it does not fight the image.
- **Aspect:** 16:9 for a scene, 4:5 for a portrait, 1:1 for an object or a
  document page.
- **No lettering of any kind inside the image.** No signage, no newspaper text,
  no document text, no flag lettering. Text in a generated image is wrong at
  the stroke level and it will be read as evidence. Captions carry the words.
- **No modern objects,** no electric light, no motor vehicles, no wristwatches,
  no printed banners in a pre-printing setting, no anachronistic uniforms.
- **No likeness claim.** For a named person, ask for a period illustration in
  the manner of a nineteenth-century print, not a portrait likeness. State the
  name in the caption, not in the prompt as a likeness target.
- **No maps inside generated images.** A map is a Kind 1 drawing, always.

#### 6.2 The image record

Every image, of any kind, gets a row in `polity/work/01/26-image-register.csv`:

```
image_id, section, kind, subject, date, place, actors, must_show, must_not_show,
aspect, file, caption, alt, credit, generated, verified_against
```

`caption` must end with one of these three clauses, verbatim:

- Kind 1: `Drawn by this course from public domain geodata.`
- Kind 2: `Photograph: <archive>, <licence>.`
- Kind 3: `Reconstruction: an illustration, not a photograph; details indicative.`

An image without that clause is a defect of the same class as a dash.

#### 6.3 The generation prompt template

Write each prompt in six parts, in this order. Do not improvise the order.

```
SCENE     what the picture is of, in one sentence, with date and place
ACTORS    who is in it, by role and dress, not by likeness
MOMENT    the single action taking place, and what the viewer's eye lands on
SETTING   architecture, ground, light, weather, time of day, season
REGISTER  period engraving or oil, palette listed above, no lettering, no map
AVOID     the specific anachronisms and confusions for this subject
```

Three worked examples, ready to use:

**IMG-1775-A, the Nandakumar trial, Calcutta, 1775.**
SCENE: a courtroom in Calcutta in June 1775, the trial of a zamindar for
forgery. ACTORS: a presiding judge in full wig and black gown on a raised bench,
four judges in a row behind him, a defendant in Indian court dress standing
between two officers, clerks at a side table. MOMENT: the judge reading a paper,
the defendant's hands bound, the bench filling the upper third. SETTING: a
whitewashed hall with shuttered windows, afternoon light in shafts, punkah
above. REGISTER: engraving in sepia and indigo, palette above, no lettering on
any paper, no map. AVOID: modern spectacles, electric fixtures, printed
newspapers, any legible script on the documents.

**IMG-1855-A, the Santhal hul at Bhognadih, 30 June 1855.**
SCENE: a village assembly of Santhal families in the Rajmahal hills on the
morning the hul is declared. ACTORS: four brothers on a low platform, bows
across their shoulders, elders seated in front, a crowd of men and women behind
with bows and axes. MOMENT: the eldest raising his hand, the crowd's faces
turning towards him. SETTING: sal forest edge, mud houses, a drum, dawn mist.
REGISTER: engraving, greens and earth tones, no lettering, no map. AVOID: any
uniform, any firearm, any banner, any building of brick.

**IMG-1923-A, the Jabalpur flag satyagraha, March 1923.**
SCENE: a municipal town hall with a crowd before it, a flag being raised on a
pole at the parapet. ACTORS: two satyagrahis on the parapet in white khadi
kurtas and Gandhi caps, police below with lathis, a crowd of men and women in
the street. MOMENT: the flag at the moment it lifts, a policeman's arm raised.
SETTING: a two storey colonial municipal building, a town square, harsh midday
light. REGISTER: period illustration in ochre and indigo, no lettering, no map.
AVOID: a tricolour with any lettering, a charkha emblem too small to survive
printing, modern railings, motorcycles.

#### 6.4 The audit of the images already in the repository

The folder `image repo/01 chapter/` holds 34 generated images whose prompts are
not recorded anywhere. Before any of them enters a page:

1. Put each one in the image register with the section it belongs to.
2. Check it against section 6.1 and reject on lettering, anachronism, likeness
   claim, or a map inside the image.
3. Add the reconstruction clause to every caption that uses one.
4. Where the subject is better done as a plate or a map, drop the image.

### 7. Style rules that continue

Paragraphs of forty to ninety words, one proposition each, first sentence
stating it. Name the actor, give the number, give the date. No performance, no
second person outside instruction boxes. Hyphens only where a compound needs
one. Hindi with Devanagari in the lexicon.

### 8. Deliverables

1. The two revised chapter pages, HTML, in house style, figures renumbered,
   cross-references updated, the five surfaces dash clean, and the renderers in
   `tools/` patched so it stays clean.
2. `polity/work/01/` files: `20-fact-register.csv`, `21-merge-receipts.md`,
   `22-reconciliation.md`, `23-exclusions.md`, `25-plate-register.csv`,
   `26-image-register.csv`, and the five ledgers A to E.
3. `polity/work/01/24-change-log.md`, newest first: what moved, what was added,
   what was merged, with section numbers.
4. One run of the checks pasted into the change log: dash codepoint scan on all
   served files, tag balance, figure count, word count, collision and overflow
   report for every plate.

### 9. Acceptance tests, pass or fail

1. Zero em dash and zero en dash codepoints in every served file, including
   `figures.html` and `scenes.html`, and a check that fails on one.
2. Zero coaching or channel names in any served page.
3. Facts dropped: zero, evidenced by the reconciliation table.
4. Every row of ledgers A to E appears in the chapter, or is in the exclusions
   register with a reason.
5. Every added fact carries a source. Unverified items are marked with the
   double dagger convention rather than stated flatly.
6. Every plate passes the particulars and replacement tests, and carries no
   collision or overflow.
7. Every image has a register row and one of the three caption clauses.
8. The three chair references agree, the Cossijurah caption names the right
   person, and the stray "470.0" is gone.
9. The seven women in ledger C appear at least once each, with a date.
10. The ten Madhya Pradesh events in ledger D appear with date, place and person.

### 10. Questions to answer before you start

1. Which branch is authoritative, and does yours descend from
   `arena/edcf8c4f-mp`?
2. Which single date range does the chapter carry, and may the index card be
   changed to match it?
3. Does the chapter absorb Khilafat and Non-Cooperation in full, or point
   forward to Chapter 02?
4. May the chapter exceed 90,000 words if the movement ledger requires it?
   State the number you are working to.
5. For the 1770 famine, keep the hedge "perhaps a third" or cite a named
   estimate? Keep the hedge unless the source is in hand.
6. Do you want the auditor to fetch archive photographs for nominated subjects,
   and if so, which subjects?

## Paste to here

---

## Appendix: the re-audit that will follow

The auditor will run the ten-category rubric in `polity/audit/CHARTER.md`, then:
sample ten rows of the movement ledger against the chapter, check the seven
women and the ten Madhya Pradesh events, spot-check twenty fact-register rows
for survival, run the dash scan on all seven served surfaces, measure every
plate for collision and overflow, verify three image captions against their
register rows, and confirm the three chair references now agree.
