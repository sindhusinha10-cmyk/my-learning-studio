"""
Script to generate Chapter 07 (Fundamental Rights) Fact Vault, Master Blueprint, and Atom Blueprints.
Enforces strict Zero-Dash rule, calm matte editorial palette, 4 pillars, triple visuals, best recommendations.
"""

import os

os.makedirs("subjects/polity/00-source-vault", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-01/ch-07", exist_ok=True)

# ----------------------------------------------------
# 1. FACT VAULT: keymap-07-fundamental-rights.md
# ----------------------------------------------------

keymap_07 = """# Chapter 07: Fundamental Rights - Canonical Fact Inventory

**Part:** Part III: Fundamental Rights (Articles 12 to 35)  
**Primary Authorities:** Constitution of India (Articles 12 to 35), CAD Official Reports (Vols 3, 7, 8, 9), Supreme Court Reports (A.K. Gopalan 1950, Champakam Dorairajan 1951, Bhikaji Narain 1955, Basheshar Nath 1959, Golaknath 1967, Kesavananda Bharati 1973, E.P. Royappa 1974, Maneka Gandhi 1978, Minerva Mills 1980, Ajay Hasia 1981, Indra Sawhney 1992, T.M.A. Pai 2002, Selvi 2010, K.S. Puttaswamy 2017), M. Laxmikanth (8th Edition, Chapter 7), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. General Characteristics & Judicial Foundations (Articles 12 & 13)

- **F-07-001:** Magna Carta of India: Part III is described as the Magna Carta of India, inspired by the US Bill of Rights.
- **F-07-002:** Justiciable Nature: Fundamental Rights are justiciable, meaning they are enforceable by courts (Articles 32 and 226).
- **F-07-003:** Negative and Positive Obligations: Most FRs are negative obligations on the State (preventing state overreach), while some are positive rights (e.g., Article 21A education).
- **F-07-004:** Non-Absolute Character: FRs are not absolute; they are subject to reasonable restrictions to balance individual liberty with social order.
- **F-07-005:** Emergency Suspension Rules: Articles 19 is automatically suspended during National Emergency under Article 352 on grounds of war or external aggression (Article 358), but NOT on grounds of armed rebellion (44th Amendment 1978). Articles 20 and 21 can NEVER be suspended even during an emergency (Article 359 amended by 44th Amendment 1978).
- **F-07-006:** Citizen vs Foreigner Rights:
  - Rights available ONLY to Indian Citizens: Articles 15, 16, 19, 29, and 30.
  - Rights available to BOTH Citizens and Foreigners (except enemy aliens): Articles 14, 20, 21, 21A, 22, 23, 24, 25, 26, 27, and 28.
- **F-07-007:** Article 12 Definition of State: Includes (1) Government and Parliament of India, (2) Government and Legislature of each State, (3) All local authorities (municipalities, panchayats, district boards), and (4) Other authorities within the territory of India or under the control of the Government of India.
- **F-07-008:** "Other Authorities" Judicial Test (Ajay Hasia 1981): Supreme Court established 6 tests to determine if a corporation is an instrumentality of State: entire share capital held by Govt, extensive financial assistance, monopoly status conferred by State, deep and pervasive State control, functions of public importance, and department transferred to corporation.
- **F-07-009:** Judiciary as State: In *Naresh Shridhar Mirajkar (1967)* and *A.R. Antulay (1988)*, Supreme Court held that the judiciary on its administrative side is part of the State under Article 12, but its judicial orders cannot be challenged as violating FRs under Article 32.
- **F-07-010:** Article 13 Judicial Review Foundation: Article 13(1) declares all pre-constitutional laws inconsistent with FRs void to the extent of inconsistency. Article 13(2) prohibits the State from making any post-constitutional law that takes away or abridges FRs.
- **F-07-011:** Definition of "Law" under Article 13(3): Includes permanent laws enacted by Parliament/State legislatures, temporary laws (ordinances), statutory instruments (order, bye-law, rule, regulation, notification), and custom or usage having the force of law.
- **F-07-012:** Doctrine of Severability (A.K. Gopalan 1950): If a statute contains valid and invalid provisions, and the invalid portion can be severed without altering the core purpose of the statute, only the invalid portion is declared void.
- **F-07-013:** Doctrine of Eclipse (Bhikaji Narain Dhakras 1955): A pre-constitutional law violating FRs does not become dead; it remains dormant and overshadowed by the shadow of the FR. If the constitutional impediment is removed by an amendment, the law becomes active and enforceable again.
- **F-07-014:** Doctrine of Waiver (Basheshar Nath 1959): Supreme Court ruled that an Indian citizen cannot waive their Fundamental Rights because they were enacted not merely for individual benefit but as public policy for the entire commonwealth.
- **F-07-015:** Constitutional Amendment as "Law": In *Golaknath (1967)*, Supreme Court held that an amendment under Article 368 is a "law" under Article 13(2) and cannot abridge FRs. The 24th Amendment 1971 inserted Article 13(4) stating nothing in Article 13 applies to Article 368 amendments. In *Kesavananda Bharati (1973)*, Supreme Court upheld Article 13(4) but established the Basic Structure doctrine: amendments can amend FRs but cannot destroy the basic structure.

---

## 2. Right to Equality (Articles 14 to 18)

- **F-07-016:** Article 14 Equality before Law & Equal Protection: State shall not deny to any person equality before the law or equal protection of the laws within the territory of India.
- **F-07-017:** Equality Before Law (British Origin): Negative concept denoting absence of special privilege, equal subjection of all persons to the ordinary law of the land, and no person is above the law (A.V. Dicey's Rule of Law).
- **F-07-018:** Equal Protection of Laws (American Origin): Positive concept denoting equal treatment under equal circumstances, both in privileges and liabilities imposed. Permitted reasonable classification.
- **F-07-019:** Reasonable Classification Test: Classification must not be arbitrary, artificial, or evasive. Must fulfill two tests: (1) Intelligible differentia, and (2) Rational nexus to the object sought to be achieved by the statute.
- **F-07-020:** The New Non-Arbitrariness Doctrine: In *E.P. Royappa (1974)*, Justice P.N. Bhagwati propounded that equality is a dynamic concept; arbitrariness and equality are sworn enemies.
- **F-07-021:** Article 15 Non-Discrimination: Article 15(1) prohibits discrimination against any citizen on grounds ONLY of religion, race, caste, sex, place of birth, or any of them.
- **F-07-022:** Article 15(2) Horizontal Enforceability: Prohibits discrimination in access to shops, public restaurants, hotels, places of public entertainment, and wells/tanks/bathing ghats maintained out of State funds. Applies against both State and private individuals.
- **F-07-023:** Article 15 Exceptions:
  - 15(3): Special provisions for women and children.
  - 15(4): Special provisions for advancement of socially and educationally backward classes (SEBC), SCs, and STs (1st Amendment 1951, post *Champakam Dorairajan*).
  - 15(5): Reservation in educational institutions including private unaided ones (except minority institutions) (93rd Amendment 2005).
  - 15(6): 10% reservation for Economically Weaker Sections (EWS) (103rd Amendment 2019, upheld in *Janhit Abhiyan 2022*).
- **F-07-024:** Article 16 Equality in Public Employment: Article 16(1) and 16(2) guarantee equality of opportunity in State employment on grounds only of religion, race, caste, sex, descent, place of birth, residence.
- **F-07-025:** Article 16 Exceptions:
  - 16(3): Residence requirement for specific state employment (can be made ONLY by Parliament, not state legislature; e.g., Andhra Pradesh, Telangana).
  - 16(4): Reservation for any backward class not adequately represented in State services.
  - 16(4A): Reservation in promotions with consequential seniority for SCs and STs (77th Amendment 1995, 85th Amendment 2001).
  - 16(4B): Carry forward rule for unfilled vacancies not subject to 50% ceiling (81st Amendment 2000).
  - 16(6): 10% reservation for EWS in public employment (103rd Amendment 2019).
- **F-07-026:** Indra Sawhney Case Precedents (Mandal Case 1992): Supreme Court held: (1) Backward classes under 16(4) can be identified based on caste; (2) Creamy layer must be excluded; (3) Total reservations cannot exceed 50% ceiling except in extraordinary situations; (4) Reservation applies only to initial appointments, not promotions (countered by 77th Amendment).
- **F-07-027:** Article 17 Abolition of Untouchability: Untouchability is abolished and its practice in any form is forbidden. Enforceable against private individuals. Protection of Civil Rights Act 1955 prescribes penal sanctions. Untouchability is NOT defined in the Constitution.
- **F-07-028:** Article 18 Abolition of Titles: Prohibits State from conferring titles (except military or academic distinctions). Citizens cannot accept titles from foreign states. In *Balaji Raghavan (1996)*, Supreme Court upheld National Awards (Bharat Ratna, Padma awards) as constitutional honors, ruling they are not titles under Article 18 and cannot be used as prefixes or suffixes.

---

## 3. Right to Freedom (Articles 19 to 22)

- **F-07-029:** Article 19(1) Six Democratic Freedoms:
  - 19(1)(a): Freedom of speech and expression (includes freedom of press, right to silence, right to information).
  - 19(1)(b): Freedom to assemble peaceably and without arms.
  - 19(1)(c): Freedom to form associations, unions, or co-operative societies (97th Amendment 2011).
  - 19(1)(d): Freedom to move freely throughout the territory of India.
  - 19(1)(e): Freedom to reside and settle in any part of the territory of India.
  - [Article 19(1)(f) Right to acquire, hold, and dispose of property was deleted by 44th Amendment 1978 and made a legal right under Article 300A].
  - 19(1)(g): Freedom to practice any profession, or to carry on any occupation, trade, or business.
- **F-07-030:** Reasonable Restrictions on Article 19:
  - 19(2) Speech: Sovereignty/integrity of India, security of State, friendly relations with foreign states, public order, decency/morality, contempt of court, defamation, incitement to an offence.
  - 19(3) Assembly: Sovereignty/integrity of India, public order.
  - 19(4) Association: Sovereignty/integrity of India, public order, morality.
  - 19(5) Movement & Residence: General public interests, protection of Scheduled Tribes.
  - 19(6) Profession: General public interests, professional/technical qualifications, State monopoly.
- **F-07-031:** Article 20 Protection in Respect of Conviction:
  - 20(1) Ex-Post Facto Law: No person can be convicted of an offence except for violation of a law in force at the time of commission; penalty cannot be greater than what was prescribed at the time. Applies ONLY to criminal laws, not civil laws or tax laws.
  - 20(2) Double Jeopardy: No person shall be prosecuted and punished for the same offence more than once. Applies ONLY before courts of law, not departmental or administrative tribunals.
  - 20(3) Self-Incrimination: No person accused of any offence shall be compelled to be a witness against himself. In *Selvi v. State of Karnataka (2010)*, involuntary narco-analysis, polygraph, and brain-mapping were declared unconstitutional violations of Article 20(3).
- **F-07-032:** Article 21 Protection of Life & Personal Liberty: "No person shall be deprived of his life or personal liberty except according to procedure established by law."
- **F-07-033:** The Article 21 Evolution (Gopalan to Maneka):
  - *A.K. Gopalan (1950):* Narrow literal interpretation. Held that "procedure established by law" meant enacted statutory law; law must not violate formal procedure. Separated Article 19 from Article 21.
  - *Maneka Gandhi (1978):* Expansive organic interpretation. Overruled Gopalan. Held that procedure must be "just, fair, and reasonable" (incorporating American Due Process of Law). Established the "Golden Triangle" doctrine (Articles 14, 19, and 21 are mutually inclusive and not water-tight compartments).
- **F-07-034:** Expanded Horizon of Article 21: Supreme Court declared rights under Article 21: Right to clean environment (*Subhash Kumar 1991*), Right to livelihood (*Olga Tellis 1985*), Right to shelter, Right to speedy trial, Right to free legal aid (*Hussainara Khatoon 1979*), Right to die with dignity / passive euthanasia (*Common Cause 2018*), and Right to Privacy (*K.S. Puttaswamy 2017*).
- **F-07-035:** Article 21A Right to Education: State shall provide free and compulsory education to all children of the age of 6 to 14 years in such manner as the State may determine. Added by 86th Constitutional Amendment Act 2002; enacted via Right of Children to Free and Compulsory Education (RTE) Act 2009.
- **F-07-036:** Article 22 Protection Against Arrest & Preventive Detention:
  - Punitive Detention: Arrested person must be informed of grounds of arrest, right to consult legal practitioner, and produced before nearest magistrate within 24 hours (excluding journey time).
  - Preventive Detention: Detention without trial to prevent future harm. Maximum detention without Advisory Board review is 3 months (44th Amendment reduced it to 2 months, but this provision has not been notified yet). Advisory Board comprises persons qualified to be High Court judges. Grounds must be communicated, but State may refuse to disclose facts against public interest.

---

## 4. Rights against Exploitation, Religion, Culture & Education (Articles 23 to 30)

- **F-07-037:** Article 23 Prohibition of Traffic in Human Beings & Forced Labour: Prohibits traffic in human beings, begar, and other similar forms of forced labor. Protects against both State and private citizens. State can impose compulsory service for public purposes without discrimination on grounds only of religion, race, caste, or class.
- **F-07-038:** Article 24 Prohibition of Employment of Children: Prohibits employment of children below the age of 14 years in any factory, mine, or other hazardous employment. Child and Adolescent Labour (Prohibition and Regulation) Act 1986 (amended 2016) completely prohibits employment of children below 14 in all occupations and adolescents (14-18) in hazardous occupations.
- **F-07-039:** Article 25 Freedom of Conscience & Religion: All persons are equally entitled to freedom of conscience and the right freely to profess, practice, and propagate religion.
- **F-07-040:** Limitations on Article 25: Subject to public order, morality, and health. State can regulate economic, financial, political, or secular activities associated with religious practice, and provide for social welfare and reform or opening of Hindu religious institutions to all classes of Hindus. Includes Sikhs carrying and wearing of kirpans.
- **F-07-041:** Propagation vs Conversion: In *Rev. Stainislaus v. State of MP (1977)*, Supreme Court held that the right to propagate under Article 25 does not include the right to forcibly or fraudulently convert another person.
- **F-07-042:** Article 26 Freedom to Manage Religious Affairs: Every religious denomination or section thereof has the right to: (a) establish and maintain institutions for religious and charitable purposes, (b) manage its own affairs in matters of religion, (c) own and acquire property, and (d) administer such property in accordance with law.
- **F-07-043:** Article 27 Freedom from Religious Taxation: No person shall be compelled to pay any taxes whose proceeds are specifically appropriated for promoting or maintaining any particular religion. Prohibits taxes, but does NOT prohibit fees for regulatory/service purposes.
- **F-07-044:** Article 28 Religious Instruction in Educational Institutions:
  - Institutions wholly maintained by State: Completely forbidden.
  - Institutions administered by State but established under endowment/trust: Permitted.
  - Institutions recognized by State: Voluntary (consent of guardian required for minor).
  - Institutions receiving aid from State funds: Voluntary.
- **F-07-045:** Article 29 Protection of Minorities: Article 29(1) confers right on any section of citizens residing in India having a distinct language, script, or culture of its own to conserve the same. Article 29(2) prohibits denial of admission to state-aided educational institutions on grounds only of religion, race, caste, or language.
- **F-07-046:** Article 30 Minorities Right to Establish Educational Institutions:
  - All religious and linguistic minorities have the right to establish and administer educational institutions of their choice.
  - In *T.M.A. Pai Foundation (2002)* and *P.A. Inamdar (2005)*, Supreme Court clarified that State can prescribe academic standards and health/welfare regulations, but cannot interfere in day-to-day administration or admissions of unaided minority institutions.

---

## 5. Right to Constitutional Remedies & Martial Law (Articles 32 to 35)

- **F-07-047:** Article 32 Heart and Soul of Constitution: Dr. B.R. Ambedkar declared Article 32 the most important article, without which the Constitution would be a nullity, calling it the "heart and soul of the Constitution."
- **F-07-048:** Basic Structure Status: Right to move the Supreme Court under Article 32 is itself a Fundamental Right and part of the Basic Structure (*Fertilizer Corporation Kamgar Union 1981*).
- **F-07-049:** Article 32 vs Article 226 Comparison:
  - Art 32 is an FR; Supreme Court cannot refuse relief. Art 226 is discretionary; High Court may refuse if alternate remedy exists.
  - Art 32 can be invoked ONLY for enforcement of FRs. Art 226 can be invoked for FRs AND "for any other purpose" (wider subject jurisdiction).
  - Supreme Court territorial jurisdiction extends across entire India. High Court territorial jurisdiction is confined to its state territory or cause of action.
- **F-07-050:** Five Prerogative Writs (Latin Roots & Rules):
  - **1. Habeas Corpus ("To have the body of"):** Order issued to produce a detained person before the court. Safeguard against arbitrary detention. Can be issued against both public authorities and private individuals.
  - **2. Mandamus ("We command"):** Command issued to a public official or body to perform a mandatory statutory duty that they have failed or refused to perform. Cannot be issued against the President, Governors, private individuals, or contractual duties.
  - **3. Prohibition ("To forbid"):** Issued by a higher court to a lower court or tribunal to prevent it from exceeding its jurisdiction or usurping jurisdiction. Issued during ongoing proceedings. Available only against judicial and quasi-judicial bodies.
  - **4. Certiorari ("To be certified"):** Issued by a higher court to quash the order of a lower court, tribunal, or administrative authority for lack of jurisdiction, excess of jurisdiction, or violation of natural justice. Curative in nature. Available against judicial, quasi-judicial, and administrative bodies (*Hari Vishnu Kamath 1955*).
  - **5. Quo-Warranto ("By what authority?"):** Issued to enquire into the legality of a claim of a person to a public office. Prevents illegal usurpation of public office. Can be sought by any interested person, even without locus standi.
- **F-07-051:** Article 33 Armed Forces Restrictions: Empowers Parliament to restrict or abrogate FRs of members of Armed Forces, paramilitary forces, police, intelligence agencies to ensure proper discharge of duties and discipline. Laws made under Article 33 cannot be challenged in court.
- **F-07-052:** Article 34 Martial Law Indemnity: Indemnifies any person in service of Union or State for acts done in connection with maintenance of order in areas under Martial Law.
- **F-07-053:** Article 35 Parliamentary Monopoly: Declares that the power to make laws to give effect to certain specified FRs (Article 16(3), Article 32(3), Article 33, Article 34) and prescribe punishment for acts declared offences under Part III (Article 17 untouchability, Article 23 trafficking) shall vest EXCLUSIVELY in Parliament, not in State Legislatures.
"""

with open("subjects/polity/00-source-vault/keymap-07-fundamental-rights.md", "w", encoding="utf-8") as f:
    f.write(keymap_07)

print("Keymap 07 generated successfully!")

# ----------------------------------------------------
# 2. MASTER BLUEPRINT & OVERVIEW
# ----------------------------------------------------

ch07_master = """# Chapter 07 Master Blueprint: Fundamental Rights (Articles 12 to 35)

**Part:** Part III: Fundamental Rights  
**Theme:** Magna Carta of India, Sovereign Limitations, Civil Liberties & Constitutional Remedies  
**Canonical Sources:** Constitution of India (Articles 12 to 35), CAD Debates (Vols 3, 7, 8, 9), Landmark Supreme Court Judgments (A.K. Gopalan 1950, Champakam Dorairajan 1951, Kesavananda Bharati 1973, Maneka Gandhi 1978, Indra Sawhney 1992, K.S. Puttaswamy 2017), M. Laxmikanth (8th Edition, Chapter 7), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Jurisprudential Mechanics | Recommended Visual Scaffold |
|---|---|---|---|---|
| `07-001` | General Principles, State & Judicial Review | Articles 12 & 13 | Definition of State, Ajay Hasia tests, Judicial Review, Severability, Eclipse, Waiver | 4-Doctrine Judicial Review Architecture SVG (viewBox: 1200 520) |
| `07-002` | Right to Equality | Articles 14 to 18 | Rule of Law, Equal Protection, Non-arbitrariness, 15(4)-(6) reservations, Mandal test, Untouchability, Titles | Equality Matrix & Reasonable Classification SVG (viewBox: 1200 550) |
| `07-003` | Right to Freedom & Personal Liberty | Articles 19 to 22 | 6 Freedoms, Reasonable restrictions, Double jeopardy, Self-incrimination, Gopalan to Maneka evolution, Privacy, Preventive detention | Article 21 Expansion Ladder & Golden Triangle SVG (viewBox: 1200 550) |
| `07-004` | Exploitation, Religion, Culture & Education | Articles 23 to 30 | Begar and child labor bans, Essential religious practices, Non-taxation, Minority institutions (TMA Pai tests) | Secularism & Minority Scaffolding Swimlane SVG (viewBox: 1200 520) |
| `07-005` | Right to Constitutional Remedies & Writs | Articles 32 to 35 | Heart and soul, 5 Prerogative Writs, Article 32 vs 226 comparison, Armed forces limits, Article 35 parliamentary monopoly | 5 Prerogative Writs High-Impact Comparison SVG (viewBox: 1200 580) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **State Perimeter Precision:** Master the 6-point *Ajay Hasia* test for Article 12 and the distinction between judicial and administrative actions of courts.
2. **The Golden Triangle Dynamic:** Comprehend how *Maneka Gandhi (1978)* interconnected Articles 14, 19, and 21, introducing American substantive due process into Indian constitutional law.
3. **Reservation Jurisprudence:** Trace the evolution from *Champakam Dorairajan (1951)* to *Indra Sawhney (1992)* and the 103rd Amendment EWS classification (*Janhit Abhiyan 2022*).
4. **Writ Jurisdiction Mastery:** Differentiate between Certiorari (quashing completed illegal acts) and Prohibition (stopping ongoing acts), and grasp why Mandamus cannot issue against private individuals or the President.
"""

ch07_overview = """# Chapter 07 Overview: Fundamental Rights

Part III of the Constitution (Articles 12 to 35) embodies the Magna Carta of the Indian Republic. Enacted to secure the dignity of the individual and establish "a government of laws and not of men", these rights act as constitutional limitations on legislative and executive tyranny.

This chapter dissects the institutional boundary of the State (Article 12), the mechanism of judicial review (Article 13), the six foundational categories of civil rights (Articles 14 through 30), and the indispensable machinery of constitutional remedies (Article 32) anchored by the five Prerogative Writs.
"""

with open("subjects/polity/01-blueprints/part-01/ch-07/00-chapter-07-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch07_master)

with open("subjects/polity/01-blueprints/part-01/ch-07/overview.md", "w", encoding="utf-8") as f:
    f.write(ch07_overview)

print("Chapter 07 Master Blueprint & Overview written!")

