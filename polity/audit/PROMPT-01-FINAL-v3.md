# Completion brief for the implementor AI: Chapter 01, version 3

Supersedes version 2. Written after the editor's four instructions of 25 October
2026: more detail on movements, battles and sessions; show what was proposed in
each pillar and what was accepted; leave the MP slot out where nothing happened;
and read every book in the repository rather than a sample of it.

Copy everything between "Paste from here" and "Paste to here".

---

## Paste from here

You are the architect and implementor of Chapter 01 of a UPSC GS-II and MPPSC
course. You plan, you draw, you write the HTML, and you may generate images.

### 0. What the editor has now decided, which overrides earlier briefs

1. **No fact may be lost**, and the chapter may grow. There is no word ceiling.
2. **Detail first.** Movements, battles, sessions and associations get real
   detail, and where detail cannot fit in a table it gets its own section with
   its own pictures. A one line row is the minimum, not the target.
3. **Every pillar shows three things**: what stood before, what was proposed,
   and what was accepted. A refusal is recorded too, because a refusal shows
   what the Act would not do.
4. **The MP slot is omitted where nothing happened.** Do not print an empty slot
   to be symmetrical. If an act did nothing to the Central Provinces, there is
   no line. The MP section carries the events that are actually MP events.
5. **Read every book.** The repository holds about forty volumes in
   `polity/resource/`, including Laxmikanth in two editions, D.D. Basu in two
   printings, J.N. Pandey, S.G. Subramanian, Ghatna Chakra 2026, four Vision IAS
   parts, both OnlyIAS volumes, the Disha compendium, the Physics Wallah Udaan
   set, the mindmaps, the quick revision notes, the handwritten complete polity
   PDF, the Mains 365 set, and the judgment compendium. Sample nothing. Every
   volume is on the reading list in section 2, and a volume may be skipped only
   with a written reason in the exclusion register.

### 1. The two shapes, which are the whole of the design

**The station**, one per instrument: four bands, a nine field dossier, one
picture, one plate, one sketch.

**The event page**, one per movement, battle, session or association: this is
new, and it is where the detail the editor asked for lives.

#### 1.1 The event page, seven fields

| Field | Content | Test |
|---|---|---|
| Why | the grievance in one paragraph, with the number or the clause that caused it | names a fact, not a mood |
| How | the form of action: boycott, march, no revenue, strike, walkout, petition, boycott of a commission | names the method |
| Who | every named person with role and one clause of biography, and the organisation with its date of founding | no unnamed crowd |
| What happened | the sequence, dated, in three to six beats | a reader can retell it |
| Outcome | what was conceded, refused, or suppressed, and the instrument that followed within five years | dated, and linked to a statute |
| Cost | who was killed, jailed, fined, dismissed, or whose land or forest was taken | a number, or the record of its absence |
| What survives | the article, the institution, the memory, or nothing | an article number or the word nothing |

Every event page carries one image, one plate or one map, and one exam line.
Length: 300 to 600 words. A movement that produced a statute gets 600. A local
action gets 300 and a place in the MP section.

#### 1.2 Where each event page sits

Three registers, and every event belongs to exactly one.

1. **The act's own station**: when the event caused the act, it is told at the
   station, in a subsection of two or three paragraphs, with the plate beside it.
2. **The movement register**: a section of its own, in date order, for events
   that changed the political argument without a single statute following. Home
   Rule, Khilafat, the Khilafat alliance, the Simon boycott, the INA trials, the
   RIN mutiny, the peasant and tribal actions that were refused relief.
3. **The Madhya Pradesh register**: the state's own line, in date order.

A chapter section may be long. The editor has said so twice. 1858 will be the
longest station in the chapter: the revolt, the transfer, the Proclamation, the
army, the finance, the doctrine of lapse before it and paramountcy after, and
the MP leaders in their own subsection with their own pictures.

### 2. The reading list: every volume, and what each is for

Read in this order. Tick each one in `polity/work/01/27-shelf-read.md`, with the
chapter or page range used, so the auditor can see the shelf was read.

**Tier 1, canonical, and to be cited in the chapter.**

1. M. Laxmikanth, *Indian Polity*, 8th edition.
2. Laxmikant 8th edition, the second printing in the folder.
3. M. Laxmikanth, *Indian Polity*, the other printing in the folder.
4. D.D. Basu, *Introduction to the Constitution of India*, both printings.
5. J.N. Pandey, *Constitutional Law of India*.
6. S.G. Subramanian, *Indian Constitution and Indian Polity*.
7. Ghatna Chakra, *Purvavlokan Polity 2026*.
8. The Constituent Assembly Debates, where the corpus holds them.
9. `polity/corpus/` holds 28 extracted text files, including the Laxmikanth set
   and `00-extracted-facts.txt`. Use these for searching, and cite the book.

**Tier 2, for coverage checking, not for citation.**

10. Vision IAS, Polity Parts 1 to 4, 2021.
11. Vision IAS, *Polity and Governance 2021*.
12. Vision IAS, PT-365 Polity 2022.
13. OnlyIAS, *Sampoorna Indian Polity and Constitution*, volumes 1 and 2.
14. Disha Experts, *The Polity and Governance Compendium*.
15. Physics Wallah, *Udaan 2026 Polity* and *Udaan 500+ Indian Polity*.
16. Physics Wallah, *UPSC Mindmap Indian Polity*.
17. AKS IAS, *Indian Polity Quick Revision*.
18. IAS Network, *Indian Polity Short Notes*, English and Hindi.
19. Manuj Jindal, *Polity Notes*.
20. CivilsDaily, *Smash Mains 2026 X-Factor Notes*.
21. PMF IAS, *Prelims 2026 Magnum CA Yearly Polity and Governance*.
22. Ufaber and UPSC Pathshala, *Polity*.
23. M. Laxmikant Polity Notes by Raj Holkar.
24. The judgment compendium, *A Complete Solution to Important Judgements*.

**Tier 3, picture and revision material.**

25. `7. Polity complete Hand Written.pdf`, which is the handwriting model for the
    sketch card, and the source to check that the sketches are drawable.
26. Khan Sir, *Polity*, only as a check on what a first time reader is told.
27. `Polity Notes.docx` and `Polity short Notes.docx`.
28. `polity/resource/vision/` and `polity/resource/mains365-2025/`.

**The rule.** Tier 1 may be cited. Tier 2 may not be cited and may not be
copied in phrasing; it is read to find out what a fact is, then the fact is
traced to Tier 1 or to the statute. Anything found only in Tier 2 and not
traceable to Tier 1 is marked with the double dagger and named to the auditor.

**The shelf audit.** At the end of stage 1, publish `27-shelf-read.md` with one
row per volume: title, pages used, what it supplied, and what it could not
supply. A volume with no row has not been read, and the stage is not complete.

### 3. The pillar delta, which is now the standard plate

Every act gets one, and the shape is fixed by the 1773 prototype at
`polity/audit/prototypes/delta-1773.svg`, built by `build_delta_1773.py` beside
it. Read both before drawing. The columns are:

1. the pillar, with its number P1 to P6;
2. **what stood**, with the value struck through when it changes, in a chip;
3. **what was proposed** in the bill or on the floor, in italic, naming who
   proposed it;
4. **what was accepted**, with the new value in a chip;
5. **where the pillar moves next**, the year and the act;
6. **the refusal**, one line beneath the row;
7. the **status**: ADDED, TIGHTENED, IN FAVOUR OF INDIA, UNTOUCHED, CLOSED.

The status vocabulary is fixed and does not vary across the chapter. Where a
pillar is untouched, say so in the row and leave the chip unstrruck, because the
omission is a finding.

The six pillars are fixed:

| Tag | Pillar | The 1950 provision it becomes |
|---|---|---|
| P1 | Trade and commerce | Articles 19(1)(g) and 301 |
| P2 | Home government, who in London directs | Articles 53 and 77 |
| P3 | The executive council, and its arithmetic | Articles 74, 75 and 78 |
| P4 | The legislature, the franchise, the lists | Articles 79, 168, 246 and 326 |
| P5 | Revenue, the purse, and the audit | Articles 148, 266 and 280 |
| P6 | Judicature, codes, and legal uniformity | Articles 124, 214 and 372 |

The chapter needs two chapter wide pillar views, and both are prototyped:
`pillar-arcs.svg`, one strip per pillar from 1773 to 1950, and
`pillar-matrix.svg`, fifteen statutes by six pillars with the status and the
number in every cell. Rebuild them with the final verified cells; do not change
the grammar.

### 4. The event register, which is the new detail work

Build `polity/work/01/28-event-register.csv` with the seven fields of the event
page, for every event in the three registers. Minimum coverage, all to be
verified: the sixteen Congress sessions that touched the constitution, the six
Muslim League resolutions, the four missions and the four conferences, the eight
mass movements, the twelve peasant and tribal actions, the seven associations,
the twelve MP events, and the nine battles and shocks. That is about eighty
event pages, of which twenty will be 600 words and the rest 300.

### 5. The images

The rules of version 2 stand: three caption clauses, one per kind, a picture
never the sole carrier of a fact, no lettering inside a generated image, no
likeness of a named person, a licence line for every photograph, alt text,
width, height and lazy loading on every `<img>`. Add one rule for the event
pages: an event page with no picture of its own may not borrow the picture of
another event.

### 6. Order of work

1. Read the shelf, and publish `27-shelf-read.md`.
2. Fact register, merge receipts, reconciliation at zero.
3. Event register, all eighty pages planned with their seven fields.
4. Ledgers A to E, every row placed.
5. Stations in order, each with its pillar delta and its event subsections.
6. The movement register and the MP register.
7. The two chapter wide pillar views, the master grid, the battle summary.
8. The pen drill and the exam hall.
9. Image register, caption clauses, and the repairs.
10. Acceptance run.

### 7. Acceptance, which the auditor will repeat on the return

1. `python3 tools/nodash.py` exits 0.
2. `python3 tools/check_polity.py` is clean.
3. `python3 tools/platekit.py --test` passes.
4. Reconciliation dropped count is zero.
5. Every act has a pillar delta with all seven columns, including a refusal line
   or the explicit words "no refusal recorded".
6. No station carries an empty MP slot; the MP register carries the MP events.
7. Every event page has all seven fields, a picture or a plate or a map, and an
   exam line.
8. `27-shelf-read.md` has a row for every volume on the reading list.
9. Every Tier 2 fact is traced to Tier 1 or the statute, or is flagged.
10. The three chair statements agree, and figure 55's caption names Linlithgow.

### 8. Questions to batch at the end of stage 1

1. Is the 1773 proposal column to be drawn from the bill's text or from the
   recorded debate? Both are available for some clauses and only one for others.
2. For the 1858 station, may the revolt subsection run to 1,500 words, given that
   the editor called it the huge one?
3. Do the Tier 3 volumes (Khan Sir, the handwritten PDF) stay out of the citation
   line entirely, or may the handwriting PDF be named as the model for sketches?
4. The two Laxmikanth printings and the two Basu printings differ in places.
   Where they disagree, which governs?

## Paste to here

---

## Note for the editor

Three of these four questions are worth answering once, because they recur for
every chapter: which printing governs, how far a single station may run, and
whether a revision volume may be named for the model of a sketch. My own view:
the 8th edition Laxmikanth governs over the other printing; a station may run to
1,500 words where the editor has called it the huge one; and the handwritten
volume may be named as the model for the sketch card, because a sketch is a
technique and not a fact.
