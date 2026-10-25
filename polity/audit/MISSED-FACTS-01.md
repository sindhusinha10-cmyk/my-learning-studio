# Missed facts, Chapter 01

Auditor's register of facts that belong in the chapter and are not in it.
Measured 26 October 2026 against `polity/01-historical-background.html` and
`polity/01b-crown-rule.html` at `8d2f6ac`. Companion to `FINAL-AUDIT-01.md`,
which scores the chapter; this file lists what is missing from it.

The machine readable version is `polity/work/01/29-missed-facts.csv`, built by
`polity/audit/prototypes/missed_facts.py`. The scan is repeatable: run the
script, compare the count, and no row here has to be trusted on my word.

## 1. What was checked, and how to read a verdict

241 facts were probed. Each probe is a pattern specific enough that a hit
means the fact is really on the page: a name, a date, a section number, a
phrase. Tags were stripped and whitespace collapsed first, so text inside a
plate counts as present, which is the generous way to test.

| Word | Meaning |
|---|---|
| absent | zero hits. The fact is not in the prose, the tables, the plates or the captions |
| thin | one or two hits. Named once and not treated, which is often worse than absent because it looks covered |
| worked | three or more hits, and the fact is doing work |

Two cautions, both honest. A zero can be a spelling variant that the probe did
not anticipate: `Nana Sahib` returned zero until the probe was widened to
`Nana Saheb`, and `Madras in 1639` returned zero until the probe was widened from
`Fort St George`. Every absent row below has therefore been checked a second
time against a looser pattern, and the four rows that failed that check were
corrected and are no longer in the list. A `worked` verdict with a high count can
also be generous where the probe was a common word.

The three verdicts, by group:

| Group | Checked | Absent | Thin |
|---|---|---|---|
| A. Before 1773 | 24 | 11 | 2 |
| B. 1773 | 9 | 3 | 3 |
| C. 1781 | 5 | 1 | 0 |
| D. 1784 and 1786 | 7 | 1 | 1 |
| E. 1793 | 7 | 2 | 0 |
| F. 1813 | 6 | 1 | 0 |
| G. 1833 | 7 | 0 | 1 |
| H. 1853 | 5 | 0 | 1 |
| I. 1857 | 17 | 5 | 3 |
| J. 1858 Act | 5 | 0 | 0 |
| K. Codes | 8 | 2 | 2 |
| L. 1861 | 6 | 0 | 1 |
| M. 1870 to 1909 | 12 | 0 | 4 |
| N. 1919 | 8 | 0 | 0 |
| O. 1927 to 1932 | 11 | 1 | 1 |
| P. 1935 | 8 | 0 | 1 |
| Q. 1940 to 1950 | 17 | 2 | 0 |
| R. The graft | 12 | 5 | 3 |
| S. Movements | 30 | 18 | 4 |
| S. Women | 15 | 13 | 1 |
| T. Madhya Pradesh | 22 | 4 | 3 |
| **Total** | **241** | **69** | **31** |

## 2. The thirty that matter most

Each of these is examinable, belongs to a section that already exists, and is
not there. Priority P1 in the scan.

| Missing fact | Why it matters | Home |
|---|---|---|
| 1670 charter, right to coin money and command troops | The charter that let the Company coin money and keep troops, which is the legal seed of a state inside a state. One line. | `s1-0` |
| 1694 Act, the interlopers' parallel trade | The Act that broke the monopoly once, and the reason 1773 had to restore it. Without 1694 the monopoly looks natural instead of granted. | `s1-0` |
| 1712 charter confirmed after the union with Scotland | The monopoly's second lease, granted after the union. Closes the gap between 1698 and 1773. | `s1-0` |
| the four councillors, Clavering, Monson, Barwell, Francis | The failure of 1773 is a story about four named men in one room. The chapter gives the arithmetic and not the men, so the deadlock reads as abstract. | `s1-2` |
| appeal to the Privy Council above 1,000 pagodas | A standard prelims number, and the first rung of the ladder to Article 136. | `s1-2` |
| the Permanent Settlement of 1793 | The largest fiscal decision of the period, and the chapter teaches revenue without it. Zamindari and ryotwari are both at zero. | `s1-5` |
| Mangal Pandey, Barrackpore, 29 March 1857 | The first date of the revolt. The chapter starts at Meerut on 10 May and leaves six weeks unexplained. | `s1-10` |
| Begum Hazrat Mahal, Lucknow | The one ruling woman of 1857, and the Awadh grievance that the annexation of 1856 created. | `s1-10` |
| Hugh Rose in Central India, Jhansi and Gwalior, 1858 | The Central India column is the province's link to 1857 and it is missing entirely: no Rose, no Jhansi campaign, no Gwalior. | `s1-10` |
| Dharasana, May 1930, and Sarojini Naidu | The second half of the Salt March, led by a woman, and the answer to the question of how non-violence was tested. | `s1-15` |
| the interim government, September 1946 | The government between the Cabinet Mission and the transfer. The chapter jumps from the mission to Mountbatten. | `s1-18` |
| Article 105 against the 1919 privileges | Parliamentary privilege grafted from the 1919 council. A standing graft question that the chapter's own method would answer in five lines. | `s1-19` |
| Article 194, the state legislature's privileges | The same power in the states, always asked with Article 105 as a pair. | `s1-19` |
| Article 361, the President and Governors shielded | The immunity of the head of state, grafted from the protection the 1935 Act gave the Governor-General. | `s1-19` |
| Article 280, the Finance Commission, from the 1935 assignments | The chapter names the 1935 assignment machinery and then drops the article that carries it. One row of the graft table. | `s1-19` |
| the 80th Amendment of 2000 and the Fifteenth Finance Commission | The current devolution fact an MPPSC paper asks by name. One sentence in the graft. | `s1-19` |
| the Khilafat movement, 1919 to 1924 | Half of the 1920 to 1922 movement the editor named. Khilafat and Non-Cooperation are at zero and one. | `s1-14` |
| Chauri Chaura, 5 February 1922 | Why Non-Cooperation was withdrawn. Without it the withdrawal has no cause and the 1922 turn is unexplained. | `s1-14` |
| Champaran, 1917 | The first satyagraha, the indigo clause and the inquiry that made the method. Its absence is the single largest omission in the chapter. | `s1-12B` |
| Kheda, 1918 | The revenue principle, and the first campaign in which women were enrolled in numbers. | `s1-12B` |
| Bardoli, 1928 | The no-revenue campaign, the Bardoli inquiry and the line from Patel to 1930. | `s1-12B` |
| the Moplah rebellion, 1921 | The rising that gave the communal reading of 1921 its evidence, and the counter-argument that has to be stated to answer it. | `s1-12B` |
| Eka or Eki, 1921 | The tribal non-cooperation of the United Provinces, used by both the UP and the MP papers. | `s1-12B` |
| Begum Hazrat Mahal | Counted twice in this scan, once under 1857 and once under women. One page answers both. | `s1-10` |
| Sarojini Naidu | Congress president in 1925 and the leader at Dharasana. Named in the brief and absent from the chapter. | `s1-15` |
| Annie Besant, Home Rule and the Congress presidency 1917 | President in 1917, founder of the Home Rule League, and the reason 1919 had to answer something organised. | `s1-12B` |
| the Sagar and Narmada territories, 1818 | The acquisition that made the province possible, and the first MP row in any register. | `s1-23` |
| Jawahar Singh Bundela of Chanderi, 1842 | The province's own rising fifteen years before 1857, and the one the MPPSC paper uses. | `s1-23` |
| S.B. Tambe and the first dyarchy ministry, 1920 | The first Indian minister under dyarchy in the province. The chapter explains dyarchy and drops the man who worked it at home. | `s1-23` |
| Sunderlal and Nathuram Modi | The organisers of the 1923 flag satyagraha. The event is mentioned and the men are not named. | `s1-23` |

The register carries 39 further absences at P2 and P3, and
31 rows that are named once and never treated. Both are listed in full,
in sections 3 and 4, so nothing here depends on the headline.

## 3. Every absent fact, by station

**A. Before 1773**, 11 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| 1609 charter made perpetual | absent | 0 | P2 | `s1-0` |
| Sir Thomas Roe embassy to Jahangir, 1615 | absent | 0 | P2 | `s1-0` |
| Bombay to the Company in 1668 for ten pounds a year | absent | 0 | P2 | `s1-0` |
| 1670 charter, right to coin money and command troops | absent | 0 | P1 | `s1-0` |
| Job Charnock, Calcutta, 1690 | absent | 0 | P2 | `s1-0` |
| 1694 Act, the interlopers' parallel trade | absent | 0 | P1 | `s1-0` |
| 1698 New Company | absent | 0 | P2 | `s1-0` |
| Godolphin's award, the two companies united, 1708 | absent | 0 | P2 | `s1-0` |
| 1712 charter confirmed after the union with Scotland | absent | 0 | P1 | `s1-0` |
| the French rivalry and Dupleix in the Carnatic, 1740s to 1760 | absent | 0 | P2 | `s1-1` |
| the Black Hole story and how it was used | absent | 0 | P3 | `s1-1` |

**B. 1773**, 3 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the four councillors, Clavering, Monson, Barwell, Francis | absent | 0 | P1 | `s1-2` |
| appeal to the Privy Council above 1,000 pagodas | absent | 0 | P1 | `s1-2` |
| the Francis duel of 1779 | absent | 0 | P3 | `s1-2` |

**C. 1781**, 1 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Act indemnified Impey | absent | 0 | P2 | `s1-3` |

**D. 1784 and 1786**, 1 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the distinction between political and commercial business | absent | 0 | P2 | `s1-4` |

**E. 1793**, 2 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Permanent Settlement of 1793 | absent | 0 | P1 | `s1-5` |
| the zamindari and the ryotwari settlement | absent | 0 | P2 | `s1-5` |

**F. 1813**, 1 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Vellore mutiny of 1806 as the warning | absent | 0 | P2 | `s1-7` |

**I. 1857**, 5 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Mangal Pandey, Barrackpore, 29 March 1857 | absent | 0 | P1 | `s1-10` |
| Begum Hazrat Mahal, Lucknow | absent | 0 | P1 | `s1-10` |
| the siege of Delhi and John Nicholson | absent | 0 | P2 | `s1-10` |
| Hugh Rose in Central India, Jhansi and Gwalior, 1858 | absent | 0 | P1 | `s1-10` |
| the Peel Commission on the army, 1859 | absent | 0 | P2 | `s1-10` |

**K. Codes**, 2 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Indian Contract Act, 1872 | absent | 0 | P2 | `s1-11` |
| the Specific Relief Act, 1877 | absent | 0 | P3 | `s1-11` |

**O. 1927 to 1932**, 1 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Dharasana, May 1930, and Sarojini Naidu | absent | 0 | P1 | `s1-15` |

**Q. 1940 to 1950**, 2 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the August Offer, 1940 | absent | 0 | P2 | `s1-18` |
| the interim government, September 1946 | absent | 0 | P1 | `s1-18` |

**R. The graft**, 5 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Article 105 against the 1919 privileges | absent | 0 | P1 | `s1-19` |
| Article 194, the state legislature's privileges | absent | 0 | P1 | `s1-19` |
| Article 361, the President and Governors shielded | absent | 0 | P1 | `s1-19` |
| Article 280, the Finance Commission, from the 1935 assignments | absent | 0 | P1 | `s1-19` |
| the 80th Amendment of 2000 and the Fifteenth Finance Commission | absent | 0 | P1 | `s1-19` |

**S. Movements**, 18 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Khilafat movement, 1919 to 1924 | absent | 0 | P1 | `s1-14` |
| Chauri Chaura, 5 February 1922 | absent | 0 | P1 | `s1-14` |
| Champaran, 1917 | absent | 0 | P1 | `s1-12B` |
| Kheda, 1918 | absent | 0 | P1 | `s1-12B` |
| Bardoli, 1928 | absent | 0 | P1 | `s1-12B` |
| the Moplah rebellion, 1921 | absent | 0 | P1 | `s1-12B` |
| Eka or Eki, 1921 | absent | 0 | P1 | `s1-12B` |
| the Sannyasi and Fakir resistance, 1760s | absent | 0 | P3 | `s1-1` |
| the Ghadar party, 1913 | absent | 0 | P2 | `s1-12B` |
| the AITUC, 1920 | absent | 0 | P2 | `s1-12B` |
| the Communist Party of India, 1925 | absent | 0 | P2 | `s1-12B` |
| Kakori, 1925 | absent | 0 | P3 | `s1-12B` |
| the Indian Association, 1876 | absent | 0 | P2 | `s1-12B` |
| the Servants of India Society, 1905 | absent | 0 | P2 | `s1-12B` |
| the Justice Party, 1917 | absent | 0 | P3 | `s1-12B` |
| the Hindu Mahasabha | absent | 0 | P3 | `s1-12B` |
| the Congress Socialist Party, 1934 | absent | 0 | P2 | `s1-12B` |
| the Forward Bloc, 1939 | absent | 0 | P2 | `s1-12B` |

**S. Women**, 13 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Begum Hazrat Mahal | absent | 0 | P1 | `s1-10` |
| Sarojini Naidu | absent | 0 | P1 | `s1-15` |
| Annie Besant, Home Rule and the Congress presidency 1917 | absent | 0 | P1 | `s1-12B` |
| Kasturba Gandhi | absent | 0 | P2 | `s1-12B` |
| Kamaladevi Chattopadhyay | absent | 0 | P2 | `s1-15` |
| Amrit Kaur | absent | 0 | P2 | `s1-19` |
| Hansa Mehta | absent | 0 | P2 | `s1-19` |
| Sucheta Kripalani | absent | 0 | P2 | `s1-18` |
| Durgabai Deshmukh | absent | 0 | P2 | `s1-18` |
| Aruna Asaf Ali and the 1942 underground | absent | 0 | P2 | `s1-18` |
| Matangini Hazra, shot 1942 | absent | 0 | P3 | `s1-18` |
| Usha Mehta and the secret Congress radio | absent | 0 | P3 | `s1-18` |
| Bhikaiji Cama and the flag raised at Stuttgart, 1907 | absent | 0 | P3 | `s1-12B` |

**T. Madhya Pradesh**, 4 absent

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Sagar and Narmada territories, 1818 | absent | 0 | P1 | `s1-23` |
| Jawahar Singh Bundela of Chanderi, 1842 | absent | 0 | P1 | `s1-23` |
| S.B. Tambe and the first dyarchy ministry, 1920 | absent | 0 | P1 | `s1-23` |
| Sunderlal and Nathuram Modi | absent | 0 | P1 | `s1-23` |

## 4. Named once and never treated

These are the dangerous ones. A reader who meets `1870` in a list believes the
Act of 1870 has been taught. It has been indexed.

**A. Before 1773**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Fort St George, Madras, 1639 | thin | 2 | P2 | `s1-0` |
| 1767 agreement, four lakh a year to Parliament | thin | 1 | P2 | `s1-1` |

**B. 1773**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| assent 10 June 1773 | thin | 1 | P2 | `s1-2` |
| Governor-General barred from overruling the majority | thin | 1 | P2 | `s1-2` |
| council deadlock and the failure of the Act | thin | 2 | P2 | `s1-2` |

**D. 1784 and 1786**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Secret Committee of three directors for secret orders | thin | 2 | P1 | `s1-4` |

**G. 1833**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| slavery to be abolished, and the Act of 1843 that did it | thin | 2 | P2 | `s1-8` |

**H. 1853**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| six new legislative members | thin | 1 | P2 | `s1-9` |

**I. 1857**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Kunwar Singh in Bihar | thin | 2 | P2 | `s1-10` |
| the army reorganised, one European to two Indian, artillery kept | thin | 2 | P1 | `s1-10` |
| the cost of the revolt and the debt it added | thin | 2 | P2 | `s1-10` |

**K. Codes**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Sadr courts abolished | thin | 1 | P3 | `s1-11` |
| the Transfer of Property Act, 1882 | thin | 1 | P3 | `s1-11` |

**L. 1861**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Council of India Act of 1869 reduced the council to ten | thin | 1 | P2 | `s1-11` |

**M. 1870 to 1909**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Act of 1870 and the nomination of Indians | thin | 1 | P2 | `s1-12` |
| the Royal Titles Act, 1876, Queen Empress | thin | 2 | P2 | `s1-12` |
| the Vernacular Press Act, 1878 | thin | 1 | P2 | `s1-12B` |
| the Congress of 1885, Bombay, W.C. Bonnerjee, seventy two delegates | thin | 1 | P1 | `s1-12B` |

**O. 1927 to 1932**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Joint Select Committee, Linlithgow, 1933 to 1934 | thin | 2 | P1 | `s1-17` |

**P. 1935**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the three lists and their counts | thin | 1 | P1 | `s1-17` |

**R. The graft**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Article 246 and the three lists of 1950 | thin | 2 | P1 | `s1-19` |
| Article 266, the Consolidated Fund, from the 1935 sections | thin | 1 | P1 | `s1-19` |
| Article 326, adult suffrage, against the 1935 franchise | thin | 2 | P1 | `s1-19` |

**S. Movements**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Home Rule movement, 1916 | thin | 1 | P1 | `s1-12B` |
| the Rampa rebellion, 1922 to 1924 | thin | 1 | P2 | `s1-12B` |
| the Bhil risings of the 1880s | thin | 1 | P2 | `s1-12B` |
| the Self Respect Movement | thin | 2 | P3 | `s1-12B` |

**S. Women**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| Subhadra Kumari Chauhan | thin | 1 | P2 | `s1-12B` |

**T. Madhya Pradesh**

| Fact | State | Hits | Priority | Home |
|---|---|---|---|---|
| the Bhonsla house of Nagpur and Appa Sahib, 1817 | thin | 2 | P1 | `s1-23` |
| Bhima Nayak and Tantya Bhil in Nimar | thin | 1 | P1 | `s1-23` |
| the Tripuri session, 1939, Bose against Pattabhi Sitaramayya | thin | 2 | P1 | `s1-23` |

## 5. What is genuinely present

Do not rebuild these. The scan returned them as worked, and several are strong:
the charter of 1600, the firman of 1717, Plassey, Buxar, the Treaty of Allahabad
and the dual government, the famine of 1770, the 1772 loan, Impey and the
Supreme Court, Nandakumar and Cossijurah, the Board of Control, the 1786
override, the twenty year renewal, the Cornwallis Code, 1813 on tea and on one
lakh for education, Macaulay and the Law Commission, section 87, the 1855
examination and Tagore, Meerut and the cartridges and the doctrine of lapse,
Bahadur Shah, Tantia Tope, the Queen's Proclamation and religious neutrality, the
Council of India of fifteen, the Penal Code, the High Courts, the portfolio
system, the ordinance clock, the 1892 budget question, the Scheduled Districts
Act, the Simon Commission, the Nehru Report, Lahore and 26 January 1930, the
Poona Pact, the White Paper, Linlithgow, the Federal Court, the three lists in
outline, the Cabinet Mission, the Radcliffe award, Articles 372 and 395, and the
whole lineage method of section 1.19A.

## 6. Direct and indirect

The editor asked for both, so the register separates them.

**Direct**, meaning a fact of the chapter's own subject, absent from it:
the 1694 and 1712 charters, the four councillors of 1773, the 1,000 pagoda
appeal, the 1786 station, the Permanent Settlement, Mangal Pandey, Hazrat Mahal,
Hugh Rose, the interim government, the six movements, the graft of Articles 105,
194, 361 and 280, and the four MP rows.

**Indirect**, meaning a fact from the neighbouring subject that a candidate needs
in order to answer a Chapter 01 question: the French in the Carnatic, the code
family of the 1860s and 1870s, the AITUC and the Communist Party, the HSRA and
Bhagat Singh, the Justice Party and the Self Respect Movement, the 80th
Amendment, the Fifteenth Finance Commission, and the nineteen women whose
campaigns bracket the statutes.

The rule is not that every indirect fact becomes a section. It is that a fact
which a Chapter 01 question needs in order to be answered correctly is either in
the chapter or in the register with a pointer.

## 7. The shape of the gap

The absences are not scattered. They fall in five bands, and the bands are
exactly where the chapter stops being a history and becomes a statute list.

1. **Before 1757.** Eleven of the twenty four facts in group A are absent, and
the missing ones are the charters that gave the Company its powers. The chapter
opens at Plassey and treats the first hundred and fifty years as background.
2. **Revenue.** The diwani is worked and the settlement is not. No Permanent
Settlement, no zamindari, no ryotwari, and the fiscal pillar dies at 1858.
3. **The revolt as a set of people.** Meerut and the doctrine of lapse are in,
Mangal Pandey, Hazrat Mahal, Rose, Nicholson, Peel and the army ratio are out.
4. **The movements and the women.** Eighteen of thirty movement facts and
thirteen of fifteen named women are absent. This is the editor's core demand.
5. **The graft's second half.** The ordinance, 311, 352, 356 and 358 are traced;
privilege, immunity, the purse and the devolution are not.

The province is its own sixth band: the section exists and runs 3,696 words, and
four of the twenty two rows are missing, including the two that predate 1857 and
the two names the flag satyagraha is remembered by.

## 8. What to do with this file

Hand it to the implementor with the master brief. It is already shaped as work:
each row names a fact, a home section and a priority. The order that costs least
for what it gains:

1. The two P1 items that are one sentence each: Mangal Pandey and the pagoda
   threshold, then the three 1773 councillors.
2. The six movements with their seven field pages, which is stage 4 of the brief
   and the largest single gain in the chapter.
3. The nineteen women as rows in the movement register, each with a date.
4. The four graft rows and the fiscal tail, one table.
5. The MP four, then the P2 and P3 rows as they fall due in their own stations.

A re-run of `missed_facts.py` after each stage is the proof of work. The target
is not zero: some rows are deliberately out of scope, and each of those should be
moved to an exclusion list with a reason rather than deleted from the scan.

