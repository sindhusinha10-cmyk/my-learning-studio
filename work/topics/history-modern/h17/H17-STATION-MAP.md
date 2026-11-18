# H17 Station Map

**Task:** H17-SA-01, Specialist Author (Station Map and Claim Requirements)
**Module:** H17, British Administrative System and Constitutional Development, 1773 to 1857
**Chapter anchor:** British administrative system, constitutional development, expansion policy and the Central India order
**Governing teaching authority:** `work/topics/history-modern/TEACHING-STANDARD-02.md`
**Governing production protocol:** `work/DEEPAI-BDD-SPECKIT-GSD-COMMAND-SUITE.md`
**Existing module specification:** `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md`
**Status:** DESIGN COMPLETE, AWAITING MAIN ARCHITECT APPROVAL. This file authorises no prose and approves nothing.
**Zero dash status:** 0 em dashes (U+2014), 0 en dashes (U+2013), pure ASCII, verified before handover.

---

## 1. The syllabus contract

### 1.1 What H17 must teach

H17 is the constitutional and administrative half of the Company story. H16 narrated how the Company acquired territory. H17 explains the legal instruments that turned a trading corporation into a supervised state, and the administrative instruments that made its rule run after the fighting stopped.

| Syllabus requirement | Station | What the learner must be able to do | Explicit limit |
| --- | --- | --- | --- |
| Regulating Act 1773 | S1 | Explain how Parliament gained oversight of the Company without taking sovereignty from it, and name the four institutional changes | Does not narrate the 1770 famine as a Bengal event; H16 owns it |
| Amending Act 1781 | S1 | Explain why the Supreme Court's jurisdiction had to be clarified against the Council | Does not teach the 1774 Impey trial as a separate case study |
| Pitt's India Act 1784 | S1 | Explain dual control, the Board of Control, the Council of Three and the subordination of Bombay and Madras | Does not treat 1784 as the start of Crown rule |
| Act of 1786 | S1 | Explain the Cornwallis override and why it mattered | Does not narrate Cornwallis's wars; H16 owns them |
| Charter Act 1793 | S2 | Explain the twenty year renewal, the India payment, the royal approval and the privilege trade | Does not teach the Permanent Settlement; H18 owns it |
| Charter Act 1813 | S2 | Explain the end of the India trade monopoly, the China and tea exception, the education grant and the first explicit Crown sovereignty clause | Does not narrate the missionary societies |
| Charter Act 1833 | S2 | Explain the end of all commercial monopoly, the Governor-General of India, the Law Member and the centralisation of legislation and revenue | Does not teach the codification statutes in detail; S6 carries the Law Commission outcome |
| Charter Act 1853 | S2 | Explain the end of patronage, the open competitive examination and the separation of executive and legislative business | Does not treat 1853 as the end of Company rule |
| Ring Fence | S3 | Explain how Hastings defended Bengal by defending Awadh's frontier at Awadh's expense | Does not re-narrate the Rohilla War or the First Maratha War |
| Subsidiary Alliance | S3 | State the five terms, explain the four stages of application, and place the roster in order | Does not narrate the Mysore or Maratha wars; H16 owns them |
| Paramountcy | S4 | Explain how the Company converted military supremacy into a claim of legal supremacy after 1818 | Does not narrate the Third Maratha War |
| Doctrine of Lapse | S4 | Explain the difference between private property and political sovereignty, and apply the doctrine to the lapsed states | Does not treat Awadh 1856 as a lapse |
| Civil services | S5 | Trace the service from Cornwallis's covenanted cadre to the 1853 competitive examination | Does not teach post-1858 Indianisation |
| Police | S5 | Trace the thana and daroga system to the collector-magistrate's control | Does not present the 1861 Police Act as a pre-1857 event |
| Army | S6 | Explain the two armies before 1857, the racial bar in the officer corps and the military logic of control | Does not narrate the 1857 revolt; H20 owns it |
| Judicial reforms under Cornwallis and Bentinck | S6 | Reconstruct the court hierarchy after 1772, 1793 and the Bentinck changes | Does not teach the 1861 Code of Criminal Procedure as a pre-1857 event |
| Central India and Madhya Pradesh | S4 and S6 | Place Gwalior, Indore, Bhopal, Rewa, Jaitpur, Baghat and Jhansi inside the residency and lapse order | Does not invent district, court, residency or ruler detail that no source supports |

### 1.2 The boundary with H16 and H18

H16 owns the war as event and the treaty as instrument. H17 owns the statute, the policy name, the standard terms and the administrative machine. A sentence such as "the Treaty of Bassein brought the Peshwa into the subsidiary system" is H17 material. A paragraph describing the fighting that produced the treaty is H16 material and must not be repeated.

H18 owns the land revenue settlements, the drain thesis and the agrarian economy. H17 may name the Permanent Settlement only when a statute or a court reform requires it, and must not explain its revenue mechanics.

H20 owns the revolt of 1857. H17 ends at the 1857 horizon with one causal sentence: the administrative and annexation order of 1848 to 1856 produced the crisis that ended Company rule. It does not narrate a single event of the revolt.

### 1.3 The project mandate for Central India

The project brief requires the Central India Agency (1854), the residencies at Gwalior and Indore, and the effect of lapse on Jhansi, Nagpur and Baghat. The two canonical narrative sources read for this map do not carry a full Central India Agency passage. That is a source gap, not a licence to invent. Section 9 states exactly what is available and what the source lane must verify before prose.

---

## 2. Design constraints

### 2.1 Six stations, not a chronological survey

The chapter order is mechanism order, not date order:

1. Parliament builds a leash for the Company (1773 to 1786).
2. Parliament renews the leash and hollows out the monopoly (1793 to 1853).
3. The Company builds buffers and then garrisons (1765 to 1805).
4. The Company turns supremacy into annexation (1813 to 1856).
5. The Company builds a district administration (1786 to 1857).
6. The Company builds a legal and military order, and applies it to Central India (1772 to 1856).

A strict date order would put the Ring Fence before the Regulating Act, then jump back to 1793, then forward to 1813. That is worse for a learner because the statutory frame explains the powers that the policies use. The chapter states the ordering rule once, in the causal spine.

### 2.2 Word budget

| Station | Target words | Reason |
| --- | --- | --- |
| S1 | 560 | Four statutes and one court conflict |
| S2 | 600 | Four renewals, each with a different constitutional function |
| S3 | 600 | Two policies and a dated roster |
| S4 | 580 | One doctrine and a contested roster |
| S5 | 520 | Two administrative services with a clear chronology |
| S6 | 640 | Army, judiciary and the Central India application |
| Chapter frame | 200 | Causal spine, boundary note and bridge to H20 |
| Total | 3,700 | Above the old 3,200 ceiling; the statutory load requires the increase and the Main Architect must approve it |

If the ceiling is enforced at 3,200, the cut order is: S5 police detail compresses to four sentences, S6 army detail compresses to five sentences, and S2 Act of 1793 compresses to three clauses. The claim ledger does not shrink with the prose. A compressed sentence still needs its row.

### 2.3 The evidence rule

Every consequential claim carries an evidence row in the claim ledger before prose is written. A claim that cannot be sourced is either removed or marked as an inference in the ledger and kept out of the student text. The student text never carries a PDF page number, a source name in parentheses, or a meta comment about the source.

---

## 3. The chapter causal spine

This table appears at the chapter head, before S1. It is the map the learner carries through all six stations.

| Link | Trigger | Mechanism | Outcome | Station |
| --- | --- | --- | --- | --- |
| 1 | The Company holds the Diwani but not the administration | Parliament regulates correspondence, creates a Governor-General and a Supreme Court | Supervision without sovereignty | S1 |
| 2 | The Regulating Act leaves control divided and vague | Pitt's India Act creates the Board of Control and dual control | The Company becomes a subordinate department of the British state | S1 |
| 3 | The charter must be renewed | Each renewal trades monopoly for oversight and adds a constitutional function | The Company loses trade rights but keeps government | S2 |
| 4 | Bengal's frontier is exposed to Maratha and Afghan pressure | Ring Fence defends the neighbour's frontier at the neighbour's cost | A buffer without annexation | S3 |
| 5 | Wellesley wants supremacy and fears French revival | Subsidiary Alliance places a British force and Resident inside the state | The ally loses external sovereignty and pays for its own garrison | S3 |
| 6 | The Company is supreme after 1818 | Paramountcy converts supremacy into a legal claim over all Indian states | Subordinate isolation | S4 |
| 7 | A dependent ruler dies without a recognised natural heir | Doctrine of Lapse separates private property from political sovereignty | Annexation by legal formula | S4 |
| 8 | The Company needs revenue and order at district level | Civil service, police and courts are organised as a hierarchy | The collector-magistrate becomes the hinge of the district | S5 and S6 |
| 9 | The annexation order of 1848 to 1856 multiplies dispossession | The administrative state has no legitimate channel for grievance | The crisis of 1857 | S6 horizon |

The spine is a chain of mechanisms, not a list of dates. Each station must name the link it carries and the link it hands forward.

---

## 4. Station ledger

### 4.1 Station H17-S1: "The leash, 1773 to 1786"

**a. Title.** "The leash: how Parliament regulated the Company without taking India"

**b. Date and event scope.** 1765 to 1786 in reference, 1773 to 1786 in narrative. Named instruments: Regulating Act 1773; Amending Act 1781; Pitt's India Act 1784; Act of 1786. Named officers: Warren Hastings, Lord North, Charles James Fox, Edmund Burke, Lord Cornwallis. Named institutions: Governor-General and Council of Four, Supreme Court at Calcutta, Court of Directors, Board of Control.

**c. Learner question.** Why did the British Parliament regulate the East India Company without taking India away from it, and what did the Company actually lose in 1773 and 1784?

**d. Trigger.** The Company held the Diwani of Bengal, Bihar and Orissa after 1765 but governed through a dual system in which it had authority without responsibility while its Indian deputies had responsibility without authority. Company servants enriched themselves through private trade, revenue collection was oppressive, and the Company itself went bankrupt while its servants flourished. In 1767 the British government demanded a 10 per cent share of a plunder estimated at four million pounds a year. The Bengal famine of 1770 and the Company's request for a loan turned a commercial scandal into a parliamentary problem.

**e. Mechanism.** The station teaches the four instruments as four different answers to one question: who controls the Company?

1. **Regulating Act 1773.** Parliament recognised that the Company's role had become administrative and political. The Court of Directors had to submit all correspondence on revenue, civil administration and military administration to the British government. Bengal was to be governed by a Governor-General and a Council of Four, acting by majority. Warren Hastings and four others were named in the Act. A Supreme Court of Judicature was to be established at Calcutta with original and appellate jurisdiction. The Governor-General received some power over Bombay and Madras, but the provision was vague.
2. **Amending Act 1781.** The Supreme Court's jurisdiction was defined: inside Calcutta it was to administer the personal law of the defendant. Company servants received immunity for acts done in the discharge of official duty. The social and religious usages of the subjects were to be honoured. The Act did not solve the underlying confusion between the Court and the Council; it drew a boundary around the worst of it.
3. **Pitt's India Act 1784.** The Company's territories in India were termed "British possessions". A Board of Control was created, consisting of the Chancellor of the Exchequer, a Secretary of State and four members of the Privy Council appointed by the Crown. The Board controlled the Company's civil, military and revenue affairs and approved all dispatches. In India the Governor-General was given a Council of Three, including the Commander-in-Chief, and Bombay and Madras were subordinated to the Governor-General. A general prohibition was placed on aggressive wars and treaties, though it was breached often.
4. **Act of 1786.** Cornwallis wanted the powers of both Governor-General and Commander-in-Chief. The Act conceded this and allowed him to override the Council if he accepted responsibility for the decision. The override was later extended to all Governors-General.

The teaching image is a leash with two hands on it. The Court of Directors holds the commercial leash. The Board of Control holds the political leash. The Governor-General holds the Indian end. The station must show that the leash was real but long: the Company kept patronage, appointment and daily administration.

**f. Outcome.** Parliament gained a permanent channel into Indian government, the Company became a subordinate department of the British state in all but name, and the legal frame for Hastings's frontier policy was in place. Sovereignty had not passed to the Crown. That is the distinction the learner must hold.

**g. Exam traps.**

- 1773 did not transfer Indian government to the British Crown. It created parliamentary oversight and a Supreme Court.
- The 1773 Act created the Governor-General of Bengal, not the Governor-General of India. The title Governor-General of India comes with the Charter Act of 1833.
- The Supreme Court was established at Calcutta in 1774 under the authority of the 1773 Act. The Act is the parent, not the date of the Court's opening.
- The Board of Control is a 1784 institution. It is not the Court of Directors and it is not the 1773 Council.
- 1784 created dual control. It did not create Crown rule. Crown rule begins in 1858.
- The 1786 Act gave Cornwallis the power to override his Council. It did not abolish the Council.
- The Regulating Act named Hastings and four others. Later members were appointed by the Company, not elected by Parliament.

**h. Boundaries.** S1 does not narrate the Bengal famine, the Plassey coup, the Buxar campaign or the Diwani grant as events. It names them as the pressure that produced the statutes and cross-refers to H16. It does not teach the Permanent Settlement. It does not teach the Impeachment of Hastings as a set piece; the impeachment can be named in one clause as the political weather around the Acts.

**i. Essential evidence.** SPEC20 PDF 533 to 535 (printed 502 to 504) for the dual system, the 1767 demand, the Regulating Act, the 1781 amendments and Pitt's India Act. SPEC20 PDF 535 for the 1786 Act. KR PDF 1693 to 1695 for the Regulating Act, the Supreme Court, the first Governor-General and the charter sequence. KR PDF 1614 for the chronology that places the Regulating Act in 1773 and the Supreme Court in 1774. KR PDF 1634 for the list of Governors-General under the 1773 and 1833 Acts.

**j. Visual.** A four-column statutory stepper: 1773 Regulating Act, 1781 Amendment, 1784 Pitt's India Act, 1786 Act. Under each column, two rows: what Parliament gained and what the Company kept. A second small diagram shows the dual leash: Court of Directors and Board of Control both pulling on the Governor-General in India. Text twin required.

**k. Answer engine.** A 5-marker on "Why is 1773 called a regulatory act rather than a transfer of power?" A 11-marker on "Trace the constitutional control of the East India Company from 1773 to 1786 and assess how far it changed the nature of Company rule." A 60-word revision card with the four instruments and one consequence each.

---

### 4.2 Station H17-S2: "The charter clock, 1793 to 1853"

**a. Title.** "The charter clock: four renewals that emptied the Company without ending it"

**b. Date and event scope.** 1793 to 1853. Named instruments: Charter Act 1793, Charter Act 1813, Charter Act 1833, Charter Act 1853. Named concepts: commercial monopoly, Crown sovereignty, Governor-General of India, Law Member, Indian Legislative Council, open competitive examination.

**c. Learner question.** Why did Parliament keep renewing the Company's lease while taking away its monopoly, and which renewal actually changed the Company from a trader into a government?

**d. Trigger.** The Company's charter was a renewable legal privilege, not a permanent right. Every renewal was a negotiation between the Company, the British government, British merchants and, after 1813, the Evangelicals and Utilitarians who wanted the Company's administration reformed. The Napoleonic continental system closed European ports to British trade and strengthened the free trade lobby. The 1833 renewal came with a parliamentary demand for codification and centralisation. The 1853 renewal came after the 1852 parliamentary inquiry into the Company's patronage.

**e. Mechanism.** The station teaches the four renewals as four turns of a clock, each adding a function and removing a commercial right.

| Renewal | What was renewed | What was removed or opened | What was added | Constitutional significance |
| --- | --- | --- | --- | --- |
| 1793 | Commercial privileges for twenty years | Nothing of substance; the monopoly continued | 500,000 pounds annual payment to the British government after expenses; royal approval for the Governor-General, governors and Commander-in-Chief; senior officials barred from leaving India without permission; privilege or country trade licences; revenue administration separated from judicial functions; Home Government members paid from Indian revenues | The Company's finances and senior appointments were tied to the British state |
| 1813 | Territories and revenue for twenty years more | Monopoly of trade in India ended | China trade and tea monopoly retained; 10.5 per cent dividend; Board of Control powers enlarged; one lakh rupees a year for literature, learning and science; regulations of Madras, Bombay and Calcutta laid before Parliament; separate commercial and territorial accounts; Christian missionaries permitted | The Crown's sovereignty over British India was stated explicitly for the first time |
| 1833 | The lease extended | Monopoly of trade with China and in tea ended; restrictions on European immigration and property lifted | India governed in the name of the Crown; Governor-General of India; complete financial, legislative and administrative centralisation; Law Member added to Council; Indian Law Commission and codification; no Indian excluded from office by religion, colour, birth or descent; slavery to be ameliorated and ultimately abolished | The Company became a governing agency with no commercial monopoly |
| 1853 | Possession of territories until Parliament provided otherwise | Company patronage over the services dissolved | Court of Directors reduced to 18; services thrown open to competitive examination; Law Member made a full member of the Executive Council; six additional members for legislative purposes; separation of executive and legislative functions; Indian Legislative Council; local representation | The Company's patronage was broken and the modern civil service examination entered |

The teaching image is a clock with four ticks. At each tick the Company keeps the hands and loses a gear. By 1853 the clock still runs, but it no longer belongs to the merchant.

**f. Outcome.** By 1853 the Company had no commercial monopoly, no patronage over recruitment, and no independent legislative authority. It retained the government of India on a parliamentary lease. The 1858 Act ended the lease. The learner must see 1853 as the last constitutional turn before Crown rule, not as Crown rule itself.

**g. Exam traps.**

- 1813 ended the India trade monopoly but retained the China trade and the tea trade.
- 1833 ended the China and tea monopoly and created the Governor-General of India. It also ended the Company's commercial character.
- 1853 did not end Company rule. It ended the Company's patronage and introduced open competition.
- The competitive examination is a 1853 Act provision. The Macaulay Committee of 1854 implemented it. The Committee is not the Act.
- The 1833 declaration that no Indian could be excluded from office was not implemented in practice. The learner must not read the clause as a description of the actual service.
- 1793 is not the first charter act. The sequence begins with 1773, and 1793 is a renewal.
- The 1793 Act renewed the monopoly for twenty years. It did not end it.
- The 1853 Act left the Company in possession "unless Parliament provided otherwise". It did not fix a new twenty year term.

**h. Boundaries.** S2 does not teach the Permanent Settlement, the ryotwari or mahalwari systems, the drain of wealth, or the social reform legislation of the period. It names the 1833 slavery clause and the 1813 education grant only as constitutional clauses. It does not narrate the missionary controversy. It does not teach the Indian Councils Acts after 1861.

**i. Essential evidence.** SPEC20 PDF 535 to 538 (printed 504 to 507) for all four charter acts. KR PDF 1693 to 1696 for the charter sequence and the constitutional development table. KR PDF 1684 for the Wellesley and Bentinck chronology that anchors 1798, 1802 and 1833. KR PDF 1685 to 1686 for the 1813 and 1853 entries in the Governor-General chronology.

**j. Visual.** A horizontal charter clock with four ticks. Above the line: what the Company kept. Below the line: what Parliament took or opened. A second matrix compares monopoly, Crown sovereignty, centralisation and recruitment across the four acts. Text twin required.

**k. Answer engine.** A 5-marker on "Which Charter Act ended the Company's commercial monopoly and why?" A 11-marker on "Show how the Charter Acts of 1793 to 1853 converted the East India Company from a trading corporation into an agency of the British state." A 60-word card with the four acts and one signature clause each.

---

### 4.3 Station H17-S3: "Buffer and garrison, 1765 to 1805"

**a. Title.** "Buffer and garrison: from the Ring Fence to the Subsidiary Alliance"

**b. Date and event scope.** 1765 to 1805. Named instruments and events: Awadh treaty 1765; Hastings's ring fence; Wellesley's subsidiary treaties; Hyderabad 1798 and 1800; Mysore 1799; Tanjore 1799; Awadh 1801; Bassein 1802; Deogaon 1803; Surji-Anjangaon 1803 and 1804; Holkar 1818 as the last acceptor.

**c. Learner question.** Why did the Company first defend its neighbours' frontiers and then place its own troops inside their states, and what did the Indian ruler give up at each step?

**d. Trigger.** Warren Hastings took charge when the Company faced a combination of the Marathas, Mysore and Hyderabad, with the Afghan ruler Zaman Shah as a northern threat. The Company's own frontier was the Bengal frontier, and the road to Bengal ran through Awadh. Wellesley arrived in 1798 with a different problem: Tipu Sultan's French connections, Napoleon's expedition to Egypt and the fear that France could attack the western coast from Mauritius. The ring fence was a defensive answer. The subsidiary alliance was an imperial answer.

**e. Mechanism.**

**Ring Fence.** The policy aimed at creating buffer zones to defend the Company's frontiers by defending the frontiers of its neighbours. The chief dangers were the Afghan invaders and the Marathas. The Company undertook to organise the defence of Awadh's frontier on condition that the Nawab defrayed the expenses of the defending army. The defence of Awadh constituted the defence of Bengal. States under the ring fence received military assistance against external aggression, but at their own expense. They maintained subsidiary forces organised, equipped and commanded by Company officers, and paid by their own rulers.

**Subsidiary Alliance.** Wellesley converted the ring fence into a system of dependence. The five mandatory terms are:

1. The ruler accepted the permanent stationing of a British force within his territory.
2. The ruler paid a subsidy for its maintenance, or ceded territory in lieu of payment.
3. The ruler accepted a British Resident at his court.
4. The ruler could not employ any European without prior consultation with the Company.
5. The ruler could not wage war or negotiate with another Indian ruler without consulting the Governor-General.

In return the British promised to defend the ruler from his enemies and to follow a policy of non-interference in the internal matters of the allied state. The promise of non-interference was real in form and weak in practice. The Resident, the garrison and the subsidy gave the Company three levers inside the state.

The four stages of application are the mechanism's inner logic. First, the Company offered troops to a friendly state. Second, the Company made common cause and took the field with the state. Third, the state was asked for money rather than men, and the Company recruited, trained and maintained a fixed contingent under British officers. Fourth, the protection fee was fixed at a high level, and when the state failed to pay, it ceded territory in full sovereignty.

**Roster.** The dated order is an exam object and must be taught as one.

| State | Date | Instrument or note |
| --- | --- | --- |
| Hyderabad | September 1798 and 1800 | First acceptor; the 1800 revision followed the fourth Mysore War |
| Mysore | 1799 | Imposed after Tipu's defeat; a minor Wodeyar ruler accepted |
| Tanjore | October 1799 | Accepted after the Mysore settlement |
| Awadh | November 1801 | Ceded Rohilkhand and the lower Doab |
| Peshwa Baji Rao II | December 1802 | Treaty of Bassein; SPEC20 prints December 1801 and the date is a source conflict |
| Bhonsle of Berar | December 1803 | Treaty of Deogaon |
| Scindia of Gwalior | December 1803, ratified February 1804 | Treaty of Surji-Anjangaon |
| Rajput states | 1818 | Jodhpur, Jaipur, Macheri, Bundi and Bharatpur |
| Holkar of Indore | 1818 | Last Maratha acceptor; Treaty of Mandasor follows the Third Maratha War |

**f. Outcome.** The Indian ruler bought security and lost external sovereignty. The state paid for a garrison it did not command, accepted a Resident it could not remove, and surrendered the right to make war or treaties. The Company gained strategic positions without the cost of annexation. The ring fence had produced buffers. The subsidiary alliance produced clients. The difference between a buffer and a client is the central discrimination of the station.

**g. Exam traps.**

- The Ring Fence is not the Subsidiary Alliance. The ring fence defended a neighbour's frontier at the neighbour's cost. The subsidiary alliance placed a permanent force and a Resident inside the state and took its foreign relations.
- Hyderabad in 1798 is the first subsidiary alliance. Awadh in 1765 is the first state in the earlier protection arrangement, not the first subsidiary alliance.
- The Peshwa accepted at Bassein in December 1802. If a source prints 1801, the ledger records the conflict and the prose uses 1802.
- Holkar in 1818 is the last acceptor, not the first. The Holkar treaty follows the Third Maratha War and belongs with the 1818 settlements.
- Awadh in 1801 ceded Rohilkhand and the lower Doab. It did not lose its internal administration at that moment.
- The promise of non-interference was a treaty promise, not a description of practice.
- The subsidiary alliance was an extension of the ring fence, not a rejection of it. Wellesley changed the purpose, not the vocabulary of defence.

**h. Boundaries.** S3 does not narrate the Mysore wars, the Maratha wars or the campaigns that produced the treaties. It names the treaty and states its terms. It does not teach the Doctrine of Lapse, which belongs to S4. It does not teach the Permanent Settlement or the revenue systems of the ceded districts. It does not teach the Central India Agency, which belongs to S6.

**i. Essential evidence.** SPEC20 PDF 150 to 154 (printed 119 to 123) for the ring fence, the subsidiary alliance, the five terms, the four stages and the roster. SPEC20 PDF 136 for the Bassein terms and the 1803 settlements. SPEC20 PDF 153 for the Wellesley judgement attributed to Sidney J. Owen. KR PDF 1648 to 1649 for Wellesley's policy and the Awadh cession. KR PDF 1661 for Bassein 1802 and the second Maratha war. KR PDF 1684 for the first subsidiary treaty with Hyderabad in 1798.

**j. Visual.** A two-panel comparison. Left panel: Ring Fence, with Awadh as a buffer and the cost arrow running from the Nawab to the Company. Right panel: Subsidiary Alliance, with a garrison inside the state, a Resident at court, a subsidy arrow running from the state to the Company, and a locked gate marked "foreign relations". Below both: the dated roster as a horizontal stepper. Text twin required.

**k. Answer engine.** A 5-marker on "State the five conditions of the Subsidiary Alliance." A 11-marker on "Distinguish the Ring Fence from the Subsidiary Alliance and assess how the later system reduced Indian states to dependence." A 60-word card with the five terms and the four stages.

---

### 4.4 Station H17-S4: "Paramountcy and paper annexation, 1813 to 1856"

**a. Title.** "Paramountcy and paper annexation: from supremacy to lapse"

**b. Date and event scope.** 1813 to 1856. Named concepts and events: Lord Hastings's paramountcy; the post-1818 settlement; Dalhousie's Doctrine of Lapse; Satara 1848; Jaitpur and Sambalpur 1849; Baghat 1850; Udaipur 1852; Jhansi 1853; Nagpur 1854; Awadh 1856.

**c. Learner question.** Once the Company had beaten every major Indian power, why did it need a legal doctrine to take a state, and how did the Doctrine of Lapse turn a family failure into an annexation?

**d. Trigger.** After the Third Maratha War and the settlement of 1818, the Company was the strongest military power in India. Military supremacy did not by itself answer the legal question: on what authority could the Company depose a ruler or take a state that had not fought it? Lord Hastings supplied the political answer in the language of paramountcy. Dalhousie supplied the legal answer in the language of lapse.

**e. Mechanism.**

**Paramountcy.** Under Lord Hastings (1813 to 1823) the Company's official policy became paramountcy. The Company's authority as paramount power superseded that of Indian rulers. As paramount power, the Company considered itself justified in annexing or threatening to annex any Indian state whenever conditions in that state violated British sensibilities. In some treaties the Company inserted a right to intervene under specified conditions. In other cases it intervened without such a provision, or in direct violation of one, to depose or set aside a ruler. The station must show the gap between treaty right and practice. That gap is the mechanism of paramountcy.

**Doctrine of Lapse.** The doctrine stated that an adopted son could be the heir to his foster father's private property, but not to the state. It was for the paramount power to decide whether to bestow the state on the adopted son or to annex it. The doctrine was said to rest on Hindu law and Indian custom, but Hindu law was inconclusive on the point. The pre-British instances of a sovereign annexing a vassal's state for lapse were rare. Dalhousie did not originate the doctrine. He applied it with more zeal and on a larger scale than his predecessors.

**Roster.** The dated roster is the exam object. It is also a source conflict zone.

| State | Date | Detail | Prose treatment |
| --- | --- | --- | --- |
| Satara | 1848 | First major lapse; the Raja had adopted a son before his death | Assert 1848 and the adoption |
| Jaitpur | 1849 | Bundelkhand state | Assert 1849; do not invent a ruler name |
| Sambalpur | 1849 | Odisha state | Assert 1849 |
| Baghat | 1850 | Small state; SPEC20 labels it Madhya Pradesh, later restored | Assert 1850 only after the region label and restoration source are verified; otherwise name Baghat without the region |
| Udaipur | 1852 | State in the Chhattisgarh region, later restored | Assert 1852 and the restoration only if the source lane verifies both |
| Jhansi | 1853 | Gangadhar Rao died; the adopted Damodar Rao was not recognised | Assert 1853 and the adoption |
| Nagpur | 1854 | Raghoji III died without a natural or adopted heir | Assert 1854 |
| Awadh | 1856 | Annexed on misgovernment, not lapse | Assert the distinction in bold prose |

The Jhansi and Nagpur dates are a live conflict. SPEC20 groups Jhansi and Nagpur under 1854. KR gives Nagpur 1853 and Jhansi 1854. The conventional teaching order is Jhansi 1853 and Nagpur 1854, and the H17 module specification uses that order. The prose adopts the conventional order and the ledger records both source variants. This is the one place where the station must tell the learner that the sources disagree, in one clean sentence, without turning the paragraph into a historiography seminar.

**Awadh.** Awadh was the oldest surviving subsidiary state. Its chronic maladministration was the Company's stated ground. Sleeman, the Resident, reported on the state; Outram, his successor, supported the report. Dalhousie hesitated and preferred permanent British administration with the Nawab retaining his title. The Court of Directors ordered annexation and the abolition of the throne in 1856. Wajid Ali Shah refused to sign away his rights and was exiled to Calcutta. The annexation was a political blunder that fed the revolt of 1857. Awadh is not a lapse case. It is the exception that proves the doctrine's boundaries.

**f. Outcome.** The Company converted military supremacy into a general claim of legal supremacy, and then used a narrow inheritance rule to annex states that had not rebelled. Dalhousie annexed eight states in eight years and about a quarter of a million square miles. The outcome was not only territory. It was a legitimacy crisis: every ruling family that had adopted an heir now had a reason to fear the next succession.

**g. Exam traps.**

- Awadh 1856 was annexed on grounds of misgovernment, not under the Doctrine of Lapse.
- Satara 1848 is the first major lapse. Do not start the roster with Jhansi.
- The Doctrine of Lapse did not originate with Dalhousie. He applied it more aggressively.
- The doctrine distinguished private property from political sovereignty. The adopted son could inherit the first, not the second.
- Baghat and Udaipur were restored. A roster that lists them as permanent annexations is wrong.
- The Jhansi and Nagpur dates conflict across the two canonical sources. Learn the conventional order and know that the conflict exists.
- Paramountcy is not a treaty. It is a claim of supremacy that could operate with or without a treaty clause.
- The Annexation of Awadh is not the same as the annexation of a lapsed state. The legal ground differs.

**h. Boundaries.** S4 does not narrate the Third Maratha War, the Pindari campaign or the Sikh wars. It does not teach the 1857 revolt. It does not teach the revenue settlement of Awadh. It does not teach the full Central India Agency, which belongs to S6. It uses Gwalior, Indore, Jaitpur, Baghat and Jhansi only as locations inside the policy story.

**i. Essential evidence.** SPEC20 PDF 154 to 156 (printed 123 to 125) for the Doctrine of Lapse, the lapsed states and Awadh. SPEC20 PDF 155 for the Awadh reports, the Court of Directors and the exile of Wajid Ali Shah. KR PDF 1650 for paramountcy under Lord Hastings. KR PDF 1651 to 1652 for Dalhousie's annexations, the quarter million square miles, the lapse cases and the Awadh ground. KR PDF 1686 for the Dalhousie chronology.

**j. Visual.** A three-step legal ladder: paramountcy, lapse, annexation. On the left, a treaty state with a Resident. On the right, a lapsed state with no ruler. A separate branch shows Awadh 1856 leaving the ladder at "misgovernment", not at "lapse". A timeline strip carries the roster. Text twin required.

**k. Answer engine.** A 5-marker on "What was the Doctrine of Lapse?" A 11-marker on "Examine how paramountcy and the Doctrine of Lapse extended Company rule between 1818 and 1856, and distinguish the annexation of Awadh from a lapse." A 60-word card with the doctrine, the roster and the Awadh exception.

---

### 4.5 Station H17-S5: "The district state, 1786 to 1857"

**a. Title.** "The district state: civil service and police"

**b. Date and event scope.** 1786 to 1857. Named officers and instruments: Cornwallis; Wellesley; Fort William College 1800; Haileybury 1806; Charter Act 1793; Charter Act 1853; Macaulay Committee 1854; daroga system 1791; Bentinck's police changes; Police Commission 1860 as horizon.

**c. Learner question.** How did the Company turn a commercial service into a district administration, and why did the collector-magistrate end up holding both revenue and order?

**d. Trigger.** The Company's early servants were merchants. They traded privately, accepted presents and collected revenue without a professional code. As territory grew, the Company needed officials who could assess revenue, keep accounts, settle disputes and maintain order in the same district. Corruption and private trade made the mercantile service unfit for government. The answer was a salaried, disciplined, covenanted service and a police force under official control.

**e. Mechanism.**

**Civil service.** Cornwallis (1786 to 1793) was the first to bring a regular civil service into existence. He raised salaries, enforced the rules against private trade, debarred servants from accepting presents and bribes, and enforced promotion by seniority. The Charter Act of 1793 reserved all posts worth 500 pounds a year for the covenanted servants of the Company. Wellesley set up Fort William College in 1800 to train new recruits. In 1806 the Court of Directors disapproved the college and set up the East India College at Haileybury in England for two years of training. The Charter Act of 1853 ended the Company's patronage and required recruitment by open competition. The Macaulay Committee of 1854 designed the examination. The 1833 Act had already declared that no Indian was to be denied office by religion, colour, birth or descent, but the declaration was not implemented in the service.

The social logic is as important as the chronology. The covenanted service was European at the top and Indian at the bottom. The higher posts were reserved, the examination was held in London and in English, and the age limit was kept low. The service was professional in form and exclusionary in composition.

**Police.** Before the British system, the Mughal order used faujdars for law and order, amils as revenue collectors with police duties, and kotwals in the cities. During the dual rule in Bengal the zamindars maintained thanedars. The zamindars often neglected the duty or colluded with dacoits. In 1770 the offices of faujdar and amil were abolished. In 1774 Warren Hastings restored the faujdars and asked the zamindars to assist them. In 1775 faujdar thanas were established in the major towns of large districts.

Cornwallis organised a regular police force in 1791 by modernising the old thana system. A daroga, an Indian officer, headed a thana, and a Superintendent of Police headed the district. The zamindars were relieved of their police duties. In 1808 Mayo appointed a Superintendent of Police for each division, assisted by spies called goyendas, but the spies preyed on the local people. In 1814 the Court of Directors abolished the appointment of darogas and their subordinates everywhere except Bengal. Bentinck (1828 to 1835) abolished the office of the Superintendent of Police. The collector-magistrate now headed the police in his jurisdiction, and the commissioner in each division acted as the Superintendent. The arrangement produced a badly organised force and placed a heavy burden on the collector-magistrate. The Police Commission of 1860 and the Indian Police Act of 1861 are the post-1857 settlement and sit on the horizon, not inside the station's main narrative.

**f. Outcome.** The district became the unit of government. The collector-magistrate combined revenue collection, magisterial authority and police control. The civil service became a career with salaries, rules and examinations. The police became an official force under the executive, not a zamindari duty. Both changes made the Company's rule administratively possible and both concentrated power in the same district officer.

**g. Exam traps.**

- Cornwallis organised the civil service. He did not create the Indian Civil Service of the 1858 to 1947 period.
- The Charter Act of 1853 introduced open competition. The Macaulay Committee of 1854 implemented it.
- The 1793 Charter Act reserved high posts for covenanted servants. It did not open them to Indians.
- The 1833 clause on Indian eligibility was a declaration, not an implemented recruitment policy.
- Cornwallis's 1791 police reform is the daroga system. Bentinck did not create the daroga system; he abolished the office of the district Superintendent of Police.
- The Police Act of 1861 is after 1857. It belongs to the post-revolt reorganisation.
- "Covenanted" refers to the Company's covenant with its servants. It is not a test of loyalty to the Crown.
- The collector-magistrate's combination of powers is the outcome of the period, not a single statute.

**h. Boundaries.** S5 does not teach the Permanent Settlement, the ryotwari or mahalwari systems, or the revenue rates. It does not teach the 1861 Police Act as a pre-1857 event. It does not teach the 1857 revolt. It does not narrate the full career of any single civil servant.

**i. Essential evidence.** SPEC20 PDF 544 to 546 (printed 513 to 515) for Cornwallis, Wellesley, Haileybury, the 1853 Act, the 1793 reservation and the exclusion of Indians. SPEC20 PDF 548 to 549 (printed 517 to 518) for the pre-British police, the 1770 to 1775 changes, Cornwallis 1791, Mayo 1808, the 1814 order, Bentinck and the 1860 to 1861 settlement. KR PDF 1682 to 1683 for the civil service stages, Cornwallis's reforms and the later Indianisation debate.

**j. Visual.** A district pyramid. At the top, the Governor-General in Council. Below, the commissioner. Below, the collector-magistrate. Below, the daroga and the thana. Beside the pyramid, a civil service timeline from 1786 to 1853. The visual must show that revenue and police meet in the same district officer. Text twin required.

**k. Answer engine.** A 5-marker on "What was the daroga system?" A 11-marker on "Trace the evolution of the civil services and the police from Cornwallis to 1857, and explain why the district officer became the centre of Company administration." A 60-word card with the service and police dates.

---

### 4.6 Station H17-S6: "Law, army and the Central India order, 1772 to 1856"

**a. Title.** "Law, army and the Central India order: the coercive state and its map"

**b. Date and event scope.** 1772 to 1856, with the Central India order after 1818. Named instruments and events: Hastings's judicial plan 1772; Supreme Court 1774; Cornwallis Code 1793; Bentinck's judicial changes 1828 to 1833; Macaulay's Law Commission 1833; the Company and Queen's armies before 1857; the Central India Agency 1854; the residencies at Gwalior, Indore, Bhopal and Rewa.

**c. Learner question.** How did the Company make its courts and its army regular, and how did that legal and military order reach Central India?

**d. Trigger.** The Company could collect revenue and station troops, but it could not rule without courts that settled property and crime, and it could not hold territory without an army that obeyed. In Central India, the settlements of 1817 to 1818 left a patchwork of princely states under treaties, Residents and subsidiary forces. The Company needed an administrative layer to manage that patchwork. The Central India Agency is that layer.

**e. Mechanism.**

**Army.** Before 1857 there were two separate military forces under British control in India. The Queen's army was part of the Crown's military force. The Company's troops were a mixture of European regiments of Britons and Native regiments recruited locally, with British officers. The Company's army was the backbone of its rule. Indians were excluded from the officer ranks. The highest rank an Indian could reach until 1914 was subedar, and commissioned ranks opened only from 1918. Europeans held a monopoly of artillery and the more advanced departments, and Indian regiments received inferior rifles. After 1857 the commissions of 1859 and 1879 reorganised the army on the principle of a one-third white army, a ratio of Europeans to Indians, and a policy of balance and counterpoise. The post-1857 material sits on the horizon; the station's main object is the pre-1857 structure and its racial logic.

**Judiciary.** The judicial order developed in three layers.

1. **Hastings, 1772 to 1785.** District Diwani Adalats tried civil disputes under the collector, applying Hindu law to Hindus and Muslim law to Muslims. Appeals went to the Sadar Diwani Adalat, which functioned under a president and two members of the Supreme Council. District Fauzdari Adalats tried criminal disputes under an Indian officer assisted by qazis and muftis, under the general supervision of the collector, and applied Muslim law. Capital punishment and confiscation required the approval of the Sadar Nizamat Adalat at Murshidabad, headed by a deputy nizam assisted by the chief qazi and chief mufti. The Supreme Court at Calcutta, established in 1774, could try all British subjects within Calcutta and the subordinate factories, including Indians and Europeans, and had original and appellate jurisdiction. Its jurisdiction often clashed with the other courts.
2. **Cornwallis, 1786 to 1793.** The District Fauzdari Courts were abolished. Circuit courts were established at Calcutta, Dacca, Murshidabad and Patna with European judges, acting as courts of appeal for civil and criminal cases. The Sadar Nizamat Adalat was shifted to Calcutta and placed under the Governor-General and the Supreme Council, assisted by the chief qazi and chief mufti. The District Diwani Adalat became the District, City or Zila Court under a district judge. The collector was left with revenue administration and no magisterial functions. A gradation of civil courts was established: Munsiff's Court under Indian officers, Registrar's Court under a European judge, District Court under the district judge, four Circuit Courts as provincial courts of appeal, Sadar Diwani Adalat at Calcutta, and the King-in-Council for appeals of 5,000 pounds and above. The Cornwallis Code separated revenue from justice, brought European subjects under the jurisdiction of the courts, made government officials answerable to the civil courts for acts done in their official capacity, and established the principle of the sovereignty of law.
3. **Bentinck, 1828 to 1833.** The four circuit courts were abolished and their functions transferred to collectors under the supervision of the commissioner of revenue and circuit. Sadar Diwani Adalat and Sadar Nizamat Adalat were set up at Allahabad for the convenience of the people of the upper provinces. Persian had been the official language of the courts; the suitor now had the option of Persian or a vernacular language, while English replaced Persian in the Supreme Court. In 1833 a Law Commission was set up under Macaulay to codify Indian laws. The Civil Procedure Code of 1859, the Indian Penal Code of 1860 and the Criminal Procedure Code of 1861 are the later outputs and sit on the horizon.

**Central India.** The treaty settlements after 1817 to 1818 placed Gwalior under the Scindias, Indore under the Holkars, Bhopal under the Nawabs and Rewa under the Baghelas, each with a Resident and a subsidiary force or political supervision. The Central India Agency was formed in 1854 with its headquarters at Indore to supervise these states as one political charge. The station treats the Agency as the administrative completion of the residency system: the Company no longer needed to conquer each state, because it already controlled their external relations, their armies and their succession disputes. The exact formation year, the first Agent and the headquarters require source verification before prose. The project mandate requires the Agency, and the source gap is recorded rather than filled by invention.

For Madhya Pradesh, the station uses only the states that the policy story already carries: Gwalior and Indore as the two great residencies; Bhopal and Rewa as the smaller Central India courts; Jaitpur in Bundelkhand and Baghat in the region the source labels Madhya Pradesh as lapse cases; Jhansi as the lapse that becomes the 1857 flashpoint. It does not invent a district, a court building, a residency address or a ruler's personal detail.

**f. Outcome.** The Company acquired a court system with a hierarchy, a professional army with a racial bar, and a political agency that managed Central India without annexing every state. The legal order gave property and crime a regular procedure. The army gave the order force. The Agency gave it a map. The 1857 revolt tested all three, and the 1858 Crown transfer replaced the Company without dismantling the administrative machine.

**g. Exam traps.**

- The Supreme Court was established in 1774 under the Regulating Act of 1773. It is not a 1773 institution in the sense of opening in that year.
- Hastings created the Diwani and Fauzdari Adalats. Cornwallis reorganised them; he did not create the Supreme Court.
- The Cornwallis Code separated revenue from justice. It did not abolish the district judge.
- Bentinck abolished the four circuit courts. He did not create them.
- The codes of 1859, 1860 and 1861 are post-1857 outputs of the 1833 Law Commission. They are not pre-1857 statutes.
- The 1865 High Courts are post-1857. They merged the Supreme Court and the Sadar Adalats.
- The Central India Agency is an administrative charge, not a treaty and not an annexation.
- Gwalior and Indore are residencies, not lapsed states. Jhansi and Jaitpur are the lapse cases.
- The Company's army before 1857 was not the Indian Army of the Crown. It was a Company force with European and Native regiments.

**h. Boundaries.** S6 does not narrate the 1857 revolt, the 1858 Crown transfer, the 1861 Police Act, the 1861 Indian Councils Act or the 1865 High Courts. It names them as horizons. It does not teach the full revenue settlement. It does not teach the military history of the wars that produced the treaties. It does not use unverified MP local detail.

**i. Essential evidence.** SPEC20 PDF 550 to 554 (printed 519 to 523) for the army, the judiciary, Hastings, Cornwallis, Bentinck, the 1833 Law Commission and the later codes. KR PDF 1672 to 1678 for the structure of the British Raj and the ideology of the administrative state. KR PDF 1682 for the collector and the separation of revenue from judicial and police functions. For the Central India Agency, no verified page has been read; the claim is marked GAP in section 8 and must be resolved before prose.

**j. Visual.** A judicial hierarchy chart: Supreme Court and Sadar Adalats at the top, Circuit and District Courts in the middle, Munsiff and Registrar Courts at the base. Beside it, a Central India residency map with Gwalior, Indore, Bhopal and Rewa, and a separate marker for the lapsed states of Jaitpur, Baghat and Jhansi. Text twin required.

**k. Answer engine.** A 5-marker on "What was the Cornwallis Code?" A 11-marker on "Trace the judicial reforms of Hastings, Cornwallis and Bentinck, and assess how the Central India Agency completed the Company's administrative control after 1818." A 60-word card with the three judicial layers and the four Central India residencies.

---

## 5. Cross-station discriminations

These are the questions a learner must be able to answer after the chapter, without a prompt. The BDD suite tests them directly.

| Discrimination | Correct answer | Common error | Stations |
| --- | --- | --- | --- |
| Regulation versus sovereignty | 1773 regulates; 1858 transfers | "The Regulating Act gave India to the Crown" | S1, S2 |
| Board of Control versus Court of Directors | Board is political, Court is commercial and patronage | Treating them as one body | S1 |
| Governor-General of Bengal versus Governor-General of India | 1773 versus 1833 | Using the titles interchangeably | S1, S2 |
| Ring Fence versus Subsidiary Alliance | Buffer at neighbour's cost versus garrison and Resident inside the state | Treating them as the same policy | S3 |
| First subsidiary state versus first protection arrangement | Hyderabad 1798 versus Awadh 1765 | "Awadh was the first subsidiary alliance" | S3 |
| Paramountcy versus Doctrine of Lapse | General claim of supremacy versus a specific inheritance rule | Using "lapse" for every annexation | S4 |
| Lapse versus misgovernment | Satara and Jhansi versus Awadh 1856 | "Awadh lapsed" | S4 |
| Civil service versus police | Recruitment and district administration versus force under the magistrate | Merging the two into one reform | S5 |
| Cornwallis versus Bentinck in police | Daroga system 1791 versus abolition of the district SP | Crediting Bentinck with the daroga system | S5 |
| Supreme Court versus Sadar Adalats | Royal charter court versus Company courts | Treating the Supreme Court as the top of the Company hierarchy | S6 |
| Central India Agency versus annexation | Political supervision versus direct rule | "The Agency annexed Central India" | S6 |
| 1853 versus 1858 | Patronage ends versus Company rule ends | "1853 ended Company rule" | S2, S6 |

---

## 6. Voice and pedagogy

### 6.1 The Smart Friend doctrine

The chapter speaks like a strong teacher who knows the learner is intelligent and short of time. It does not defend the topic, apologise for its complexity, or announce that it is being careful. It explains the mechanism and lets the mechanism carry the weight.

| Avoid | Write instead |
| --- | --- |
| "It is important to note that the Regulating Act did not transfer power." | "The Regulating Act did not hand India to the Crown. It handed Parliament a seat inside the Company's correspondence." |
| "Historians generally agree that..." | Name the historian only when the judgement matters, and then name the person and the book. Otherwise state the fact. |
| "This is a complex and debated topic." | State the two positions in one sentence and move to the consequence. |
| "Some say that..." | "Spectrum groups Jhansi and Nagpur under 1854. Krishna Reddy reverses the two dates. The conventional teaching order is Jhansi 1853 and Nagpur 1854, and that is the order this chapter uses." |
| "It is worth remembering that..." | Delete the frame. Give the fact. |
| "Needless to say..." | Delete. |
| "In conclusion, we can say..." | End on the mechanism, not on a summary of the summary. |

### 6.2 The four-beat body

Each station uses Trigger, Mechanism, Outcome and Exam Trap because the material is causal and the exam is date heavy. The beats are not decorative boxes. The Trigger names the problem. The Mechanism does the teaching. The Outcome states what changed. The Exam Trap states the discrimination that the examiner will test.

### 6.3 No invented scenes

The chapter may describe a real setting only when a source supports the detail. It must not invent dialogue for Hastings, Wellesley, Cornwallis, Bentinck or Dalhousie. It must not invent a durbar scene, a Residency room, a court exchange or a soldier's thought. A sensory hook is allowed only as a real, sourced object: the dispatch, the statute, the map, the roster, the court record.

### 6.4 Honest uncertainty

Where the sources disagree, the student text says so once, in plain language, and then adopts a position for teaching. The ledger records both variants. The prose does not pretend that the conflict does not exist and does not turn the station into a review of historiography.

---

## 7. Visual and answer engine plan

### 7.1 Visual inventory

| Visual ID | Station | Type | What it must explain | Text twin |
| --- | --- | --- | --- | --- |
| H17-V1 | S1 | Four-column statutory stepper plus dual-leash diagram | What each statute changed and who pulled the leash | Required |
| H17-V2 | S2 | Charter clock and monopoly matrix | What was renewed, what was removed, what was added | Required |
| H17-V3 | S3 | Two-panel Ring Fence versus Subsidiary Alliance plus roster | The difference between a buffer and a client | Required |
| H17-V4 | S4 | Paramountcy to lapse ladder plus Awadh branch | How supremacy becomes annexation and why Awadh is different | Required |
| H17-V5 | S5 | District pyramid plus service timeline | Where revenue and police meet | Required |
| H17-V6 | S6 | Judicial hierarchy plus Central India residency map | How the courts rank and where the residencies sit | Required |

Every visual must be static SVG or a static table. No script, no canvas, no interactive element. Every visual must carry a semantic text twin in the HTML. The text twin is not a caption. It is a complete table or list that conveys the same content.

### 7.2 Answer engine

| Station | 5-marker | 11-marker | 60-word card |
| --- | --- | --- | --- |
| S1 | Why is 1773 a regulatory act, not a transfer of power? | Control of the Company from 1773 to 1786 | Four instruments, four consequences |
| S2 | Which Charter Act ended the commercial monopoly? | From trading corporation to state agency, 1793 to 1853 | Four renewals, four signatures |
| S3 | Five conditions of the Subsidiary Alliance | Ring Fence versus Subsidiary Alliance | Five terms, four stages, roster |
| S4 | What was the Doctrine of Lapse? | Paramountcy and lapse, 1818 to 1856, with Awadh | Doctrine, roster, Awadh exception |
| S5 | What was the daroga system? | Civil service and police from Cornwallis to 1857 | Service and police dates |
| S6 | What was the Cornwallis Code? | Judicial reforms and the Central India order | Three judicial layers, four residencies |

Each 5-marker answer must fit a 45-second margin sketch. Each 11-marker answer must carry a scoring rubric with a thesis, three mechanism paragraphs and a judgement. Each 60-word card must be usable for last-minute revision and must contain only verified claims.

---

## 8. Claim requirements for the evidence ledger

### 8.1 Ledger schema

The evidence ledger at `work/topics/history-modern/h17/audits/H17-CLAIM-EVIDENCE-TABLE.md` must use these columns:

| Field | Meaning |
| --- | --- |
| Claim ID | Stable ID in the form H17-S1-C01 |
| Station | S1 to S6 |
| Claim requirement | One atomic assertion that the prose will make |
| Evidence class | STATUTE, TEXT, INFERENCE, GLOSS or CONFLICT |
| Primary witness | The source and locator that carries the claim |
| Second witness | A second source and locator, or NONE |
| Gate | READ, VERIFIED, CONFLICT, GAP or DROP |
| Prose treatment | ASSERT, HEDGE, CROSS-REF or OMIT |
| Note | The exact qualification, conflict or inference basis |

A claim may enter the prose only when its gate is VERIFIED or when it is an INFERENCE that the prose explicitly marks as reasoning. A claim with gate GAP stays out of the prose. A claim with gate CONFLICT may enter only with the conflict stated in the ledger and a teaching position recorded.

### 8.2 Claim seed table

The table below is the complete seed set extracted from this station map. It is not a verified ledger. It is the list of claims the ledger must carry before authoring begins. The seed table compresses the schema to seven columns for reading; the ledger must restore the Note column for every row.

#### S1 claims

| Claim ID | Claim requirement | Class | Primary witness | Second witness | Gate | Prose |
| --- | --- | --- | --- | --- | --- | --- |
| H17-S1-C01 | The Company held the Diwani of Bengal, Bihar and Orissa after 1765 and governed through a dual system | TEXT | SPEC20 PDF 533 | KR PDF 1614 | READ | ASSERT |
| H17-S1-C02 | In 1767 the British government demanded 10 per cent of a plunder estimated at four million pounds a year | TEXT | SPEC20 PDF 533 | NONE | READ | ASSERT |
| H17-S1-C03 | The dual system produced corruption, oppressive revenue collection and Company bankruptcy while servants flourished | TEXT | SPEC20 PDF 533 | NONE | READ | ASSERT |
| H17-S1-C04 | The Regulating Act 1773 recognised the Company's administrative and political role and introduced centralised administration | STATUTE | SPEC20 PDF 533 to 534 | KR PDF 1693 | READ | ASSERT |
| H17-S1-C05 | The Court of Directors had to submit revenue, civil and military correspondence to the British government | STATUTE | SPEC20 PDF 534 | KR PDF 1693 | READ | ASSERT |
| H17-S1-C06 | Bengal was governed by a Governor-General and a Council of Four acting by majority, with Hastings and four others named in the Act | STATUTE | SPEC20 PDF 534 | KR PDF 1693 | READ | ASSERT |
| H17-S1-C07 | A Supreme Court was established at Calcutta with original and appellate jurisdiction, and its jurisdiction clashed with the Council | STATUTE | SPEC20 PDF 534 | KR PDF 1693 | READ | ASSERT |
| H17-S1-C08 | The Governor-General received some power over Bombay and Madras, but the provision was vague | STATUTE | SPEC20 PDF 534 | KR PDF 1693 | READ | ASSERT |
| H17-S1-C09 | The Amending Act 1781 defined the Supreme Court's jurisdiction inside Calcutta, applied the personal law of the defendant, gave official immunity and protected social and religious usages | STATUTE | SPEC20 PDF 534 | NONE | READ | ASSERT |
| H17-S1-C10 | Pitt's India Act 1784 termed the territories British possessions and created a Board of Control with the Chancellor of the Exchequer, a Secretary of State and four Privy Councillors | STATUTE | SPEC20 PDF 534 to 535 | KR PDF 1694 | READ | ASSERT |
| H17-S1-C11 | The Board of Control supervised civil, military and revenue affairs and approved all dispatches, creating dual control | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S1-C12 | The 1784 Act gave the Governor-General a Council of Three including the Commander-in-Chief and subordinated Bombay and Madras | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S1-C13 | The 1784 Act prohibited aggressive wars and treaties, and the prohibition was often breached | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S1-C14 | The Act of 1786 gave Cornwallis the powers of Governor-General and Commander-in-Chief and allowed him to override the Council with responsibility | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S1-C15 | The 1773 Act did not transfer sovereignty to the Crown; the Company retained administration and patronage | INFERENCE | Derived from H17-S1-C04 to C14 | NONE | READ | ASSERT |
| H17-S1-C16 | The 1773 Act created the Governor-General of Bengal, not the Governor-General of India; the 1833 Act creates the latter title | STATUTE | SPEC20 PDF 534 and 537 | KR PDF 1695 | READ | ASSERT |

#### S2 claims

| Claim ID | Claim requirement | Class | Primary witness | Second witness | Gate | Prose |
| --- | --- | --- | --- | --- | --- | --- |
| H17-S2-C01 | The Charter Act 1793 renewed the Company's commercial privileges for twenty years | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S2-C02 | The 1793 Act required an annual payment of 500,000 pounds to the British government after expenses, interest, dividends and salaries | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S2-C03 | The 1793 Act required royal approval for the appointment of the Governor-General, governors and Commander-in-Chief | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S2-C04 | The 1793 Act barred senior officials from leaving India without permission and treated departure as resignation | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S2-C05 | The 1793 Act allowed privilege or country trade licences and opened the way for opium shipments to China | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S2-C06 | The 1793 Act separated revenue administration from judicial functions and the Maal Adalats disappeared | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S2-C07 | The 1793 Act provided that Home Government members were paid from Indian revenues, a practice that continued to 1919 | STATUTE | SPEC20 PDF 535 | NONE | READ | ASSERT |
| H17-S2-C08 | The 1813 Act ended the Company's monopoly of trade in India but retained the China trade and the tea trade | STATUTE | SPEC20 PDF 536 | KR PDF 1695 | READ | ASSERT |
| H17-S2-C09 | The 1813 Act gave shareholders a 10.5 per cent dividend on Indian revenue | STATUTE | SPEC20 PDF 536 | KR PDF 1695 | READ | ASSERT |
| H17-S2-C10 | The 1813 Act retained territories and revenue for twenty years more without prejudice to the sovereignty of the Crown, the first explicit definition of the constitutional position | STATUTE | SPEC20 PDF 536 | KR PDF 1695 | READ | ASSERT |
| H17-S2-C11 | The 1813 Act enlarged the powers of the Board of Control | STATUTE | SPEC20 PDF 536 | NONE | READ | ASSERT |
| H17-S2-C12 | The 1813 Act set aside one lakh rupees a year for literature, learning and science | STATUTE | SPEC20 PDF 536 | KR PDF 1695 | READ | ASSERT |
| H17-S2-C13 | The 1813 Act required the regulations of Madras, Bombay and Calcutta to be laid before Parliament | STATUTE | SPEC20 PDF 536 | NONE | READ | ASSERT |
| H17-S2-C14 | The 1813 Act required separate accounts for commercial transactions and territorial revenues and permitted Christian missionaries | STATUTE | SPEC20 PDF 536 | NONE | READ | ASSERT |
| H17-S2-C15 | The 1833 Act extended the lease and provided that India was to be governed in the name of the Crown | STATUTE | SPEC20 PDF 536 | KR PDF 1696 | READ | ASSERT |
| H17-S2-C16 | The 1833 Act ended the China and tea monopoly and lifted restrictions on European immigration and property | STATUTE | SPEC20 PDF 536 | KR PDF 1696 | READ | ASSERT |
| H17-S2-C17 | The 1833 Act centralised finance, legislation and administration under the Governor-General and removed the legislative powers of Madras and Bombay | STATUTE | SPEC20 PDF 537 | KR PDF 1696 | READ | ASSERT |
| H17-S2-C18 | The 1833 Act added a Law Member, provided for codification and created the Indian Law Commission under Macaulay | STATUTE | SPEC20 PDF 537 | KR PDF 1696 and 1699 | READ | ASSERT |
| H17-S2-C19 | The 1833 Act declared that no Indian was to be denied office by religion, colour, birth or descent, but the declaration was not implemented | STATUTE | SPEC20 PDF 537 and 545 | KR PDF 1696 | READ | ASSERT |
| H17-S2-C20 | The 1833 Act urged the amelioration of slavery and slavery was abolished in 1843 | STATUTE | SPEC20 PDF 537 | NONE | READ | ASSERT |
| H17-S2-C21 | The 1853 Act allowed the Company to hold territories until Parliament provided otherwise and reduced the Court of Directors to 18 | STATUTE | SPEC20 PDF 537 | NONE | READ | ASSERT |
| H17-S2-C22 | The 1853 Act dissolved Company patronage and required recruitment by open competitive examination | STATUTE | SPEC20 PDF 537 | KR PDF 1696 | READ | ASSERT |
| H17-S2-C23 | The 1853 Act made the Law Member a full member of the Executive Council and added six members for legislative purposes | STATUTE | SPEC20 PDF 537 | KR PDF 1696 | READ | ASSERT |
| H17-S2-C24 | The 1853 Act separated executive and legislative functions, created the Indian Legislative Council and introduced local representation | STATUTE | SPEC20 PDF 537 to 538 | KR PDF 1696 | READ | ASSERT |
| H17-S2-C25 | The 1853 Act did not end Company rule; it ended patronage and opened the services | INFERENCE | Derived from H17-S2-C21 to C24 | NONE | READ | ASSERT |
| H17-S2-C26 | The Macaulay Committee of 1854 implemented the competitive examination; it is not the 1853 Act | TEXT | SPEC20 PDF 544 to 545 | NONE | READ | ASSERT |

#### S3 claims

| Claim ID | Claim requirement | Class | Primary witness | Second witness | Gate | Prose |
| --- | --- | --- | --- | --- | --- | --- |
| H17-S3-C01 | Hastings faced a combination of the Marathas, Mysore and Hyderabad, with the Afghan ruler Zaman Shah as a northern threat | TEXT | SPEC20 PDF 150 to 151 | NONE | READ | ASSERT |
| H17-S3-C02 | The Ring Fence aimed at buffer zones to defend the Company's frontiers by defending the frontiers of its neighbours | TEXT | SPEC20 PDF 151 | NONE | READ | ASSERT |
| H17-S3-C03 | The Company undertook to defend Awadh's frontier on condition that the Nawab paid for the defending army | TEXT | SPEC20 PDF 151 | NONE | READ | ASSERT |
| H17-S3-C04 | The defence of Awadh constituted the defence of Bengal | TEXT | SPEC20 PDF 151 | NONE | READ | ASSERT |
| H17-S3-C05 | Ring-fence states received military assistance at their own expense and maintained subsidiary forces organised, equipped and commanded by Company officers | TEXT | SPEC20 PDF 151 | NONE | READ | ASSERT |
| H17-S3-C06 | Wellesley's subsidiary alliance was an extension of the ring fence and sought to reduce Indian states to dependence | TEXT | SPEC20 PDF 151 | KR PDF 1648 | READ | ASSERT |
| H17-S3-C07 | Wellesley feared French revival and a Napoleonic attack on the western coast from Mauritius | TEXT | SPEC20 PDF 152 | NONE | READ | ASSERT |
| H17-S3-C08 | The five terms were a permanent British force, a subsidy or ceded territory, a Resident, no European employment without permission, and no war or foreign relations without consultation | TEXT | SPEC20 PDF 151 | KR PDF 1648 | READ | ASSERT |
| H17-S3-C09 | The British promised defence and non-interference in internal matters in return for the five terms | TEXT | SPEC20 PDF 151 | NONE | READ | ASSERT |
| H17-S3-C10 | The subsidiary alliance passed through four stages: troops offered, common cause, money instead of men, and cession on default | TEXT | SPEC20 PDF 153 | NONE | READ | ASSERT |
| H17-S3-C11 | Hyderabad accepted in September 1798 and again in 1800 and was the first subsidiary ally | TEXT | SPEC20 PDF 153 | KR PDF 1684 | READ | ASSERT |
| H17-S3-C12 | Mysore accepted in 1799, Tanjore in October 1799 and Awadh in November 1801 | TEXT | SPEC20 PDF 153 | NONE | READ | ASSERT |
| H17-S3-C13 | The Peshwa accepted the subsidiary alliance at Bassein in December 1802 | TEXT | SPEC20 PDF 136 | KR PDF 1661 | CONFLICT | HEDGE |
| H17-S3-C14 | Bhonsle accepted at Deogaon in December 1803 and Scindia at Surji-Anjangaon in December 1803, ratified February 1804 | TEXT | SPEC20 PDF 136 and 153 | NONE | READ | ASSERT |
| H17-S3-C15 | The Rajput states accepted in 1818 and Holkar was the last Maratha acceptor in 1818 | TEXT | SPEC20 PDF 153 | NONE | READ | ASSERT |
| H17-S3-C16 | The alliance stripped the ruler of external sovereignty, imposed a Resident, consumed revenue and protected oppressive rulers | TEXT | SPEC20 PDF 152 | NONE | READ | ASSERT |
| H17-S3-C17 | Awadh in 1765 is the first state in the earlier protection arrangement, not the first subsidiary alliance | INFERENCE | Derived from H17-S3-C03 and C11 | NONE | READ | ASSERT |
| H17-S3-C18 | The difference between a buffer and a client is the presence of a permanent garrison, a Resident and surrendered foreign relations | INFERENCE | Derived from H17-S3-C02 to C09 | NONE | READ | ASSERT |

#### S4 claims

| Claim ID | Claim requirement | Class | Primary witness | Second witness | Gate | Prose |
| --- | --- | --- | --- | --- | --- | --- |
| H17-S4-C01 | After 1818 the Company was the strongest military power in India | TEXT | SPEC20 PDF 137 | KR PDF 1650 | READ | ASSERT |
| H17-S4-C02 | Lord Hastings made paramountcy the official policy: Company authority superseded that of Indian rulers | TEXT | SPEC20 PDF 137 | KR PDF 1650 | READ | ASSERT |
| H17-S4-C03 | The Company claimed the right to annex or threaten any state whose conditions violated British sensibilities | TEXT | SPEC20 PDF 137 | KR PDF 1650 | READ | ASSERT |
| H17-S4-C04 | Some treaties gave the Company a right to intervene; in other cases it intervened without a treaty clause or against one | TEXT | SPEC20 PDF 137 | KR PDF 1650 | READ | ASSERT |
| H17-S4-C05 | The Doctrine of Lapse held that an adopted son could inherit private property but not the state | TEXT | SPEC20 PDF 154 | KR PDF 1651 | READ | ASSERT |
| H17-S4-C06 | The doctrine claimed Hindu law and custom, but Hindu law was inconclusive and pre-British lapse annexations were rare | TEXT | SPEC20 PDF 154 to 155 | KR PDF 1651 | READ | ASSERT |
| H17-S4-C07 | Dalhousie did not originate the doctrine; he applied it more zealously than his predecessors | TEXT | SPEC20 PDF 155 to 156 | KR PDF 1652 | READ | ASSERT |
| H17-S4-C08 | Satara was annexed in 1848 and was the first major lapse | TEXT | SPEC20 PDF 156 | KR PDF 1686 | READ | ASSERT |
| H17-S4-C09 | Jaitpur in Bundelkhand and Sambalpur in Odisha were annexed in 1849 | TEXT | SPEC20 PDF 156 | KR PDF 1686 | READ | ASSERT |
| H17-S4-C10 | Baghat was annexed in 1850 and later restored | TEXT | SPEC20 PDF 156 | NONE | GAP | HEDGE |
| H17-S4-C11 | Udaipur was annexed in 1852 and later restored | TEXT | SPEC20 PDF 156 | NONE | GAP | HEDGE |
| H17-S4-C12 | Jhansi was annexed in 1853 after Gangadhar Rao's death and the rejection of Damodar Rao | TEXT | SPEC20 PDF 156 | KR PDF 1652 | CONFLICT | HEDGE |
| H17-S4-C13 | Nagpur was annexed in 1854 after Raghoji III died without a natural or adopted heir | TEXT | SPEC20 PDF 156 | KR PDF 1652 | CONFLICT | HEDGE |
| H17-S4-C14 | Awadh was annexed in 1856 on grounds of misgovernment, not lapse, after the Sleeman and Outram reports | TEXT | SPEC20 PDF 155 | KR PDF 1651 | READ | ASSERT |
| H17-S4-C15 | Wajid Ali Shah refused to sign away his rights and was exiled to Calcutta | TEXT | SPEC20 PDF 155 | NONE | READ | ASSERT |
| H17-S4-C16 | Dalhousie annexed eight states and about a quarter of a million square miles in eight years | TEXT | SPEC20 PDF 156 | KR PDF 1651 | READ | ASSERT |

#### S5 claims

| Claim ID | Claim requirement | Class | Primary witness | Second witness | Gate | Prose |
| --- | --- | --- | --- | --- | --- | --- |
| H17-S5-C01 | The term civil service began as a distinction between commercial servants and military or naval servants | TEXT | SPEC20 PDF 544 | KR PDF 1682 | READ | ASSERT |
| H17-S5-C02 | Cornwallis was the first to bring a regular civil service into existence and organise it | TEXT | SPEC20 PDF 544 | KR PDF 1682 | READ | ASSERT |
| H17-S5-C03 | Cornwallis raised salaries, enforced the rules against private trade, banned presents and bribes, and promoted by seniority | TEXT | SPEC20 PDF 545 | KR PDF 1682 | READ | ASSERT |
| H17-S5-C04 | The Charter Act 1793 reserved all posts worth 500 pounds a year for covenanted servants | STATUTE | SPEC20 PDF 545 | NONE | READ | ASSERT |
| H17-S5-C05 | Wellesley set up Fort William College in 1800 for the training of new recruits | TEXT | SPEC20 PDF 545 | NONE | READ | ASSERT |
| H17-S5-C06 | In 1806 the Court of Directors disapproved Fort William College and set up Haileybury for two years of training | TEXT | SPEC20 PDF 545 | NONE | READ | ASSERT |
| H17-S5-C07 | The Charter Act 1853 ended Company patronage and required open competition | STATUTE | SPEC20 PDF 545 | KR PDF 1682 | READ | ASSERT |
| H17-S5-C08 | The 1833 Act opened the services to Indians in theory, but the provision was not implemented | STATUTE | SPEC20 PDF 545 | KR PDF 1683 | READ | ASSERT |
| H17-S5-C09 | Before the British system, faujdars, amils, kotwals and zamindari thanedars carried law and order duties | TEXT | SPEC20 PDF 548 | NONE | READ | ASSERT |
| H17-S5-C10 | In 1770 the offices of faujdar and amil were abolished; Hastings restored the faujdars in 1774 and faujdar thanas were set up in 1775 | TEXT | SPEC20 PDF 548 | NONE | READ | ASSERT |
| H17-S5-C11 | Cornwallis organised a regular police force in 1791 with thanas under a daroga and a Superintendent of Police at the district head, and relieved the zamindars | TEXT | SPEC20 PDF 549 | NONE | READ | ASSERT |
| H17-S5-C12 | Mayo appointed a Superintendent of Police for each division in 1808, assisted by goyendas | TEXT | SPEC20 PDF 549 | NONE | READ | ASSERT |
| H17-S5-C13 | In 1814 the Court of Directors abolished darogas and subordinates everywhere except Bengal | TEXT | SPEC20 PDF 549 | NONE | READ | ASSERT |
| H17-S5-C14 | Bentinck abolished the office of the Superintendent of Police and made the collector-magistrate head the district police, with the commissioner as SP | TEXT | SPEC20 PDF 549 | NONE | READ | ASSERT |
| H17-S5-C15 | The Police Commission of 1860 led to the Indian Police Act of 1861, with an Inspector-General in the province and a Superintendent in the district | TEXT | SPEC20 PDF 549 | NONE | READ | HORIZON |
| H17-S5-C16 | The district officer became the hinge of revenue, magistracy and police by the end of the period | INFERENCE | Derived from H17-S5-C02 to C14 | NONE | READ | ASSERT |

#### S6 claims

| Claim ID | Claim requirement | Class | Primary witness | Second witness | Gate | Prose |
| --- | --- | --- | --- | --- | --- | --- |
| H17-S6-C01 | Before 1857 there were two military forces under British control in India: the Queen's army and the Company's troops | TEXT | SPEC20 PDF 550 | NONE | READ | ASSERT |
| H17-S6-C02 | The Company's troops were a mixture of European regiments and Native regiments with British officers | TEXT | SPEC20 PDF 550 | NONE | READ | ASSERT |
| H17-S6-C03 | Indians were excluded from officer ranks and the highest rank available until 1914 was subedar | TEXT | SPEC20 PDF 550 | NONE | READ | ASSERT |
| H17-S6-C04 | Europeans held a monopoly of artillery and advanced departments, and Indian regiments received inferior rifles | TEXT | SPEC20 PDF 550 | NONE | READ | ASSERT |
| H17-S6-C05 | The post-1857 commissions of 1859 and 1879 reorganised the army on a one-third white ratio and a policy of balance and counterpoise | TEXT | SPEC20 PDF 550 to 551 | NONE | READ | HORIZON |
| H17-S6-C06 | Hastings established District Diwani Adalats for civil disputes under the collector, applying Hindu law to Hindus and Muslim law to Muslims | TEXT | SPEC20 PDF 552 | NONE | READ | ASSERT |
| H17-S6-C07 | Appeals from District Diwani Adalats went to the Sadar Diwani Adalat under a president and two Supreme Council members | TEXT | SPEC20 PDF 552 | NONE | READ | ASSERT |
| H17-S6-C08 | District Fauzdari Adalats tried criminal disputes under an Indian officer with qazis and muftis, under the collector's supervision, applying Muslim law | TEXT | SPEC20 PDF 552 | NONE | READ | ASSERT |
| H17-S6-C09 | The Sadar Nizamat Adalat at Murshidabad was headed by a deputy nizam with the chief qazi and chief mufti and approved capital punishment and confiscation | TEXT | SPEC20 PDF 552 | NONE | READ | ASSERT |
| H17-S6-C10 | The Supreme Court at Calcutta was established in 1774 under the 1773 Act and could try all British subjects in Calcutta and the subordinate factories | STATUTE | SPEC20 PDF 552 | KR PDF 1693 | READ | ASSERT |
| H17-S6-C11 | Cornwallis abolished the District Fauzdari Courts and established circuit courts at Calcutta, Dacca, Murshidabad and Patna | TEXT | SPEC20 PDF 553 | NONE | READ | ASSERT |
| H17-S6-C12 | Cornwallis shifted the Sadar Nizamat Adalat to Calcutta under the Governor-General and Council | TEXT | SPEC20 PDF 553 | NONE | READ | ASSERT |
| H17-S6-C13 | Cornwallis made the District Diwani Adalat a Zila Court under a district judge and left the collector with revenue only | TEXT | SPEC20 PDF 553 | NONE | READ | ASSERT |
| H17-S6-C14 | The Cornwallis civil court gradation ran from Munsiff and Registrar to District, Circuit, Sadar and the King-in-Council for appeals of 5,000 pounds and above | TEXT | SPEC20 PDF 553 | NONE | READ | ASSERT |
| H17-S6-C15 | The Cornwallis Code separated revenue from justice, brought Europeans under jurisdiction, made officials answerable to civil courts and established the sovereignty of law | TEXT | SPEC20 PDF 553 | NONE | READ | ASSERT |
| H17-S6-C16 | Bentinck abolished the four circuit courts and transferred their functions to collectors under the commissioner of revenue and circuit | TEXT | SPEC20 PDF 553 | NONE | READ | ASSERT |
| H17-S6-C17 | Bentinck set up Sadar Diwani and Sadar Nizamat Adalats at Allahabad and allowed Persian or a vernacular in court, with English in the Supreme Court | TEXT | SPEC20 PDF 553 to 554 | NONE | READ | ASSERT |
| H17-S6-C18 | The 1833 Law Commission under Macaulay produced the Civil Procedure Code 1859, the Indian Penal Code 1860 and the Criminal Procedure Code 1861 | TEXT | SPEC20 PDF 554 | NONE | READ | HORIZON |
| H17-S6-C19 | The Supreme Court and Sadar Adalats were merged into High Courts at Calcutta, Bombay and Madras in 1865 | TEXT | SPEC20 PDF 554 | NONE | READ | HORIZON |
| H17-S6-C20 | The Central India Agency was formed in 1854 with headquarters at Indore to supervise Gwalior, Indore, Bhopal and Rewa | TEXT | No verified page read | NONE | GAP | HEDGE |
| H17-S6-C21 | Gwalior was the Scindia residency, Indore the Holkar residency, Bhopal the Nawab's court and Rewa the Baghela court | TEXT | No verified page read | NONE | GAP | HEDGE |
| H17-S6-C22 | Jaitpur, Baghat and Jhansi were the lapse cases inside the Central India and Bundelkhand story | TEXT | SPEC20 PDF 156 | NONE | READ | ASSERT |
| H17-S6-C23 | The 1857 revolt tested the administrative, judicial and military order built between 1773 and 1856 | INFERENCE | Derived from S1 to S6 | NONE | READ | HORIZON |

### 8.3 Claims that must not enter the prose

| Claim | Reason | Disposition |
| --- | --- | --- |
| The Regulating Act transferred Indian government to the Crown | False | DROP |
| The Board of Control was created in 1773 | False | DROP |
| Awadh was annexed under the Doctrine of Lapse | False | DROP |
| The 1853 Act ended Company rule | False | DROP |
| The 1813 Act ended the China trade | False | DROP |
| The Police Act 1861 was a pre-1857 reform | Anachronism | OMIT |
| The High Courts were created in 1857 | Anachronism | OMIT |
| The Central India Agency was created by a treaty | Category error | DROP |
| Gwalior and Indore lapsed in 1854 | False | DROP |
| Any exact MP district, residency address, court building or ruler detail not in a verified source | Unsourced local detail | OMIT |
| Any invented dialogue or scene involving Hastings, Wellesley, Cornwallis, Bentinck or Dalhousie | Invented evidence | OMIT |

---

## 9. Source base, conflicts and gaps

### 9.1 What is available

| Source | Locator | What it carries for H17 |
| --- | --- | --- |
| Spectrum 2020, chapter 6, Constitutional, Administrative and Judicial Developments | PDF 533 to 554, printed 502 to 523 | The four charter acts, 1781 and 1786, civil service, police, army, judiciary and the 1858 horizon |
| Spectrum 2020, chapter on expansion and consolidation | PDF 150 to 156, printed 119 to 125 | Ring Fence, Subsidiary Alliance, the five terms, the four stages, the roster, Doctrine of Lapse, Awadh |
| Spectrum 2020, Maratha chapter | PDF 136 to 137, printed 105 to 106 | Bassein terms, the 1803 settlements, paramountcy under Hastings |
| Krishna Reddy, British Expansion and Administration | PDF 1693 to 1696 | Constitutional development table and the charter sequence |
| Krishna Reddy, Structure of British Raj | PDF 1672 to 1683 | The administrative state, civil service, collector, police and army context |
| Krishna Reddy, Governor-General chronology | PDF 1614, 1634, 1684 to 1686 | Dates, titles and the Dalhousie roster |
| Krishna Reddy, paramountcy and lapse | PDF 1650 to 1652 | Hastings's paramountcy, Dalhousie's annexations and the lapse cases |

### 9.2 Source conflicts that the ledger must record

| Conflict | Source A | Source B | Teaching position |
| --- | --- | --- | --- |
| Bassein date | SPEC20 PDF 153 prints the Peshwa under December 1801 | SPEC20 PDF 136 and KR PDF 1661 give Bassein 1802 | Use December 1802; record the 1801 printing as a conflict |
| Jhansi and Nagpur dates | SPEC20 PDF 156 groups Jhansi and Nagpur under 1854 | KR PDF 1651 gives Nagpur 1853 and Jhansi 1854; the H17 module specification uses Jhansi 1853 and Nagpur 1854 | Use Jhansi 1853 and Nagpur 1854; record both variants and explain the conventional order |
| Baghat and Udaipur dates and restorations | SPEC20 PDF 156 names Baghat but gives no date; the module specification adds 1850 and 1852 and says both were restored | No second witness read | Gate GAP; either the source lane verifies the dates and restorations or the prose names Baghat without a date and omits Udaipur |
| Central India Agency | The project mandate and the module specification state 1854, Indore and Sir Robert Hamilton | No verified page read in SPEC20 or KR | Gate GAP; verify formation year, headquarters and first Agent before prose |
| Number of lapsed states | SPEC20 says seven states under the doctrine | KR says Satara, Nagpur, Jhansi and eight smaller states | Use "seven states" only if the ledger can list them; otherwise say "several states" and give the named core roster |
| Dalhousie's total annexation | SPEC20 says eight states in eight years and a quarter million square miles | KR says a quarter million square miles and substantially more than any other Governor-General | The quarter million figure is safe; the "eight states" figure needs a ledger row |

### 9.3 The Central India gap

The map deliberately does not invent the Central India Agency. The module needs it, but the two narrative sources read here do not carry a full passage. The source lane has three legitimate options:

1. Find a verified page in Spectrum, Krishna Reddy, the Tamil Nadu Board text, Udaan or a standard MP history source and enter the locator in the ledger.
2. Use the Agency only as a named administrative completion of the residency system, with the 1854 date and Indore headquarters stated as a verified fact only after a locator is found.
3. If no locator is found, drop the Agency from the prose and keep the MP material at the level the verified pages support: Gwalior and Indore as residencies, Jaitpur and Baghat as lapse cases, Jhansi as the 1853 flashpoint. The chapter then honestly says less, rather than inventing an administrative history.

---

## 10. Acceptance and open decisions

### 10.1 What this map fixes

- Six stations, each with a learner question, a mechanism, a boundary and a claim seed list.
- The constitutional acts have a home in S1 and S2.
- The expansion policies have a home in S3 and S4.
- The civil service and police have a home in S5.
- The army, judiciary and Central India order have a home in S6.
- The H16, H18 and H20 boundaries are explicit.
- The source conflicts and the Central India gap are visible.

### 10.2 What still needs approval

1. **Word ceiling.** The map proposes 3,700 words against the old 3,200 ceiling. Approve the increase or enforce the cut order in section 2.2.
2. **Central India Agency.** Approve the source-lane search, or approve the fallback that keeps the Agency out of the prose if no locator is found.
3. **Baghat and Udaipur.** Approve the GAP treatment, or supply a second witness for the dates and restorations.
4. **Jhansi and Nagpur.** Approve the conventional order with a stated source conflict.
5. **S6 load.** Approve the combined army, judiciary and Central India station, or split S6 into two stations and reduce S1 to a shorter statutory frame.

### 10.3 What this map does not do

This map does not write the chapter. It does not create the claim ledger. It does not approve the station design. It does not certify any claim as verified. It does not create a visual, a manuscript or an HTML file. It is the design and the claim seed set that the next lane can execute against.

---

## 11. Zero dash and ASCII certification

The file was scanned with Python before handover. Em dashes: 0. En dashes: 0. All punctuation is ASCII. The only non-ASCII characters permitted in this file are none. If a later edit introduces a typographic dash, the zero dash gate fails and the file must be repaired before handover.
