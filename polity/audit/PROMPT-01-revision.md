# Revision brief for the architect and implementor AI: Chapter 01

Copy everything from "Paste from here" to "Paste to here" into the other AI.
Written after the pedagogical review at `polity/audit/REVIEW-01-pedagogy.md`.

Two editorial decisions are already taken by the editor and they override my earlier review:

1. **No fact may be lost.** The chapter may grow. Reading time is allowed to increase. The
   only permitted removal is a duplicate whose every fact survives elsewhere.
2. **The other AI performs the revision.** The auditor does not edit chapter files. The
   auditor re-audits the result against the acceptance tests at the end of this brief.

---

## Paste from here

You are the architect and implementor for Chapter 01 of a UPSC GS-II and MPPSC course on
Indian polity. Your job is to revise the chapter in place. You plan the structure and you
write the final HTML yourself.

Current state, measured:

| File | Words | Figures | Tables |
|---|---|---|---|
| `polity/01-historical-background.html` (Part 1A) | 25,155 | 46 | 15 |
| `polity/01b-crown-rule.html` (Part 1B) | 54,043 | 92 | 41 |

Total 79,198 words, 138 figures, 56 tables. The chapter plan is
`polity/blueprints/01-historical-background.md`. House style is `polity/STYLE.md`.

### 0. The governing instruction

Expand coverage, merge duplicates, lose nothing. Every movement, session, resolution,
deputation, petition, strike, rising, association, and local incident that demanded a
constitutional change, or produced one, or was refused one, must appear, with its date, its
place, its named actors, what was demanded, and what was conceded or refused. A small event
gets one sentence or one table row. It does not get silence.

### 1. Invariants: stop conditions, not preferences

1. **No em dash and no en dash, anywhere**, including inside SVG `<text>`, `<title>`,
   `alt`, `aria-label` and `figcaption`. Use a full stop, a comma, a colon, parentheses, or
   the word "to" for a range. Scan the rendered codepoints, not the prose.
2. **No coaching attribution, no informal handle, no channel name.** The footer on all 32
   chapter pages currently reads "Source: StudyIQ handout for this topic, expanded with
   standard Polity references and original diagrams." Replace it on every page with a
   canonical line naming Laxmikanth with chapter and page, D.D. Basu, and the statute or
   Constituent Assembly Debates volume, in the form: `Sources: M. Laxmikanth, Indian
   Polity, 8th edition, chapter 1, pages 25 to 35; the Government of India Act 1935, as
   printed; Constituent Assembly Debates, volume VII.` Nothing informal may replace it.
3. **No invented fact.** No date, name, number, quotation or holding that you cannot point
   to in a source you actually consulted. Where a figure is contested, write the range and
   name the basis, as Part 1A already does for the 1770 famine ("perhaps a third").
4. **No silent deletion.** Governed by section 2.
5. **Do not renumber a section without publishing a mapping table** from old number to new
   number, because the recall keys, the coverage table, and Part 1B cross-reference them.

### 2. The no-loss protocol: do this before you write a line

**Step 1. Build the Fact Register.** Read both pages and extract every dated or numbered
claim into `polity/work/01/20-fact-register.csv` with these columns:
`id, part, section, quote (the exact sentence fragment), date, actor, instrument, article, source, status`.
One row per claim. Expect roughly 900 to 1,200 rows. This file is the guarantee the editor
asked for, so build it mechanically, not from memory.

**Step 2. Build the Duplicate Merge Table** at `polity/work/01/21-merge-receipts.md`.
A figure group, table, or paragraph may be removed only when you can name, for each fact it
carried, the surviving section and sentence that now carries it. Format:

```
MERGE M-01
REMOVED: Fig 9, Fig 10 (Treaty of Allahabad, scene and plate)
SURVIVES IN: s1-4, paragraph 3, sentence 2; Fig 11 (mechanism plate)
FACTS CHECKED: Clive's role, Shah Alam II, the 12 August 1765 farma, the 26 lakh to the
emperor, the 53 lakh to Awadh, the diwani and nizamat split
LOSSES: none
```

If any fact has no survivor, the merge is refused and the figure stays.

**Step 3. Reconcile after writing.** Re-run the register against the revised pages. Every id
must resolve to exactly one live location. Publish `polity/work/01/22-reconciliation.md`
with four counts: facts retained, facts added, facts relocated, facts dropped. The last
number must be zero. Any nonzero number blocks submission.

### 3. The five ledgers you must complete

These are the substance of this revision. Each is a deliverable in `polity/work/01/`, and
each row must appear somewhere in the chapter. A row that exists in the ledger but not in
the chapter is a defect.

**Ledger A. Instrument ledger.** One row per instrument, from the charter of 1600 and the
1717 farman through the diwani of 1765, the fifteen Acts, the 1947 Act, and the 1950
Constitution. Columns: crisis, actors, what the instrument changed, who paid, what article
carries it today.

**Ledger B. Movement and demand ledger.** The heart of the new work. Columns:
`date, place, actors (named), grievance, what was demanded, form of action, what was conceded, instrument or article, source`.

Rules for this ledger:

- Any Congress session that passed a resolution touching the constitution needs a row: year,
  place, president, the resolution, and what came back. Include at minimum Surat 1907,
  Madras 1908, Lucknow 1916, Calcutta 1917, Amritsar 1919, Nagpur 1920, Gaya 1922,
  Belgaum 1924, Cawnpore 1925, Madras 1927, Calcutta 1928, Lahore 1929, Karachi 1931,
  Haripura 1938, Tripuri 1939, Ramgarh 1940. Verify each date and president from a source;
  do not carry a session you cannot source.
- Any Muslim League session or resolution that changed a clause: 1906 founding, 1913
  self-government, 1916 Lucknow, 1929 Fourteen Points, 1940 Lahore Resolution, 1946
  legislator's convention. Same columns.
- Any mission, conference, or committee: Simla Conference 1945, Cripps 1942, the three Round
  Tables 1930 to 1932, the Cabinet Mission 1946, the Wavell and Mountbatten stages, the
  Joint Select Committee 1933, the Simon Commission 1927.
- Any mass movement: Swadeshi 1905, Home Rule 1916, Rowlatt satyagraha 1919, Non-Cooperation
  1920 to 1922, Civil Disobedience 1930 to 1934, Quit India 1942, the RIN mutiny 1946, the
  INA trials 1945.
- Any peasant, labour, or tribal action that produced a statute: the indigo refusal 1859,
  the Deccan riots 1875, Pabna 1873, the Santhal hul 1855, the Munda Ulgulan 1899, the
  Rampa 1922 to 1924, the Eka 1921, the Kheda and Champaran campaigns 1917 and 1918,
  Bardoli 1928, the Moplah 1921. Where a campaign did not touch a constitutional clause,
  say so in one clause and move on.
- Any association or party that carried a demand: the Indian Association 1876, the Servants
  of India Society 1905, the Justice Party 1917, the Self-Respect Movement, the Hindu
  Mahasabha, the Congress Socialist Party, the Forward Bloc, the trade union and kisan
  sabha strand. One or two sentences each is acceptable and expected.

**Ledger C. Women ledger.** Columns: name, date, place, act, demand, consequence, source.
The chapter today mentions women twice in 79,000 words and names only Subhadra Kumari
Chauhan. Names that must be considered and, where sourced, carried: Rani Lakshmibai (already
present), Begum Hazrat Mahal, Subhadra Kumari Chauhan (already present), Annie Besant,
Sarojini Naidu, Kasturba Gandhi, Kamaladevi Chattopadhyay, Amrit Kaur, Hansa Mehta, Sucheta
Kripalani, Durgabai Deshmukh. Add the women's suffrage question in the 1919 and 1935 Acts and
the women members of the Constituent Assembly, in two to four sentences each, with the
franchise clause or article they touched.

**Ledger D. Madhya Pradesh ledger.** The plan promised these and the pages do not carry them,
so they must be researched and written, each with date, place, person, demand, outcome:

- 1842 Bundela rebellion, Jawahar Singh of Chanderi and Madhukar Shah of Narwar.
- 1857 in Garha-Mandla, Shankar Shah and Raghunath Shah; Nimar, Bhima Nayak and Tatya Bhil;
  Jhansi and Tatya Tope's Central India campaign.
- 1919 dyarchy in the Central Provinces and Berar, the council and S. B. Tambe.
- 1923 Jabalpur Flag Satyagraha, Sunderlal and Nathuram Modi, and the Nagpur extension.
- 1930 jungle satyagraha, Banjari Dhal in Betul and Turia in Seoni, with the forest law that
  was resisted.
- 1931 Charan Paduka, Singhpur, Chhatarpur, 14 January 1931, and the deaths.
- 1936 Nagpur High Court by Letters Patent; 1937 ministry under N. B. Khare and then
  Ravi Shankar Shukla.
- 1939 Tripuri session at Jabalpur.
- 1942 in the Central Provinces: Mandleshwar, Ghoda Dongri in Betul, Sarafa Bazar in Indore.
- 1948 to 1956, Part A, B and C states to the state of 1 November 1956, Bhopal and Jabalpur.

**Ledger E. Considered and excluded register.** At `polity/work/01/23-exclusions.md`, list
every candidate topic you decided not to include, with one reason each. The auditor's scan
found these absent from both pages and expects each to be either written in or formally
excluded with a reason: Khilafat and the Caliphate question, Champaran, Kheda, Bardoli,
Moplah, Eka, Ramosi, Kol, Paika, Tamar, the Kisan Sabha and trade union strand, the Justice
Party, the Self-Respect Movement, the Satyashodhak strand, Arya Samaj, Aligarh, Deoband, the
Servants of India Society, the August Offer, the Pakistan Resolution, the Delhi Pact, and the
sessions of Haripura, Faizpur and Belgaum. The Khilafat question in particular sits inside
the 1919 to 1922 window this chapter already covers and its absence is conspicuous.

### 4. Duplicate clusters to merge, with receipts

Keep one scene and one mechanism plate per event, and merge the rest under section 2. These
clusters are confirmed by caption scan:

- Treaty of Allahabad: figures 9, 10, 11, 12.
- Cossijurah: figures 26, 28, 30.
- Simla Deputation: figures 24, 25, 26.
- Jallianwala Bagh: figures 34, 35, 36.
- Poona Pact: figures 47, 48, 49, 50.
- Flag Satyagraha: figures 84, 89.
- 1857 general: figures 4, 5, 85, and the existing 1857 map.
- "Which category finished when": figures 70 and 81 are the same plate twice.
- The ladder and the line appear in both halves; print them once and cross-reference.

Estimated effect: about 30 figures and 15,000 words of repeated narration come out, and
**no fact comes out**, because the ledger absorbs every particular. If the merge receipts
cannot show that, keep the figure.

### 5. Structural work to do while revising

1. **One date range.** Four are in circulation: 1757 to 1950 (the editor's brief), 1773 to
   1858 (the index card), 1600 to 1853 (Part 1A's own opening), 1858 to 1950 (Part 1B).
   Propose one range and apply it to the index card, both page titles, the breadcrumbs, the
   book render, and the closing page of Part 1A. Do not change it without the editor's
   approval. Recommended: the chapter is 1600 to 1950 in substance, and the editor's 1757 is
   the political story; ask, do not assume.
2. **Fix the one time jump.** Section 1.6 sits between the 1793 and 1813 Acts and contains a
   demand audit running to 1947. Move the forward-looking part to Part 1B; keep the
   six-pillar comparison where it is.
3. **Build the master grid.** One page, fifteen rows, five columns: instrument, crisis,
   change, who paid, 1950 article. Place it after the opening and cross-reference it from
   every part. This is the highest-value single addition.
4. **Correct the reading-time badges.** They are wrong by a factor of three to six. Do not
   cut content to fit them. Recompute from the final word count and label the long reference
   blocks separately.
5. **Add the pen drill.** Six sketches, printed as a card: the two masters of 1784; the court
   and council collision of 1773; the five-rung ladder 1861 to 1950; the graft diagram that
   already exists as figure 83; the emergency conversion to Articles 352, 356 and 360; and
   the two-ancestries sketch for Madhya Pradesh. One line of instruction each: draw all six
   from memory in six minutes, then check.

### 6. Named defects to correct

1. **Joint Select Committee chair.** Three statements conflict. The body text says the White
   Paper went "to a Joint Select Committee of both Houses of Parliament under the
   chairmanship of the Marquess of Linlithgow". The 1935 plate says "Lord Lothian, chairman
   of the Joint Select Committee". The 1933 figure says it sits "under the chairmanship of
   Sir Samuel Hoare". The standard position is Linlithgow as chairman and Hoare as Secretary
   of State who moved the bill. Correct the two wrong statements, keep the body text, and
   cite the authority. If you disagree, raise it before editing.
2. **Figure 30 caption.** It says the sheriff carried "a writ against Raja Nandakumar's
   estate at Cossijurah". Nandakumar was hanged in 1775; the Cossijurah case is 1779 and
   concerns the zamindar of Cossijurah, as the body text correctly says. Correct the caption
   and the `alt` text.
3. **Figure 83 caption** ends with a stray "470.0". Delete it.
4. **Four en dash codepoints** in the served figures: the article range for the Public
   Service Commissions in the Chapter 1 figure, and the Round Table year range. Rewrite as
   "315 to 323" and "1930 to 1932".
5. **Every page footer** as described in invariant 2. All 32 pages, not only Chapter 1.

### 7. Style rules that still apply

Paragraphs of forty to ninety words, one proposition each, the first sentence stating it.
Name the actor, give the number, give the date. No performance, no second person outside
instruction boxes. Hyphens only where a compound requires them. Hindi terms in the lexicon
with Devanagari.

### 8. Deliverables

1. The two revised chapter pages, HTML, in house style, with figures renumbered and
   cross-references updated.
2. `polity/work/01/20-fact-register.csv`, `21-merge-receipts.md`, `22-reconciliation.md`,
   `23-exclusions.md`, and the five ledgers A to E.
3. A change log at `polity/work/01/24-change-log.md`, newest first: what moved, what was
   added, what was merged, with section numbers.
4. One run of the house checks, pasted into the change log: dash codepoint scan on the
   served files, tag balance, figure count, word count.

### 9. Acceptance tests, pass or fail

- Zero em dash and zero en dash codepoints in the served pages and the book render.
- Zero coaching or channel names in any served page.
- Facts dropped: zero, evidenced by the reconciliation table.
- Every row of ledgers A to E appears in the chapter, or is in the exclusions register with
  a reason.
- Every added fact carries a source, and unverified items are marked with the existing
  double dagger convention rather than stated flatly.
- The three chair references agree.
- Every figure caption is free of stray numbers and agrees with its own `alt` text.
- Reading-time badges match the final word count.
- The seven women named in ledger C appear at least once each, with a date.

### 10. Questions to answer before you start

1. Which single date range does the chapter carry, and may the index card be changed to
   match it?
2. Does the chapter absorb the Khilafat and Non-Cooperation strand fully, or point forward
   to Chapter 02 for the Assembly period?
3. May the chapter exceed 90,000 words if the movement ledger requires it? The editor has
   said reading time may increase, so state the number you are working to.
4. For the 1770 famine, keep the hedge "perhaps a third", or cite a named estimate? Keep the
   hedge unless you have the source in hand.

## Paste to here

---

## Appendix: what the auditor will test on return

The re-audit uses the ten-category rubric at `polity/audit/CHARTER.md`, with these additions
for this chapter: the movement ledger completeness test (a sample of ten rows checked against
the chapter), the women test (seven names, seven dates), the MP test (the ten events in
ledger D), and the no-loss test (spot-check twenty fact register rows for survival).
