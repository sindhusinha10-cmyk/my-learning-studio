# Coverage audit of the polity notes

25 October 2026. Scope: every page of the book, twenty two pages in chapters 01 to 19 and eight summary pages, measured against the source chapters of Laxmikanth, 8th edition, and against the text of the Constitution.

## 1. The finding

1. **Chapters 01 to 19 are complete against their source.** Every chapter of Laxmikanth assigned to them is represented in the notes, with one exception: consumer commissions, Lok Adalats and family courts are assigned to chapter 17 and receive a paragraph between them. On every page from chapter 05 to chapter 19 the doctrine, the figures, the Madhya Pradesh section and the two current affairs windows are present.
2. **Pages 20 to 27 are not complete.** Those eight pages carry 356 pages of Laxmikanth in 11,278 words, which is **32 words per source page**. Chapters 01 to 19 carry 563 pages in 160,517 words, which is **285 words per source page**. The tail is one ninth as dense as the body of the book.
3. **Twenty one subjects assigned to those pages have no treatment, or only a passing mention.** The list is at §4.
4. **The record of amendments and article citations is sound in substance and uneven in citation.** Forty four of the one hundred and six amendments are named by number. Most of the sixty two that are not named are ten-year extensions of reservation, instruments creating states and union territories, and the Punjab security amendments of 1988 to 1991. The article numbers cited are uneven, but in the chapters that were read in full the doctrine is usually stated without the number. Three absences are substantive, not editorial: Articles 371A to 371J, Articles 299 and 300, and Part XVII.

The book is accurate where it is written. It is silent over a defined area, and that area is the whole of Laxmikanth chapters 37 to 95 outside the constitutional bodies.

## 2. Method

Six screens, all reproducible from `tools/coverage_audit.py`:

| Screen | Command | What it counts |
|---|---|---|
| Source chapters | `--books` | the 95 chapters of Laxmikanth, each with a probe; `covered`, `thin` or `missing` |
| Subjects | `--gaps` | 21 named institutions and instruments, with the home page and the source pages |
| Structure | `--structure` | words, figures, Madhya Pradesh section, current affairs window, questions |
| Articles | `--articles` | Articles 1 to 395 and the lettered articles, by Part, with the numbers never written |
| Amendments | `--amendments` | the 106 amendments by number |
| Summary | no flag | articles, lettered articles, amendments, schedules, Parts |

Two limits govern the reading of the output.

- The screen counts names. **Absence of a name is proof that a subject is not treated. Presence of a name is not proof that a subject is treated.** Every row of §4 was read in context before it was accepted, and single-word hits were rejected. A passing reference to the Law Commission of 1833 does not treat the statutory body of 1965, and a sentence naming consumer commissions in a list of subordinate courts does not treat the Consumer Protection Act.
- The prose count excludes the text inside figures. The article total is 181 in prose and 187 when figure text is included. Six numbers appear only in a diagram: 129, 221, 243, 292, 310 and 332.

## 3. The ratio of source to note

| Group | Pages | Words | Pages of Laxmikanth | Words per source page |
|---|---|---|---|---|
| Chapters 01 to 19 | 22 | 160,517 | 563 | 285 |
| Pages 20 to 27 | 8 | 11,278 | 356 | 32 |

| Page | Words | Pages of Laxmikanth | Words per source page | Figures | Madhya Pradesh | Current affairs |
|---|---|---|---|---|---|---|
| 20 inter-state relations | 1,336 | 12 | 111 | 2 | absent | absent |
| 21 local government | 1,600 | 45 | 36 | 2 | absent | absent |
| 22 union territories, schedules | 1,539 | 25 | 62 | 2 | absent | absent |
| 23 constitutional bodies | 1,456 | 47 | 31 | 3 | absent | absent |
| 24 non-constitutional bodies | 1,471 | 86 | 17 | 2 | absent | absent |
| 25 regulatory bodies | 1,376 | 30 | 46 | 3 | absent | absent |
| 26 elections | 1,320 | 45 | 29 | 3 | absent | absent |
| 27 administration | 1,180 | 66 | 18 | 3 | absent | absent |

Two chapters in the first group are also compressed: chapter 13 (Parliament) at 55 words per source page and chapter 16 (Supreme Court) at 63. Both carry eight or nine figures, a Madhya Pradesh section and two current affairs windows, and both were written to the height of their subject. The difference in the tail is not compression of style. It is the absence of the subject.

## 4. Subjects without a treatment

A row marked `absent` has no occurrence of the instrument or the institution anywhere in the book. A row marked `passing mention` has one phrase inside an argument about something else. Probe absence was verified in context. Source pages are those of Laxmikanth, 8th edition, as mapped in `resource/laxmikanth-index.md`.

| Subject | Home page | Source | State |
|---|---|---|---|
| Indian Parliamentary Group | 13 | 25 | absent |
| State Human Rights Commission | 24 | 58 | absent |
| National Commission for Protection of Child Rights | 24 | 60 | absent |
| National Commission for Minorities | 24 | 61 | absent |
| National Investigation Agency | 24 | 67 | absent |
| National Disaster Management Authority | 24 | 68 | absent |
| Bar Council of India | 25 | 69 | absent |
| Law Commission of India | 24 | 70 | absent |
| National Commission to Review the Working of the Constitution | 27 | 90 | absent |
| Role of regional parties | 26 | 80 | absent |
| Pressure groups | 27 | 87 | absent |
| Voting behaviour | 26 | 84 | absent |
| National integration | 27 | 88 | absent |
| Official language, Part XVII | 27 | 74 | passing mention |
| Coalition government | 26 | 85 | passing mention |
| Corrupt practices under the Act of 1951 | 26 | 82 | absent |
| Special provisions, Articles 371A to 371J | 22 | 78 | absent |
| Contracts and suits, Articles 299 and 300 | 27 | 76 | absent |
| Second Schedule, emoluments | 12 | not in Laxmikanth | absent |
| Consumer commissions | 25 | 37 | passing mention |
| Co-operative societies, Part IXB | 21 | 73 | passing mention |

Nine of the twenty one sit on one page. Page 24 holds fourteen chapters of Laxmikanth, in the span of printed pages 653 to 745, in 1,471 words.

## 5. Articles and amendments

Articles named, by Part, with the numbers never written:

| Part | Subject | Range | Named | Unused |
|---|---|---|---|---|
| I | Union and its territory | 1-4 | 4 | 0 |
| II | Citizenship | 5-11 | 7 | 0 |
| III | Fundamental Rights | 12-35 | 24 | 0 |
| IV | Directive Principles | 36-51 | 16 | 0 |
| V | The Union | 52-151 | 41 | 59 |
| VI | The States | 152-237 | 31 | 55 |
| VIII | Union Territories | 239-242 | 3 | 1 |
| XI | Relations between Union and States | 245-263 | 13 | 6 |
| XII | Finance, property, contracts | 264-300 | 10 | 27 |
| XIV | Services | 308-323 | 6 | 10 |
| XV | Elections | 324-329 | 3 | 3 |
| XVI | Special provisions | 330-342 | 5 | 8 |
| XVII | Official language | 343-351 | 2 | 7 |
| XVIII | Emergency | 352-360 | 6 | 3 |

Fourteen Parts are named by numeral: I, II, III, IV, IVA, V, VIII, IX, IXA, IXB, X, XVIII, XX and XXII. The eleven that are not are not therefore untreated. Part VI is the subject of chapters 14 and 15, Part XI of chapter 19, Part XVII of nothing (§4), and Part VII was repealed in 1957. The total is **181 named in prose, 187 with figure text, of 395**. Nineteen of the thirty four listed lettered articles are named. Never named: 31D, 243W, 243ZD, 243ZE, 244A, 342A and Articles 371A to 371J.

Most of the unnamed numbers in Parts V and VI are procedural: oaths, salaries, sessions, quorum, committees, the registry of the Supreme Court and the rule-making power. The doctrine that these articles carry is stated in prose without the number. Six examples were read in full and confirmed as present: 103 (disqualification), 109 (money bill), 163 (aid and advice), 171 (composition of the Legislative Council), 199 (money bill in a state) and 233 (district judges).

Three absences are substantive:

- **Articles 371A to 371J.** No number in the series appears anywhere in the book. The special provisions for Nagaland, Assam, Manipur, Andhra Pradesh, Sikkim, Mizoram, Arunachal Pradesh, Goa, Karnataka and Maharashtra are not treated.
- **Articles 299 and 300.** The single occurrence of "299" is the membership of the Constituent Assembly. The law of government contracts, suits against the State and the liability of the Union for tort is absent.
- **Part XVII.** Articles 343 and 345 appear once each, in passing. The Official Languages Act 1963, the three-language formula, the Eighth Schedule as a list of languages, Articles 344 to 351 and the 92nd Amendment additions are absent.

Two smaller omissions follow from the same source. The **Second Schedule** is never named, and the notes nowhere state the emoluments of the President, the Governors, the presiding officers, the judges or the Comptroller and Auditor General. The **Lok Sabha strength of 545** is absent, although the Rajya Sabha strength of 250 is stated.

**Amendments.** Forty four of the 106 are named by number: 1 to 7, 9, 24, 25, 29, 30, 36, 38, 39, 42, 44, 52, 58, 60, 61, 69, 70, 71, 73, 74, 77, 81, 84, 86 to 89, 91, 93, 95, 97, 99, 101 to 106. The pattern is good: every amendment that changed a doctrine is named, including the 42nd, the 44th, the 52nd, the 73rd, the 74th, the 101st, the 103rd and the 106th. The unnamed sixty two are dominated by four families: reservation extended by ten years (8, 23, 45, 62, 76, 79), states and union territories created or renamed (10, 12, 18, 22, 27, 32, 35, 37, 53, 55, 56, 57, 72, 83, 90, 94, 96, 98), the Punjab security amendments (59, 63, 64, 66, 67, 68) and the reorganisation of 1956 (7 is named, 18 is not). Eight facts are missing with their numbers: Sindhi (21st), Bodo, Dogri, Maithili and Santhali (92nd), Article 244A (22nd), Article 224A (15th), Article 335, Article 371J (98th), the abolition of privy purses (26th) and the Lok Sabha strength of 545 (31st).

## 6. What the audit cannot see

- **Wrong facts.** The measurement proves presence, not truth. Every sentence added to close a gap must still be traced to `resource/` before it is written.
- **A fact omitted inside a treated subject.** Chapter 16 covers the jurisdictions of the Supreme Court, but Laxmikanth gives 84 pages to the same court. The audit cannot say whether every item in those pages is present.
- **The figures.** The prose count strips the text inside a diagram. A fact carried only by a figure is counted as absent from the prose and present in the article total.
- **The register.** This audit says nothing about style. The register pass is closed at a mean of 0.0 per thousand on 33 pages and is not affected by any finding here.

## 7. Options, and the decision

The four packs below were put to the reader on 25 October. The answer was that every row is to be closed, so the plan at `work/PLAN.md` takes A as the method for the eight pages, C as the method for the written chapters, and B as the minimum for any row that A does not reach. The packs are kept as the record of what was offered and of what each would have cost.

**A. The tail brought to the standard of chapters 06 to 19.** Eight pages rewritten at 4,000 to 5,000 words each, with eight to ten figures, a Madhya Pradesh section and two current affairs windows, one for 2020 to 2024 and one for 2024 to today. About 36,000 words and seventy figures. This closes findings 2, 3 and 6 together, and absorbs option B.

**B. The twenty one subjects inserted in the present structure.** About 9,000 words and twenty five figures, placed where the table at §4 puts them. The pages stay at one quarter of the depth of the body, but nothing assigned to them remains unwritten.

**C. The citation pass.** Articles 371A to 371J, 299 and 300, Part XVII, the Second Schedule and the eight missing amendment facts, together with the numbers omitted where the doctrine is already stated. About forty edits across twelve pages and one new section on special provisions. This closes finding 4 and leaves findings 2 and 3 open.

**D. The register only.** Enter the twenty one subjects and the three substantive absences in `work/REGISTER.md` as known gaps, and proceed to another subject.

## 8. Where this leads

The measurement is closed here. The work that follows is in two files: `work/GAPS.md`, one row for each thing the sources give and the notes do not, with the page that owns it; and `work/PLAN.md`, the order of the eight rewrites, the insertions into the written chapters and the depth audit, with the test that closes each row.

## 9. Progress after the first rewrite, 25 October 2026

The audit was re-run after P-24 was rewritten. Five of the twenty one subjects moved from `absent` or
`passing mention` to `TREATED` on the page they belong to, and two more were closed on a page other
than the one the register had assigned: the Bar Council of India, written in page 24 and homed by the
register in page 25, and the Law Commission of India. The open count stands at fourteen of the
twenty one, and the eight rewrites of `PLAN.md` are the work that closes them.
