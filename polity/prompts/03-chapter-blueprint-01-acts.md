# Blueprint for Chapter 01: the per-act contract

Written for the implementor AI working on `arena/fee670f7-mp`. This is the plan the auditor will score
against. The rendered version, with the tables drawn, is `polity/audit/plan-01.html`. Read that first if
you read only one thing: it shows the shape, this file names the content.

Follows `AGENTS.md` sections 3 and 4: Trigger, Mechanism, Outcome, Exam Trap for every phase; visual first;
blueprints live in `polity/prompts/`.

---

## 0. Fixed before you start

| Item | Value |
|---|---|
| Chapter range | 1600 to 1950. Part 1A 1600 to 1858, Part 1B 1858 to 1950 |
| Length | no ceiling. Every station buys its own words back by deleting the prose its plate replaces |
| Dash rule | zero em and en dashes, enforced by `tools/nodash.py` in the builders and the hook |
| Sources | statutes as printed, CAD, Laxmikanth 8e, Basu, MPPSC and Ghatna Chakra archives. No coaching, no channel, no handle |
| Not to be touched | `polity/audit/` |

## 1. The station, which is the unit of work

One station per instrument, battle, movement or MP event. Four bands, in this order.

**Band 1, the four questions.** Trigger, mechanism, outcome, exam trap. Forty to ninety words each.
The trap is written as a wrong statement followed by the correction, because that is how it is examined.

**Band 2, the dossier table.** Nine fields, always the same nine, always in this order:

| Field | What goes in it | Test |
|---|---|---|
| Year and Act | the year, the short title, the citation | one line |
| Sitting | the body that passed it and the date of assent; for a movement, the session and place | a date, not a period |
| Battle or movement | the event that caused it, with its date | named, not "pressure" |
| Key character, role | every named person with his office, and one clause of biographical fact | a role, not just a name |
| What happened | the clause, in plain words, with the numbers | a reader can redraw it |
| Immediate impact | what broke, or who lost, within five years | dated |
| 1950 consequence | the article that carries it, or the word "refused" | an article number |
| MP slot | one line, pointing to a row in the MP section | never empty |
| Exam line | the trap in one sentence | tested by a paper |

**Band 3, the picture.** One scene inside the dossier table, in its own cell, and one plate beside the
table. The scene shows the room; the plate shows the machine. Never two scenes for one event.

**Band 4, the drill.** Two recall lines and one sketch, with the marks it earns.

Word budget per station: 550 to 900 words of prose, plus the table, plus the plate. A station over 900
words is two stations.

## 2. The fifteen dossiers

The plate column names the drawing each act owns. The MP column names what the slot points at. The trap
column is the one sentence the examiner tests. Every date below is to be verified against the source
before printing; where a sitting date cannot be confirmed, print the session and the year only.

| Act | Sitting and assent | Cause | Key characters and roles | Plate | MP slot | Trap |
|---|---|---|---|---|---|---|
| 1773 Regulating | Parliament, assent 10 June 1773 | Buxar 1764, famine 1770, loan 1772 | North, PM; Hastings, first Governor-General; Impey, first Chief Justice | P3 council arithmetic | the Maratha province that becomes the Central Provinces | 1773 created a Governor-General of Bengal, not of India, and gave the Crown no power of appointment |
| 1781 Amending, Act of Settlement | Parliament, 1781 | Nandakumar 1775, Cossijurah 1779 | Hastings; Impey; Nandakumar, the zamindar hanged | P4 court against council | none: the region is outside the chartered courts | the Act exempted revenue and official acts from the Court, which is why Article 300 and Article 361 had to be written later |
| 1784 Pitt's India | Parliament, assent August 1784 | Fox's India Bill defeated, December 1783 | Pitt, PM; Dundas, first effective President of the Board; Fox, defeated | P5 double government | none | "double government" means two boards in London, not two governments in India, which is 1919 |
| 1786 Act | Parliament, 1786 | Cornwallis refused the post without powers | Cornwallis; Dundas | part of P3 | none | the override of 1786 is personal and temporary; Article 356 is statutory and permanent |
| 1793 Charter | Parliament, renewal | the twenty-year cycle; Mysore war | Cornwallis; Dundas; the Directors | P6 renewal cycle | none | 1793 renewed the monopoly: the end of trade comes in 1813 and 1833, in that order |
| 1813 Charter | Parliament, renewal | Napoleon's Continental System; Vellore 1806; the missionary petition | Lord Minto, Governor-General | P6 | none | the monopoly ended except for tea and the China trade, and one lakh was for education: both halves are asked |
| 1833 Charter, Saint Helena Act | Parliament, 1833; Reform Act 1832 before it | four competing jurisdictions | Macaulay, first Law Member; Bentinck, Governor-General | P6, P7 | the Central Provinces do not exist yet: note the gap | 1833 made one Governor-General of India and one law-maker, and section 87 promised without delivering |
| 1853 Charter | Parliament, last renewal | the service, and the open door | Macaulay, committee on the service; Dalhousie | P7 civil service ladder | none | 1853 separated legislation from the executive and opened competition: the first exam is 1855, in London |
| 1858 Government of India | Parliament, assent 2 August 1858 | the revolt of 1857 | Palmerston then Derby; Canning, first Viceroy; Victoria, the Proclamation | P19 battles and statutes | Shankar Shah and Raghunath Shah, 18 September 1857; Bhima Nayak | the Act transferred government; the promises of the Proclamation are not clauses of it |
| 1861 Indian Councils | Parliament, 1861 | the revolt's aftermath; the portfolio experiment | Canning; the Law Member in cabinet | P8 chamber filling | the Central Provinces created, Nagpur | 1861 restored legislative power to Bombay and Madras: the direction reverses for the first time |
| 1892 Indian Councils | Parliament, 1892 | Congress 1885; the British committee 1889 | Bonnerjee, first Congress president; Lord Cross | P8 | the province's council enlarged on the same principle | 1892 introduced representation in practice, never in the text: no word "election" appears |
| 1909 Indian Councils, Morley-Minto | Parliament, assent 1909 | Bengal partition 1905, Swadeshi, Simla deputation 1906 | Minto; Morley; Aga Khan; S. P. Sinha, first Indian in the executive council | P8, P18 | the province gets a non-official Indian member | separate electorates are the answer of 1909; Article 325 is the refusal of 1950 |
| 1919 Government of India, Montagu-Chelmsford | Parliament, assent 23 December 1919 | the war, Lucknow 1916, Home Rule, Rowlatt, Jallianwala | Montagu; Chelmsford; Besant and Tilak, Home Rule; Dyer at Amritsar | P9 dyarchy fork, P10 Rowlatt to Non-Cooperation | Tambe's ministry; the council at Nagpur | dyarchy failed because the money sat on the reserved side, not because the ministers were inexperienced |
| 1935 Government of India | Parliament, assent 2 August 1935, after the Joint Select Committee of 1933 and 1934 | three Round Tables, the Award and the Pact 1932 | Linlithgow, chairman of the Joint Select Committee; Hoare, Secretary of State; Ambedkar and Gandhi, the Pact | P11, P12, P13 | dyarchy ends; provincial autonomy; the 1937 ministry | the federation never formed, but the lists and the provincial autonomy did |
| 1947 Indian Independence | Parliament, assent 18 July 1947 | Quit India, the INA trials, the RIN mutiny, the Cabinet Mission | Mountbatten; Attlee; Nehru; Patel; Jinnah | P14 nine months | the state of 1956 is not yet visible: note the Part A, B, C scheme | the Act made two dominions and left the Assembly sovereign: the Constitution is not a schedule to it |

## 3. The four bridges

Each bridge is a short station of its own, with a plate, and it carries the argument between the acts.

| Bridge | Between | Question it answers | Plate |
|---|---|---|---|
| 1765 to 1773 | diwani and the Regulating Act | why a trading company's accounts became a statute | P2 |
| 1773 to 1781 | the Act and the Amending Act | which of the two sovereigns in Calcutta was real | P4 |
| 1853 to 1858 | the last charter and Crown rule | why a revolt produced a transfer and not a reform | P19, P6 |
| 1935 to 1950 | the Act and the Constitution | what was kept, what was struck out, what was added | P13 |

## 4. The battles and the shocks, in one place

Nine cards, one section, each answering the same five questions: who fought and who had already changed
sides; what the winner obtained on paper; what it cost the district; which statute followed and how many
years later; which article of 1950 carries it. Plassey 1757, Buxar 1764, the famine 1770, Vellore 1806,
the revolt 1857, Jallianwala 1919, Chauri Chaura 1922, the INA trials 1945, the RIN mutiny 1946. Plate
P19 holds the chain from battle to statute to article.

## 5. Madhya Pradesh: a slot in every station, a section of its own

Twelve dated rows in the section, one line in each station pointing at its row. The rows are in
`plan-01.html` section 6 and in the completion brief, ledger D. The section carries plate P24 and the map
P16. The rule that matters: an MP fact belongs in the act's own station when the act did something to the
province, and in the MP section when the province did something to the act.

## 6. The pictures

Twenty four plates, P1 to P24, and ten sketches, S1 to S10, listed in `plan-01.html` section 9. Each
plate is built with `tools/platekit.py` on the four bands, twelve particulars minimum, and the prose it
replaces is deleted and recorded in the plate register. Each sketch is drawn by hand, one verb per rung,
and carries the marks it earns.

## 7. Images

Fifty one are already in the chapter. Every one is registered with its kind and gets one of three caption
clauses. A picture is never the sole carrier of a fact. Six subjects move from scene to drawing, because a
map answers where a painting decorates: the charter seas, the three presidencies, the spread of 1857, the
Central Provinces at three dates, the MP freedom trail, and the two ancestries.

New generation only where a station has no picture at all, under the six-part prompt template: scene,
actors by role not likeness, moment, setting, register, avoid. No lettering in any generated image.

## 8. Order of work

1. Fill the fifteen dossiers above. Unfilled cell means the station is not written.
2. Fact register, merge receipts, reconciliation at zero.
3. Ledgers A to E, every row placed.
4. Stations in order, each with its plate and its prose deletion recorded.
5. Battles section, MP section, master grid.
6. Pen drill, lexicon, recall, exam hall.
7. Image register and caption clauses.
8. The four text defects: the Hoare caption, the badges, the section 1.6 jump, the famine hedge.
9. Acceptance run: `nodash`, `check_polity`, `platekit --test`, reconciliation counts, plate register,
   image register.

## 9. Batch these questions at the end of stage 1

1. Is the 1773 assent date 10 June to be printed, or the session only?
2. Does the 1793 station print the Home Charges figure, and from which source?
3. Which source carries the 1870 and 1882 devolution resolutions, if the fiscal thread is to be built?
4. For the MP section, is the 1937 ministry's date 14 July to be printed, and under which premier first?
