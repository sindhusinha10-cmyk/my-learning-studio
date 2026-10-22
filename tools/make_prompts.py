#!/usr/bin/env python3
"""Generate one research/validation prompt per chapter.

Each prompt is a self-contained brief that can be handed to another model
(or a human researcher) and whose answer comes back in a fixed, machine-
readable contract. `tools/ingest_research.py` parses that contract, validates
it, and files it under polity/research/<chapter>.md.

    python3 tools/make_prompts.py            # regenerate all 29 prompts
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'polity', 'prompts')

# key, slug, title, provisions, the question the chapter must answer,
# cases/doctrines to confirm, facts to verify, CA hooks, MP hook
CHAPTERS = [
 ('01', 'historical-background', 'Historical Background, 1773–1947',
  'Regulating Act 1773 → Indian Independence Act 1947; the Government of India Acts of 1919 and 1935 in detail',
  'Which colonial provisions actually survived into the 1950 Constitution, and through which article?',
  ['Government of India Act 1935 → Articles 1, 3, 246, 254, 256–263 (the federal scheme)', '1919 Act → provincial autonomy, dyarchy, communal electorates'],
  ['Exact number of Acts between 1773 and 1947', 'Which Act first used the word "federation"', 'The 1935 Act\'s three lists: exact subject counts'],
  ['75 years of the Constitution (26 Nov 2024)', 'Any 2024–26 statute that traces its drafting lineage to a colonial Act'],
  ['MP was formed from CP & Berar + princely states; the 1956 reorganisation — exact dates and the States Reorganisation Act provisions']),
 ('02', 'making-of-constitution', 'Making of the Constitution, 1946–50',
  'Cabinet Mission 1946; Constituent Assembly composition; Objectives Resolution; Drafting Committee; 11 sessions; adoption and commencement',
  'What did partition cost the Assembly, and why does that explain the Preamble\'s explicit secularism?',
  ['Objectives Resolution (13 Dec 1946) — the exact text', 'Article 394 and what commenced on 26 Nov 1949'],
  ['Members: 389 initially, 299 after partition', '11 sessions, 165 days, 2 years 11 months 18 days', 'Cost ₹64 lakh (confirm)', 'Amendments moved: 7,635 (confirm)'],
  ['75th anniversary of the Constitution, 26 Nov 2024 — official commemoration', 'Any 2024–26 debate on a new Constitution / constituent assembly'],
  ['MP\'s representatives in the Constituent Assembly — names and constituencies (verify)']),
 ('03', 'elite-document', '“An Elite Document”?',
  'The charge sheet: representation, sovereignty, speed, one-party dominance, lawyer-politician dominance, community composition',
  'Is the charge true in authorship, and false in purpose?',
  ['Austin, The Indian Constitution: Cornerstone of a Nation — the exact phrase to quote', 'Ambedkar\'s 25 Nov 1949 speech — verbatim passages'],
  ['Occupations of members (lawyers %, etc.) — with a source', 'Defeated amendments and the vote margins'],
  ['Any 2024–26 scholarly reassessment of the Assembly'],
  ['MP members and their recorded interventions (verify)']),
 ('04', 'mains-answer', 'Mains Answer Lab',
  'Answer structure; word budgets; the 250-word answer; the Hindi version; the quote bank',
  'What separates a 9-mark answer from a 13-mark answer on the same content?',
  ['Topper answer copies for GS-II polity questions 2022–2025'],
  ['GS-II marks distribution 2013–2025 (verify against the notification)', 'Directive words: discuss / critically examine / evaluate / comment'],
  ['2024–25 GS-II paper: the polity questions actually asked'],
  ['MPPSC Mains polity question style, for contrast']),
 ('05', 'preamble', 'The Preamble',
  'The full text; 42nd Amendment (socialist, secular, integrity); Berubari → Kesavananda → LIC of India',
  'Why is a non-justiciable text the most quoted part of the Constitution?',
  ['Berubari Union (1960)', 'Kesavananda Bharati (1973)', 'LIC of India (1995)', 'S.R. Bommai (1994) — Preamble as an aid to reading federalism'],
  ['Exact words added in 1976 and the exact phrase replaced', 'The Constituent Assembly debate on the Preamble (17 Oct 1949)'],
  ['Any 2025–26 invocation of the Preamble by the Supreme Court or in parliamentary debate'],
  ['MP\'s Preamble-reading programmes in schools — if any (verify)']),
 ('06', 'citizenship', 'Citizenship',
  'Part II (Arts 5–11); Citizenship Act 1955; CAA 2019 and its rules; Section 6A and Assam; OCI',
  'Why is Indian citizenship single and federal, and what does that forbid?',
  ['Section 6A upheld (2024) — the bench and the holding', 'Puttaswamy on citizenship (confirm)', 'NRC/Assam Accord chain'],
  ['CAA Rules notified 11 Mar 2024 — the eligibility dates', 'Cut-off date 24 Mar 1971 and Operation Searchlight', 'Number of people excluded from the 2019 NRC draft (1.9 million)'],
  ['CAA implementation in practice 2024–26: applications received and granted', 'Any 2025–26 OCI/ citizenship litigation'],
  ['MP: number of CAA applications from the state, if published (verify)']),
 ('07', 'union-and-territories', 'The Union and its Territory',
  'Arts 1–4; the Article 3 proviso; States Reorganisation; UTs; the 2019 J&K reorganisation; Article 370',
  'Why must a State be consulted on its own boundaries but not obeyed?',
  ['In re Article 370 (Dec 2023) — exact holdings', 'Article 3 cases: Babulal Parate, Mangal Singh'],
  ['Number of States and UTs today', 'The 1956, 1960, 1966, 2000, 2014, 2019 reorganisation Acts'],
  ['J&K statehood restoration status', 'Any 2025–26 demand for a new State'],
  ['MP\'s own formation: 1 Nov 1956; Bhopal merged 1956 — exact sequence (verify)']),
 ('08a', 'architecture-of-rights', 'Rights I · The Architecture',
  'Arts 12, 13, 32, 33–35; eclipse, severability, waiver; the five writs',
  'Who can be sued, which law dies, which court enforces it, and who may lawfully cut a right?',
  ['Ajay Hasia (1981)', 'Zee Telefilms (2005)', 'Bhikaji Narain (1955)', 'Mahendra Lal Jaini (1963)', 'L. Chandra Kumar (1997)', 'I.R. Coelho (2007)', 'Narasu Appa Mali (1952)'],
  ['Ninth Schedule: number of laws today', 'Puttaswamy on horizontal application'],
  ['2024–26: any case on Article 12 reach over private bodies (e.g. platforms, sports bodies)'],
  ['MP HC rulings on writ jurisdiction against cooperative societies (verify)']),
 ('08b', 'equality-and-freedom', 'Rights II · Equality and Freedom',
  'Arts 14–22; the two-gate test; Arts 15(3)–(6), 16(3)–(4); Art 19\'s eight freedoms; Art 21 from Gopalan to Puttaswamy; Art 22 preventive detention',
  'Is equality a sameness or a test?',
  ['Maneka (1978)', 'Indra Sawhney (1992)', 'Janhit Abhiyan (2022)', 'Davinder Singh (2024)', 'Tanvi Behl v. Shrey Goel (2025)', 'Puttaswamy (2017)'],
  ['States that have notified SC sub-classification since 2024', 'The exact six grounds in Art 19(2)–(6)'],
  ['Maratha Reservation judgment 2021 and the 105th Amendment', 'Janhit Abhiyan 2022 on EWS', 'Davinder Singh 2024 on sub-classification', 'Tanvi Behl v. Shrey Goel 2025 on domicile reservation — date it and place it'],
  ['MP: any State notification sub-classifying SCs; MP HC on reservation (verify)']),
 ('08c', 'exploitation-religion-minorities', 'Rights III · Exploitation, Religion, Minorities',
  'Arts 23–30; forced labour; freedom of religion; essential religious practices; minority institutions',
  'Where does the State\'s power to reform religion end?',
  ['Shirur Mutt (1954)', 'Sabarimala (2018) and the 2019 review reference', 'Bijoe Emmanuel (1986)', 'T.M.A. Pai (2002)', 'Azan/essential practices cases 2022–24'],
  ['Art 25(2)(b) exact words', 'The 2018 Sabarimala bench split'],
  ['2024–26: the pending review of essential-practices doctrine; any uniform-civil-code litigation in Uttarakhand'],
  ['MP: State law on religious conversion (2021 Act) — provisions and challenges (verify)']),
 ('09', 'dpsp', 'Directive Principles & Fundamental Duties',
  'Arts 36–51A; the three families; Art 31C; Art 37; the 11th Fundamental Duty',
  'If DPSPs are non-justiciable, why are they the most powerful part of the Constitution?',
  ['Kesavananda on the balance', 'Minerva Mills (1980)', 'Property Owners Association (2024) on Art 39(b)', 'State of Madras v. Champakam Dorairajan (1951)'],
  ['Exact number of DPSPs (verify)', 'Which articles implement which DPSP'],
  ['2024–26 legislation traceable to a DPSP (e.g. UCC, health, environment)'],
  ['MP schemes mapping to DPSPs: Ladli Behna → Art 39(a)/(d); Mission-mode schemes (verify)']),
 ('10', 'amendment-basic-structure', 'Amendment & Basic Structure',
  'Art 368; the procedural vs substantive amendment; Shankari Prasad → Kesavananda → Minerva → NJAC; Art 368(4)-(5)',
  'Who decides what cannot be amended?',
  ['The 13-judge Kesavananda bench and the 7:6 split', 'NJAC (2015)', 'I.R. Coelho (2007)', 'Waman Rao (1981)'],
  ['Exact list of basic features named across judgments', 'Number of amendments to date (106+)'],
  ['2024–26: any amendment challenged on basic-structure grounds'],
  ['MP: no direct hook — use the Assembly\'s ratification debates if any (verify)']),
 ('11', 'system-of-government', 'System of Government',
  'Parliamentary vs presidential; Arts 74–75, 163–164; collective responsibility; comparative (UK, USA, France)',
  'What single fact generates the entire parliamentary system?',
  ['S.R. Bommai (1994)', 'Ramsarup Das / Yogendra Kumar on Art 75', 'Nabam Rebia (2016)'],
  ['Comparative table: UK / USA / France / India on 6 criteria'],
  ['2024–26: any debate on a presidential system or fixed-term parliaments'],
  ['MP: Assembly confidence motions in the last decade (verify)']),
 ('12', 'union-executive', 'Union Executive',
  'President (Arts 52–62, 72, 74–78), Vice-President, PM, Council of Ministers, Cabinet committees',
  'How can the President have all the executive power and no discretion?',
  ['S.R. Bommai', 'Shamsher Singh (1974)', 'Union of India v. Rajendra Shah (2021) on the Delhi services dispute', 'Pardon: Kehar Singh, Epuru Sudhakar'],
  ['Exact discretionary powers list with article numbers', 'Cabinet committee list as of 2026'],
  ['2024–26: President\'s action on Bills under Art 111, and any reference of a Bill to the Court'],
  ['MP: Governor\'s record on Bills 2024–26 (verify from Raj Bhavan releases)']),
 ('13', 'union-legislature', 'Union Legislature',
  'Arts 79–122; officers; sessions; bills and the money-bill certification; committees; privileges',
  'Where is Parliament\'s real work done — the floor or the committees?',
  ['Art 110 certification — the Speaker\'s unreviewable act', 'Rojer Mathew (2019) on tribunals', 'Nabam Rebia (2016)', 'Special Reference No. 1 of 2002 (Gujarat Assembly)'],
  ['Seat numbers: LS 543, RS 245 (verify current)', 'Sitting days per year 2019–2025', 'Bills passed vs referred to committees, 17th and 18th LS'],
  ['2024–26: Deputy Speaker vacancy, private members\' bills, committee referrals, any privilege case'],
  ['MP: Assembly sittings per year, bills passed, committees — from the Vidhan Sabha\'s own reports (verify)']),
 ('14', 'state-executive', 'State Executive',
  'Governor (Arts 153–162, 200, 213, 356, 361); CM; State Council of Ministers',
  'Why is the Governor structurally conflicted?',
  ['State of Punjab v. Principal Secretary to the Governor (2023)', 'Nabam Rebia (2016)', 'S.R. Bommai', 'Sarkaria and Punchhi Commission recommendations on the Governor'],
  ['Exact discretion list under Art 163', 'Cases where assent was withheld 2020–2026'],
  ['2024–26: TN / Kerala / Bengal Governor–government disputes; any presidential reference'],
  ['MP: Governor\'s assent record and any withheld Bill 2020–26 (verify)']),
 ('15', 'state-legislature', 'State Legislature',
  'Arts 168–212; composition; Legislative Councils; Art 169 abolition; Art 200–201',
  'Is a second chamber worth its cost?',
  ['Art 169 procedure and States that abolished/created councils', 'Art 197 (money bills in States)'],
  ['Councils: which States have them today; strength and composition rules (1/3, 1/12, graduates, teachers, nominees)'],
  ['2024–26: any move to create or abolish a Council'],
  ['MP: no Legislative Council — confirm the position and the last attempt to create one (verify)']),
 ('16', 'supreme-court', 'Supreme Court',
  'Arts 124–147; jurisdictions 131, 132–134, 136, 143; collegium; NJAC; contempt; Art 142',
  ['Where do the five doors into the Court differ in who may knock?', 'In re Prashant Bhushan (2020) on contempt'],
  ['Second Judges (1993), Third Judges (1998), NJAC (2015)', 'Collegium memorandum of procedure status'],
  ['Sanctioned strength 34; vacancies as of today', 'Cases decided 2024–25; pendency'],
  ['2024–26: collegium recommendations published; any reform bill; AI/tech in courts'],
  ['MP HC judges\' strength and vacancy; SC judges from MP (verify)']),
 ('17', 'high-courts', 'High Courts',
  'Arts 214–231; Art 226 vs 32; Art 227 superintendence; tribunals (323A/323B); Lok Adalats; consumer commissions',
  'Why is Article 226 wider than Article 32, and why is that the more important fact?',
  ['L. Chandra Kumar (1997)', 'Rojer Mathew (2019)', 'Madras Bar Association (2021)'],
  ['Number of High Courts (25) and their benches', 'Tribunal vacancies 2024–26'],
  ['2024–26: Tribunal Reforms Act litigation; consumer commission pendency'],
  ['MP HC: principal seat Jabalpur, benches at Indore and Gwalior — sanctioned strength (verify)']),
 ('18', 'emergency', 'Emergency Provisions',
  'Arts 352–360; national emergency; Art 356; financial emergency; the 44th Amendment repairs',
  'What did India learn from 1975, expressed as an amendment?',
  ['ADM Jabalpur (1976)', 'Minerva Mills (1980)', 'S.R. Bommai (1994)', 'Rameshwar Prasad (2006)'],
  ['The 44th Amendment\'s exact word changes', 'Number of times Art 356 was used, by State'],
  ['2024–26: any Art 356 invocation; any emergency-law debate'],
  ['MP: 1977 post-Emergency election results in MP, and the Janata sweep (verify)']),
 ('19', 'centre-state-relations', 'Centre–State Relations',
  'Arts 245–255; the four legislative devices (249, 250, 252, 253); Art 254 repugnancy; Art 356; fiscal federalism (268–293); GST Council',
  'When may Parliament legislate on a State subject, and how often has it?',
  ['Art 249 usage record', 'State of West Bengal v. Union of India (2024) on CBI consent', 'GST Council jurisprudence (Mohit Minerals, 2022)'],
  ['Divisible pool share to States (41%? verify)', 'Finance Commission 16th report recommendations'],
  ['2024–26: 16th Finance Commission award; any new cess/surcharge controversy'],
  ['MP: share in the divisible pool, per-capita transfers, and its position among States (verify from FC report)']),
 ('20', 'inter-state-relations', 'Inter-State Relations',
  'Arts 261–263; Inter-State Council; water disputes (Art 262, ISWD Act 1956); Zonal Councils; NEC',
  'Who decides a river dispute when the States will not?',
  ['Cauvery (2018)', 'Krishna, Ravi-Beas, Vansadhara, Mahanadi tribunals', 'T.N. Godavarman on inter-state forests (confirm)'],
  ['Inter-State Council meetings held since 1990', 'Tribunals constituted and their status'],
  ['2024–26: any new tribunal or award; Mahanadi/Vansadhara developments'],
  ['MP: Narmada water disputes — MP vs Gujarat/Rajasthan, the Tribunal\'s award (verify)']),
 ('21', 'local-government', 'Local Government',
  '73rd and 74th Amendments; Arts 243 to 243ZG; 11th and 12th Schedules; PESA; State Finance Commissions',
  'Why did constitutional status not produce fiscal autonomy?',
  ['Constitutional validity of the 73rd/74th (1992–93)', 'PESA litigation', 'Any SC ruling on SFC recommendations (2021–25)'],
  ['29 subjects, 18 subjects — exact lists', 'Devolution indices by State (RBI/PRS)'],
  ['2024–26: SFC reports; any State\'s devolution reform'],
  ['MP: three-tier structure, panchayat elections 2022, SFC constitution and award (verify)']),
 ('22', 'uts-scheduled-tribal-areas', 'UTs & Scheduled and Tribal Areas',
  'Arts 239–241; Art 244; Fifth vs Sixth Schedule; PESA; Art 371 series; special provisions',
  'What is the difference between a Fifth and a Sixth Schedule area?',
  ['Sixth Schedule cases (Assam, Meghalaya)', 'Any Fifth Schedule Governor\'s report litigation'],
  ['States with Sixth Schedule areas (4)', 'Fifth Schedule States and Scheduled Areas notifications'],
  ['2024–26: Ladakh\'s Sixth Schedule demand; any new Scheduled Area'],
  ['MP: Fifth Schedule areas — districts and the Tribes Advisory Council (verify)']),
 ('23', 'constitutional-bodies', 'Constitutional Bodies',
  'EC (324), UPSC (315–323), FC (280), GST Council (279A), NCSC/NCST/NCBC, CAG (148), AG (76), Advocate General (165)',
  'What distinguishes a constitutional body — appointment, removal, or function?',
  ['Anoop Baranwal (2023)', 'CEC Act 2023 challenge', 'CAG: Arvind Gupta (2022) on the audit mandate'],
  ['Removal procedures compared: same as a judge vs pleasure', 'EC: number of commissioners today'],
  ['2024–26: CEC appointment under the 2023 Act; any challenge decided'],
  ['MP: State Election Commission, MPPSC composition and recent controversies (verify)']),
 ('24', 'non-constitutional-bodies', 'Non-Constitutional Bodies',
  'NITI Aayog, NHRC, NCW, NCPCR, NCM, CVC, CBI, Lokpal, NIA, NDMA, Bar Council, Law Commission, Delimitation Commission',
  'What actually changed when the Planning Commission became NITI Aayog?',
  ['CBI consent cases (2024 West Bengal)', 'Lokpal appointments and the leader-of-opposition question'],
  ['NITI governing council meetings; NHRC appointments'],
  ['2024–26: Lokpal annual report; CBI consent withdrawal by States'],
  ['MP: Lokayukta, State Human Rights Commission, State Information Commission — composition (verify)']),
 ('25', 'regulatory-quasi-judicial', 'Regulatory & Quasi-Judicial Bodies',
  'Tribunals (323A/323B); SEBI, TRAI, CCI, IRDAI, RBI; consumer commissions; Lok Adalats; CIC/SIC',
  'What makes a body “quasi-judicial”, and why does that label matter?',
  ['Madras Bar Association (2010, 2021)', 'Rojer Mathew (2019)', 'CCI jurisprudence 2023–25'],
  ['Number of tribunals and vacancies', 'Which regulators are statutory vs executive'],
  ['2024–26: tribunal appointments; any regulator\'s powers curtailed by a judgment'],
  ['MP: State Consumer Commission pendency; MP Electricity Regulatory Commission (verify)']),
 ('26', 'elections-rpa', 'Elections & the RPA',
  'Arts 324–329; ECI; RPA 1950 and 1951; disqualifications (ss.8–10A); delimitation (Arts 81, 82, 170); electoral bonds; women\'s reservation',
  'Who draws the line between a candidate and a constituency, and how is it drawn?',
  ['Electoral bonds (2024)', 'Lily Thomas (2013)', 'Public Interest Foundation (2018)', 'Anoop Baranwal (2023)', 'ADR v. ECI (2024)'],
  ['Delimitation freeze expiry and the 2026 census', 'Disqualification statistics since 2019', 'Women: 74 in the 18th LS'],
  ['2024–26: ECI reform, electoral roll revision, any delimitation commission constituted'],
  ['MP: 29 Lok Sabha seats, 230 Assembly seats, 2023 and 2024 results, MP State Election Commission (verify)']),
 ('27', 'administration-governance', 'Administration & Governance',
  'Civil services (Arts 308–314); All-India Services; Mission Karmayogi; RTI and its 2019 amendment; e-governance; 2nd ARC; citizen\'s charters',
  'Why does a well-designed scheme fail in implementation?',
  ['2nd ARC 15th report recommendations', 'RTI Amendment Act 2019 challenges', 'Any SC ruling on the RTI amendment'],
  ['Civil service strength; Mission Karmayogi numbers', 'e-governance indices and India\'s rank'],
  ['2024–26: Mission Karmayogi uptake, DPDP Act implementation, any new governance reform'],
  ['MP: Cyber Tehsil, Samadhan Yojana, e-governance awards, the 2025–26 budget\'s governance allocations (verify)']),
]

TEMPLATE = """# Research prompt · {key} · {title}

> **How to use this file.** Paste everything below the line into a capable model with web access (or give it to a human researcher). Ask for the answer in the **return contract** at the end — that format is machine-readable and `tools/ingest_research.py` will validate and file it. Do not renumber the item IDs.

---

## Your task

You are preparing verified raw material for a UPSC-grade chapter on **{title}** (chapter {key} of a 29-chapter Indian Polity course). You are not writing the chapter. You are supplying **claims that can be checked**, each with a source and a date.

### The chapter in one question

**{question}**

### Scope

- Provisions in scope: **{provisions}**
- Laxmikanth 8th edition covers this in the chapter(s) mapped to `{key}` (see `resource/laxmikanth-index.md` for page numbers). Where he and a primary source disagree, **the primary source wins** — say so explicitly.

### What I need from you, in order of value

1. **VERBATIM** — the exact text of the provisions named above, as amended, with the amendment that last touched each. No paraphrase. If you cannot verify the text, say `verbatim not verified` rather than reconstructing it.
2. **JUDGMENTS** — for each case listed below: **full case name, year, bench strength, and the holding in one sentence**. If a case has been overruled or doubted, say by whom and when. Cases to confirm:
{cases}
3. **FACTS AND NUMBERS** — verify or correct these. Each needs a value, a year and a source:
{facts}
4. **CURRENT AFFAIRS** — in two windows. **Window A (1 Jan 2020 – 31 Dec 2024)** is what *settled*: amendments, judgments, statutory changes, institutional practice changes. **Window B (1 Jan 2024 – today)** is what is *live*. Not awards, not personalities, not party politics. Place each item in the right window yourself. Suggested starting points — some are deliberately early, to be dated:
{ca}
5. **STATUS OF EVERY ITEM** — for each current-affairs claim: `current`, `superseded` or `withdrawn`, with the date of the change. A superseded position is still examinable, so keep it and label it.
6. **MADHYA PRADESH** — material for a fixed eight-slot panel. Give me what exists, and mark anything you cannot confirm as `UNVERIFIED`:
   - MP-1 constitutional footprint (Lok Sabha/RS seats, Assembly strength, HC seats and benches, districts)
   - MP-2 the state-level analogue of this chapter's institutions
   - MP-3 a judgment of the MP High Court (or an SC case arising in MP) on this subject
   - MP-4 MP policy 2020–24 · MP-5 MP policy 2024–today
   - MP-6 two or three MP numbers usable in an answer
   - MP-7 **one sentence** showing how the MP material can be used in a Mains answer without irrelevance
   - MP-8 three to five Hindi administrative terms an answer would use
   - Specific hook to check: {mp}
7. **PYQ** — every UPSC question (Prelims and Mains) asked on this chapter, **2013 to 2025**, with the **exact wording** and year. This is the most valuable section; do not summarise the questions, reproduce them.
8. **WHAT THE STANDARD BOOKS GET WRONG** — errors, oversimplifications or stale statements you can identify in Laxmikanth, in coaching notes, or on the internet. Name the source and the correction.

### Rules

- **Never invent.** If you do not know, write `UNKNOWN`. An honest gap is worth more than a confident error.
- **Every number needs a year and a source.** "About 40%" is not an answer.
- **Every judgment needs a year.** "The Supreme Court has held" is not an answer.
- **Say when something changed.** If the position in 2019 differs from the position in 2025, give both and date the change.
- **Distinguish the text from the practice.** A provision may say one thing and the institution do another; both are examinable.
- Prefer primary sources: the Constitution, the statute, the judgment, PIB, PRS, ECI, NCRB, the Finance Commission, the state gazette. Use newspapers only for dates and for colour you will label as such.
- Do not pad. Nothing in the answer should be there because the topic is "important".

### Return contract — use this format exactly

Return one block per claim. The ingestion tool reads `ID`, `TYPE`, `CLAIM`, `SOURCE`, `DATE`, `CONFIDENCE`. Anything else is optional but welcome.

```
### [V-01] VERBATIM · Article 14
CLAIM: <the exact text, quoted>
SOURCE: Constitution of India, Article 14 (unamended since 1950)
DATE: 1950-01-26
CONFIDENCE: high
NOTE: <optional: what changed, what to watch>
```

```
### [J-01] JUDGMENT · Maneka Gandhi v. Union of India
CLAIM: <holding in one sentence>
BENCH: 7 judges
SOURCE: (1978) 1 SCC 248
DATE: 1978-01-25
CONFIDENCE: high
```

```
### [F-01] FACT · number of States in the Union
CLAIM: 28 States and 8 Union Territories
VALUE: 28 / 8
SOURCE: <source>
DATE: <as-of date>
CONFIDENCE: high
```

```
### [C-01] CURRENT · <event>
CLAIM: <what happened, in one sentence>
WINDOW: A            # A = 2020-2024 settled, B = 2024-today live
DATE: YYYY-MM-DD
SOURCE: <primary source first>
CONFIDENCE: high | medium | low
STATUS: current | superseded | withdrawn
```

```
### [M-01] MP · <slot, e.g. MP-5 policy 2024-today>
CLAIM: <what happened / what the number is>
SLOT: MP-5
SOURCE: <state gazette / PIB / department release>
DATE: YYYY-MM-DD
CONFIDENCE: high | medium | low
```

```
### [P-01] PYQ · <year> <paper>
CLAIM: <the question, verbatim, with marks>
SOURCE: UPSC question paper
DATE: YYYY
CONFIDENCE: high
```

```
### [X-01] CORRECTION · <what is wrong>
CLAIM: <the correction>
WRONG_IN: <Laxmikanth p. ___ / coaching note / website>
SOURCE: <authority for the correction>
DATE: YYYY-MM-DD
CONFIDENCE: high
```

### Finally

Close with a short section headed **GAPS** listing what you could not verify and what someone would need access to in order to verify it. That section is read more carefully than the rest.
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, slug, title, prov, question, cases, facts, ca, mp in CHAPTERS:
        body = TEMPLATE.format(
            key=key, title=title, provisions=prov, question=question,
            cases='\n'.join('   - ' + c for c in cases),
            facts='\n'.join('   - ' + f for f in facts),
            ca='\n'.join('   - ' + c for c in ca),
            mp=' '.join(mp) if isinstance(mp, (list, tuple)) else mp)
        path = os.path.join(OUT, f'{key}-{slug}.md')
        open(path, 'w', encoding='utf-8').write(body)
        print('wrote', os.path.basename(path))
    print(f'\n{len(CHAPTERS)} prompts in {OUT}')


if __name__ == '__main__':
    main()
