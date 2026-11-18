# H17 BDD Feature Specifications

**Task:** H17-SA-01, Specialist Author (BDD and Spec-Kit acceptance suite)
**Module:** H17, British Administrative System and Constitutional Development, 1773 to 1857
**Station map:** `work/topics/history-modern/h17/H17-STATION-MAP.md`
**Governing teaching authority:** `work/topics/history-modern/TEACHING-STANDARD-02.md`
**Governing production protocol:** `work/DEEPAI-BDD-SPECKIT-GSD-COMMAND-SUITE.md`
**Status:** DESIGN COMPLETE, AWAITING MAIN ARCHITECT APPROVAL. No scenario below has been executed against a chapter, because no H17 chapter exists yet.
**Zero dash status:** 0 em dashes (U+2014), 0 en dashes (U+2013), pure ASCII, verified before handover.

---

## 1. How to read this suite

This is the executable acceptance contract for H17. Each feature describes a behaviour the finished chapter must show. A scenario is written so that an author, a reviewer or an automated checker can tell whether the chapter passes or fails without arguing about taste.

The suite has six feature groups:

1. Constitutional sequence and statutory accuracy.
2. Expansion policy discrimination.
3. Administrative machinery.
4. Central India and Madhya Pradesh.
5. Student reading contract and Smart Friend voice.
6. Production, evidence and publication gates.

The suite does not replace the teaching standard. A chapter can pass every scenario here and still fail the transfer test in section 5 of the teaching standard. The suite is necessary, not sufficient.

### 1.1 Actors

| Actor | What the actor does |
| --- | --- |
| Student | Reads the chapter without a teacher and answers unseen questions |
| Author | Writes the station against the approved station map |
| Claim auditor | Verifies each ledger row against a source locator |
| Teaching reviewer | Runs the four teaching questions and the transfer test |
| Build runner | Runs the static HTML, SVG, print and Next.js build gates |
| Main Architect | Approves the design, the word ceiling and any gap disposition |

### 1.2 Preconditions for the whole suite

- The station map at `H17-STATION-MAP.md` is approved.
- The claim ledger at `audits/H17-CLAIM-EVIDENCE-TABLE.md` exists and covers every seed claim in station map section 8.
- The chapter source file is the approved H17 HTML path.
- The source locators use the repository copies, not remembered page numbers.
- The zero dash checker and the claim coverage checker are available.

### 1.3 Tags

| Tag | Meaning |
| --- | --- |
| `@constitution` | Statutory sequence and legal accuracy |
| `@policy` | Ring Fence, Subsidiary Alliance, Paramountcy, Lapse |
| `@administration` | Civil service, police, army, judiciary |
| `@central-india` | Gwalior, Indore, Bhopal, Rewa, Jaitpur, Baghat, Jhansi |
| `@voice` | Smart Friend doctrine and student reading contract |
| `@evidence` | Claim ledger and source conflict handling |
| `@production` | Static HTML, SVG, print, accessibility, build |
| `@transfer` | Unseen question and application test |
| `@p0` | Release blocking |
| `@p1` | Release blocking unless the Main Architect grants a written waiver |

---

## 2. Feature: Constitutional sequence and statutory accuracy

```gherkin
@constitution @p0
Feature: H17 constitutional sequence
  The chapter must teach the statutes in the order in which they changed the
  constitutional position of the East India Company, and must not merge
  regulation with sovereignty.

  Background:
    Given the student is reading the H17 chapter
    And the chapter follows the approved station map
    And the claim ledger covers every statutory claim in stations S1 and S2

  Scenario: H17-BDD-C01 The Regulating Act regulates without transferring sovereignty
    When the student reads the Regulating Act section in S1
    Then the chapter states that Parliament gained oversight of the Company
    And the chapter states that the Company retained administration and patronage
    And the chapter does not say that the Crown took over India in 1773
    And the ledger row H17-S1-C15 records the no-transfer conclusion as an inference

  Scenario: H17-BDD-C02 The Regulating Act creates the Governor-General of Bengal
    When the student reads the office created in 1773
    Then the chapter names the Governor-General of Bengal
    And the chapter states that the Governor-General of India is created in 1833
    And the chapter does not use the two titles interchangeably

  Scenario: H17-BDD-C03 The Supreme Court date is 1774
    When the student reads about the Supreme Court at Calcutta
    Then the chapter says the Court was established in 1774 under the 1773 Act
    And the chapter does not say that the Court opened in 1773

  Scenario: H17-BDD-C04 The 1781 amendment defines the Court's jurisdiction
    When the student reads the Amending Act 1781
    Then the chapter states that the Court's jurisdiction was defined inside Calcutta
    And the chapter states that the personal law of the defendant applied
    And the chapter states that official acts received immunity
    And the chapter states that social and religious usages were protected

  Scenario: H17-BDD-C05 Pitt's India Act creates dual control
    When the student reads the 1784 Act
    Then the chapter names the Board of Control
    And the chapter states that the Board supervised civil, military and revenue affairs
    And the chapter states that all dispatches were approved by the Board
    And the chapter calls the result dual control
    And the chapter does not call the Board of Control the Court of Directors

  Scenario: H17-BDD-C06 The 1786 Act gives Cornwallis the override
    When the student reads the Act of 1786
    Then the chapter states that Cornwallis received the powers of Governor-General and Commander-in-Chief
    And the chapter states that he could override the Council if he accepted responsibility
    And the chapter does not say that the Council was abolished

  Scenario Outline: H17-BDD-C07 Each charter renewal has one constitutional function
    When the student reads the Charter Act of <year>
    Then the chapter states <renewed>
    And the chapter states <removed_or_opened>
    And the chapter states <added>
    And the ledger row <claim_id> is verified or the conflict is recorded

    Examples:
      | year | renewed | removed_or_opened | added | claim_id |
      | 1793 | commercial privileges for twenty years | nothing of substance; the monopoly continued | annual payment, royal approval, privilege trade, separation of revenue from justice | H17-S2-C01 |
      | 1813 | territories and revenue for twenty years | monopoly of trade in India | China and tea retained, education grant, explicit Crown sovereignty | H17-S2-C08 |
      | 1833 | the lease extended | China and tea monopoly | Governor-General of India, Law Member, centralisation, codification | H17-S2-C15 |
      | 1853 | possession until Parliament provided otherwise | Company patronage | open competition, executive and legislative separation, Indian Legislative Council | H17-S2-C21 |

  Scenario: H17-BDD-C08 The 1813 exception is not the 1833 settlement
    When the student compares 1813 and 1833
    Then the chapter states that 1813 ended the India trade monopoly
    And the chapter states that 1813 retained the China trade and the tea trade
    And the chapter states that 1833 ended the China and tea monopoly
    And the chapter does not say that 1813 ended the China trade

  Scenario: H17-BDD-C09 The 1853 Act does not end Company rule
    When the student reads the 1853 Act
    Then the chapter states that the Company retained the territories until Parliament provided otherwise
    And the chapter states that patronage ended and competition began
    And the chapter does not say that 1853 ended Company rule
    And the ledger row H17-S2-C25 records the distinction

  Scenario: H17-BDD-C10 The examination is 1853 and the committee is 1854
    When the student reads about the competitive examination
    Then the chapter attributes the opening to the Charter Act 1853
    And the chapter attributes the design to the Macaulay Committee of 1854
    And the chapter does not attribute the examination to the 1858 Act

  Scenario: H17-BDD-C11 The 1833 Indian eligibility clause is not a description of practice
    When the student reads the 1833 clause on religion, colour, birth and descent
    Then the chapter states that the clause declared eligibility
    And the chapter states that the declaration was not implemented in the service
    And the chapter does not present the clause as evidence that Indians held high office

  Scenario: H17-BDD-C12 The statutory sequence stops at the 1857 horizon
    When the student reaches the end of S2 and S6
    Then the chapter names 1858, 1861 and 1865 only as horizons
    And the chapter does not narrate the 1858 Crown transfer as a completed event inside H17
    And the chapter does not teach the 1861 Indian Councils Act as part of the H17 statutory sequence
```

---

## 3. Feature: Expansion policy discrimination

```gherkin
@policy @p0
Feature: H17 expansion policy discrimination
  The chapter must teach each policy by its mechanism, not by its label, and
  must keep the Ring Fence, the Subsidiary Alliance, paramountcy, lapse and
  annexation for misgovernment distinct.

  Background:
    Given the student is reading stations S3 and S4
    And the chapter follows the approved station map
    And the claim ledger covers the policy claims in those stations

  Scenario: H17-BDD-P01 Ring Fence defends a neighbour's frontier at the neighbour's cost
    When the student reads the Ring Fence section
    Then the chapter names Awadh as the buffer
    And the chapter states that the Company defended Awadh's frontier
    And the chapter states that the Nawab paid for the defending army
    And the chapter states that the defence of Awadh was the defence of Bengal
    And the chapter does not describe the Ring Fence as a system of permanent garrisons inside the state

  Scenario: H17-BDD-P02 Subsidiary Alliance places a force and a Resident inside the state
    When the student reads the Subsidiary Alliance section
    Then the chapter states the five mandatory terms
    And the chapter states that the ruler paid for the force or ceded territory
    And the chapter states that the ruler accepted a Resident
    And the chapter states that the ruler surrendered foreign relations
    And the chapter states that the ruler could not employ Europeans without permission

  Scenario: H17-BDD-P03 The five terms are complete
    When the student is asked to list the five terms without the chapter open
    Then the answer contains the permanent force
    And the answer contains the subsidy or cession
    And the answer contains the Resident
    And the answer contains the European employment bar
    And the answer contains the war and foreign relations bar

  Scenario: H17-BDD-P04 The four stages explain how the alliance tightened
    When the student reads the stages of application
    Then the chapter states that the Company first offered troops
    And then made common cause with the state
    And then asked for money instead of men
    And then fixed a high protection fee and took territory on default

  Scenario: H17-BDD-P05 Hyderabad is first and Holkar is last
    When the student reads the roster
    Then the chapter places Hyderabad in September 1798 and 1800 before Mysore and Tanjore
    And the chapter places Holkar in 1818 as the last Maratha acceptor
    And the chapter does not place Awadh 1765 as the first subsidiary alliance

  Scenario: H17-BDD-P06 Bassein is dated 1802
    When the student reads the Peshwa's treaty
    Then the chapter dates the Treaty of Bassein to December 1802
    And the ledger row H17-S3-C13 records the SPEC20 1801 printing as a conflict
    And the chapter does not silently choose the 1801 printing

  Scenario: H17-BDD-P07 Awadh 1801 cedes Rohilkhand and the lower Doab
    When the student reads the Awadh subsidiary treaty
    Then the chapter names 1801
    And the chapter names Rohilkhand and the lower Doab
    And the chapter does not say that Awadh lost its internal administration in 1801

  Scenario: H17-BDD-P08 Paramountcy is a claim of supremacy, not a treaty
    When the student reads the paramountcy section
    Then the chapter states that Company authority superseded Indian rulers
    And the chapter states that the Company claimed the right to annex or threaten any state
    And the chapter states that intervention could occur with or without a treaty clause
    And the chapter does not call paramountcy a treaty

  Scenario: H17-BDD-P09 The Doctrine of Lapse separates property from sovereignty
    When the student reads the Doctrine of Lapse
    Then the chapter states that an adopted son could inherit private property
    And the chapter states that the adopted son could not inherit the state without the paramount power's decision
    And the chapter states that the doctrine claimed Hindu law and custom
    And the chapter states that the legal basis was inconclusive

  Scenario: H17-BDD-P10 The doctrine predates Dalhousie
    When the student reads the attribution of the doctrine
    Then the chapter states that Dalhousie did not originate the doctrine
    And the chapter states that he applied it more zealously than his predecessors
    And the chapter does not credit Dalhousie with inventing the doctrine

  Scenario Outline: H17-BDD-P11 The lapsed states are placed in the right order
    When the student reads the lapse roster
    Then the chapter places <state> in <date>
    And the chapter states <detail>
    And the ledger row <claim_id> is verified, records a conflict, or records a gap that the prose hedges

    Examples:
      | state | date | detail | claim_id |
      | Satara | 1848 | first major lapse; the Raja had adopted a son | H17-S4-C08 |
      | Jaitpur | 1849 | Bundelkhand state | H17-S4-C09 |
      | Sambalpur | 1849 | Odisha state | H17-S4-C09 |
      | Baghat | 1850 | small state, later restored, region label subject to verification | H17-S4-C10 |
      | Udaipur | 1852 | state later restored, subject to source verification | H17-S4-C11 |
      | Jhansi | 1853 | Gangadhar Rao died and Damodar Rao was not recognised | H17-S4-C12 |
      | Nagpur | 1854 | Raghoji III died without a natural or adopted heir | H17-S4-C13 |

  Scenario: H17-BDD-P12 Awadh 1856 is not a lapse
    When the student reads the Awadh annexation
    Then the chapter states that the ground was misgovernment
    And the chapter names the Sleeman and Outram reports
    And the chapter states that Wajid Ali Shah was exiled
    And the chapter does not classify Awadh as a lapse
    And the chapter does not put Awadh in the lapse roster

  Scenario: H17-BDD-P13 The Jhansi and Nagpur conflict is visible
    When the student reads the Jhansi and Nagpur entries
    Then the chapter uses Jhansi 1853 and Nagpur 1854 as the teaching order
    And the ledger records that SPEC20 groups both under 1854
    And the ledger records that Krishna Reddy reverses the two dates
    And the chapter tells the student in one sentence that the sources differ

  Scenario: H17-BDD-P14 A new case can be classified
    Given a state accepts a permanent British force
    And the state pays a subsidy
    And the state accepts a Resident
    And the state surrenders its foreign relations
    When the student is asked to classify the arrangement
    Then the student answers Subsidiary Alliance
    And the student does not answer Ring Fence or Doctrine of Lapse

  Scenario: H17-BDD-P15 A different new case can be classified
    Given a dependent ruler dies without a recognised natural heir
    And the ruler had adopted a son without prior British sanction
    When the student is asked to classify the issue
    Then the student answers Doctrine of Lapse
    And the student states that the adopted son could inherit private property but not the state

  Scenario: H17-BDD-P16 The chapter does not use annexation as a synonym for every policy
    When the reviewer scans S3 and S4 for the words annex, annexation and lapse
    Then every use of annexation is attached to a named instrument or ground
    And every use of lapse is attached to a dependent state and a succession
    And the Ring Fence is not described as annexation
    And the Subsidiary Alliance is not described as annexation in its own section
```

---

## 4. Feature: Administrative machinery

```gherkin
@administration @p0
Feature: H17 administrative machinery
  The chapter must show how the Company turned revenue, order, law and force
  into a district administration, and must keep the pre-1857 structure separate
  from the post-1857 reorganisation.

  Background:
    Given the student is reading stations S5 and S6
    And the chapter follows the approved station map
    And the claim ledger covers every administrative claim

  Scenario: H17-BDD-A01 Cornwallis organises the civil service
    When the student reads the civil service section
    Then the chapter states that Cornwallis was the first to organise a regular civil service
    And the chapter states that he raised salaries
    And the chapter states that he enforced the ban on private trade
    And the chapter states that he banned presents and bribes
    And the chapter states that promotion ran by seniority

  Scenario: H17-BDD-A02 The 1793 reservation excludes Indians from high posts
    When the student reads the 1793 reservation
    Then the chapter states that posts worth 500 pounds a year were reserved for covenanted servants
    And the chapter states that the covenanted service was European at the top
    And the chapter does not say that the 1793 Act opened the service to Indians

  Scenario: H17-BDD-A03 Fort William and Haileybury are in the right order
    When the student reads the training institutions
    Then the chapter places Fort William College in 1800
    And the chapter places Haileybury in 1806
    And the chapter states that the Court of Directors disapproved Fort William College
    And the chapter does not reverse the two institutions

  Scenario: H17-BDD-A04 The 1853 examination is not the 1858 Act
    When the student reads the recruitment change
    Then the chapter attributes open competition to the Charter Act 1853
    And the chapter attributes the examination design to the Macaulay Committee 1854
    And the chapter does not attribute open competition to the 1858 Crown transfer

  Scenario: H17-BDD-A05 The police chronology runs from thana to collector-magistrate
    When the student reads the police section
    Then the chapter states that zamindars held police duties during the dual rule
    And the chapter states that faujdar and amil offices were abolished in 1770
    And the chapter states that Hastings restored the faujdars in 1774
    And the chapter states that Cornwallis organised the daroga system in 1791
    And the chapter states that Bentinck abolished the district Superintendent of Police
    And the chapter states that the collector-magistrate then headed the district police

  Scenario: H17-BDD-A06 The 1861 Police Act is a horizon, not a pre-1857 reform
    When the student reads the police section
    Then the chapter names the Police Commission of 1860 and the Act of 1861 only as the post-1857 settlement
    And the chapter does not present the 1861 Act as a Company reform
    And the chapter does not use the 1861 Act to explain the 1791 daroga system

  Scenario: H17-BDD-A07 The two armies are distinguished
    When the student reads the army section
    Then the chapter names the Queen's army
    And the chapter names the Company's troops
    And the chapter states that the Company's troops mixed European regiments and Native regiments under British officers
    And the chapter does not call the Company's army the Indian Army of the Crown

  Scenario: H17-BDD-A08 The racial bar in the officer corps is stated
    When the student reads the army hierarchy
    Then the chapter states that Indians were excluded from officer ranks
    And the chapter states that the highest rank available until 1914 was subedar
    And the chapter states that Europeans held the artillery and advanced departments
    And the chapter does not imply that Indian officers commanded European troops

  Scenario: H17-BDD-A09 Hastings creates the first judicial layer
    When the student reads the 1772 judicial plan
    Then the chapter names the District Diwani Adalat
    And the chapter names the Sadar Diwani Adalat
    And the chapter names the District Fauzdari Adalat
    And the chapter names the Sadar Nizamat Adalat at Murshidabad
    And the chapter states that Hindu law applied to Hindus and Muslim law to Muslims in the civil courts
    And the chapter states that Muslim law applied in the Fauzdari Adalats

  Scenario: H17-BDD-A10 Cornwallis reorganises the courts
    When the student reads the Cornwallis reforms
    Then the chapter states that the District Fauzdari Courts were abolished
    And the chapter states that circuit courts were set up at Calcutta, Dacca, Murshidabad and Patna
    And the chapter states that the Sadar Nizamat Adalat moved to Calcutta
    And the chapter states that the District Diwani Adalat became the Zila Court under a district judge
    And the chapter states that the collector lost magisterial functions

  Scenario: H17-BDD-A11 The civil court gradation is complete
    When the student reads the Cornwallis court hierarchy
    Then the chapter lists the Munsiff's Court
    And the Registrar's Court
    And the District Court
    And the Circuit Courts
    And the Sadar Diwani Adalat
    And the King-in-Council for appeals of 5,000 pounds and above

  Scenario: H17-BDD-A12 The Cornwallis Code has four operative principles
    When the student reads the Cornwallis Code
    Then the chapter states the separation of revenue from justice
    And the chapter states that European subjects came under the courts
    And the chapter states that officials were answerable to the civil courts
    And the chapter states the sovereignty of law

  Scenario: H17-BDD-A13 Bentinck changes the courts without creating them
    When the student reads the Bentinck reforms
    Then the chapter states that he abolished the four circuit courts
    And the chapter states that their functions went to collectors under the commissioner
    And the chapter states that Sadar courts were set up at Allahabad
    And the chapter states that Persian or a vernacular was allowed in court and English in the Supreme Court
    And the chapter does not credit Bentinck with creating the circuit courts

  Scenario: H17-BDD-A14 The codification statutes are horizons
    When the student reads the 1833 Law Commission
    Then the chapter names Macaulay
    And the chapter names the Civil Procedure Code 1859, the Indian Penal Code 1860 and the Criminal Procedure Code 1861 as later outputs
    And the chapter does not present those codes as pre-1857 law
    And the chapter does not present the 1865 High Courts as a pre-1857 court

  Scenario: H17-BDD-A15 The district officer is the hinge
    When the student is asked why the collector-magistrate became central
    Then the answer connects revenue collection, magisterial authority and police control
    And the answer names the district as the unit of government
    And the answer does not reduce the change to a single statute
```

---

## 5. Feature: Central India and Madhya Pradesh

```gherkin
@central-india @p1
Feature: H17 Central India and Madhya Pradesh
  The chapter must place the Central India Agency, the residencies and the
  lapsed states inside the administrative story without inventing local detail
  that the sources do not carry.

  Background:
    Given the student is reading S4 and S6
    And the chapter follows the approved station map
    And the claim ledger marks every Central India claim as verified or gap

  Scenario: H17-BDD-M01 The Central India Agency is an administrative charge
    When the student reads the Central India Agency passage
    Then the chapter calls the Agency an administrative charge
    And the chapter does not call the Agency a treaty
    And the chapter does not call the Agency an annexation

  Scenario: H17-BDD-M02 The Agency date and headquarters are verified or omitted
    When the reviewer checks the Central India Agency sentence
    Then either the 1854 date and the Indore headquarters carry a verified ledger locator
    Or the chapter omits the date and headquarters and says only what the verified sources support
    And the chapter does not state an unverified first Agent or an unverified formation story

  Scenario Outline: H17-BDD-M03 The Central India courts are placed correctly
    When the student reads the Central India map
    Then the chapter places <state> under <house>
    And the chapter does not move the state to a different house
    And the ledger row <claim_id> is verified or the state is omitted

    Examples:
      | state | house | claim_id |
      | Gwalior | Scindia | H17-S6-C21 |
      | Indore | Holkar | H17-S6-C21 |
      | Bhopal | Nawab | H17-S6-C21 |
      | Rewa | Baghela | H17-S6-C21 |

  Scenario: H17-BDD-M04 The residencies are not lapsed states
    When the student reads the Central India section
    Then the chapter distinguishes Gwalior and Indore as residencies
    And the chapter distinguishes Jhansi and Jaitpur as lapse cases
    And the chapter does not say that Gwalior or Indore lapsed in 1854

  Scenario: H17-BDD-M05 The MP lapse cases are placed
    When the student reads the MP material
    Then the chapter places Jaitpur in Bundelkhand
    And the chapter places Baghat in the region the source labels Madhya Pradesh, or omits the region label
    And the chapter places Jhansi in Bundelkhand
    And the chapter states that Jhansi's lapse is part of the 1857 background
    And the chapter does not narrate the 1857 revolt itself

  Scenario: H17-BDD-M06 No invented local detail
    When the reviewer scans the MP passages for district names, court buildings, residency addresses, ruler numerals and local anecdotes
    Then every such detail has a ledger row with a verified locator
    And any detail without a locator is removed
    And the chapter does not fill the Central India gap with invented colour

  Scenario: H17-BDD-M07 The 1857 horizon is one sentence
    When the student reaches the end of S6
    Then the chapter states that the order of 1848 to 1856 produced the crisis of 1857
    And the chapter does not narrate Meerut, Delhi, Jhansi or any other 1857 event
    And the chapter hands the learner to H20 in one clause
```

---

## 6. Feature: Student reading contract and Smart Friend voice

```gherkin
@voice @p0
Feature: H17 student reading contract
  The chapter must read like a strong teacher explaining a mechanism to an
  intelligent learner. It must not defend the topic, perform caution, or hide
  the explanation behind source talk.

  Background:
    Given the student is reading the published H17 chapter
    And the student has not read H16 or H18
    And the chapter carries no teacher beside it

  Scenario: H17-BDD-V01 No inline citation spam
    When the reviewer scans the student reading prose
    Then there are 0 occurrences of "PDF page"
    And there are 0 parenthetical source citations
    And there are 0 phrases of the form "Spectrum says", "Krishna Reddy says" or "the source states"
    And every source locator lives in the claim ledger

  Scenario: H17-BDD-V02 No defensive disclaimers
    When the reviewer scans the student reading prose
    Then there are 0 occurrences of "it is important to note"
    And there are 0 occurrences of "needless to say"
    And there are 0 occurrences of "this is a complex topic"
    And there are 0 occurrences of "it is worth remembering"
    And there are 0 occurrences of "historians generally agree" without a named historian and a named work
    And there are 0 occurrences of "some say" without a named speaker

  Scenario: H17-BDD-V03 The mechanism carries the explanation
    When the reviewer reads any station body
    Then each major fact is followed by its cause, its consequence or its relation to the next fact
    And no paragraph is a list of dates without a mechanism
    And no paragraph is a moral judgement without an institutional consequence

  Scenario: H17-BDD-V04 No invented scenes or dialogue
    When the reviewer scans for quoted speech, imagined rooms, imagined gestures and invented thoughts
    Then there are 0 invented quotations
    And there are 0 invented durbar scenes
    And there are 0 invented Residency interiors
    And every sensory detail is a real, sourced object such as a statute, dispatch, map, roster or court record

  Scenario: H17-BDD-V05 Source disagreement is stated once and used
    When the chapter reaches the Bassein date, the Jhansi and Nagpur dates, or the Baghat and Udaipur gap
    Then the chapter states the disagreement in one plain sentence
    And the chapter adopts a teaching position
    And the chapter does not turn the station into a review of historiography
    And the ledger carries both variants

  Scenario: H17-BDD-V06 The four beats are present when they serve the material
    When the reviewer reads any station
    Then the station has a trigger that names the problem
    And a mechanism that explains the instrument
    And an outcome that states what changed
    And an exam trap that names the discrimination
    And no beat is present as an empty heading with no content

  Scenario: H17-BDD-V07 The answer engine is complete
    When the student reaches the end of any station
    Then there is a 5-marker answer with a 45-second margin sketch
    And there is an 11-marker answer with a scoring rubric
    And there is a 60-word revision card
    And every answer uses only claims that are verified in the ledger

  Scenario: H17-BDD-V08 The transfer test
    Given the student has read the chapter
    And the student has not seen the question before
    When the student is asked to classify a new arrangement or explain a new succession dispute
    Then the student can name the correct policy
    And the student can state the mechanism
    And the student can name the consequence
    And the student does not need the chapter open
```

---

## 7. Feature: Evidence, source conflicts and ledger coverage

```gherkin
@evidence @p0
Feature: H17 claim evidence coverage
  Every consequential claim in the chapter must have a ledger row. A claim
  without a row is not allowed into the prose. A source conflict must be
  visible in the ledger and handled in the prose.

  Background:
    Given the station map seed table exists at H17-STATION-MAP.md section 8
    And the ledger exists at audits/H17-CLAIM-EVIDENCE-TABLE.md

  Scenario: H17-BDD-E01 Every seed claim has a ledger row
    When the reviewer matches the station map seed table against the ledger
    Then every claim ID from H17-S1-C01 to H17-S6-C23 has exactly one ledger row
    And no ledger row is duplicated
    And no ledger row is missing

  Scenario: H17-BDD-E02 Every ledger row has the required fields
    When the reviewer opens any ledger row
    Then the row has a Claim ID
    And a Station
    And a Claim requirement
    And an Evidence class
    And a Primary witness
    And a Second witness or NONE
    And a Gate
    And a Prose treatment
    And a Note

  Scenario: H17-BDD-E03 A claim enters the prose only with a valid gate
    When the reviewer checks any consequential sentence against the ledger
    Then the matching row has gate VERIFIED or the sentence is an explicitly marked inference
    And no sentence relies on a row with gate GAP
    And no sentence relies on a row with gate DROP

  Scenario: H17-BDD-E04 A conflict row is not silently resolved
    When the reviewer checks a conflict row
    Then the row names both source variants
    And the row records the teaching position
    And the prose states the disagreement once
    And the prose does not present one variant as if the other did not exist

  Scenario: H17-BDD-E05 A gap row stays out of the prose
    When the reviewer checks a gap row
    Then the row states what is missing
    And the prose either omits the claim or states only the verified part
    And the chapter does not fill the gap with invented detail

  Scenario: H17-BDD-E06 No claim laundering
    When the reviewer finds a factual sentence in the prose
    Then the sentence maps to a ledger row
    And the ledger row maps to a source locator
    And the source locator can be opened in the repository copy
    And the source actually carries the claim as written

  Scenario: H17-BDD-E07 The ledger does not outsource judgement
    When the reviewer reads a ledger note
    Then the note states whether the claim is statute, text, inference, gloss or conflict
    And an inference states its basis
    And a gloss states that it is a definition
    And a conflict states the two variants
```

---

## 8. Feature: Production and publication gates

```gherkin
@production @p0
Feature: H17 production and publication gates
  The chapter must be a static, printable, accessible artifact that builds in
  the project web app and carries every visual's meaning in text.

  Background:
    Given the H17 chapter HTML exists at the approved path
    And the assets exist at their approved paths

  Scenario: H17-BDD-R01 Zero dash invariant
    Given any H17 file in Markdown, HTML, SVG or JSON
    When the file is scanned with UTF-8 encoding
    Then the count of em dashes (U+2014) is exactly 0
    And the count of en dashes (U+2013) is exactly 0
    And the punctuation uses ASCII hyphens, colons, parentheses or structured lists

  Scenario: H17-BDD-R02 Static HTML only
    When the reviewer inspects the chapter source
    Then there are 0 script tags
    And there are 0 canvas elements
    And there are 0 interactive event handlers
    And every teaching statement survives with JavaScript disabled

  Scenario: H17-BDD-R03 Print survives
    When the chapter is printed to A4
    Then the page uses 1.5 cm margins
    And station blocks use break-inside avoid
    And tables and SVGs do not split across pages in a way that destroys meaning
    And the chapter remains readable in greyscale

  Scenario: H17-BDD-R04 Every visual has a text twin
    When the reviewer checks each H17 visual
    Then the visual has a semantic text twin in the HTML
    And the twin carries the same data, labels and relationships as the visual
    And the twin is not merely a caption

  Scenario: H17-BDD-R05 SVG is well formed and accessible
    When the reviewer parses each H17 SVG
    Then the SVG is well-formed XML
    And there is no figcaption nested inside the SVG
    And the contrast ratio meets WCAG 2.1 AA
    And the SVG has a title and a description for assistive technology

  Scenario: H17-BDD-R06 The visual explains a relationship
    When the reviewer covers the prose and looks only at the visual
    Then the visual still shows the statutory sequence, the policy difference, the court hierarchy or the Central India map
    And the visual is not an empty text box
    And the visual is not decorative

  Scenario: H17-BDD-R07 The next build is green
    Given the chapter is mounted in the web app route
    When the build runner runs the production build
    Then the build exits with code 0
    And the route renders the chapter without a runtime error

  Scenario: H17-BDD-R08 Claim coverage is complete before publication
    When the build runner runs the claim coverage check
    Then 100 per cent of the consequential claims in the chapter map to ledger rows
    And 100 per cent of the ledger rows have a gate
    And 0 rows with gate GAP appear in the prose as asserted fact

  Scenario: H17-BDD-R09 The chapter passes the H17 acceptance checker
    When the build runner runs the H17 acceptance checker
    Then the checker exits with code 0
    And the report names the checked file and the checked assets
    And the report does not claim a pass for an unrun check
```

---

## 9. Traceability matrix

| Acceptance criterion | Feature and scenario | Verification method |
| --- | --- | --- |
| AC-1 Zero dash | H17-BDD-R01 | UTF-8 scan for U+2014 and U+2013 |
| AC-2 Station anchors present | H17-BDD-C01 to C12 and H17-BDD-R09 | DOM check for H17-S1 to H17-S6 |
| AC-3 Static HTML only | H17-BDD-R02 | Source scan for script, canvas and handlers |
| AC-4 Awadh is misgovernment, not lapse | H17-BDD-P12 | Prose check and ledger conflict row |
| AC-5 MP states accurately treated | H17-BDD-M01 to M07 | Prose check and ledger gap rows |
| AC-6 SVG well formed, no nested figcaption | H17-BDD-R05 | XML parser and source scan |
| AC-7 Text twin present | H17-BDD-R04 | DOM check for the twin |
| AC-8 Acceptance checker exits 0 | H17-BDD-R09 | Checker run |
| Teaching quality | H17-BDD-V03, V06, V08 | Reviewer reading and transfer test |
| Evidence coverage | H17-BDD-E01 to E07 | Ledger match and source spot check |
| Smart Friend voice | H17-BDD-V01 to V04 | Prose scan and reviewer reading |
| Print and accessibility | H17-BDD-R03 to R06 | Print proof and accessibility check |

### 9.1 Release blocking order

1. H17-BDD-E01 to E07: no prose before the ledger covers the claims.
2. H17-BDD-C01 to C12: the statutory sequence must be correct before style review.
3. H17-BDD-P01 to P16: the policy discrimination must be correct before the transfer test.
4. H17-BDD-A01 to A15: the administrative chronology must be correct before the build.
5. H17-BDD-M01 to M07: the Central India gap must be resolved or honestly omitted.
6. H17-BDD-V01 to V08: the student reading contract and the transfer test.
7. H17-BDD-R01 to R09: the production gates.

A failure in an earlier group is not waived by a pass in a later group.

### 9.2 Definition of done

H17 is done only when all of the following are true:

- The station map is approved, including the word ceiling and the Central India disposition.
- The claim ledger covers every seed claim and no row is missing.
- Every consequential sentence maps to a verified row or an explicit inference.
- Every source conflict is visible in the ledger and handled once in the prose.
- Every gap is either verified, omitted or stated as a gap.
- The chapter passes the statutory, policy and administrative scenarios.
- The chapter passes the student reading contract and the transfer test.
- The visual twins, print proof and build gates pass.
- The zero dash invariant holds in every file.
- The final report names the checks that actually ran, and does not claim a check that did not run.

---

## 10. Execution notes

### 10.1 What is automated

The following can be automated without judgement:

- Zero dash scan.
- Presence of station anchors.
- Absence of script, canvas and event handlers.
- SVG XML well formedness.
- Presence of text twins.
- Claim ID coverage between the station map and the ledger.
- Presence of the ledger fields.
- Build exit code.
- Print CSS presence.

### 10.2 What requires a human reviewer

The following cannot be automated and must not be reported as automated:

- Whether the explanation actually teaches.
- Whether the mechanism framing is clear.
- Whether the student can apply the material to an unseen question.
- Whether a visual stands alone.
- Whether a source conflict is handled honestly in prose.
- Whether a claim is an inference rather than a fact.
- Whether the Smart Friend voice is present rather than performed.

### 10.3 What must never be claimed

- Never claim that the chapter passed a gate that was not run.
- Never claim that a source was checked when only a remembered page was used.
- Never claim that the Central India Agency is verified when the row is still GAP.
- Never claim that the transfer test passed when no fresh reader has taken it.
- Never claim that a visual is accessible because it has a caption.

---

## 11. Zero dash and ASCII certification

This file was scanned with Python before handover. Em dashes: 0. En dashes: 0. All punctuation is ASCII. The Gherkin blocks use ASCII hyphens only. If a later edit introduces a typographic dash, the zero dash gate fails and the file must be repaired before handover.
