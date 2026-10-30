# 06. Older context, ruling chains and cross subject links

## 1. Present position

The book is rich in older narrative.
Chapter 01 is almost entirely older context.
Chapters 02 and 03 explain the founding record in depth.
Rights chapters carry long case ladders.
Federal chapters carry commission history.
The weakness is not absence of history.
The weakness is absence of a uniform relation system.
A reader meets an old case inside prose.
The reader cannot always see what it changed.
The reader cannot jump to the linked subject or chapter.
The research schema cannot express that relation.

Source level page links are nearly absent.
Only `02-making-of-constitution.html` has a distinct page href.
The other source pages rely on prose references.
The built reader supplies contents navigation.
Contents navigation is not a conceptual link.
Chapter mentions do not create a learning path.
Research has no LINK block type.
Cross subject work therefore remains author memory.

## 2. Link findings

| ID | Severity | Finding |
|---|---:|---|
| LC-01 | P1 | Research has no LINK block type. Older context and cross subject relations cannot be checked. |
| LC-02 | P1 | Source pages rely on prose mentions. Only one source page carries a distinct page href. |
| LC-03 | P1 | Several current judgments sit mainly in Chapter 15. Their subject doctrine is missing at the chapter where the rule operates. |
| LC-04 | P2 | Ruling history is present in many chapters, but bench, overruling and later status do not follow one contract. |
| LC-05 | P2 | Cross subject value is implicit. No controlled GS1, GS2, GS3, GS4 or MP tag set exists. |
| LC-06 | P2 | Census, assent, privacy and local finance each cross at least four chapters. No canonical home and digest rule joins them. |
| LC-07 | P3 | A printed bridge rail is absent. Navigation alone cannot carry meaning into print. |

## 3. Add a LINK research block

Proposed block header:

```text
### [L-001] LINK · short relation title
FROM: ch07 s7b-5
TO: ch25 s25-1
RELATION: doctrine
OLDER_CONTEXT: ADR disclosure cases of 2002 and 2003
CLAIM: The free speech right to information supplies the doctrine for campaign finance disclosure.
EXAM_USE: GS2 polity and GS4 political ethics
SOURCE: Supreme Court judgment PDF, opened, with paragraph locator
STATUS: held
AS_OF: 2026-10-31
REVIEW_BY: 2027-04-30
```

Allowed relation values should be small and stable.

| Relation | Use |
|---|---|
| origin | The older event or text explains why the rule exists. |
| doctrine | A case supplies the legal test used in another station. |
| institution | One body performs work taught in another chapter. |
| data | A count or dataset changes the answer in another chapter. |
| federal | The same power is divided across levels of government. |
| procedure | A process in one chapter controls action in another. |
| consequence | A reform changes incentives or rights elsewhere. |
| comparison | Two designs answer the same governance problem. |

The block needs a reciprocal display rule.
The build may generate the return link.
Authors should not hand maintain both directions.
A broken target must fail the link checker.

## 4. Ruling chain contract

Every major current judgment needs one chain.
The chain should be visual where the sequence matters.
It should be a compact table where only status matters.
No chain should become a decorative timeline.

Required fields:

1. Older rule.
2. Case or statute that created it.
3. Trigger for reconsideration.
4. Bench that reconsidered it.
5. Question actually decided.
6. Rule after the decision.
7. What survived from the older rule.
8. Dissent or concurrence that changes use.
9. Later implementation or reference.
10. Present status and as of date.

### 4.1 Priority ruling chains

| Chain | Primary home | Older context | Present audit need |
|---|---|---|---|
| Preamble status | Ch 04 `s4-5`, Ch 09 | Berubari, Kesavananda, LIC | Add the 2024 words case as the present endpoint. |
| Basic structure | Ch 09 | Shankari Prasad, Sajjan Singh, Golaknath, Kesavananda, Minerva Mills | Separate amendment power from later applications. |
| Article 21 expansion | Ch 07 `s7b-14` | Gopalan, Kharak Singh, Maneka Gandhi, Puttaswamy | Extend the ladder beyond 2017 with climate, demolition and data. |
| Reservation equality | Ch 07 | Indra Sawhney, Nagaraj, Jarnail Singh, Janhit Abhiyan | Add Davinder Singh implementation and caste data link. |
| SC sub classification | Ch 07 | Chinnaiah as the displaced rule | Print overruling clearly. Add State action without treating it as national uniformity. |
| Money Bill | Ch 09 and Ch 12 | Aadhaar decision, Roger Mathew reference | Keep the reference pending unless a later judgment is opened. |
| Governor assent | Ch 13, Ch 14, Ch 18 | Shamsher Singh, Nabam Rebia, Punjab, Tamil Nadu line | Add the Presidential Reference outcome in every affected home. |
| Defection and Speaker | Ch 12, Ch 14, Ch 25 | Kihoto Hollohan, Nabam Rebia, Subhash Desai | Mark referrals and avoid treating an order as final doctrine. |
| Election Commission appointments | Ch 22 | Dhanoa, Seshan, Anoop Baranwal, 2023 Act | Add appointment and later litigation status from official sources. |
| Electoral disclosure | Ch 07 and Ch 25 | ADR 2002, PUCL, bond amendments | Place the 2024 endpoint at both subject homes. |
| Delhi services | Ch 21 | 2018 interpretation, 2023 services decision, 2023 Act | State the reference and statute positions separately. |
| Tribunals | Ch 24 | Sampath Kumar, L. Chandra Kumar, Madras Bar Association line | Add every later reform judgment in sequence. |
| Internet restrictions | Ch 07 | Shreya Singhal, Puttaswamy, Anuradha Bhasin | Add IT Rules, shutdown review and synthetic content controls. |
| Arrest safeguards | Ch 07 and Ch 16 | D. K. Basu, Arnesh Kumar, Satender Kumar Antil | Add PMLA written grounds cases and BNSS changes. |
| Places of worship | Ch 07 | 1991 Act, Ayodhya discussion, later survey litigation | Add the interim freeze and its exact limits. |
| Minority institutions | Ch 07 | Azeez Basha, St. Xavier line, Inamdar | Keep AMU status open after the 2024 test correction. |
| Property and Article 39(b) | Ch 08 | First Amendment, 31C cases, Minerva Mills | Use Property Owners as the present endpoint. |
| Emergency and Article 356 | Ch 17 | State of Rajasthan line, Bommai | Add Manipur as the current administrative example. |
| Citizenship in Assam | Ch 05 | Assam Accord, Sonowal, register litigation | Add the 2024 Section 6A endpoint. |
| Local reservation | Ch 20 | K. Krishna Murthy, Vikas Kishanrao Gawali | Add the triple test to current local election discussion. |

## 5. Older context standard

Older context should answer four questions.
What problem existed before the rule?
Who held power at that time?
What instrument changed the position?
What part of the older design still operates?
A date list does not answer those questions.
A paragraph of names also does not answer them.
Each current station should name the predecessor mechanism.
Each static station should name one present consequence.

### 5.1 Examples of missing bridges

Farm law repeal needs the 1935 list inheritance.
It also needs post 1950 agricultural market regulation.
Census delay needs the 1971 freeze and the 84th Amendment.
It also needs the 106th Amendment trigger.
Online gaming needs State betting entries and Union communication power.
It also needs older lottery and prize competition cases.
Ladakh needs the 2019 reorganisation promise.
It also needs the difference between Article 240 and the Sixth Schedule.
DPDP needs the older SPDI rules and the abandoned 2019 Bill route.
It also needs the RTI tension created by the later amendment.

## 6. Cross subject taxonomy

Use paper level tags, not free text labels.

| Tag | Meaning |
|---|---|
| `GS1-HIST` | Modern history, freedom movement and post independence consolidation. |
| `GS1-SOC` | Caste, religion, women, urbanisation and social empowerment. |
| `GS1-GEO` | Territory, rivers, resources, regions and settlement. |
| `GS2-GOV` | Governance, transparency, accountability and service delivery. |
| `GS2-SJ` | Welfare, education, health and vulnerable sections. |
| `GS2-IR` | Sovereignty, diaspora, neighbourhood and international commitments. |
| `GS3-ECON` | Fiscal policy, markets, agriculture, labour and infrastructure. |
| `GS3-ENV` | Environment, forests, climate and disaster management. |
| `GS3-SEC` | Internal security, borders, agencies and organised crime. |
| `GS3-ST` | Data, platforms, artificial intelligence and digital systems. |
| `GS4-ETH` | Integrity, constitutional morality, probity and civil service values. |
| `MP-SPL` | Madhya Pradesh history, geography, economy, tribes and administration. |

A link needs an exam use sentence.
It should say what the candidate transfers.
A tag without a transfer sentence is decoration.

## 7. Chapter bridge map

| Chapter | Strongest older bridge | Strongest sideways bridge | Required enhancement |
|---:|---|---|---|
| 01 | Colonial statutes into Article 372 | History and economy | Add a closing bridge to criminal law, federal lists and State formation. |
| 02 | Cabinet Mission into the Assembly | History and ethics | Link representation choices to Ch 07, Ch 12 and Ch 25. |
| 03 | Assembly criticism into constitutional practice | Society and political theory | Link social revolution claims to reservation, franchise and welfare. |
| 04 | Objectives Resolution into the Preamble | Ethics and IR | Link each value to one rights, one DPSP and one institution station. |
| 05 | Partition citizenship into the 1955 Act | IR, security and geography | Add refugee, diaspora and foreigners law boundaries. |
| 06 | Accession and linguistic reorganisation | Geography and security | Link boundary change to rivers, finance and representation. |
| 07 | Rights cases from 1950 to date | Society, economy, environment and S&T | Build one rights chain index with present endpoints. |
| 08 | Welfare state debates | Economy, health, education and labour | Link each directive family to one statute and one data source. |
| 09 | Amendment battles of 1951 to 1980 | Law and political history | Add current amendment Bills without confusing stage. |
| 10 | Assembly choice of parliamentary government | Comparative politics and ethics | Add world constitution matrix and accountability links. |
| 11 | Head of State conventions | IR and governance | Link assent, pardon and ordinance to State mirrors. |
| 12 | Legislative procedure under colonial councils | Economy and ethics | Link budget and committees to CAG and Finance Commission. |
| 13 | Governor under the 1935 design | Federal politics | Link every discretion example to Ch 18. |
| 14 | Provincial legislatures into State Houses | Representation and local data | Link defection and presiding officers to Ch 12 and Ch 25. |
| 15 | Federal Court into Supreme Court | Ethics, law and S&T | Link each major judgment back to its subject chapter. |
| 16 | Charter courts into High Courts | Access to justice and geography | Link pendency, legal aid, ADR and criminal procedure. |
| 17 | 1935 emergency design and 1975 | Security, disaster and rights | Link Disaster Management Act as the non emergency alternative. |
| 18 | 1935 lists into Seventh Schedule | Economy, geography and public finance | Link tax, borrowing, schemes and State capacity. |
| 19 | River awards and zonal consultation | Geography and environment | Add live council and river board updates. |
| 20 | Community development into 73rd and 74th Amendments | Society, urban geography and local finance | Link census, State Finance Commissions and service delivery. |
| 21 | Part C States into Union Territories | Geography, tribes and security | Link Ladakh, Delhi and Jammu and Kashmir by design type. |
| 22 | Watchdog design in the Assembly | Ethics and public finance | Link appointment design to Ch 23 and Ch 24. |
| 23 | Post 1990 watchdog statutes | Human rights, corruption and security | Link RTI to privacy and CBI consent to federalism. |
| 24 | Tribunal experiments after 1976 | Economy, S&T and environment | Link each regulator to its sector chapter use. |
| 25 | 1950 universal franchise settlement | Society, ethics and campaign finance | Link rolls to citizenship, census and delimitation. |
| 26 | ICS into All India Services | Ethics, S&T and service delivery | Link personnel reform to federal control and local delivery. |
| 27 | Previous papers by year | All GS papers | Index every item back to one station and one bridge tag. |
| 28 | Answer architecture | All GS papers | Model answers must show transfer, not only static recall. |

## 8. Display design

Use one bridge rail only where it earns space.
The rail has three lines.
Line one names the older rule.
Line two names the sideways subject use.
Line three names the present status.
The rail should not repeat the station summary.
It should not list every possible link.
Two strong links beat eight weak tags.
A chapter closing map can carry the wider network.
The static SVG remains the printed artefact.
HTML links may support navigation, but meaning must survive print.

## 9. Acceptance tests

1. Every LINK block has two existing station ids.
2. Every relation uses the controlled vocabulary.
3. Every current judgment has one older predecessor or a nil reason.
4. Every cross subject tag has one transfer sentence.
5. Every reciprocal link resolves in the built reader.
6. No station carries more than three bridge links without a split decision.
7. A print render still explains the relation without clicking.
8. The link checker fails on one deliberately broken target.

## 10. Priority order

First, add links for current judgments with subject homes outside Chapter 15.
Second, add Census links across representation, equality and finance.
Third, add assent links across Chapters 11, 13, 14 and 18.
Fourth, add data links across privacy, RTI and regulators.
Fifth, add local government finance and census links.
Sixth, add ethics links for appointments and campaign finance.
Decorative chapter mention links come last.
