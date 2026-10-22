# Laxmikanth 8th edition — page index

The book is in the repo (`polity/resource/Laxmikant 8th edition …pdf`, 1,186 pages, text-extractable). Use it as the **base text for wording**: where our chapter says something Laxmikanth also says, his sentence is the one to keep, trimmed. Everything else (judgments after 2021, statistics, Mains framing) comes from the layers below him.

**How to read a page.** `pypdf` page indices are **14 lower** than the printed page numbers (printed 25 = index 11). The table below gives *indices*, so pass them straight to the puller:

```
python3 tools/pull_source.py laxmikanth --pages 113-125
```

## Our chapter → Laxmikanth chapter

| Our chapter | Laxmikanth ch. | Pull these pages |
|---|---|---|
| `01 historical-background` | **1** Historical Background (11–24) | `--pages 11` |
| `02 making-of-constitution` | **2** Making of the Constitution (25–41) | `--pages 25` |
| `03 elite-document` | **3** Concept of the Constitution (42–47), **4** Salient Features of the Constitution (48–70) | `--pages 42, 48` |
| `04 mains-answer` | **4** Salient Features of the Constitution (48–70), **91** Landmark Judgements (867–893) | `--pages 48, 867` |
| `05 preamble` | **5** Preamble of the Constitution (71–78) | `--pages 71` |
| `06 citizenship` | **7** Citizenship (96–112) | `--pages 96` |
| `07 union-and-territories` | **6** Union and Its Territory (79–95), **41** Union Territories (573–579) | `--pages 79, 573` |
| `08 fundamental-rights` | **8** Fundamental Rights (113–159) | `--pages 113` |
| `09 dpsp` | **9** Directive Principles of State Policy (160–173), **10** Fundamental Duties (174–178) | `--pages 160, 174` |
| `10 amendment-basic-structure` | **11** Amendment of the Constitution (179–183), **12** Basic Structure of the Constitution (184–191) | `--pages 179, 184` |
| `11 system-of-government` | **13** Parliamentary System (192–198), **14** Federal System (199–206), **95** World Constitutions (935–960) | `--pages 192, 199, 935` |
| `12 union-executive` | **18** President (262–286), **19** Vice-President (287–293), **20** Prime Minister (294–300), **21** Central Council of Ministers (301–309), **22** Cabinet Committees (310–312) | `--pages 262, 287, 294, 301, 310` |
| `13 union-legislature` | **23** Parliament (313–379), **24** Parliamentary Committees (380–395), **25** Indian Parliamentary Group (396–399) | `--pages 313, 380, 396` |
| `14 state-executive` | **30** Governor (438–454), **31** Chief Minister (455–459), **32** State Council of Ministers (460–465) | `--pages 438, 455, 460` |
| `15 state-legislature` | **33** State Legislature (466–493) | `--pages 466` |
| `16 supreme-court` | **26** Supreme Court (400–416), **27** Judicial Review (417–423), **28** Judicial Activism (424–431), **29** Public Interest Litigation (432–437), **36** Tribunals (511–515), **92** Judgements Expanding Fundamental Rights (894–897), **93** Judgements Relating to the Constitution (898–901), **94** Important Doctrines of Constitutional Interpretation (902–934) | `--pages 400, 417, 424, 432, 511, 894, 898, 902` |
| `17 high-courts` | **34** High Court (494–507), **35** State Judiciary (508–510), **37** Consumer Commissions (516–521), **38** Lok Adalats and Other Courts (522–533) | `--pages 494, 508, 516, 522` |
| `18 emergency` | **17** Emergency Provisions (245–261) | `--pages 245` |
| `19 centre-state-relations` | **15** Centre–State Relations (207–236) | `--pages 207` |
| `20 inter-state-relations` | **16** Inter-State Relations (237–244), **72** North Eastern Council (746–749) | `--pages 237, 746` |
| `21 local-government` | **39** Panchayati Raj (534–554), **40** Municipalities (555–572), **73** Co-operative Societies (750–755) | `--pages 534, 555, 750` |
| `22 uts-scheduled-tribal-areas` | **41** Union Territories (573–579), **42** Scheduled and Tribal Areas (580–584), **77** Special Provisions for Certain Classes (777–781), **78** Special Provisions for Some States (782–789) | `--pages 573, 580, 777, 782` |
| `23 constitutional-bodies` | **43** Election Commission (585–589), **44** UPSC (590–594), **45** State PSC (595–599), **46** Finance Commission (600–603), **47** GST Council (604–606), **48** NCSC (607–609), **49** NCST (610–612), **50** NCBC (613–614), **51** Special Officer for Linguistic Minorities (615–617), **52** CAG (618–625), **53** Attorney General (626–628), **54** Advocate General (629–631) | `--pages 585, 590, 595, 600, 604, 607, 610, 613, 615, 618, 626, 629` |
| `24 non-constitutional-bodies` | **56** NITI Aayog (653–663), **57** NHRC (664–668), **58** SHRC (669–672), **59** NCW (673–678), **60** NCPCR (679–686), **61** NCM (687–689), **64** CVC (697–701), **65** CBI (702–706), **66** Lokpal and Lokayuktas (707–714), **67** NIA (715–718), **68** NDMA (719–723), **69** Bar Council of India (724–730), **70** Law Commission (731–736), **71** Delimitation Commission (737–745) | `--pages 653, 664, 669, 673, 679, 687, 697, 702, 707, 715, 719, 724, 731, 737` |
| `25 regulatory-quasi-judicial` | **36** Tribunals (511–515), **37** Consumer Commissions (516–521), **38** Lok Adalats and Other Courts (522–533), **62** CIC (690–692), **63** SIC (693–696) | `--pages 511, 516, 522, 690, 693` |
| `26 elections-rpa` | **79** Political Parties (790–795), **80** Role of Regional Parties (796–798), **81** Elections (799–806), **82** Election Laws (807–810), **83** Electoral Reforms (811–820), **84** Voting Behaviour (821–824), **85** Coalition Government (825–829), **86** Anti-Defection Law (830–834) | `--pages 790, 796, 799, 807, 811, 821, 825, 830` |
| `27 administration-governance` | **75** Public Services (763–770), **76** Rights and Liabilities of the Government (771–776), **87** Pressure Groups (835–839), **88** National Integration (840–844), **90** National Commission to Review the Working of the Constitution (853–866), **55** Constitutional Prescriptions (632–652), **74** Official Language (756–762) | `--pages 763, 771, 835, 840, 853, 632, 756` |

**Unassigned by design:** chapter **89** Foreign Policy (845–852) belongs to GS-II International Relations, not to the polity course. Recorded here so the page count is complete; it is not a gap.

## Chapters with no Laxmikanth home

Two areas of our manifest have no single Laxmikanth chapter and must be assembled:

- **Governance / public policy / e-governance / social justice (Ch 27).** Laxmikanth ch. 75–76, 87–88, 90 give the institutional skeleton only. Substance comes from `vision2021` and `pmf`.
- **Regulatory and quasi-judicial bodies beyond tribunals (Ch 25).** Laxmikanth ch. 36–38 plus 62–63; the sectoral regulators (SEBI, TRAI, CCI, IRDAI) are not in the book at all — they come from `vision2021` and `pmf`.

## The full mapping, chapter by chapter

| Ch. | Title | Pages |
|---:|---|---|
| 1 | Historical Background | 11–24 |
| 2 | Making of the Constitution | 25–41 |
| 3 | Concept of the Constitution | 42–47 |
| 4 | Salient Features of the Constitution | 48–70 |
| 5 | Preamble of the Constitution | 71–78 |
| 6 | Union and Its Territory | 79–95 |
| 7 | Citizenship | 96–112 |
| 8 | Fundamental Rights | 113–159 |
| 9 | Directive Principles of State Policy | 160–173 |
| 10 | Fundamental Duties | 174–178 |
| 11 | Amendment of the Constitution | 179–183 |
| 12 | Basic Structure of the Constitution | 184–191 |
| 13 | Parliamentary System | 192–198 |
| 14 | Federal System | 199–206 |
| 15 | Centre–State Relations | 207–236 |
| 16 | Inter-State Relations | 237–244 |
| 17 | Emergency Provisions | 245–261 |
| 18 | President | 262–286 |
| 19 | Vice-President | 287–293 |
| 20 | Prime Minister | 294–300 |
| 21 | Central Council of Ministers | 301–309 |
| 22 | Cabinet Committees | 310–312 |
| 23 | Parliament | 313–379 |
| 24 | Parliamentary Committees | 380–395 |
| 25 | Indian Parliamentary Group | 396–399 |
| 26 | Supreme Court | 400–416 |
| 27 | Judicial Review | 417–423 |
| 28 | Judicial Activism | 424–431 |
| 29 | Public Interest Litigation | 432–437 |
| 30 | Governor | 438–454 |
| 31 | Chief Minister | 455–459 |
| 32 | State Council of Ministers | 460–465 |
| 33 | State Legislature | 466–493 |
| 34 | High Court | 494–507 |
| 35 | State Judiciary | 508–510 |
| 36 | Tribunals | 511–515 |
| 37 | Consumer Commissions | 516–521 |
| 38 | Lok Adalats and Other Courts | 522–533 |
| 39 | Panchayati Raj | 534–554 |
| 40 | Municipalities | 555–572 |
| 41 | Union Territories | 573–579 |
| 42 | Scheduled and Tribal Areas | 580–584 |
| 43 | Election Commission | 585–589 |
| 44 | UPSC | 590–594 |
| 45 | State PSC | 595–599 |
| 46 | Finance Commission | 600–603 |
| 47 | GST Council | 604–606 |
| 48 | NCSC | 607–609 |
| 49 | NCST | 610–612 |
| 50 | NCBC | 613–614 |
| 51 | Special Officer for Linguistic Minorities | 615–617 |
| 52 | CAG | 618–625 |
| 53 | Attorney General | 626–628 |
| 54 | Advocate General | 629–631 |
| 55 | Constitutional Prescriptions | 632–652 |
| 56 | NITI Aayog | 653–663 |
| 57 | NHRC | 664–668 |
| 58 | SHRC | 669–672 |
| 59 | NCW | 673–678 |
| 60 | NCPCR | 679–686 |
| 61 | NCM | 687–689 |
| 62 | CIC | 690–692 |
| 63 | SIC | 693–696 |
| 64 | CVC | 697–701 |
| 65 | CBI | 702–706 |
| 66 | Lokpal and Lokayuktas | 707–714 |
| 67 | NIA | 715–718 |
| 68 | NDMA | 719–723 |
| 69 | Bar Council of India | 724–730 |
| 70 | Law Commission | 731–736 |
| 71 | Delimitation Commission | 737–745 |
| 72 | North Eastern Council | 746–749 |
| 73 | Co-operative Societies | 750–755 |
| 74 | Official Language | 756–762 |
| 75 | Public Services | 763–770 |
| 76 | Rights and Liabilities of the Government | 771–776 |
| 77 | Special Provisions for Certain Classes | 777–781 |
| 78 | Special Provisions for Some States | 782–789 |
| 79 | Political Parties | 790–795 |
| 80 | Role of Regional Parties | 796–798 |
| 81 | Elections | 799–806 |
| 82 | Election Laws | 807–810 |
| 83 | Electoral Reforms | 811–820 |
| 84 | Voting Behaviour | 821–824 |
| 85 | Coalition Government | 825–829 |
| 86 | Anti-Defection Law | 830–834 |
| 87 | Pressure Groups | 835–839 |
| 88 | National Integration | 840–844 |
| 89 | Foreign Policy | 845–852 |
| 90 | National Commission to Review the Working of the Constitution | 853–866 |
| 91 | Landmark Judgements | 867–893 |
| 92 | Judgements Expanding Fundamental Rights | 894–897 |
| 93 | Judgements Relating to the Constitution | 898–901 |
| 94 | Important Doctrines of Constitutional Interpretation | 902–934 |
| 95 | World Constitutions | 935–960 |

## Other sources in this folder, and what each is for

| Short name | What it is | Pages | Use it for |
|---|---|---|---|
| `laxmikanth` / `laxmikanth-alt` | Indian Polity, 8th ed. (two scans of the same book) | 1,186 | **Base text and wording.** The spine. |
| `vision2021` | Vision IAS Polity & Governance 2021 | 263 | Mains framing, governance, policy — the layer Laxmikanth lacks. |
| `vision-pt365` | Vision IAS PT-365 Polity 2022 | 60 | Current-affairs triggers in the `Why in the News` idiom. |
| `pmf` | PMF IAS Prelims 2026 Magnum (CA, yearly) | 105 | **Freshest facts** — 2024–25 schemes, Acts, indices. |
| `onlyias1` / `onlyias2` | Sampoorna Indian Polity | 322 + 222 | Cross-check for any bare claim; good tables. |
| `jnpandey` | J.N. Pandey, Constitutional Law | 550 | Doctrine and case detail, deeper than Laxmikanth. |
| `basu` | D.D. Basu, Introduction to the Constitution | 248 | **Image-only scan — no text layer.** Cannot be searched or quoted by machine. |
| `manuj` | Manuj Jindal (AIR 53) notes | 250 | Answer structure and the topper's register. |
| `aks` | AKS IAS quick revision | 68 | Last-minute revision lists only. |
| `iasnetwork` | IAS Network short notes | 103 | Skim only; uncorroborated. |
| `22.)–25.)` Vision 2021 Parts 1–4 | Foundation classroom notes | 4 vols | **Encrypted (FileNotDecrypted).** Ask for an unlocked copy if needed. |

## Rule

Every factual sentence in a chapter must be traceable to one of these, and the trace recorded in the chapter's hidden build comment if it is contested. A claim that cannot be traced gets deleted, not softened.
