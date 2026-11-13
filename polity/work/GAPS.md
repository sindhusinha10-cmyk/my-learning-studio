# Register of uncovered ground

25 October 2026. One row for each thing the sources give and the notes do not. The audit that produced these rows is `tools/coverage_audit.py`, and the reading of it is `work/COVERAGE.md`.

A row is closed only when the subject has a section of its own in a page, sourced, of the length the home page carries elsewhere, and `python3 tools/coverage_audit.py --gaps --strict` reports `TREATED` for it. A passing mention does not close a row.

## 0. The state of a row, and the four states a recheck may return

**25 October rows are a snapshot and some of them are already stale.** One is proved: G-28 is recorded as absent and page 17 treats Article 224A in full, naming the Constitution (Fifteenth Amendment) Act, 1963 and the rise of the retirement age from 60 to 62. Two more were re-homed on 1 November, G-02 to page 17 and G-10 to page 24, because their substantive treatments sit there and the register had them on 25.

So a row is no longer classified by a reading of the register. It is classified by a measurement, and the measurement returns one of four states:

| State | What it means, and what follows |
|---|---|
| `TREATED` | present on the registered home page, sourced, with a station of its own. The row closes on the audit tool and not on a reading |
| `TREATED ELSEWHERE` | present in the book, on a page the register does not name. **The register home is amended or the primary link is recorded before any production row is issued.** No content is written |
| `PARTIAL` | named on the home page and not developed. Content is written |
| `ABSENT` | not found on the home page and not found in the rest of `polity/book/src`. Content is written |

The rule that follows from it: **search the registered home first and the whole source tree second**, never the home alone, and never trust this file's state column without re-measuring it. The recheck is written to `polity/work/GAP-RECHECK-01.tsv` and its three counts are printed in the round report.

## 1. Subjects with no treatment

| ID | Subject | Home page | Source chapter and pages | State on 25 October, snapshot, re-measure before use | Closes with |
|---|---|---|---|---|---|
| G-01 | Consumer commissions | 25 | 37, 516-521 | passing mention | P-25 |
| G-02 | Lok Adalats, family courts, permanent Lok Adalats | 17 | 38, 522-533 | treated on 17 at 16.14, absent on 25 | P-17, primary link recorded |
| G-03 | Co-operative societies and Part IXB | 21 | 73, 750-755 | passing mention | P-21 |
| G-04 | Indian Parliamentary Group | 13 | 25, 396-399 | absent | P-13 |
| G-05 | State Human Rights Commission | 24 | 58, 669-672 | absent | P-24 |
| G-06 | National Commission for Protection of Child Rights | 24 | 60, 679-686 | absent | P-24 |
| G-07 | National Commission for Minorities | 24 | 61, 687-689 | absent | P-24 |
| G-08 | National Investigation Agency | 24 | 67, 715-718 | absent | P-24 |
| G-09 | National Disaster Management Authority | 24 | 68, 719-723 | absent | P-24 |
| G-10 | Bar Council of India | 24 | 69, 724-730 | treated on 24 at 23.11, absent on 25 | P-24, primary link recorded |
| G-11 | Law Commission of India | 24 | 70, 731-736 | absent | P-24 |
| G-12 | National Commission to Review the Working of the Constitution | 27 | 90, 853-866 | absent | P-27 |
| G-13 | Role of regional parties | 26 | 80, 796-798 | absent | P-26 |
| G-14 | Pressure groups | 27 | 87, 835-839 | absent | P-27 |
| G-15 | Voting behaviour | 26 | 84, 821-824 | absent | P-26 |
| G-16 | National integration | 27 | 88, 840-844 | absent | P-27 |
| G-17 | Official language, Part XVII | 27 | 74, 756-762 | passing mention | P-27 |
| G-18 | Coalition government | 26 | 85, 825-829 | passing mention | P-26 |
| G-19 | Corrupt practices under the Act of 1951 | 26 | 82, 807-810 | absent | P-26 |
| G-20 | Special provisions, Articles 371A to 371J | 22 | 78, 782-789 | absent | P-22 |
| G-21 | Contracts and suits, Articles 299 and 300 | 27 | 76, 771-776 | passing mention | P-27 |

## 2. Facts absent inside treated subjects

These are not missing subjects. They are facts that a page which does treat the subject has left out.

| ID | Fact | Home page | Present state |
|---|---|---|---|
| G-22 | The Second Schedule: the emoluments of the President, the Governors, the presiding officers, the judges and the Comptroller and Auditor General | 12, 13, 16, 17 | the Schedule is never named and no figure is given |
| G-23 | The strength of the Lok Sabha, 545, and its composition of 530, 13 and 2 | 13 | the Rajya Sabha strength of 250 is stated; the Lok Sabha figure is not |
| G-24 | The 26th Amendment, the abolition of privy purses | 12 | absent |
| G-25 | Sindhi, the 21st Amendment | 27 | absent |
| G-26 | Bodo, Dogri, Maithili and Santhali, the 92nd Amendment | 27 | absent |
| G-27 | Article 244A, autonomous state within Assam, the 22nd Amendment | 22 | absent |
| G-28 | Article 224A, retired judges sitting in a High Court | 17 | absent |
| G-29 | Article 335, the claims of the Scheduled Castes and Tribes to services | 09, 23 | absent |
| G-30 | Article 371J, the Hyderabad Karnataka region, the 98th Amendment | 22 | absent |
| G-31 | Article 129 and Article 215, contempt jurisdiction named by article | 16, 17 | the power is stated; the article is not |
| G-32 | Article 122 and Article 212, the bar on inquiry by courts | 13, 15 | absent |
| G-33 | Article 105 and Article 194, privileges named by article | 13, 15 | the privileges are discussed; the articles are not |

## 3. Depth not yet audited

The register above measures names. Three areas were assigned to a page, are named there, and have not been checked sentence by sentence against the source. They are recorded so that the audit is not mistaken for a certificate.

| ID | Area | Home page | Source pages | Why it is open | Phrases the row is measured by |
|---|---|---|---|---|---|
| G-34 | Parliament, at 55 words per source page | 13 | 23, 313-379 and 24, 380-395 | 67 pages of source were written in 4,797 words. The committees are listed; the working of each is not. | phrases: Public Accounts Committee; Departmentally Related Standing Committees; Committee on Public Undertakings |
| G-35 | Supreme Court, at 63 words per source page | 16 | 26, 400-416 | the jurisdictions are complete; the case law of the court after 2021 is not. | phrases: Electoral Bonds; Sita Soren; Article 370 |
| G-36 | Non-constitutional bodies at 17 words per source page | 24 | 56 to 71 | the ratio alone shows that the fourteen chapters are summarised, not written. | phrases: Lokpal; National Human Rights Commission; Central Vigilance Commission |

## 4. Deliberate exclusions

Recorded so that they are not counted as gaps on a later reading.

| Excluded | Reason |
|---|---|
| Laxmikanth chapter 89, Foreign Policy | General Studies paper II, international relations. Not a gap in the polity course. |
| Part VII, Article 238 | repealed by the 7th Amendment in 1956. The repeal is stated; there is no subject left. |
| Articles 369 to 392, temporary and transitional provisions | spent by 1950 and by the reorganisation of 1956. Article 370 and Article 371 are treated; the remainder has no operative content. |
| The two hundred and more article numbers in Parts V and VI that state procedure | the doctrine each carries is written in prose. Where a number is examined, the number is given. This is a citation question, not a gap, except where §2 records it. |

## 5. Chapter 01, closed on 25 October 2026

The master directive of this date listed six structural pillars and seven regional events for chapter 01. The audit below records what was already present and what was added. Sources marked with the double dagger are additions outside the supplied PDFs, recorded with their instrument.

| Item in the directive | State before | Action | Where it now stands |
|---|---|---|---|
| Section 87 of 1833 against Article 16(2) | Section 87 present, Article 16 absent from the chapter | Added a paragraph on the two texts, the grounds each names, and Article 32 as the remedy the 1833 clause lacked | §1.8, `01a` |
| The 1919 transfer of the Secretary of State's salary to British funds | present in the demands ledger and the 1919 table | no change | §1.14, §1.18C |
| Section 93 of 1935 against Article 356 | one sentence in the CAD passage | Added a five point comparison: who acts, the ground, the check, the duration, what may be done; and the Bommai propositions | §1.19 |
| The ladder of self-government | eight rungs, L0 to L7, present | no change | §1.9B, §1.31 |
| James Wilson and the reform of 1860 | absent: no income tax, no paper currency, no audit reform | Added §1.10B: the deficit, the first budget of February 1860, Act XXXII of 1860, the licence tax, the paper currency, the reform of audit, and Articles 112, 265, 266 and 148 as successors ‡ | new §1.10B |
| The Supreme Court of 1774 against the Federal Court of 1937 | both present, the advisory jurisdiction of 1937 given | no change | §1.2, §1.17, §1.19A |
| Tilka Manjhi, 1784 | absent | Added with the killing of Cleveland and the execution at Bhagalpur ‡ | new §1.12D |
| Santhal hul, 1855, and Act XXXVII | one clause, no statute | Added the rising, the Eden inquiry, Act XXXVII of 1855, the non-regulation district, and the Schedule of 1874 in which it appears ‡ | §1.12D |
| Birsa Munda, 1899 to 1900, and the tenancy Act of 1908 | absent | Added the Ulgulan, the dates, the khuntkatti tenure, and the Act of 1908 ‡ | §1.12D |
| Genesis of the Fifth and Sixth Schedules | absent: Article 244 and both Schedules were not named anywhere in the book | Added the 1935 excluded areas, the two sub-committees of 1947, the five features of the Fifth Schedule, the Sixth Schedule, Article 244A, PESA 1996 and the Forest Rights Act 2006 | §1.12D, with a new figure |
| The 1857 martyrs of Jabalpur | present, with the 1857 storm centres | no change | §1.23 |
| Jabalpur Flag Satyagraha against Article 19(1)(a) and Naveen Jindal | event present, article and case absent | Added both | §1.23 |
| Betul Jungle Satyagraha against the Forest Rights Act | event present, statute absent | Added the Act of 2006 and the grievance of 1930 | §1.23 |
| Charan Paduka against the merger and the Act of 1956 | present | no change | §1.23 |

### What was already present when the directive arrived

The directive reads in places as a specification of work still to be done. Six of its items were
already in the chapter and were left alone: the 1919 transfer of the Secretary of State's salary, the
ladder of self-government in eight rungs, the five parties of the room of 1773, the storm centres of
1857 including the execution of Shankar Shah and Raghunath Shah at Jabalpur, the Flag Satyagraha of
1923, and Charan Paduka in 1931.

### The seven parties plate

The plate supplied as `polity/figures/01-parliament-actors-1773.svg` was not usable as it stood. It
carried a figure of 10 million dead in the famine of 1770 and a claim that Warren Hastings forced the
Amending Act of 1786, both unsupported by any source in `resource/`, and it set its text inside a
`<style>` block, which the house rules forbid in a figure. It was replaced by a figkit plate drawn from
the record of the two committees of 1772, with eight cards, the last of them recording who was not in
the room. The old file is left in `polity/figures/` and is not linked from any page.

### Two items not implemented

**The Prelims Trap and Mains Analytical Angle boxes after every Act.** The instruction conflicts with
the register rule against examination vocabulary, which `work/REGISTER.md` records and which the reader
required on 25 October. The equivalent content is in the chapter already, in the `For the paper` line
that closes each Act. If the reader wants the box restored, it is a change of rule and not of facts,
and it should be decided before it is applied to twenty two pages.

**The 33 images.** They were in the repository unused, at `image repo/01 chapter/`. On 25 October
the reader directed that they be used as plates beside the drawn figures, one per event, with the name
and the post in the caption rather than painted on the picture. That is now done: the thirty three
plates are converted to WebP at 1,200 pixels and 6.85 MB, filed in `polity/assets/img/01-pNN-*.webp`,
registered in `tools/events_curated.py` and `tools/figures_all.py` with a caption that carries the
names, the offices and the dates, and placed in the section that treats the event. Every caption ends
with the word Reconstruction, because none of them is a contemporary drawing. Two of the plates are
duplicates of scene prompts already in the chapter (the Constituent Assembly and the Poona Pact) and
are used for a second moment of the same event, the first sitting and the adoption.

**Two paragraphs added with the plates.** Two of the plates carry an event the chapter named only in
passing, so the text was written to meet the plate. In §1.2 a paragraph now records the parliamentary
route: Burgoyne's select committee of 1772, the Company's request for a loan, the 1.4 million pounds
granted with conditions, and the bill carried in the spring of 1773 under Lord North. In §1.12B a
paragraph now records the Ilbert Bill of 1883, the bar it would have removed in the district courts,
the European agitation against it, and the compromise of January 1884 on the jury. Both are flagged,
because neither is stated in the supplied pages.

**The two boxes.** The reader directed that the boxes be added only where the chapter has nothing of
the kind, and then at the end of the chapter. The chapter already carries the equivalent twice: §1.21
is a table of recurring errors with the ground on which each pair is confused, and §1.22 is a model
answer with the reasoning set out. Nothing was added, and the directive is satisfied by the existing
sections.

### The decision, taken on 25 October 2026

The reader answered both questions in the same turn: the images are used as plates beside the drawn
figures, with the name and the post in the caption; and the boxes are added only where nothing of the
kind exists, and then once at the end of the chapter. Both answers are implemented or, in the second
case, found to be already met. Chapter 01 is closed.

## 6. Page 24 closed on 25 October 2026

The page was rewritten against Laxmikanth chapters 56 to 71, printed pages 653 to 745. It now runs to
7,569 words of prose in sixteen sections, from the classification of a body by the instrument that
creates it to the two windows of current affairs, with ten plates, a comparison of the Planning
Commission and the NITI Aayog, the appointment and jurisdiction plates for the Human Rights
Commission, the Lokpal and the Central Bureau of Investigation, the three levels of disaster
management, the report to Act pipeline of the Law Commission, and the freeze on seats from 1971 to
2026. The register stands at 0.0 and the build and the diagram check are clean.

Seven rows of this register were closed by the page: the State Human Rights Commissions, the
Commission for Protection of Child Rights, the Commission for Minorities, the National Investigation
Agency, the National Disaster Management Authority, the Bar Council of India and the Law Commission.
Two items of the plan were not carried in full. The current affairs window after 2024 carries two
items that beyond the supplied pages and are flagged with the double dagger. The figures of the
National Human Rights Commission and the National Commission for Protection of Child Rights are
stated as the Act of 2019 and the Act of 2005 give them, and the tenure of a member of the
Information Commission is described as what the Central Government prescribes, because the Act of 2019
removed the fixed term.
