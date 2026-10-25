# Final audit, Chapter 01

Issued under the charter of the Chief Forensic Auditor. Date of measurement,
26 October 2026. Branch `arena/edcf8c4f-mp`, head `8d2f6ac`. Scope: the two served
chapter files, `polity/01-historical-background.html` and
`polity/01b-crown-rule.html`, and nothing else.

The auditor has edited no chapter file. Every number below comes from a command
run against the files as committed, not from the research folder and not from a
reading of the plan.

---

## 1. Verdict

**68 of 100. Reject.** Below 75, the chapter returns to the research file for
structural revision, not for line patches.

The gates are all closed, which is why the verdict is issued at all. The chapter
is clean, disciplined and in places excellent; it is also incomplete in exactly
the three places the editor named, and one of those three is the device the whole
redesign was built around.

The plate that carries the verdict is `polity/audit/prototypes/scorecard-01.svg`,
drawn by `build_scorecard.py` in the same folder.

| | |
|---|---|
| Words | 79,977 (1A 25,558, 1B 54,419) |
| Figures | 139 (64 drawn plates, 51 images, 24 boards) |
| Tables | 56 |
| Gates | 3 of 3 closed |
| Rubric | 68 of 100 |
| Categories below the pass mark | 4 of 10 |
| Verdict | Reject |

---

## 2. Method

Four measurements, all repeatable.

**2.1 The three tool gates.**

```
python3 tools/nodash.py          exit 0, no dashes on the served surfaces
python3 tools/check_polity.py    exit 0, 35 pages, 574 diagrams, all clean
python3 tools/platekit.py --test exit 0, 7 checks passed
```

**2.2 Counts over the served text.** Keywords stripped of tags, then counted
across both files together, so a fact in a plate counts as present. This is the
generous method: where a count is zero, the chapter does not carry the item in
prose or in a plate.

**2.3 The paragraph census.** 533 prose paragraphs, mean 56 words, median 47.
Only 34.7 per cent fall inside the 40 to 90 word band the style note sets. Forty
are longer than 120 words.

**2.4 The caption audit.** 139 captions, 33 with a clause saying what kind of
picture they are. 106 without.

---

## 3. Gates

| Gate | Result | Evidence |
|---|---|---|
| INV-1, no em dash | closed | codepoint scan of 35 pages, 0 hits |
| INV-2, no en dash | closed | codepoint scan of 35 pages, 0 hits, including inside unspaced ranges |
| INV-3, no coaching residue | closed | no coaching name, handle or imprint in either chapter file |

No gate is breached, so the scorecard stands as issued.

---

## 4. The scorecard

| # | Category | Score | Basis |
|---|---|---|---|
| 1 | Causal problem statement | 9 | every station opens on its crisis: 1772 at 51 mentions, the famine at 26, 1857 at 54, dyarchy at 75, the Cabinet Mission at 21 |
| 2 | Pillar 1, trade and the monopoly | 7 | 1600, the diwani at 42, 1793, 1813, 1833, 1853, 1858 all worked; the 1694 and 1712 privileges absent |
| 3 | Pillar 2, London government | 9 | Court of Directors 35, Board of Control 51, Secretary of State 69, Council of India 16; the two masters stated as a mechanism |
| 4 | Pillar 3, council arithmetic | 8 | council of four 13, 1784 at 78, 1786 at 29, the casting vote at 9; the 1935 council of three at 1 |
| 5 | Pillar 4, legislature and the lists | 7 | 1861 at 101, 1892 at 70, 1909 at 98; the Provincial List absent, Article 246 at 2 |
| 6 | Pillar 5, purse and audit | 5 | Article 266 absent, Article 280 absent, the 80th Amendment absent, the Finance Commission at 3 |
| 7 | Pillar 6, judicature | 7 | the Supreme Court at 73, 1774 at 12, the Federal Court at 24; codification unnamed, Article 124 once |
| 8 | The constitutional graft | 5 | a strong lineage for the ordinance, Article 311, 352, 356, 358; Articles 105, 194 and 361 absent |
| 9 | Subaltern and regional record | 4 | six demanded movements absent outright, nine of eleven named women absent |
| 10 | Typography and source discipline | 7 | gates closed, but 106 captions carry no clause and 40 paragraphs overrun the band |
| | **Total** | **68** | **Reject** |

---

## 5. Findings

Thirteen findings, ordered by what they cost the reader. Each names the clause of
the master brief that closes it, so the implementor has one destination and not
two.

### F1. The movements the editor asked for are not in the chapter, and neither are the women

**Severity: critical.** Category 9, 4 of 10.

Counted across prose and plates, these return zero:

| Absent outright | Count |
|---|---|
| Champaran, 1917 | 0 |
| Kheda or Kaira, 1918 | 0 |
| Bardoli, 1928 | 0 |
| Moplah or Mappila, 1921 | 0 |
| Eka or Eki, 1921 | 0 |
| Chauri Chaura, 1922 | 0 |
| Dharasana, 1930 | 0 |
| Khilafat | 0 |
| Mhow | 0 |

Present only as a token: Non-Cooperation 1, Home Rule 1, Swadeshi 4, Quit India 5,
Dandi 5. Present and worked: Santhal 10, Munda 7, Ulgulan 3, jungle satyagraha 7,
Charan Paduka 8, Shankar Shah 5, Bhima Nayak 1.

The women are the same story. Sarojini Naidu, Annie Besant, Kasturba Gandhi,
Amrit Kaur, Hansa Mehta, Kamaladevi Chattopadhyay, Sucheta Kripalani, Durgabai
Deshmukh and Begum Hazrat Mahal are all at zero. Subhadra Kumari Chauhan appears
once, Rani Lakshmibai three times.

This is the editor's first and loudest instruction, and it is unmet. A chapter
that carries the statute line this well and cannot name Champaran is a statute
list with social history attached in patches.

**Closure**: master brief, parts 8, 9 and 10. About eighty event pages, each with
the seven fields, and the twelve row MP register.

### F2. The pillar plate is designed, prototyped and approved, and built into no station

**Severity: critical.** Categories 2 to 7.

The five status words occur zero times in both pages: ADDED 0, TIGHTENED 0,
UNTOUCHED 0, IN FAVOUR OF INDIA 0, CLOSED 0. So does the phrase "what stood",
which is the first column of the plate. The words "proposed" appear 10 times, in
passing.

The plate exists and it is good. `delta-1773.svg`, `pillar-arcs.svg` and
`pillar-matrix.svg` in `polity/audit/prototypes/` are drawn, measured, collision
free and signed off. Not one of them is in the chapter, and no act after 1773 has
a delta at all.

This is the finding that matters most, because the editor's rejection was about
figure detail and the answer to the rejection is sitting in an audit folder.

**Closure**: master brief, part 7, and the worked 1773 content pillar by pillar.

### F3. The graft stops at five powers

**Severity: major.** Category 8, 5 of 10.

Section 1.19A is the best writing in the chapter. It follows the ordinance from
section 48 of 1861 to Articles 123 and 213 and shortens the clock from six months
to six weeks, and it does the same for Article 311, Article 352, Article 356 and
Article 358. Then it stops.

The charter names six provisions that must be shown: Article 105 against the 1919
privileges, Article 194, Article 361, Article 143, Article 246, and the emergency
group. Article 105 is at zero. Article 194 is at zero. Article 361 is at zero.
Article 143 appears 3 times and Article 246 twice, neither as a graft.

**Closure**: a graft table in 1.19, one row per power, in the same five column
shape as the ordinance: the colonial section, the year, the article, what changed
in 1950, and how it is used now.

### F4. The fiscal chain stops where the federation begins

**Severity: major.** Category 6, 5 of 10.

Article 148 appears 4 times, Article 266 zero, Article 280 zero, the 80th
Amendment zero, the Fifteenth Finance Commission zero, the Finance Commission 3.
The chapter follows the purse from the diwani to the 1858 transfer and then loses
it, which is where the MPPSC paper asks the question.

**Closure**: master brief part 6, field 7, plus the P22 plate on revenue from the
diwani to Article 266.

### F5. The three lists are named and not taught

**Severity: major.** Category 5, 7 of 10.

Federal List 1, Provincial List 0, Concurrent List 4, Article 246 twice, Article
245 once, against 21 for bicameralism. The 1935 station explains provincial
autonomy well and then does not show the lists as the federal machine they were,
which is the one thing a GS-II candidate is examined on.

**Closure**: plates P12 and P13, the three lists and the graft between them.

### F6. The Act of 1786 has no station

**Severity: major.** Category 4.

Fourteen of the fifteen statutes carry a section. 1786 does not: it is mentioned
29 times, always inside the 1784 or the 1793 station, and never given its own
trigger, mechanism, outcome and trap. The charter requires it because the
override of 1786 is the direct ancestor of Article 356, and because Cornwallis
refusing the post without powers is the cleanest example in the period of a
servant bargaining with Parliament.

**Closure**: master brief part 6, the 1786 row of the station table, plate shared
with P3.

### F7. Two required trade privileges are absent

**Severity: major.** Category 2.

1694 and 1712 return zero. The charter names them because the 1694 Act created
the parallel or interlopers' trade and the 1712 Act fixed the Company's status
after the union with Scotland, and without them the 1773 monopoly reads as
something that always existed rather than something that was granted, lost and
regranted.

**Closure**: master brief part 6, the 1773 station, first column.

### F8. One hundred and six captions do not say what the picture is

**Severity: major.** Category 10.

33 of 139 captions carry a clause of the three. That is the defect that lets a
reconstruction pass as evidence, which is the one thing the editor may not
concede.

**Closure**: master brief part 13, the three clauses verbatim, and the list of the
eighteen image figures that need one.

### F9. One caption is false and two badges are wrong

**Severity: minor.** Category 10.

Figure 55 says the Joint Select Committee sat "under the chairmanship of Sir
Samuel Hoare". Hoare moved the appointing motion as Secretary of State;
Linlithgow chaired, from April 1933 to November 1934, and the body text of the
same page now says so. The caption contradicts its own section.

The index says 48 minutes for 25,558 words and 40 minutes for 54,419. At 200
words a minute those are 128 and 272 minutes.

**Closure**: two edits, no research.

### F10. The paragraph band is not held

**Severity: minor.** Category 10.

533 paragraphs, median 47 words, mean 56. Only 34.7 per cent fall in the 40 to 90
word band; 40 exceed 120 words, the longest at 201. Most of the short ones are
table cells and plate labels, so the true prose distribution is worse than the
figure suggests. The style note is not being enforced anywhere, which is why it
drifts.

**Closure**: a paragraph counter in `check_polity.py`, band 40 to 90, warning
above 120.

### F11. Four boards and the INA bench carry prose inside a rectangle

**Severity: minor.** Category 10.

The pile sort found them; they have not been converted. A rectangle full of prose
is a paragraph that believes it is a diagram.

**Closure**: convert to a platekit plate or demote to a table, moving the prose
into the section rather than summarising it.

### F12. Section 1.27 does not exist

**Severity: minor.** Numbering.

The chapter runs 1.26 then 1.28. Either a section was dropped without a mapping
or a number was skipped. Under the brief's no-silent-loss rule, a gap in the
numbering is a receipt that was never filed.

**Closure**: state which, in one line, in the merge receipts.

### F13. The MP record is real and narrow

**Severity: minor, and not a fault of the chapter so much as of its scope.**

Section 1.23 runs 3,696 words: Jabalpur 18 mentions, Nagpur 24, Bhopal 10,
Gwalior 9, Indore 7, Sagar 3, Nimar 3, Betul 3, Mandla 2, Hoshangabad 1. Mhow is
at zero, Chhindwara at zero, and the register the editor asked for, twelve dated
rows each with a demand and an outcome, is not in the chapter in that form.

**Closure**: master brief part 10.

---

## 6. What must not be touched

The rewrite will be tempted to start again. It should not. These are the parts
that score 9 and they took the longest to build.

1. **The causal spine.** Every station opens on the crisis that produced it, with
   a date, an actor and a consequence. That is the hardest thing in the chapter
   and it is done.
2. **The two masters.** The 1784 double government is explained as a mechanism,
   not as a name, and it is the model for how the other five pillars should be
   taught.
3. **The lineage method.** Section 1.19A, one power followed through five texts
   from 1861 to 2026, is the exact form the graft should be extended in, not
   replaced with.
4. **The apparatus.** The lexicon at 604 words, recall at 732, the exam hall at
   3,304, and the coverage table at 1.30 already exist. They need extension, not
   construction.
5. **The hygiene.** Zero dash codepoints across 35 pages and 574 diagrams, three
   gates green, no coaching residue. Do not lose this while adding 30,000 words.

---

## 7. Conditions for re-audit

The chapter comes back for a full re-score when, and only when, these twelve hold.

1. The six absent movements carry event pages: Champaran, Kheda, Bardoli, Moplah,
   Eka, and Chauri Chaura, and Khilafat with Non-Cooperation as one page.
2. The eleven named women appear with a date and the clause or event each touches.
3. Every one of the fifteen statutes carries a pillar delta with seven columns, or
   the print of "no refusal recorded".
4. The pillar delta plate is in the chapter, not only in the prototypes folder.
5. The graft covers Articles 105, 194, 361, 143 and 246.
6. Article 266, Article 280 and the 80th Amendment appear in the fiscal chain.
7. The three lists are shown as a plate, with the 1950 lists beside them.
8. The Act of 1786 has a station with its four questions.
9. 1694 and 1712 appear in the 1773 station.
10. All 139 captions carry one of the three clauses.
11. Figure 55 names Linlithgow; the two badges are recomputed.
12. The MP register carries its twelve dated rows with demand and outcome.

The three gates are re-run from a clean checkout at that point, not from a working
tree, and the paragraph counter of F10 is added before then.

---

## 8. Auditor's note

The plan is not the problem. Nineteen parts, fifteen stations, twenty four
plates, ten sketches, six stage gates and sixteen acceptance tests are written and
signed; the 1773 plate that the editor asked for is drawn and approved. What has
not happened is the chapter.

A reader who opens the chapter today gets a careful, clean, well caused account of
the statutes, with good tables, a fine lineage section and a strong apparatus, and
almost no account of the people who made the statutes necessary. That is a
Reject, and it is a Reject with a destination: the master brief is the
specification, the prototypes are the form, and the shelf is read. The next
artifact from this branch should be stage 1 and stage 2 of the brief, not another
plan.
