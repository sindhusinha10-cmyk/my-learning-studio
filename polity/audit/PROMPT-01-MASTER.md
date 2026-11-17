# Chapter 01 · the master brief for the implementor AI

One document, complete. It replaces every earlier brief (`PROMPT-01-revision.md`,
`PROMPT-01-revision-v2.md`, `PROMPT-01-FINAL.md`, `PROMPT-01-FINAL-v3.md`) and the
separate plate plan. Nothing outside it is required reading, except the four
working papers on the branch named in part 2, and the shelf described in part 4.

Copy everything between "Paste from here" and "Paste to here" into the other AI,
in one message.

Written for the branch `arena/edcf8c4f-mp`. Prepared by the auditor on
25 October 2026.

---

## Paste from here

You are the architect and implementor of Chapter 01 of a UPSC GS-II and MPPSC
course on Indian polity. You plan the structure, you draw the figures, you write
the HTML, and you may generate images. This brief is the contract. The auditor
will mark the chapter against it, clause by clause, and will not accept a stage
that fails an acceptance test in part 16.

### Part 0 · The state of the work, measured

| Measure | Old 1A | Old 1B | Total |
|---|---|---|---|
| Words | 25,558 | 54,419 | 79,977 |
| Figures | 47 | 92 | 139 |
| Drawn plates and boards | 30 | 58 | 88 |
| Images | 17 | 34 | 51 |
| Tables | 15 | 41 | 56 |
| Dash codepoints on the seven served surfaces | 0 | 0 | 0 |

The measurement is taken on the old two part cut. The editor's decision of
26 October 2026 recuts the chapter into three parts at 1757 and 1857, so the
figures above are a baseline and not a plan. See part 6.0.

Closed and not to be reopened: the dash guard in both builders and the pre-commit
hook, the canonical sources line on all 32 pages, the renderer bug that printed a
canvas height as a caption, the Linlithgow correction in the body text, and the
six decisions in `polity/work/01/18-DECISIONS.md`.

Open, and this brief closes it:

1. no fact register, no merge receipts, no reconciliation;
2. the movements, battles, sessions and associations are thin or missing;
3. the six pillars appear as a word in a table and never as a picture;
4. no act shows what was proposed and what was refused;
5. 106 of 139 captions carry no clause saying what kind of picture they are;
6. nine duplicate clusters of figures, unmerged;
7. no sketch card, no pen drill;
8. three live defects, listed in part 20.2.

### Part 1 · The editor's decisions, which override everything else

1. **No fact may be lost.** The chapter may grow. There is no word ceiling. A
   sentence is cut only for padding, never for length.
2. **Detail first.** Movements, battles, sessions and associations get real
   detail. Where the detail cannot fit a table it gets its own section with its
   own pictures. A one line row is the floor, not the target.
3. **Every pillar shows three things**: what stood before, what was proposed,
   and what was accepted. A refusal is recorded too, because a refusal shows what
   the Act would not do.
4. **No empty Madhya Pradesh slot.** If an act did nothing to the Central
   Provinces, there is no line. The province appears where something happened to
   it or where it did something, and in its own register.
5. **Read every volume on the shelf**, and prove it, as part 4 requires.
6. **The auditor does not edit chapter files, and you do not edit
   `polity/audit/`.** That folder is the auditor's.

### Part 2 · Branch, working papers, and delivery

Cut your branch from `arena/edcf8c4f-mp`, not from an older branch. Older
branches do not carry the working papers, and two branches editing the same two
chapter files will collide.

Four working papers live on that branch and are to be read before you write:

| File | What it gives you |
|---|---|
| `polity/audit/plan-01.html` | the rendered plan: the station shape, the fifteen dossiers, the battle summary, the MP space, the plates and sketches. Open it in a browser |
| `polity/audit/prototypes/delta-1773.svg` and `build_delta_1773.py` | the pillar delta plate, built, measured, with its build script |
| `polity/audit/prototypes/pillar-arcs.svg` and `pillar-matrix.svg`, with `build_pillar_views.py` | the two chapter wide pillar views and their builder |
| `polity/audit/PROMPT-01-FINAL-v3.md` | the decision record and the shelf tiers, if you want the long form |

Do not copy those files into the chapter. Copy the geometry and the grammar, and
rebuild the data from the statutes.

Commit per stage, with the stage number in the message. Push each stage. The
auditor re-runs the tests on every push and reports only what fails.

### Part 3 · Invariants, which stop the work if broken

1. **No em dash and no en dash anywhere**, in prose, tables, captions, `alt`
   text, `aria-label`, or inside SVG text. `tools/nodash.py` enforces it in both
   builders and in the pre-commit hook. Repair the sentence, never substitute a
   comma mechanically, because a mechanical swap hides the sentence that needed
   rewriting.
2. **No coaching name, handle, channel or imprint** in any chapter, caption,
   citation line, image prompt or diagram label. The file names on the shelf
   carry commercial imprints; those names belong in a repository manifest and
   nowhere in the book.
3. **Internet verification is permitted, citation is not.** The statutes as
   printed, the Gazette, the Hansard record and the archive pages may be checked
   online, and the URL and the date of retrieval go in the register row. No
   coaching site, blog, video or aggregator may be cited, and no fact is printed
   on the strength of one source of that kind. Where two books disagree, the
   conflict goes to the editor with both readings, not into the text.
4. **Canonical sources only**: the statutes as printed, the Constituent Assembly
   Debates, the Constitution of India, and the standard references named in part
   4. A fact you cannot trace is not printed. Where a number is contested, state
   it once and name the basis in the same sentence, and never write a sentence
   about how hard it is to count.
5. **No silent loss.** Part 5 governs.
6. **No renumbering of a section** without a mapping table from old number to
   new, because the recall keys and the cross references depend on the numbers.
   The split into three parts is the largest renumbering the chapter will ever
   take, and it is done once, under `polity/audit/STRUCTURE-01.md`.

### Part 4 · The shelf: read every volume, and prove it

`polity/resource/` holds 38 entries, about 40 volumes, 881 MB. Sample nothing.

**Tier 1, citable.** M. Laxmikanth, *Indian Polity*, 8th edition. Two further
printings of Laxmikanth in the same folder, which differ in places and are read
for the differences. D.D. Basu, *Introduction to the Constitution of India*, both
printings. J.N. Pandey. S.G. Subramanian. Ghatna Chakra, *Purvavlokan Polity
2026*. The Constituent Assembly Debates where the corpus holds them. The
extracted text in `polity/corpus/`, 28 files, is for searching, and citations go
to the book.

**Tier 2, read and never cited.** The commercial revision compendia in the
folder: the four part Polity set of 2021, the two volume comprehensive set, the
compendium for prelims and state PSC, the three foundation course volumes, the mindmap, the
quick revision notes, the two short note sets in English and Hindi, the personal
notes, the mains notes, the current affairs annual, the judgments digest, and the
miscellaneous volumes. Read them to find out what a fact is. Then trace the fact
to Tier 1 or to the statute. Anything that exists only here is marked with the
double dagger and named to the auditor in the report; it is not printed as fact.

**Tier 3, technique.** The handwritten complete Polity volume, which the editor
has assigned to the mains answer section and not to the sketch cards, and the two
`.docx` note sets, and the vision and mains folders. Its role is the shape of a
written answer: how many points, in what order, with what diagram in the margin.
The sketches come from the forty five second drill in part 12 and from nowhere
else. No other Tier 3 material enters the book.

**The shelf manifest.** Publish `polity/work/01/27-shelf-read.md`, one row per
volume: file name, pages or sections used, what it supplied, what it could not
supply, and the tier. A volume with no row counts as unread and the stage is not
complete. Give the total count of volumes read at the foot of the file.

**Where the printings disagree**, the 8th edition Laxmikanth governs over the
other printings, and the later Basu printing governs over the earlier.

### Part 5 · The no-loss protocol, before any new prose

**Step 1. The fact register.** Extract every dated or numbered claim from both
pages into `polity/work/01/20-fact-register.csv`:
`id, part, section, quote, date, actor, instrument, article, source, status`.
Expect 900 to 1,200 rows. Build it with a script over the HTML, not from memory.

**Step 2. Merge receipts.** At `polity/work/01/21-merge-receipts.md`, a figure,
table or paragraph leaves only when every fact it carried is named against the
surviving section and sentence:

```
MERGE M-09
REMOVED: 1A figures 27 and 30 (Cossijurah, scene and board)
SURVIVES IN: s1-3 paragraph 4; plate P4 (court against council)
FACTS CHECKED: the writ of 1779, the zamindar of Cossijurah, Hastings deploying
  sepoys, the 1781 Act exempting revenue, the immunity that follows
LOSSES: none
```

One fact without a survivor and the merge is refused.

**Step 3. Reconciliation.** After the rewrite, re-run the register and publish
`polity/work/01/22-reconciliation.md` with four counts: retained, added,
relocated, dropped. Dropped must be zero.

### Part 6 · The station, which is the unit for every instrument

One station per instrument, from the charter of 1600 through the fifteen
statutes to the 1947 Act and the 1950 Constitution. Seven elements, in this
order.

**6.0 The three parts, decided 26 October 2026.** The chapter is one story in
three movements, not two halves. The cut falls at the two events that change what
the Company is.

| Part | Range | The question it answers | Opens on | Closes on |
|---|---|---|---|---|
| 1 | 1600 to 1757 | how a trading licence became a territorial power | the charter of 1600 | Plassey, June 1757 |
| 2 | 1757 to 1857 | how a power became a government, and what broke it | the diwani and the drain | the revolt, and the transfer it forced |
| 3 | 1857 to 1947 | how a government became a constitution | the Queen's Proclamation | the transfer of power, with the graft as its closing bridge to 1950 |

Three consequences, and they are requirements:

1. **Plassey closes part 1.** Part 1 ends on the victory of June 1757, which hands
   the Company a province's revenue and no legal right to it. Part 2 opens on that
   gap: the diwani of 1765, the drain, and the first statute that tried to govern
   a merchant holding a revenue. The consequence belongs to part 2, the victory to
   part 1, and no sentence may be left straddling the two.
2. **Part 2 is the statute run**, 1773 to 1853, and it is where the pillar deltas
   do most of their work.
3. **The graft stays in part 3** as its last two sections, so the chapter ends at
   Articles 372 and 395 and hands the Assembly to chapter 02.

The word, figure and plate budget is set per part in part 6.6, and the migration
rules for the three files are in `polity/audit/STRUCTURE-01.md`. No prose is
rewritten during the split.

**6.1 The four questions**, forty to ninety words each. **Trigger** the crisis.
**Mechanism** the clause. **Outcome** what changed at once. **Exam trap** written
as a wrong statement followed by the correction, because that is how it is
examined.

**6.2 The nine field dossier table.** The same nine fields, always this order:

| Field | Content | Test |
|---|---|---|
| Year and Act | year, short title, citation | one line |
| Sitting | the body that passed it and the date of assent. For a movement, the session, place, president | a date, never a period |
| Battle or movement that caused it | named, with its date | not "pressure" |
| Key character, role | every named person with office, and one clause of biography | a role, not just a name |
| What happened | the clause in plain words, with the numbers | a reader can redraw it |
| Immediate impact | what broke, or who lost, within five years | dated |
| 1950 consequence | the article that carries it, or the word refused | an article number |
| Madhya Pradesh | one line, only if something happened, pointing at a row in the MP register | never empty and never blank |
| Exam line | the trap in one sentence | tested by a paper |

**6.3 The pillar delta**, part 7.

**6.4 The picture.** One scene inside the table, in its own cell, and one plate
beside the table. The scene shows the room, the plate shows the machine. Never
two scenes for one event.

**6.5 The movement sheets**, for the movements that produced this act, in the form
of part 8.2: a table first, one plate, and prose only where the table cannot carry
the fact. Not a prose page.

**6.6 The drill.** Two recall lines and one sketch with the marks it earns.

**6.7 The MP line**, absent where nothing happened.

Length: 550 to 900 words of prose per station, plus the tables and plates, except
where part 9 says otherwise. There is no ceiling on the chapter, only a ban on
repetition: a fact is told once, at its station, and referred to afterwards by a
cross reference and a number, never retold. A paragraph that repeats a table is
deleted and the table kept.

**6.6 The budget, per part.** These are floors, not ceilings, and they exist so
that no part is starved.

| Part | Stations | Movement sheets | Plates | Images | Draft words |
|---|---|---|---|---|---|
| 1 | 1600 as a survey, then 2 stations | 6 | 6 | 6 | 9,000 |
| 2 | 8 stations | 14 | 10 | 12 | 24,000 |
| 3 | 6 stations, plus the graft | 30 | 12 | 20 | 40,000 |

**The fifteen stations**, with the plate, the trap and the MP line each owns.
Every date is verified against the source before printing; where an assent date
cannot be confirmed, print the session and the year only.

| Act | Assent | Cause | Key characters and offices | Plate | MP line | Trap |
|---|---|---|---|---|---|---|
| 1773 Regulating | 10 June 1773 | Buxar 1764, famine 1770, loan 1772 | North, PM; Hastings, first Governor-General; Impey, first Chief Justice | P3 | none | a Governor-General of Bengal, not of India, and no Crown power of appointment |
| 1781 Amending, Act of Settlement | 1781 | Nandakumar 1775, Cossijurah 1779 | Hastings; Impey; Nandakumar, the zamindar hanged | P4 | none | revenue and official acts exempted from the Court, which is what Article 300 and Article 361 later answer |
| 1784 Pitt's India | August 1784 | Fox's India Bill defeated, December 1783 | Pitt, PM; Dundas, the Board's first effective president; Fox | P5 | none | double government means two boards in London, not two governments in India |
| 1786 Act | 1786 | Cornwallis refused the post without powers | Cornwallis; Dundas | with P3 | none | the override of 1786 is personal and temporary; Article 356 is statutory |
| 1793 Charter | renewal | the twenty year cycle, and the Mysore war | Cornwallis; Dundas; the Directors | P6 | none | 1793 renewed the monopoly; trade ends in 1813 and 1833 |
| 1813 Charter | renewal | the Continental System, Vellore 1806, the missionary petition | Lord Minto, Governor-General | P6 | none | the monopoly ended except tea and China, and one lakh was for education |
| 1833 Charter, Saint Helena Act | 1833, after the Reform Act of 1832 | four competing jurisdictions | Macaulay, first Law Member; Bentinck | P6, P7 | the province does not exist yet; the gap is worth one clause | one Governor-General of India and one law-maker, and a promise in section 87 not delivered |
| 1853 Charter | the last renewal | the service, and the open door | Macaulay, the committee; Dalhousie | P7 | none | legislation separated from the executive, and competition opened; the first examination is 1855 |
| 1858 Government of India | 2 August 1858 | the revolt of 1857 | Palmerston then Derby; Canning, first Viceroy; Victoria, the Proclamation | P19, P6 | a full subsection: Shankar Shah and Raghunath Shah, Bhima Nayak, Tatya Tope | the Act transferred government; the promises of the Proclamation are not clauses of it |
| 1861 Indian Councils | 1861 | the aftermath of the revolt, and the portfolio experiment | Canning; the Law Member in cabinet | P8 | the Central Provinces created at Nagpur | legislative power returns to Bombay and Madras; the direction reverses for the first time |
| 1892 Indian Councils | 1892 | the Congress of 1885, and the British committee of 1889 | Bonnerjee, first Congress president; Lord Cross | P8 | the provincial council enlarged on the same principle | representation in practice, never in the text; the word election does not appear |
| 1909 Indian Councils | 1909 | Bengal partitioned 1905, Swadeshi, the Simla deputation 1906 | Minto; Morley; Aga Khan; S. P. Sinha | P8, P18 | a non-official Indian member for the province | separate electorates are the answer of 1909; Article 325 is the refusal of 1950 |
| 1919 Government of India | 23 December 1919 | the war, Lucknow 1916, Home Rule, Rowlatt, Jallianwala | Montagu; Chelmsford; Besant and Tilak; Dyer | P9, P10 | Tambe's ministry and the council at Nagpur | dyarchy failed because the money sat on the reserved side |
| 1935 Government of India | 2 August 1935, after the Joint Select Committee of 1933 and 1934 | three Round Tables, the Award and the Pact | Linlithgow, chairman of the Joint Select Committee; Hoare, Secretary of State; Ambedkar and Gandhi | P11, P12, P13 | dyarchy ends; autonomy; the ministry of 1937 | the federation never formed, but the lists and provincial autonomy did |
| 1947 Indian Independence | 18 July 1947 | Quit India, the INA trials, the RIN mutiny, the Cabinet Mission | Mountbatten; Attlee; Nehru; Patel; Jinnah | P14 | the Part A, B and C scheme, one clause | two dominions, and an Assembly already sovereign; the Constitution is not a schedule to the Act |

**The four bridges**, each a short station with one plate: 1765 to 1773, why a
trading company's accounts became a statute (P2); 1773 to 1781, which of the two
sovereigns in Calcutta was real (P4); 1853 to 1858, why a revolt produced a
transfer and not a reform (P19); 1935 to 1950, what was kept, struck out and
added (P13).

### Part 7 · The pillar delta, which every act carries

The six pillars are fixed. Never rename them, never add a seventh.

| Tag | Pillar | The 1950 provision it becomes |
|---|---|---|
| P1 | Trade and commerce, the monopoly and the open door | Articles 19(1)(g) and 301 |
| P2 | Home government, who in London directs | Articles 53 and 77 |
| P3 | The executive council and its arithmetic | Articles 74, 75 and 78 |
| P4 | The legislature, the franchise, and the lists | Articles 79, 168, 246 and 326 |
| P5 | Revenue, the purse, and the audit | Articles 148, 266 and 280 |
| P6 | Judicature, the codes, and legal uniformity | Articles 124, 214 and 372 |

**Columns of the plate**: the pillar; what stood, with the value in a chip and
struck through when it changes; what was proposed in the bill or on the floor, in
italic, naming who proposed it; what was accepted, with the new value in a chip;
where the pillar moves next, the year and the act; the refusal, one line beneath
the row; and the status.

**The five statuses**, used for all fifteen acts, no synonyms:

| Status | Meaning |
|---|---|
| ADDED | the pillar had no value, or did not exist, and now has one |
| TIGHTENED | the value moved against the Company or against the executive |
| IN FAVOUR OF INDIA | the value moved towards the Indian side |
| UNTOUCHED | the act left the pillar exactly as it found it, and the omission is the finding |
| CLOSED | the pillar ceased to exist as an instrument |

Where a pillar is untouched, the chip is not struck, the row says so, and the
status word carries it. A refusal that is not recorded in the record is printed
as "no refusal recorded", never invented.

**The worked example, to copy.** `delta-1773.svg` is the standard. Its content,
which is also the content of the 1773 station:

- **P1**: private trade allowed, struck; proposed, the servants asked to keep it
  and a minority asked for the monopoly itself to end; accepted, servants barred
  from private trade, gifts and agency, the monopoly and the China trade kept;
  status TIGHTENED; refused, the end of the monopoly; next 1813 and 1833.
- **P2**: no reports to Parliament, struck; proposed, the Crown to appoint the
  Governor-General and the Company to surrender its correspondence; accepted,
  annual reports to the Treasury and the Secretary of State; status ADDED;
  refused, a Crown veto on treaties and war; next 1784 and 1858.
- **P3**: no council, struck; proposed by Hastings, sole authority, and by the
  House, a council to bound him with the members named in the Act; accepted, four
  councillors, majority decision, a casting vote and not a veto; status ADDED;
  refused, sole authority and any veto over the majority; next 1786, 1833.
- **P4**: no electorate; proposed, Parliament to legislate for India directly;
  accepted, the presidencies subordinated to Bengal in war and treaty, the room
  and the vote untouched; status UNTOUCHED; refused, direct legislation; next
  1853, 1861.
- **P5**: no dividend cap, struck; proposed, a loan on terms, a dividend cap and
  a fixed annual payment; accepted, 1.4 million pounds at 4 per cent, a cap of 6
  per cent, 400,000 pounds a year; status TIGHTENED; refused, a parliamentary
  audit, which arrives in 1858; next 1793, 1858.
- **P6**: no royal judges, struck; proposed, a Supreme Court with jurisdiction
  over every inhabitant; accepted, one Chief Justice and three judges from 1774,
  appeal to the Privy Council above 1,000 pagodas; status ADDED; refused,
  jurisdiction over revenue, which 1779 settles the other way; next 1781, 1861,
  1937.

Beneath the six rows, two bands: **TAKEN AWAY OUTRIGHT**, which for 1773 is the
right of Bombay and Madras to make war or treaty alone; and **ADDED, AND NOBODY
ASKED FOR IT**, which is the tea clause that reaches Boston.

**Two chapter wide views**, both prototyped: `pillar-arcs.svg`, one strip per
pillar from 1773 to 1950 with a dot for every act that moves it, and
`pillar-matrix.svg`, fifteen statutes by six pillars with the status and the
number in every cell. Rebuild both with verified cells and do not change the
grammar. The matrix doubles as the master grid for revision.

### Part 8 · The event page, for movements, battles, sessions and associations

Seven fields. This is where the editor's demand for detail is met.

| Field | Content | Test |
|---|---|---|
| Why | the grievance in one paragraph, with the number or the clause that caused it | names a fact |
| How | the form of action: boycott, march, no revenue, walkout, strike, petition, boycott of a commission | names the method |
| Who | every named person with role and one clause of biography, and the organisation with its founding date | no unnamed crowd |
| What happened | the sequence in three to six dated beats | a reader can retell it |
| Outcome | conceded, refused or suppressed, and the instrument within five years | linked to a statute |
| Cost | who was killed, jailed, fined, dismissed, or lost land or forest | a number, or the record of its absence |
| What survives | the article, the institution, the memory, or nothing | an article number or the word nothing |

Each event page carries one image or one plate or one map, and one exam line.

**8.2 The form is a sheet, not an essay.** The editor's correction of 26 October
2026 is that a full prose page per movement is too much, and that the detail
should be carried in a shape a candidate can revise from. So an event is published
as a sheet:

| Element | Rule |
|---|---|
| the seven field table | the spine. Every field filled, no field empty, no field a paragraph |
| the dated beats | three to six, each one line, in the table and not in prose |
| one plate or one map or one image | whatever shows the thing that words cannot: the route, the room, the spread of the risings |
| the prose | capped at 250 words, and only for what a table cannot carry: the grievance in the words of the record, the reason the method worked, the argument that still divides historians |
| the exam line | one sentence, and one previous year item where the paper has asked it |

Two exceptions, and only two. The 1858 station runs to 1,500 words because it is
the hinge of the book. And a movement that produced a statute may run to 400
words of prose where the causal chain from the street to the clause cannot be
tabulated.

A sheet with a full table and no prose beats a page of prose with no table. If a
choice has to be made, the table wins.

**Three registers, and every event belongs to exactly one.**

1. **The station**: the event that caused the act is told at the station.
2. **The movement register**, in date order, for events that changed the argument
   without producing a statute.
3. **The Madhya Pradesh register**, in date order, for the state's own line.

**Minimum coverage**, all verified before printing. The event register at
`polity/work/01/28-event-register.csv` carries these with the seven fields.

- **Congress sessions that touched the constitution**, with year, place,
  president and resolution: 1885 Bombay, 1907 Surat, 1908 Madras, 1916 Lucknow,
  1917 Calcutta, 1919 Amritsar, 1920 Nagpur, 1922 Gaya, 1924 Belgaum, 1925
  Cawnpore, 1927 Madras, 1928 Calcutta, 1929 Lahore, 1931 Karachi, 1938
  Haripura, 1939 Tripuri, 1940 Ramgarh.
- **Muslim League**: 1906 founding, 1913 self-government, 1916 Lucknow, 1929
  Fourteen Points, 1940 Lahore, 1946 legislators' convention.
- **Missions and conferences**: the three Round Tables 1930 to 1932, the Joint
  Select Committee 1933, Simon 1927, Cripps 1942, Simla 1945, the Cabinet Mission
  1946, the Wavell and Mountbatten stages.
- **Mass movements**: Swadeshi 1905, Home Rule 1916, Rowlatt 1919, Khilafat 1919
  to 1924, Non-Cooperation 1920 to 1922 including Chauri Chaura, Civil
  Disobedience 1930 to 1934 including Dharasana, Quit India 1942, the INA trials
  1945, the RIN mutiny 1946.
- **Peasant, labour and tribal action**, each with the statute it produced or the
  refusal it met: indigo 1859, Pabna 1873, the Deccan riots 1875, the Santhal hul
  1855, the Munda Ulgulan 1899, Eka 1921, Moplah 1921, Rampa 1922 to 1924,
  Champaran 1917, Kheda 1918, Bardoli 1928, and the kisan and trade union strand.
- **Associations and parties**, one to three sentences each: the Indian
  Association 1876, the Servants of India Society 1905, the Justice Party 1917,
  the Self-Respect Movement, the Hindu Mahasabha, the Congress Socialist Party,
  the Forward Bloc, the princes' chamber.
- **Women**, each with a date and the clause she touched: Rani Lakshmibai, Begum
  Hazrat Mahal, Subhadra Kumari Chauhan, Annie Besant, Sarojini Naidu, Kasturba
  Gandhi, Kamaladevi Chattopadhyay, Amrit Kaur, Hansa Mehta, Sucheta Kripalani,
  Durgabai Deshmukh. A name that cannot be sourced is left out and the omission
  is recorded in the exclusion register.

Roughly eighty sheets in part 8.2 form: about sixty as tables with a plate and
under 250 words of prose, twenty with the longer prose allowance because a
statute followed them.

### Part 9 · 1858, which is the huge station

The editor has called this the big one. It may run to 1,500 words, and it has one
subsection per element:

1. the revolt, May 1857 onward, place by place, with the leaders and their
   offices, and the Central India column: Jhansi, Gwalior, Kanpur, Lucknow,
   Sagar, Mandla, Nimar;
2. the Central Provinces subsection: Shankar Shah and Raghunath Shah, executed
   18 September 1857 at Malgodam Chowk; Bhima Nayak and Tatya Bhil in Nimar;
   Tatya Tope's campaign; with their own pictures;
3. the transfer: the Company dissolved, the Secretary of State with a council of
   fifteen, the Viceroy;
4. the Proclamation of 1 November 1858, and the difference between a promise in
   a proclamation and a clause in a statute;
5. the army, the finance and the Home Charges after 1858;
6. doctrine of lapse before 1858 and paramountcy after, in one comparison;
7. what 1858 did not change, which is most of the machinery.

### Part 10 · Madhya Pradesh, without empty slots

Twelve dated rows in the MP register, each with date, place, person and office,
grievance and demand, and outcome:

| Date | Place | Person and office | Demand | Outcome |
|---|---|---|---|---|
| 1842 | Chanderi, Narwar | Jawahar Singh Bundela, Madhukar Shah, local chiefs | relief from revenue extortion in the Sagar and Narmada territories | suppressed, and direct administration follows |
| 1857 | Jabalpur, Garha-Mandla | Shankar Shah and Raghunath Shah, Gond rulers | restoration of the dynasty | executed by cannon on 18 September 1857 |
| 1857 | Nimar | Bhima Nayak, Bhil leader; Tatya Bhil | land and forest grievance under the new settlements | suppressed, and Bhima Nayak transported |
| 1861 | Nagpur | the Governor-General in council | consolidation after the revolt | the Central Provinces created, Nagpur the capital |
| 1903 | Nagpur | Curzon, Viceroy | the Berar lease from the Nizam | Central Provinces and Berar, one administration |
| 1920 | Nagpur | S. B. Tambe, minister | Indian responsibility for transferred subjects | the first dyarchy ministry in the province |
| 1923 | Jabalpur | Sunderlal, Nathuram Modi | the right to hoist the national flag | flag satyagraha, arrests, the spread to Nagpur |
| 1930 | Betul, Seoni | Banjari Dhal, Korku; Durga Shankar Mehta; the women of Turia | the forest grazing law | jungle satyagraha, and firing at Turia |
| 1931 | Singhpur, Chhatarpur | the Political Agent, Fisher, and the crowd at Charan Paduka | a meeting on Makar Sankranti | firing on 14 January 1931 |
| 1937 | Nagpur | N. B. Khare, then Ravi Shankar Shukla | office under provincial autonomy | the first Congress ministry, resigning in 1939 |
| 1939 | Jabalpur, Tripuri | Bose and Pattabhi Sitaramayya, rival candidates | control of the Congress | Bose wins, resigns, and the Forward Bloc follows |
| 1942 | Mandleshwar, Ghodadongri, Indore | local satyagrahis; Ganjan Singh Korku | Quit India | jailbreak, rail sabotage, firing in Sarafa Bazar |
| 1948 to 1956 | Bhopal, Jabalpur | the States Reorganisation Commission | one state for the Hindi speaking centre | the state of 1 November 1956, Bhopal the capital, Jabalpur the High Court |

**The rule for the station line**: an MP fact belongs in the act's station when
the act did something to the province, and in the register when the province did
something about the act. Where neither, there is no line, and that is correct.

**Pictures for the register**: the two ancestries map P16, and the freedom trail
P24. Every MP event page carries its own picture.

### Part 11 · Battles and shocks, in one summary space

Nine cards, one section, each answering the same five questions in the same order:

1. who fought, and who had already changed sides;
2. what the winner obtained on paper, not only on the field;
3. what it cost the district that paid for it;
4. which statute followed, and how many years later;
5. which article of 1950 carries the consequence.

The nine: Plassey 1757, Buxar 1764, the famine of 1770, Vellore 1806, the revolt
of 1857, Jallianwala 1919, Chauri Chaura 1922, the INA trials 1945, the RIN
mutiny 1946. Plate P19 holds the chain from battle to statute to article. A
battle never appears twice: one card, one scene, one plate.

### Part 12 · Figures: the plates, the sketches, and the rules

**The plate rule.** A plate replaces the prose on its own subject. Everything in
that subject is printed on the plate, and the paragraphs it replaces are deleted,
not summarised beside it. Twelve particulars is the floor. A plate below the
floor is a table or a sentence.

**The four bands**, 980 wide, built with `tools/platekit.py`, which measures every
label before drawing and refuses a collision, an overflow, text below 11px, a
dash, or an empty 120 by 120 patch:

| Band | Height | Contents |
|---|---|---|
| clause | 110 | the operative words quoted, with a number row of five key figures |
| chart | 250 | a map, an authority chart, or a causal flow |
| register | 165 | three or four columns of named actors and their facts |
| ruler | 160 | a dated sequence, each date with its consequence |

The pillar delta is the exception to the four bands: it is a seven column table
plate, and its grammar is fixed by the 1773 prototype.

**The twenty four plates**, with the section each belongs to:

| No | Plate | Section | Form |
|---|---|---|---|
| P1 | The grant on a world map | 1600 | map with a ruler |
| P2 | The Company machine, 1772 | 1600 to 1773 | authority chart |
| P3 | The pillar delta, 1773 | 1773 | seven column plate |
| P4 | Court against council, 1773 to 1781 | 1781 | process flow |
| P5 | Double government, 1784 | 1784 | authority chart |
| P6 | The renewal cycle, 1793 to 1853 | charters | axis with bars |
| P7 | The civil service ladder, 1773 to 1950 | 1853 | ladder |
| P8 | The chamber filling, 1861 to 1919 | 1909 | seat matrix |
| P9 | Dyarchy, the fork | 1919 | decision tree |
| P10 | Rowlatt to Non-Cooperation | 1919 to 1922 | causal flow |
| P11 | 71 into 148 | 1932 | comparison rail |
| P12 | The three lists | 1935 | tree |
| P13 | The graft | 1935 to 1950 | before and after |
| P14 | Nine months, 1947 | 1947 | timeline |
| P15 | Emergency conversion | 1935 to 1950 | process flow |
| P16 | Two ancestries of MP | MP | timeline tree |
| P17 | The master grid | revision | matrix |
| P18 | The demands answered, 1885 to 1947 | movement register | comparison rail |
| P19 | The battles and their statutes | battle summary | causal chain |
| P20 | The six threads, one matrix | revision | matrix |
| P21 | Who held power, 1765 and 1950 | closing | before and after |
| P22 | Revenue, diwani to Article 266 | fiscal | axis |
| P23 | Law, 1774 to Article 124 | judicature | case ladder |
| P24 | The MP freedom trail | MP | map |
| P25 | The graft wall, with icons | the graft, part 3 | icon panel plate |
| P26 | Privilege and immunity, 1919 to 1950 | the graft | comparison rail |
| P27 | The purse, 1860 to 2026 | the graft | axis with bars |

**The ten sketches**, each drawable in forty five seconds with a pen and no
ruler, each with the marks it earns: S1 two masters 1784; S2 the 1773 collision;
S3 the ladder talk, ask, vote, control, money; S4 the graft, kept and replaced;
S5 emergency conversion; S6 MP, two arrows into one box; S7 dyarchy fork; S8 the
three lists as three columns; S9 cause, battle, act, article; S10 the demand
ledger as a seesaw.

**The pen drill**, one card near the end, headed **Six sketches, forty five
seconds each**, with the shape, the labels and the questions each answers, and
one instruction: draw all six from memory in six minutes, then check.

**Representations, chosen by the question and never by taste.**

| Shape | Use when | Example |
|---|---|---|
| Stepper | a process with fixed stages | petition, select committee, three readings, assent |
| Authority chart | who appoints, directs, removes | 1784, Crown and Directors |
| Seat matrix | a chamber filling over time | 1861 to 1919, each square one seat |
| Comparison rail | two things on the same criteria | 1935 against 1950 |
| Ladder | power gained in steps | talk, ask, vote, control, money |
| Causal flow | a crisis becoming a clause | famine to Act to court to collision |

### Part 13 · Images

**Three kinds, three caption clauses, one of them on every image, verbatim:**

- drawn: `Drawn by this course from public domain geodata.`
- photograph: `Photograph: <archive>, <licence>.`
- generated: `Reconstruction: an illustration, not a photograph; details indicative.`

**Rules, in order.**

**A scene may be a sequence, and usually is.** The scene system is specified in
`polity/prompts/ch01-scene-system.md` and works to five plate kinds: the
character card, the room, the action, the consequence panel and the place. A
station may run two or three of them in order, numbered on the plate, to a maximum
of three. Drawn plates carry text and are supposed to; photographs and generated
images carry none and never do. No likeness of a named person is generated: a card
carries an archive portrait with its licence, or an emblem that says so. The
working pair is `polity/audit/prototypes/scene-pair-1773.svg`.

1. A picture is never the sole carrier of a fact.
2. No lettering inside a generated image. No map inside a generated image. No
   named person as a likeness target. No anachronism, no modern object.
3. One house register: period engraving or oil, never photographic. Palette: ink
   `#23211e`, paper `#fdfcf8`, amber `#96603f`, indigo `#33475b`, green `#3e5a4c`,
   crimson `#74383c`, gold `#8b7434`.
4. A photograph comes from an archive page whose licence permits reuse, with the
   licence, file name and retrieval date in the register.
5. Every `<img>` carries `alt`, `width`, `height` and `loading="lazy"`.
6. An event page may not borrow another event's picture.
7. A subject that is a place, a boundary or a spread of places is a drawn map and
   not a photograph.

**The generation template**, six parts, in this order: SCENE, one sentence with
date and place. ACTORS, by role and dress, never by likeness. MOMENT, the single
action. SETTING, architecture, ground, light, season. REGISTER, period engraving,
the palette, no lettering, no map. AVOID, the anachronisms specific to the
subject.

**The register**, `polity/work/01/26-image-register.csv`:
`image_id, section, kind, subject, date, place, actors, must_show, must_not_show,
aspect, file, caption, alt, credit, generated, verified_against`.

**Work the existing 51 images**: add the missing clause to the 18 image figures
without one (1A figures 9, 10, 14, 17, 23, 27, 30; 1B figures 5, 23, 25, 36, 42,
43, 44, 49, 66, 72, 89), merge the duplicates by event (Allahabad 3, Nandakumar
3, Poona 3, Cossijurah 2, Simla 2, Jallianwala 2, Flag Satyagraha 2, Buxar 2,
Round Table 2, 1857 2), and either delete or put back to work the three orphaned
derivatives `01-i1-buxar.webp`, `01-i2-revolt-1857.webp`, `01-i3-jallianwala.webp`.

### Part 14 · The house HTML conventions

Keep the shape the chapter already uses, so the reader never has to relearn it.

- Chapter page: `data-chapter` attribute, `<main>`, sections with `id="s1-N"`.
- Figure: `<figure id="<chapter>-fig-N" class="fig">` for a board, `class="fig
  scene"` for an image, `<svg ... data-kind="plate" data-layout="<form>"
  role="img" aria-label="<the relationship, in one sentence>">`.
- Caption: `<figcaption><span class="fignum">Fig N</span> <takeaway sentence></figcaption>`.
  The caption states the point, never the description.
- Tables: `<div class="tablewrap">` around the `<table>`, a `<thead>`, one idea
  per column header.
- Boxes: `<div class="box calc"><span class="tag">label</span> ...`, used for a
  computation, never for prose in disguise.
- Recall: `<details><summary>question</summary><div class="ans">answer</div></details>`.
- Hindi: `<span class="hi" lang="hi">देवनागरी</span>`, in the lexicon block.
- The footer on every page carries the canonical sources line, and nothing else.

**Paragraph discipline**: forty to ninety words, one proposition each, first
sentence stating it, last sentence stating the consequence. Name the actor, give
the number, give the date. No second person outside an instruction box.

### Part 15 · The heading tree, so no level is invented

**H1** the chapter. **H2** the part: Part 1, Part 2, Part 3, then the apparatus.
**H3** the module inside a part: A the charter age, B the Company statutes, C
battles and shocks, D Crown rule, E the transfer and the graft, F Madhya Pradesh,
G the learning apparatus. **H4** the act, movement, session or association.
**H5** the clause, the number, the collision, the trap.

Five levels is one more than the chapter uses today, and it is the price of three
parts. The alternative, flattening the parts into the modules, is rejected
because the parts are the story and the modules are the filing system.

The MP register is F in part 3, and it is a module, not an appendix. The movement
register sits inside the modules in date order, or as its own H3 where it grows
past a thousand words. The plates P25 to P27 are new and belong to the graft and
the two comparison rails.

### Part 16 · Order of work, with six stage gates

**Stage 1, the shelf and the register.** Shelf manifest with a row per volume;
fact register; event register planned. Gate: the manifest has every volume, the
register has 900 rows or more.

**Stage 2, the receipts and the reconciliation.** Merge receipts for every
removal, and the reconciliation showing zero dropped. Gate: dropped equals zero.

**Stage 3, the ledgers.** Five ledgers, A to E, every row placed or excluded with
a reason. Gate: every row resolves to a live section.

**Stage 4, the stations.** In date order, each with its four questions, its
dossier, its pillar delta, its picture, its event subsections, its drill. Gate:
each station passes the four checks, and the deltas carry all seven columns.

**Stage 5, the registers and the apparatus.** The movement register, the MP
register, the battle summary, the two pillar views, the master grid, the pen
drill, the lexicon, the recall, the exam hall. Gate: the counts match the plan.

**Stage 6, the images and the repairs.** The image register, the caption clauses,
the duplicate merges, the three live defects in part 20.2, the final scan. Gate: the acceptance
list below.

### Part 17 · Acceptance, which the auditor repeats on every push

1. `python3 tools/nodash.py` exits 0.
2. `python3 tools/check_polity.py` reports every page and diagram clean.
3. `python3 tools/platekit.py --test` passes.
4. The reconciliation shows zero dropped.
5. Every act carries a pillar delta with all seven columns and a refusal line, or
   the words "no refusal recorded".
6. No station carries an empty MP slot, and the MP register carries the twelve
   rows.
7. Every event page has all seven fields, a picture or a plate or a map, and an
   exam line.
8. The shelf manifest has a row for every volume on the shelf.
9. Every Tier 2 fact is traced to Tier 1 or to the statute, or is flagged.
10. Every image has a register row and one of the three clauses.
11. Every plate passes the particulars and replacement tests, with no collision
    and no overflow.
12. The three chair references agree, figure 55's caption names Linlithgow, and
    no stray figure sits in a caption.
13. The eleven women and the twelve MP rows each appear with a date.
14. The index badges carry a reading time computed from the word count, at 200
    words a minute, rounded to five minutes.
15. No board carries prose inside a rectangle: the four boards named in part
    20.2 are converted to platekit plates or demoted to tables, with the prose
    they carried moved, not summarised.
16. The page weight of each chapter file stays under 4 MB and the widest plate
    reads without horizontal scroll at 380px.
17. A second independent read of the shelf is recorded, with its disagreements
    against the first read listed.
18. No scene runs past three panels, every panel is numbered in its sequence, and
    every character card carries the seven fields of the scene system.
19. No generated image carries lettering or a named person, and every drawn plate
    carries the labels that make it readable without the caption.
20. Every fact that appears on a plate also appears in a sentence in its station.
21. No prose sentence exceeds 45 words, and no sentence carries a semicolon chain
    of three or more clauses.
22. No heading is a riddle: every heading states what the section contains.
23. The chapter describes itself at most twice per part, and never in the first
    sentence of a section.
24. Every quotation carries its author, and the words "which is the examinable
    point" appear nowhere.
25. The clarity scan is run before every push and the flagged prose count does not
    rise. The repair for an inventory sentence is a table, not a shorter inventory.

### Part 18 · What to report back

One page, no prose beyond it: the stage commits; the thirty acceptance
results with the command output pasted; the reconciliation counts; the plate list
with particulars per plate; the event count by register; the images registered by
kind; the volumes read, against the shelf count; and any question you batched.

### Part 19 · The editor's answers of 26 October 2026, which close the questions

The four questions of the earlier draft are answered, and two of them were
answered by changing the design rather than by choosing between two options.

| Question | The answer | What changes |
|---|---|---|
| Which printing governs where the Laxmikanth and Basu printings disagree | the 8th edition Laxmikanth, and the later Basu; the others are read only to catch a difference | no change, part 4 already says this |
| How long the 1858 station may run | there is no word limit; the rule is no exaggeration and no repetition | 1,500 words as part 9 assumes, and the ban on retelling a fact stated in part 6.6 |
| Whether the 1793 land settlement is in scope | yes | the revenue pillar runs to 1858, and the settlement gets a plate |
| Whether the movement can carry a full prose page each | no. Detail yes, prose pages no | part 8.2, the movement sheet |
| Which articles carry the graft | all four, and they want pictures, icons and a diagram rather than a paragraph | plates P25, P26 and P27 |
| What the handwritten volume is for | the mains answer section, not the sketch cards | part 4 Tier 3, and part 12 sketches drawn from the drill alone |
| May the implementor search the internet and ask the editor about books that disagree | yes, with the retrieval date in the register row, and the disagreement sent to the editor rather than settled in the text | part 3, item 3 |

Two standing permissions follow, and they are narrow. The internet is for
verification and for an archive photograph, never for a fact on its own. And a
conflict between two books is a question for the editor, who answers it in one
line and whose answer goes into `polity/work/01/18-DECISIONS.md`.

### Part 20 · What this brief does not cover, stated so nothing is assumed

Part 19 is the last question I expect you to raise, and part 20 is the last thing I owe you. This part is the last thing
I owe you: the places where the brief stops, so that you do not read silence as
approval.

**20.1 Three boundaries to respect, not to cross.**

1. **The material before 1773 is a survey and not a station.** The charter of
   1600, the charters of 1661, 1668, 1712 and 1753, and the diwani of 1765 are
   told in the opening section, with plate P1 on the grant and P2 on the Company
   machine of 1772. They do not each get a nine field dossier, because a dossier
   is a device for an instrument that changed the constitution, and these changed
   a balance of trade. Where one of them did change the constitution, the diwani
   of 1765 is the case, it is told inside the 1773 station as the cause, and its
   facts live in the 1773 dossier.
2. **The Constituent Assembly belongs to chapter 02.** Chapter 01 ends with the
   Indian Independence Act of 1947, the graft plate P13 and the six threads. The
   Assembly, the Objectives Resolution, the committees, the three readings and 26
   November 1949 are chapter 02's station. Chapter 01 speaks of them only where a
   clause of 1950 is being traced back, and it never retells the Assembly's
   story. Duplication is a defect in both chapters and it is the likeliest one to
   appear once the event pages start to grow.
3. **The chapter is not a history of India.** A movement, a session or an
   association enters only when it moved a clause or met a refusal. Everything
   else, however famous, goes to the exclusion register with a reason.

**20.2 The three live defects, with the repair stated.**

| Defect | Where | The repair |
|---|---|---|
| The Joint Select Committee is said to sit "under the chairmanship of Sir Samuel Hoare" | part 1B, figure 55 caption, and it now contradicts the corrected body text | Linlithgow chaired; Hoare moved the appointing motion as Secretary of State. One sentence |
| The index badges read 48 minutes and 40 minutes for pages of 25,558 and 54,419 words | `polity/index.html`, the two cards | recompute at 200 words a minute and round to five: 130 minutes and 270 minutes, and label the second figure as a full reading |
| Four "before and after" boards and the INA bench carry prose inside a rectangle | part 1B, by the pile sort's own finding | convert each to a platekit plate, or demote to a table, and move the prose to the section it belongs to |

There is no fourth defect. An earlier count said four and that count was wrong.

**20.3 The apparatus needs a specification, not a mention.** Stage 5 asks for a
lexicon, an exam hall and recall, and this brief so far has named them without
saying what they are. They are these, and they are not optional.

- **Lexicon**: 40 to 60 terms, each with the Devanagari form in `<span class="hi">`,
  the statute or article where it first appears, and one sentence. Terms such as
  diwani, firman, nizamat, sanad, escheat, subah, pargana, zamindari, ryotwari,
  inam, jagir, dyarchy, reserved and transferred, instrument of accession,
  paramountcy, lapse.
- **Exam hall**: three blocks. Nine previous year items, each with the year, the
  paper and the answer in one line. Seven statement based items in the "which of
  the statements is correct" form, with the correct option and the reason. Two
  mains questions with a skeleton: the demand of the question, four points, one
  diagram to draw in the margin, one closing sentence.
- **Recall**: twelve `<details>` items, question in the summary, answer in the
  body, each answer one sentence and one number, placed at the ends of the
  stations rather than collected at the back, so the reader meets them where the
  forgetting happens.

**20.4 The chapter has two readers, and one of them is an MPPSC candidate.** Add
one table near the head of module F: the MP events already in the register,
against the MPPSC Paper 1 or Paper 2 unit that examines them, and against the
UPSC theme each one illustrates. Twelve rows, no new facts, so nothing is
duplicated.

**20.5 The shelf is read twice.** The editor's instruction is that a second AI
cross-checks the same shelf. You do the first read and the manifest. When the
manifest is published, an independent second read is commissioned against the
same 38 entries, and its disagreements are listed in
`polity/work/01/27-shelf-read.md` under a heading "second read". A disagreement
is not a fault; an unlisted disagreement is.

**20.6 Print, mobile, and weight.** The plates are dense and they will be heavy.
Each chapter file stays under 4 MB. Every plate is legible at 380px without
horizontal scrolling, which in practice means no plate below a 11px label and no
text column that needs zooming. The print stylesheet hides the navigation block
and keeps each plate on one page, as the existing stylesheet already attempts.

**20.7 When the chapter is finished, these six checks are run from a clean
checkout, not from your working tree**: the three tool checks; a link check on
every internal anchor; an image check for a missing file, a missing `alt`, a
missing caption clause; a count of stations against fifteen; a count of event
pages against the register; and a grep for the twenty excluded coaching names.

**20.8 And the honest limit.** When all of this is delivered, chapter 01 will
carry the acts, the movements, the sessions, the battles, the province, the
plates, the sketches and the tests. What it will not carry is the rest of the
book: 27 further pages, chapter 02 among them, and the boundary in 20.1 means
chapter 02's station is now the one that must be brought up to this standard. Do
not start it in this branch.

### Part 21 · The second reviewer, and what its findings change

There are two reviewers, and they do different jobs. I audit facts, structure and
the gate. The pedagogical reviewer, at `polity/prompts/ch01-pedagogy-reviewer.md`,
reads the chapter the way a candidate reads it and answers four questions: does
the story hold, where does a picture save a page, what can a candidate draw in
forty five seconds, and what is unclear enough to ask.

Three of its findings are already work and need no new instruction. The charters
before 1757, the land settlement of 1793, and the movements and figures between
1919 and 1947 are in parts 6, 8 and 9 of this brief.

Four are new, and they are additions to the acceptance list in part 17:

22. Every station names its six pillar cells, so that the pillar matrix in part 7
    can be built from the stations and not written separately.
23. The nine thin figures of the pedagogical review each carry a role clause and
    a dated act: Gokhale, Dadabhai Naoroji, Curzon, Dalhousie, Ripon, Linlithgow,
    Tilak, Bose and Jinnah.
24. The two masters of 1784, the dyarchy fork and the graft rail appear as plates,
    because those three are the highest gain pictures in the chapter.
25. Every plate and every sketch carries a line saying what question it answers,
    and the six pen sketches of part 12 sit together as one drill with the marks
    each one earns.

Its report on the chapter as it stands is `polity/audit/PEDAGOGY-REVIEW-01.md`.
Read it with this brief, not instead of it: where the two disagree, this brief
governs, and a disagreement is reported to the editor rather than resolved by
the implementor.

---

## For the editor, the three answers I would give the implementor

1. **Which printing governs**: the 8th edition Laxmikanth, and the later Basu.
   The other printings are read to catch a difference, not to settle one.
2. **How long the 1858 station may be**: 1,500 words, because you called it the
   huge one, and because the revolt, the transfer, the Proclamation, the army,
   the finance and the province cannot be told in less.
3. **Whether a revision volume may be named**: you have settled it. The
   handwritten volume belongs to the mains answer section and to nothing else,
   and the sketch cards are drawn from the forty five second drill in part 12.
   Everything else on the shelf is read and never named.

Two things are worth watching as the stages arrive. The event register is where
this chapter either becomes the one you asked for or stays a statute list, and it
is the stage most likely to be rushed. And the pillar delta is only trustworthy
if the proposal column carries a real proposal with a name attached; a proposal
invented to fill a column is worse than an empty one, and the auditor will check
three of them against the record.
