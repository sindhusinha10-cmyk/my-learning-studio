import json
import os
import re

# Load extracted inventory
with open('polity/work/polity_chapters_inventory.json', 'r', encoding='utf-8') as f:
    chapters = json.load(f)

# Supplementary data dictionary for pedagogical vehicles, recommended visuals, current affairs, and issues
META = {
    "01a-trading-company.html": {
        "unit": "Unit 1: Constitutional History",
        "topic": "1600 Charter to 1757 Plassey",
        "vehicle": "Evolutionary Stepper: Charter to Territorial Sovereign",
        "svg_needed": "1600 Charter London-to-India authority split & factory network map",
        "omni_prompt": "Vintage 17th-century Surat factory port counter with East India Company supercargoes, weighing scales, dockside ledger clerks, zero text, vintage engraving style",
        "current_affairs": "Archival review of historic charter rights vs territorial sovereign claims",
        "ai_recommendation": "Abolish courtroom setup; use chronological milestone steppers tracing commercial monopoly to political foothold."
    },
    "01b-company-rule.html": {
        "unit": "Unit 1: Constitutional History",
        "topic": "1773 Regulating Act to 1853 Charter Act",
        "vehicle": "Dual Control Matrix: Commerce vs Political Oversight",
        "svg_needed": "Pitt's India Act 1784 dual government flowchart (Court of Directors vs Board of Control)",
        "omni_prompt": "18th-century Westminster parliamentary committee examining Company dispatches, parchment scrolls, brass lamps, zero text, vintage political cartoon style",
        "current_affairs": "Evolution of open meritocratic civil services examination (Macaulay Committee 1854)",
        "ai_recommendation": "Keep 6 existing SVGs; add 3-marker, 5-marker, 11-marker answer writing cards with exact MPPSC word limits."
    },
    "01c-crown-and-transfer.html": {
        "unit": "Unit 1: Constitutional History",
        "topic": "1858 Crown Takeover to 1947 Independence",
        "vehicle": "Constitutional Evolution Corridor: Dyarchy to Federal Autonomy",
        "svg_needed": "1919 Dyarchy (Transferred vs Reserved) vs 1935 Provincial Autonomy comparative matrix",
        "omni_prompt": "Simla conference hall with round wooden table, delegation seated formally, morning light, zero text, historical lithograph style",
        "current_affairs": "Direct statutory concordance mapping 1935 Act sections to 1950 Constitution Articles",
        "ai_recommendation": "Subdivide 56k-word monolithic text into modular stations; remove redundant exam trap radar widgets."
    },
    "02-making-of-constitution.html": {
        "unit": "Unit 1: Constituent Assembly",
        "topic": "Cabinet Mission to 26 Nov 1949 Enactment",
        "vehicle": "Deliberative Assembly Chamber: Election formula to Final Signing",
        "svg_needed": "389-Member Assembly seat distribution tree (292 Provinces, 93 Princely States, 4 Chief Commissioners)",
        "omni_prompt": "Dr. B.R. Ambedkar standing before Dr. Rajendra Prasad presenting the Draft Constitution, Central Hall, period-accurate garments, zero text, editorial engraving",
        "current_affairs": "Constituent Assembly Debates (CAD) archival cross-referencing on fundamental rights vs DPSP priority",
        "ai_recommendation": "Integrate exact CAD volume and date pins; verify Dr. Ambedkar's final address on 25 Nov 1949."
    },
    "03a-the-assembly.html": {
        "unit": "Unit 1: Constituent Assembly",
        "topic": "Key Personalities, Major Committees & Debates",
        "vehicle": "Committee Network Authority Graph",
        "svg_needed": "Major vs Minor Committees radial chart (Ambedkar Drafting, Nehru Union Powers, Patel Advisory on Minorities)",
        "omni_prompt": "Patel, Nehru, and Rajendra Prasad in discussion around committee drafts, parchment manuscripts, zero text, vintage engraving",
        "current_affairs": "Role of advisory bodies in drafting foundational articles",
        "ai_recommendation": "Connect personality philosophical anchors to corresponding constitutional clauses."
    },
    "03b-the-charges.html": {
        "unit": "Unit 1: Constituent Assembly",
        "topic": "Churchill Charges & Assembly Sovereignty Rebuttal",
        "vehicle": "Dilemma Chamber: Charge vs Historical Rebuttal vs Legal Reality",
        "svg_needed": "Two-column critique vs rebuttal matrix (Winston Churchill/Simon charges vs Ambedkar/Granville Austin rebuttals)",
        "omni_prompt": "Vintage 1946 editorial caricature depicting parliamentary debate on Indian constituent sovereignty, zero typography",
        "current_affairs": "Sovereignty of Constituent Assembly under Section 8 of Indian Independence Act 1947",
        "ai_recommendation": "Add 5-marker model answers refuting charges of non-representative nature."
    },
    "03c-the-legacy.html": {
        "unit": "Unit 1: Constitutional Foundations",
        "topic": "Sources of Constitution & Global Borrowings",
        "vehicle": "Global Heritage Synthesis Tree",
        "svg_needed": "Global influence flow to Indian Constitutional synthesis (1935 Act 70%, UK Parliamentary, US Rights, Irish DPSP)",
        "omni_prompt": "Antique library table with Constitution of India open beside classical legal texts, brass reading lamp, zero text, vintage lithograph",
        "current_affairs": "Supreme Court living tree doctrine and dynamic interpretation",
        "ai_recommendation": "Dispel the copy-paste myth by emphasizing domestic adaptations tailored to Indian pluralism."
    },
    "05-preamble.html": {
        "unit": "Unit 1: Constitutional Foundations",
        "topic": "Preamble Philosophy, 42nd Amendment, Basic Structure",
        "vehicle": "Constitutional Compass: Core Values to Judicial Enforceability",
        "svg_needed": "Preamble architecture: Authority Source -> Nature of Polity -> Objectives -> Adoption Date",
        "omni_prompt": "Calligraphic artisan sketching Preamble border illustrations under ambient studio light, illuminated manuscript desk, zero text",
        "current_affairs": "Supreme Court 2024 rulings upholding Secularism and Socialism as integral basic structure elements",
        "ai_recommendation": "Integrate Berubari (1960), Kesavananda (1973), and LIC of India (1995) three-case progression table."
    },
    "06-citizenship.html": {
        "unit": "Unit 2: Citizenship & Territories",
        "topic": "Articles 5-11 & Citizenship Act 1955",
        "vehicle": "Statutory Decision Tree: Modes of Acquisition & Termination",
        "svg_needed": "Acquisition (Birth, Descent, Registration, Naturalisation, Incorporation) vs Loss (Renunciation, Termination, Deprivation) tree",
        "omni_prompt": "Border immigration checkpoint post-1947 partition, families presenting permit papers, vintage pen-and-ink engraving, zero text",
        "current_affairs": "Citizenship Amendment Act (CAA) 2019 Rules notification (11 March 2024) and online portal operationalisation",
        "ai_recommendation": "Differentiate constitutional transitional citizenship (Arts 5-8) from statutory citizenship under 1955 Act."
    },
    "07-union-and-territories.html": {
        "unit": "Unit 2: Citizenship & Territories",
        "topic": "Articles 1-4, State Reorganisation, Integration",
        "vehicle": "Spatial Territorial Stepper: Princely Accession to State Reorganisation",
        "svg_needed": "Article 2 (Admission/Establishment of new states) vs Article 3 (Formation/Alteration of existing states) procedural flowchart",
        "omni_prompt": "Sardar Vallabhbhai Patel and V.P. Menon reviewing map of princely states, rolled parchment maps, period-accurate garments, zero text",
        "current_affairs": "Supreme Court verdict (Dec 2023) upholding abrogation of Article 370 and reorganization of J&K into UTs",
        "ai_recommendation": "Highlight MP reorganization history: Part A (CP & Berar), Part B (Madhya Bharat), Part C (Vindhya Pradesh, Bhopal) to 1 Nov 1956."
    },
    "08a-architecture-of-rights.html": {
        "unit": "Unit 3: Fundamental Rights",
        "topic": "Concept of Rights, Article 12 (State), Article 13 (Judicial Review)",
        "vehicle": "Constitutional Shield & Sword: State Definition & Voidness Doctrines",
        "svg_needed": "Article 12 agency test flowchart (Ajay Hasia / Pradeep Kumar Biswas) and Article 13 Eclipse/Severability diagram",
        "omni_prompt": "Scale of justice balancing citizen liberties against sovereign executive seal, legal chamber setting, zero text, vintage engraving",
        "current_affairs": "Private entities and tech platforms exercising public functions under Article 12 scrutiny",
        "ai_recommendation": "Clarify that fundamental rights are primarily vertical claims against the State, with horizontal exceptions (Arts 15(2), 17, 23, 24)."
    },
    "08b-equality-and-freedom.html": {
        "unit": "Unit 3: Fundamental Rights",
        "topic": "Articles 14-18 (Equality) & Articles 19-22 (Freedoms)",
        "vehicle": "Landmark Constitutional Courtroom: Golden Triangle (Arts 14, 19, 21)",
        "svg_needed": "Evolution of Article 21 from AK Gopalan (1950) procedure established by law to Maneka Gandhi (1978) due process to Puttaswamy (2017)",
        "omni_prompt": "Supreme Court courtroom during landmark constitutional bench hearing, advocates arguing before seven seated judges, zero text, vintage lithograph",
        "current_affairs": "Same-sex marriage verdict (Supriyo, 2023) and Right to clean environment/climate change (MK Ranjitsinh, 2024)",
        "ai_recommendation": "Include the 4-prong proportionality test (legitimate goal, rational connection, necessity, balancing)."
    },
    "08c-exploitation-religion-minorities.html": {
        "unit": "Unit 3: Fundamental Rights",
        "topic": "Articles 23-24 (Exploitation), 25-28 (Religion), 29-30 (Minorities), 32 (Writs)",
        "vehicle": "Writ Jurisprudence & Essential Religious Practices Compass",
        "svg_needed": "Comparative 5-Writ Matrix (Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto: Grounds, Target, Standing)",
        "omni_prompt": "Historic judicial bench issuing high prerogative writ with official wax seal, court clerks recording orders, zero text",
        "current_affairs": "Places of Worship Act 1991 litigation; Essential Religious Practice (ERP) doctrine in ongoing Supreme Court reviews",
        "ai_recommendation": "Contrast Article 32 (Supreme Court, guaranteed fundamental right) with Article 226 (High Court, broader discretionary remedy)."
    },
    "09-dpsp.html": {
        "unit": "Unit 4: Directive Principles & Duties",
        "topic": "Articles 36-51 (DPSP) & Article 51A (Fundamental Duties)",
        "vehicle": "Harmony & Balance Scales: Welfare State Governance",
        "svg_needed": "DPSP Three-Fold Classification (Socialistic, Gandhian, Liberal-Intellectual) + Part III vs Part IV judicial harmonization timeline",
        "omni_prompt": "Village panchayat assembly seated under banyan tree implementing rural social welfare, vintage rural engraving, zero text",
        "current_affairs": "Uttarakhand Uniform Civil Code (UCC) Act 2024 under Article 44 constitutional scrutiny",
        "ai_recommendation": "Use Minerva Mills (1980) bed-rock analogy: Indian Constitution is founded on the bedrock of the balance between Parts III and IV."
    },
    "10-amendment-basic-structure.html": {
        "unit": "Unit 4: Amendment & Basic Structure",
        "topic": "Article 368, Constituent Power & Basic Structure Doctrine",
        "vehicle": "High-Stakes Courtroom Marathon: Shankari Prasad to Kesavananda",
        "svg_needed": "13-Judge bench split (7:6) in Kesavananda Bharati (1973) with Justice HR Khanna swing-vote architecture diagram",
        "omni_prompt": "Full bench of thirteen Supreme Court judges listening intently to senior advocates, courtroom courtroom tension, zero text, vintage engraving",
        "current_affairs": "Debates on National Judicial Appointments Commission (NJAC) verdict and limits of constituent amending power",
        "ai_recommendation": "Construct complete chronological stepper: Shankari Prasad (1951) -> Sajjan Singh (1965) -> Golak Nath (1967) -> 24th CAA -> Kesavananda (1973) -> Minerva Mills (1980)."
    },
    "11-system-of-government.html": {
        "unit": "Unit 5: System of Government",
        "topic": "Parliamentary vs Presidential; Federal vs Unitary Dynamics",
        "vehicle": "Comparative Executive-Legislative Matrix",
        "svg_needed": "Westminster Executive-Legislative Fusion vs US Separation of Powers structural diagram",
        "omni_prompt": "Parliament House circular colonnade viewed from plaza under twilight, formal institutional architecture, zero text",
        "current_affairs": "Coalition government dynamics and collective responsibility in 18th Lok Sabha (2024)",
        "ai_recommendation": "Emphasize KC Wheare's quasi-federal label and Granville Austin's cooperative federalism."
    },
    "12-union-executive.html": {
        "unit": "Unit 6: Union Executive",
        "topic": "President, Vice-President, PM, Council of Ministers, Attorney General",
        "vehicle": "Executive Authority Flow: De Jure Sovereign vs De Facto Ruler",
        "svg_needed": "Presidential Election Value of Vote formula (MLA & MP) + Electoral College composition and quota calculation flowchart",
        "omni_prompt": "Rashtrapati Bhavan ceremonial forecourt with presidential equestrian escort, formal state occasion, zero text, vintage engraving",
        "current_affairs": "Presidential discretion in government formation and 106th CAA 2023 assent",
        "ai_recommendation": "Detail Article 74(1) binding advice post-42nd and 44th CAAs (reconsideration once)."
    },
    "13-union-legislature.html": {
        "unit": "Unit 6: Union Legislature",
        "topic": "Lok Sabha, Rajya Sabha, Law-Making, Committees",
        "vehicle": "Parliamentary Bill Passage Stepper & Bicameral Balance",
        "svg_needed": "Ordinary Bill vs Money Bill (Art 110) vs Constitutional Amendment Bill comparison flowchart",
        "omni_prompt": "Lok Sabha chamber in session with Speaker presiding on elevated dais, members seated in semicircular rows, zero text, vintage engraving",
        "current_affairs": "Enactment of Nari Shakti Vandan Adhiniyam (106th CAA 2023), Telecommunications Act 2023, and new Criminal Laws (BNS, BNSS, BSA)",
        "ai_recommendation": "Patch unclosed HTML tags flagged by check_polity.py; deepen Public Accounts Committee (PAC) and Estimates Committee scrutiny."
    },
    "14-state-executive.html": {
        "unit": "Unit 7: State Government",
        "topic": "Governor, Chief Minister, State Council of Ministers, Advocate General",
        "vehicle": "Federal Tension Chamber: Dual Role of Governor (Constitutional Head vs Centre Agent)",
        "svg_needed": "Article 200 Bill Options Flowchart (Assent, Withhold, Return, Reserve for President under Art 201)",
        "omni_prompt": "Raj Bhavan formal study room with Governor reviewing legislative bill dispatches, period furnishings, zero text, vintage engraving",
        "current_affairs": "Supreme Court rulings on Governor delay in assenting to state bills (State of Punjab 2023, State of Tamil Nadu 2024)",
        "ai_recommendation": "Correct Article 156 errors flagged by Auditor 2: Art 156(1) is pleasure; Art 156(3) is 5-year term; proviso is continuance until successor enters office."
    },
    "15-state-legislature.html": {
        "unit": "Unit 7: State Government",
        "topic": "Vidhan Sabha, Vidhan Parishad (Creation/Abolition Art 169), Speaker",
        "vehicle": "State Legislative Engine: Unicameral vs Bicameral Dynamics",
        "svg_needed": "Article 169 procedure for creation or abolition of Legislative Council (Special majority in Assembly + Simple in Parliament)",
        "omni_prompt": "State legislative assembly floor during voting division, tellers counting ballots, zero text, vintage engraving",
        "current_affairs": "MP Legislative Assembly structure (230 seats, 1 Anglo-Indian nominated seat abolished by 104th CAA 2019)",
        "ai_recommendation": "Contrast Legislative Council's delay-only powers (maximum 4 months) with Rajya Sabha's substantive bicameral veto."
    },
    "16-supreme-court.html": {
        "unit": "Unit 8: Judiciary",
        "topic": "Supreme Court: Composition, Collegium, Original/Appellate/Advisory/Writ Jurisdiction",
        "vehicle": "Judicial Authority & Precedent Pyramid",
        "svg_needed": "Three Judges Cases (1981, 1993, 1998) Collegium evolution flowchart and Article 142 complete justice mechanism",
        "omni_prompt": "Supreme Court of India facade with Ashoka pillar emblem, majestic sandstone columns, zero text, vintage architectural engraving",
        "current_affairs": "Collegium transparency debates, Memorandum of Procedure (MoP), and live-streaming of Constitution Benches",
        "ai_recommendation": "Provide clear breakdown of Original (Art 131), Appellate (Arts 132-136), Advisory (Art 143), and Review (Art 137) jurisdictions."
    },
    "17-high-courts.html": {
        "unit": "Unit 8: Judiciary",
        "topic": "High Courts, MP High Court (Jabalpur, Indore, Gwalior), Subordinate Courts",
        "vehicle": "State Judicial Hierarchy & Supervisory Jurisdiction",
        "svg_needed": "MP High Court jurisdictional structure (Principal Bench Jabalpur, Permanent Benches Indore & Gwalior) and Subordinate Court hierarchy",
        "omni_prompt": "Historic red-brick Jabalpur High Court building designed by Henry Irwin, arched gothic porticos, zero text, vintage engraving",
        "current_affairs": "All India Judicial Service (AIJS) constitutional debate and digitisation of district courts (e-Courts Phase III)",
        "ai_recommendation": "Contrast Article 226 (can issue writs for fundamental rights and other legal rights) with Article 32 (only fundamental rights)."
    },
    "18-emergency.html": {
        "unit": "Unit 9: Emergency Provisions",
        "topic": "National (Art 352), President's Rule (Art 356), Financial (Art 360)",
        "vehicle": "Constitutional Safeguard Stepper: Proclamation to Judicial Review",
        "svg_needed": "Comparative Emergency Matrix (Arts 352, 356, 360: Grounds, Approval majority, Duration, Impact on Fundamental Rights)",
        "omni_prompt": "Emergency cabinet meeting late evening with ministers reviewing gazette extraordinary draft, tense atmosphere, zero text, vintage lithograph",
        "current_affairs": "SR Bommai (1994) 9-judge guidelines on judicial review of Article 356 and legislative assembly dissolution",
        "ai_recommendation": "Detail 44th Amendment Act 1978 safeguards: armed rebellion replaced internal disturbance; written cabinet advice mandated; Arts 20 & 21 immune."
    },
    "19-centre-state-relations.html": {
        "unit": "Unit 10: Federalism & Inter-State",
        "topic": "Legislative (7th Schedule), Administrative, Financial Relations (Arts 245-293)",
        "vehicle": "Federal Fiscal & Legislative Tension Matrix",
        "svg_needed": "Seventh Schedule three-list distribution diagram + Article 248 Residuary Powers + GST Council voting weight matrix",
        "omni_prompt": "Inter-State Council meeting hall with Chief Ministers and Union Cabinet ministers seated around conference horseshoe, zero text, vintage engraving",
        "current_affairs": "16th Finance Commission Terms of Reference (S.O. 5533(E), 31 Dec 2023) and cessation of GST 5-year compensation cess",
        "ai_recommendation": "Integrate Sarkaria Commission (1987) and Punchhi Commission (2010) recommendations on federal harmony."
    },
    "20-inter-state-relations.html": {
        "unit": "Unit 10: Federalism & Inter-State",
        "topic": "Inter-State Water Disputes (Art 262), Inter-State Council (Art 263), Zonal Councils",
        "vehicle": "Cooperative Federalism Dispute Adjudication Engine",
        "svg_needed": "Article 262 Inter-State River Water Disputes Act 1956 tribunal constitution and exclusion of Supreme Court jurisdiction flowchart",
        "omni_prompt": "River valley basin map laid out on wooden table with civil engineers and state representatives conferring, zero text, vintage engraving",
        "current_affairs": "Ken-Betwa River Link Project tripartite agreement implementation (MP, UP, and Union Jal Shakti Ministry)",
        "ai_recommendation": "Highlight Narmada Water Disputes Tribunal award and Central Zonal Council (headquartered at Prayagraj, covering MP, UP, Uttarakhand, Chhattisgarh)."
    },
    "21-local-government.html": {
        "unit": "Unit 11: Local Governance",
        "topic": "73rd & 74th CAAs: Panchayati Raj (11th Sched), Municipalities (12th Sched), MP Local Body Laws",
        "vehicle": "Grassroots Democratic Stepper: 3-Tier Panchayati Raj Architecture",
        "svg_needed": "3-Tier PRI structure (Gram, Janpad, Zilla) with MP 50% reservation for women and State Election Commission role flowchart",
        "omni_prompt": "Gram Sabha meeting under village council tree with women sarpanch addressing village assembly, open ledger, zero text, vintage engraving",
        "current_affairs": "MP Panchayat Elections OBC reservation triple-test rule adherence (Vikas Gawali / K Krishna Murthy framework)",
        "ai_recommendation": "Emphasize MP's pioneer role: first state to implement 73rd CAA via MP Panchayati Raj Adhiniyam 1993."
    },
    "22-uts-scheduled-tribal-areas.html": {
        "unit": "Unit 12: Special Areas & Tribals",
        "topic": "Union Territories (Art 239-241), Fifth Schedule, Sixth Schedule, PESA Act 1996",
        "vehicle": "Tribal Self-Governance Compass: Customary Law & Gram Sabha Sovereignty",
        "svg_needed": "Fifth Schedule (Governor + TAC) vs Sixth Schedule (ADCs with legislative/judicial power) comparative matrix",
        "omni_prompt": "Tribal elder council in central Indian forest settlement discussing community forest resources, traditional ornaments, zero text, vintage engraving",
        "current_affairs": "Madhya Pradesh PESA Rules notified on 15 Nov 2022 (Janjatiya Gaurav Divas) at Shahdol by President Droupadi Murmu",
        "ai_recommendation": "Address Auditor 2 caution: date-anchor the 10 Autonomous District Councils of Assam, Meghalaya, Tripura, Mizoram explicitly."
    },
    "23-constitutional-bodies.html": {
        "unit": "Unit 13: Constitutional Bodies",
        "topic": "ECI (Art 324), UPSC/SPSC (Arts 315-323), CAG (Arts 148-151), Finance Commission (Art 280), NCSC/NCST/NCBC",
        "vehicle": "Constitutional Independence & Accountability Ledger",
        "svg_needed": "CAG audit jurisdiction, report submission to President/Governor, and Public Accounts Committee (PAC) review loop flowchart",
        "omni_prompt": "High constitutional official taking oath of office before President of India, formal darbar hall, ceremonial guards, zero text, vintage lithograph",
        "current_affairs": "Chief Election Commissioner and Other Election Commissioners Act 2023 appointment committee composition",
        "ai_recommendation": "Compare tenure security, appointment method, and removal grounds across all constitutional bodies in a single master matrix."
    },
    "24-non-constitutional-bodies.html": {
        "unit": "Unit 14: Statutory & Non-Constitutional Bodies",
        "topic": "NITI Aayog, NHRC, SHRC, CIC, SIC, CVC, CBI, Lokpal & Lokayuktas, NIA",
        "vehicle": "Statutory Integrity & Anti-Corruption Oversight Network",
        "svg_needed": "Lokpal complaint, preliminary inquiry (CVC/CBI), investigation, and special court prosecution workflow flowchart",
        "omni_prompt": "Anti-corruption ombudsman chamber with investigative magistrates examining evidence dossiers, formal legal setting, zero text, vintage engraving",
        "current_affairs": "Appointment of Justice AM Khanwilkar as Lokpal Chairperson (March 2024); DPDP Act 2023 amendment to RTI Section 8(1)(j)",
        "ai_recommendation": "Fix duplicate ID s23-17 and unclosed bold tags; compare MP Lokayukta powers with central Lokpal."
    },
    "25-regulatory-quasi-judicial.html": {
        "unit": "Unit 14: Regulatory Bodies",
        "topic": "NGT, SEBI, CCI, TRAI, IRDAI, Appellate Tribunals (Arts 323A, 323B)",
        "vehicle": "Quasi-Judicial Regulatory Engine: Market Discipline & Environmental Justice",
        "svg_needed": "Tribunal Appeals Hierarchy: District/Forum -> Specialized Tribunal (NGT/NCLAT) -> High Court (Art 226) / Supreme Court (Art 136)",
        "omni_prompt": "National Green Tribunal court hall in session with expert and judicial members seated on bench, environmental dossiers, zero text, vintage engraving",
        "current_affairs": "Tribunal Reforms Act 2021 judicial strikes; NGT Central Zone Bench at Bhopal orders on river conservation",
        "ai_recommendation": "Detail L. Chandra Kumar (1997) doctrine: tribunals cannot exclude High Court judicial review under Articles 226/227."
    },
    "26-elections-rpa.html": {
        "unit": "Unit 15: Elections & Representation",
        "topic": "RPA 1950, RPA 1951, Electoral Reforms, Model Code of Conduct, Anti-Defection",
        "vehicle": "Electoral Integrity & Disqualification Stepper",
        "svg_needed": "Section 8 RPA 1951 criminal disqualification triggers (Lily Thomas 2013 rule, 2-year imprisonment automatic disqualification) flowchart",
        "omni_prompt": "Polling station queue in rural India with voters showing indelible ink marks, ballot boxes, peaceful democratic exercise, zero text, vintage engraving",
        "current_affairs": "Supreme Court verdict striking down Electoral Bonds Scheme (15 Feb 2024) and 100% VVPAT tallying rejection verdict (April 2024)",
        "ai_recommendation": "Examine Tenth Schedule Anti-Defection law (52nd CAA 1985 and 91st CAA 2003) and Speaker's timeline under Keisham Meghachandra (2020)."
    },
    "27-administration-governance.html": {
        "unit": "Unit 16: Governance & Accountability",
        "topic": "Good Governance, Citizen Charter, RTI Act 2005, MP Public Service Guarantee Act 2010",
        "vehicle": "Citizen-Centric Administrative Engine: Statutory Service Guarantees",
        "svg_needed": "MP Lok Seva Guarantee Adhiniyam 2010 two-tier appeal timeline and designated officer penalty mechanism flowchart",
        "omni_prompt": "Citizen service facilitation kiosk (Lok Seva Kendra) with village applicant receiving computerised certificate receipt, zero text, vintage engraving",
        "current_affairs": "Implementation of DPDP Act 2023, Mission Karmayogi civil services capacity building",
        "ai_recommendation": "Highlight that MP was the pioneer state to enact the Public Services Guarantee Act in 2010 (copied by 20+ other states)."
    },
    "28a-prelims-how-and-method.html": {
        "unit": "Unit 17: Prelims Mastery",
        "topic": "Polity Prelims Scientific Methodology & Elimination Architecture",
        "vehicle": "Strategic Question Decomposition Engine",
        "svg_needed": "Prelims 4-Quadrant Question Analysis: Absolute Knowledge vs Elimination vs Boundary Risk",
        "omni_prompt": "Scholar's desk with multiple choice question sheets, optical mark recognition answer sheet, pencil, vintage study desk, zero text",
        "current_affairs": "Trend shift in UPSC (Only 1, Only 2 pairs) vs MPPSC direct statutory article matching",
        "ai_recommendation": "Focus on high-yield traps: 'Shall' vs 'May', 'Parliament' vs 'President', 'Constitution provides' vs 'Statute provides'."
    },
    "28b-prelims-upsc.html": {
        "unit": "Unit 17: Prelims Mastery",
        "topic": "UPSC Past 15-Year Polity Topic-Wise Deconstruction",
        "vehicle": "Past Paper Reverse-Engineering Matrix",
        "svg_needed": "UPSC 15-Year Topic Frequency Bar Chart (Rights, Judiciary, Parliament, Executive, Panchayats)",
        "omni_prompt": "Candidate reviewing past civil services examination papers under green library lamp, vintage archives, zero text",
        "current_affairs": "Analysis of UPSC Prelims 2022, 2023, and 2024 Polity questions",
        "ai_recommendation": "Group questions by thematic clusters to reveal repeating analytical patterns."
    },
    "28c-prelims-mppsc.html": {
        "unit": "Unit 17: Prelims Mastery",
        "topic": "MPPSC Past 15-Year Polity & MP Governance Deconstruction",
        "vehicle": "State PSC Direct Fact & Article Engine",
        "svg_needed": "MPPSC Question Distribution Map: State Constitutional Bodies (SPSC, SEC, SHRC, Lokayukta) vs Central Polity",
        "omni_prompt": "MPPSC examination hall with candidates filling answer sheets calmly, formal hall setting, zero text, vintage engraving",
        "current_affairs": "MPPSC Prelims 2020-2024 exact question dissection (High Court judges tenure, Governor lists, 73rd CAA articles)",
        "ai_recommendation": "Drill exact Article numbers (e.g., 243K for State Election Commission, 243I for State Finance Commission)."
    },
    "28d-prelims-mocks.html": {
        "unit": "Unit 17: Prelims Mastery",
        "topic": "Protected Prelims Simulated Mock Papers & Diagnostics",
        "vehicle": "Diagnostic Simulated Test Chamber",
        "svg_needed": "Diagnostic Scorecard & Topic Weakness Radar chart",
        "omni_prompt": "Examiner grading answer papers with red quill pen in collegiate evaluation room, zero text, vintage engraving",
        "current_affairs": "Latest simulated questions anchored to 2023-2024 statutory enactments",
        "ai_recommendation": "Preserve mock answer keys untouched per repository security contract."
    },
    "28e-prelims-ledger.html": {
        "unit": "Unit 17: Prelims Mastery",
        "topic": "Master Prelims Question Bank & Verification Ledger",
        "vehicle": "Master Question Inventory & Provenance Tracker",
        "svg_needed": "Question bank balance sheet: Source year, topic tag, difficulty, verification status",
        "omni_prompt": "Archivist cataloging examination ledger in institutional library stacks, zero text, vintage engraving",
        "current_affairs": "Complete ledger linking each question to primary act and page locator",
        "ai_recommendation": "Ensure zero fabricated citations; every question must tie to an official past exam."
    },
    "29a-mains-method.html": {
        "unit": "Unit 18: Mains Answer Lab",
        "topic": "MPPSC GS-2 Paper II Mains Answer Writing Methodology",
        "vehicle": "Mains Answer Architecture Engine (3, 5, 11-Marker Formats)",
        "svg_needed": "Three-Tier Answer Blueprint: 3-Marker (Definition+Source) vs 5-Marker (2-Column Table) vs 11-Marker (Multi-Dimensional Tree)",
        "omni_prompt": "Candidate writing disciplined answer sheet with fountain pen, stopwatch beside manuscript, focused intensity, zero text",
        "current_affairs": "New MPPSC Mains syllabus pattern (Word limits: 3-marker ~15-20 words, 5-marker ~50 words, 11-marker ~200 words)",
        "ai_recommendation": "Provide strict time management: 45s for 3-marker, 110s for 5-marker, 450s for 11-marker."
    },
    "29b-mains-upsc-bank.html": {
        "unit": "Unit 18: Mains Answer Lab",
        "topic": "UPSC GS-2 Past Mains Question Archive (2013-2024)",
        "vehicle": "Thematic Analytical Question Bank",
        "svg_needed": "Analytical Dimension Matrix (Constitutional, Statutory, Executive, Judicial, Civil Society)",
        "omni_prompt": "Cabinet briefing room with policy briefs on desk, analytical discussion setting, zero text, vintage engraving",
        "current_affairs": "Integration of 2023 and 2024 UPSC GS-2 Mains questions",
        "ai_recommendation": "Structure models to demonstrate constitutional morality and institutional balance."
    },
    "29c-mains-models.html": {
        "unit": "Unit 18: Mains Answer Lab",
        "topic": "Authentic High-Scoring MPPSC Model Answers (3, 5, 11 Markers)",
        "vehicle": "Master Exemplar Model Lab with 45-Second Diagram Sketches",
        "svg_needed": "12 Hand-drawn style SVG diagram templates for rapid 45-second exam reproduction",
        "omni_prompt": "Model handwritten answer sheet marked with distinction scores and marginal commendations, zero text, vintage study desk",
        "current_affairs": "Model answers on 106th CAA, Governor assent disputes, and Electoral Bonds judgment",
        "ai_recommendation": "Embed exact 45-second ballpoint diagram sketches suitable for exam-hall reproduction under time pressure."
    },
    "29d-mains-mppsc.html": {
        "unit": "Unit 18: Mains Answer Lab",
        "topic": "MPPSC Past 10-Year Mains Paper II Topic-Wise Question Bank",
        "vehicle": "State Mains Trend Analysis Engine",
        "svg_needed": "MPPSC Mains Unit-Wise Mark Allocation Distribution Chart",
        "omni_prompt": "State secretariat archive room with bound legislative proceedings and civil service papers, zero text, vintage engraving",
        "current_affairs": "Questions on MP Public Services Guarantee, MP PESA, and State Commissions",
        "ai_recommendation": "Map each question directly to its syllabus unit and sub-topic."
    },
    "29e-mains-ledger.html": {
        "unit": "Unit 18: Mains Answer Lab",
        "topic": "Master Mains Question & Model Answer Acceptance Ledger",
        "vehicle": "Mains Evaluator Scorecard & Forensic Acceptance Register",
        "svg_needed": "Mains answer quality audit rubric (Legal accuracy, visual twin, word limit, MP context)",
        "omni_prompt": "Chief examiner stamping official seal of acceptance on examination dossier, formal office, zero text, vintage engraving",
        "current_affairs": "Verification ledger certifying 0 en/em dashes and factual citations across all model answers",
        "ai_recommendation": "Enforce strict zero-dash invariant across every model answer."
    }
}

# Generate complete HTML interactive studio
html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Master Chapter Studio: 42-Chapter Review, Planning & Input Deck</title>
<style>
:root {
  --primary: #090d16;
  --primary-light: #1e3a8a;
  --secondary: #1e293b;
  --accent: #b45309;
  --accent-light: #f59e0b;
  --bg: #0b0f19;
  --card-bg: #111827;
  --card-alt: #1e293b;
  --text: #f8fafc;
  --text-muted: #94a3b8;
  --border: #334155;
  --border-light: #1e293b;
  --success: #10b981;
  --success-bg: rgba(16, 185, 129, 0.15);
  --warning: #f59e0b;
  --warning-bg: rgba(245, 158, 11, 0.15);
  --danger: #ef4444;
  --danger-bg: rgba(239, 68, 68, 0.15);
  --purple: #8b5cf6;
  --purple-bg: rgba(139, 92, 246, 0.15);
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: var(--font-sans);
  background: var(--bg);
  color: var(--text);
  line-height: 1.5;
  padding-bottom: 80px;
}

/* Master Header */
.top-header {
  background: linear-gradient(135deg, #090d16 0%, #0f172a 40%, #1e3a8a 100%);
  border-bottom: 3px solid var(--accent-light);
  padding: 24px 32px;
}

.top-badge {
  display: inline-block;
  background: rgba(245, 158, 11, 0.2);
  color: var(--accent-light);
  font-family: var(--font-mono);
  font-size: 0.75rem;
  font-weight: 700;
  padding: 3px 10px;
  border-radius: 20px;
  border: 1px solid rgba(245, 158, 11, 0.4);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.top-header h1 {
  font-size: 1.85rem;
  font-weight: 800;
  margin-bottom: 6px;
  color: #ffffff;
}

.top-header p {
  font-size: 0.95rem;
  color: #cbd5e1;
  max-width: 1200px;
}

/* Sticky Master Command Bar */
.sticky-command-bar {
  position: sticky;
  top: 0;
  z-index: 9999;
  background: #090d16;
  border-bottom: 2px solid var(--accent);
  padding: 10px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  box-shadow: 0 6px 20px rgba(0,0,0,0.5);
}

.search-filter-box {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.search-input {
  background: #1e293b;
  border: 1px solid var(--border);
  color: #ffffff;
  padding: 7px 14px;
  border-radius: 6px;
  font-size: 0.88rem;
  width: 260px;
  outline: none;
}
.search-input:focus { border-color: var(--accent-light); }

.filter-select {
  background: #1e293b;
  border: 1px solid var(--border);
  color: #ffffff;
  padding: 7px 12px;
  border-radius: 6px;
  font-size: 0.85rem;
  cursor: pointer;
  outline: none;
}

.stat-pills {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.stat-pill {
  background: #1e293b;
  border: 1px solid rgba(255,255,255,0.1);
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 0.8rem;
  font-family: var(--font-mono);
  color: #cbd5e1;
}
.stat-pill strong { color: var(--accent-light); }

.action-btns {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn {
  background: #1e3a8a;
  color: white;
  border: 1px solid #3b82f6;
  padding: 7px 14px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}
.btn:hover { background: #2563eb; }
.btn-save-all { background: #059669; border-color: #10b981; }
.btn-save-all:hover { background: #10b981; }
.btn-export { background: #b45309; border-color: #f59e0b; }
.btn-export:hover { background: #d97706; }

/* Main Container */
.container {
  max-width: 1440px;
  margin: 20px auto;
  padding: 0 20px;
}

/* Chapter Card Grid */
.chapter-grid {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.chapter-card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 14px rgba(0,0,0,0.3);
  transition: border-color 0.2s ease;
}
.chapter-card:hover { border-color: #475569; }
.chapter-card.has-user-input { border-left: 5px solid var(--success); }

.card-header {
  background: #162032;
  border-bottom: 1px solid var(--border);
  padding: 14px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.card-title-group {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.chapter-num {
  background: var(--accent);
  color: white;
  font-family: var(--font-mono);
  font-weight: 800;
  font-size: 0.85rem;
  padding: 3px 10px;
  border-radius: 4px;
}

.chapter-name {
  font-size: 1.15rem;
  font-weight: 800;
  color: #ffffff;
}

.chapter-unit {
  font-size: 0.78rem;
  color: #94a3b8;
  background: #1e293b;
  padding: 2px 8px;
  border-radius: 4px;
  font-family: var(--font-mono);
}

.metrics-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.82rem;
  font-family: var(--font-mono);
}

.metric-tag {
  padding: 3px 8px;
  border-radius: 4px;
  background: #1e293b;
  border: 1px solid rgba(255,255,255,0.08);
}
.metric-tag.zero-svg { background: var(--danger-bg); color: #fca5a5; border-color: rgba(239,68,68,0.3); }
.metric-tag.has-svg { background: var(--success-bg); color: #86efac; border-color: rgba(16,185,129,0.3); }

/* Card Body Layout */
.card-body {
  padding: 18px 20px;
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 20px;
}

@media (max-width: 1024px) {
  .card-body { grid-template-columns: 1fr; }
}

/* Left Column: Pedagogical Architecture */
.section-block {
  margin-bottom: 14px;
}

.section-label {
  font-size: 0.75rem;
  text-transform: uppercase;
  font-weight: 800;
  letter-spacing: 0.5px;
  color: var(--accent-light);
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.info-box {
  background: #1a2436;
  border: 1px solid #293548;
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.88rem;
  color: #e2e8f0;
}

.info-box strong { color: #ffffff; }

.visual-box {
  background: rgba(139, 92, 246, 0.08);
  border: 1px solid rgba(139, 92, 246, 0.25);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.85rem;
  color: #ddd6fe;
}

.omni-box {
  background: rgba(245, 158, 11, 0.08);
  border: 1px solid rgba(245, 158, 11, 0.25);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.85rem;
  color: #fde68a;
  font-style: italic;
}

.current-box {
  background: rgba(16, 185, 129, 0.08);
  border: 1px solid rgba(16, 185, 129, 0.25);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.85rem;
  color: #a7f3d0;
}

.ai-recommendation-box {
  background: #1e293b;
  border-left: 3px solid var(--accent-light);
  padding: 8px 12px;
  font-size: 0.82rem;
  color: #cbd5e1;
  margin-top: 6px;
}

/* Right Column: User Input & Directive Center */
.user-input-center {
  background: #141d2c;
  border: 1px solid #2d3b50;
  border-radius: 6px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.user-input-header {
  font-size: 0.88rem;
  font-weight: 800;
  color: #ffffff;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.user-textarea {
  width: 100%;
  height: 120px;
  background: #0b111c;
  border: 1px solid #334155;
  border-radius: 6px;
  color: #ffffff;
  padding: 10px 12px;
  font-size: 0.85rem;
  font-family: var(--font-sans);
  resize: vertical;
  outline: none;
  line-height: 1.4;
}
.user-textarea:focus { border-color: var(--accent-light); }
.user-textarea::placeholder { color: #64748b; }

.input-ctrl-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  flex-wrap: wrap;
}

.status-indicator {
  font-size: 0.78rem;
  font-family: var(--font-mono);
  color: #94a3b8;
}

.save-btn {
  background: #059669;
  color: white;
  border: none;
  padding: 6px 14px;
  border-radius: 4px;
  font-weight: 700;
  font-size: 0.82rem;
  cursor: pointer;
  transition: background 0.2s ease;
}
.save-btn:hover { background: #10b981; }

.quick-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.quick-tag-btn {
  background: #1e293b;
  border: 1px solid #334155;
  color: #94a3b8;
  font-size: 0.75rem;
  padding: 3px 8px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.15s ease;
}
.quick-tag-btn:hover {
  background: #334155;
  color: #ffffff;
  border-color: #64748b;
}

/* Toast Notification */
#toast {
  position: fixed;
  bottom: 24px;
  right: 24px;
  background: #10b981;
  color: white;
  padding: 12px 24px;
  border-radius: 8px;
  font-weight: 700;
  box-shadow: 0 6px 20px rgba(0,0,0,0.4);
  transform: translateY(100px);
  opacity: 0;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
  z-index: 99999;
}
#toast.show {
  transform: translateY(0);
  opacity: 1;
}

/* Quick Nav Drawer */
.drawer-toggle {
  background: #1e293b;
  color: #f59e0b;
  border: 1px solid #f59e0b;
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
}
</style>
</head>
<body>

<header class="top-header">
  <span class="top-badge">Autonomous Multi-Agent Polity Engineering Studio</span>
  <h1>MPPSC Polity Master Chapter Studio: 42-Chapter Review &amp; Input Deck</h1>
  <p>Live interactive workspace uniting Chief Antigravity, Implementor 1, Kilo, Cline, iCline, and Omni Flow. Review every chapter's current metrics, pedagogical vehicles, planned SVGs, Omni scene prompts, and verified 2022-2024 current affairs. Save your custom chapter directives directly to local storage and export them for multi-agent execution.</p>
</header>

<!-- STICKY MASTER COMMAND BAR -->
<div class="sticky-command-bar">
  <div class="search-filter-box">
    <input type="text" id="searchInput" class="search-input" placeholder="🔍 Search chapter, topic, or keyword..." oninput="filterChapters()">
    <select id="unitFilter" class="filter-select" onchange="filterChapters()">
      <option value="ALL">All Units (42 Files)</option>
      <option value="Unit 1">Unit 1: Constitutional History &amp; Assembly</option>
      <option value="Unit 2">Unit 2: Citizenship &amp; Territories</option>
      <option value="Unit 3">Unit 3: Fundamental Rights</option>
      <option value="Unit 4">Unit 4: DPSP &amp; Basic Structure</option>
      <option value="Unit 5">Unit 5: System of Government</option>
      <option value="Unit 6">Unit 6: Union Executive &amp; Legislature</option>
      <option value="Unit 7">Unit 7: State Executive &amp; Legislature</option>
      <option value="Unit 8">Unit 8: Judiciary (Supreme &amp; High Courts)</option>
      <option value="Unit 9">Unit 9: Emergency Provisions</option>
      <option value="Unit 10">Unit 10: Federalism &amp; Inter-State</option>
      <option value="Unit 11">Unit 11: Local Governance (Panchayats)</option>
      <option value="Unit 12">Unit 12: Special Areas &amp; Tribals</option>
      <option value="Unit 13">Unit 13: Constitutional Bodies</option>
      <option value="Unit 14">Unit 14: Non-Constitutional &amp; Regulatory</option>
      <option value="Unit 15">Unit 15: Elections &amp; RPA</option>
      <option value="Unit 16">Unit 16: Governance &amp; Accountability</option>
      <option value="Unit 17">Unit 17: Prelims Suite (28a-e)</option>
      <option value="Unit 18">Unit 18: Mains Suite (29a-e)</option>
    </select>
    <select id="svgFilter" class="filter-select" onchange="filterChapters()">
      <option value="ALL">All Visual Statuses</option>
      <option value="ZERO">Zero SVGs (27 Chapters - Starvation)</option>
      <option value="HAS">Has SVGs (15 Chapters)</option>
      <option value="HAS_INPUT">Has Saved User Input</option>
    </select>
  </div>

  <div class="stat-pills">
    <div class="stat-pill">Total Words: <strong>326,658</strong></div>
    <div class="stat-pill">Files: <strong>42</strong></div>
    <div class="stat-pill">Zero-SVG Deficit: <strong style="color: #f87171;">27 files</strong></div>
    <div class="stat-pill">Saved Inputs: <strong id="savedCountDisplay" style="color: #34d399;">0</strong></div>
  </div>

  <div class="action-btns">
    <button class="btn btn-save-all" onclick="saveAllInputs()">💾 Save All Inputs</button>
    <button class="btn btn-export" onclick="exportUserDirectives()">📤 Export JSON Directives</button>
  </div>
</div>

<main class="container">
  <div class="chapter-grid" id="chapterGrid">
"""

# Render all 42 chapter cards
for ch in chapters:
    fn = ch["file"]
    meta = META.get(fn, {
        "unit": "General Polity",
        "topic": ch.get("title", fn),
        "vehicle": "Diagnostic Concept Breakdown",
        "svg_needed": "Concept structural flowchart",
        "omni_prompt": "Historical legal document review setting, period accurate, zero text",
        "current_affairs": "Statutory concordance and recent judicial rulings",
        "ai_recommendation": "Review structure and ensure authentic MPPSC answer lab integration."
    })
    
    words = ch["words"]
    svgs = ch["svgs"]
    figs = ch["figs"]
    unit = meta["unit"]
    topic = meta["topic"]
    vehicle = meta["vehicle"]
    svg_needed = meta["svg_needed"]
    omni_prompt = meta["omni_prompt"]
    current_affairs = meta["current_affairs"]
    ai_recommendation = meta["ai_recommendation"]
    
    svg_badge = f'<span class="metric-tag zero-svg">⚠️ 0 SVGs (Starvation)</span>' if svgs == 0 else f'<span class="metric-tag has-svg">✅ {svgs} SVGs ({figs} Figs)</span>'

    card_html = f"""
    <div class="chapter-card" id="card-{fn}" data-unit="{unit}" data-svgs="{svgs}" data-file="{fn}">
      <div class="card-header">
        <div class="card-title-group">
          <span class="chapter-num">{fn[:3].rstrip('-')}</span>
          <span class="chapter-name">{fn}</span>
          <span class="chapter-unit">{unit}</span>
        </div>
        <div class="metrics-bar">
          <span class="metric-tag">📄 {words:,} words</span>
          {svg_badge}
        </div>
      </div>

      <div class="card-body">
        <!-- LEFT: Pedagogical Blueprint & Diagnostics -->
        <div class="pedagogy-details">
          <div class="section-block">
            <div class="section-label">🎯 Chapter Scope &amp; Topic</div>
            <div class="info-box"><strong>{topic}</strong></div>
          </div>

          <div class="section-block">
            <div class="section-label">⚙️ Tailored Pedagogical Vehicle</div>
            <div class="info-box" style="border-left: 3px solid #3b82f6;"><strong>{vehicle}</strong></div>
          </div>

          <div class="section-block">
            <div class="section-label">📊 Required Static Inline SVG (Kilo / Cline)</div>
            <div class="visual-box">📐 <strong>SVG Specification:</strong> {svg_needed}</div>
          </div>

          <div class="section-block">
            <div class="section-label">🎨 Omni Flow 16:9 Master Scene Prompt</div>
            <div class="omni-box">🎬 <strong>Prompt:</strong> &ldquo;{omni_prompt}&rdquo;</div>
          </div>

          <div class="section-block">
            <div class="section-label">📰 Station 5: Verified Current Affairs (2022-2024)</div>
            <div class="current-box">⚖️ <strong>Gazette &amp; Case:</strong> {current_affairs}</div>
          </div>

          <div class="section-block">
            <div class="section-label">🤖 Multi-Agent Consensus &amp; Auditor Recommendations</div>
            <div class="ai-recommendation-box">💡 {ai_recommendation}</div>
          </div>
        </div>

        <!-- RIGHT: User Custom Input & Directives -->
        <div class="user-input-center">
          <div class="user-input-header">
            <span>✍️ Your Custom Review &amp; Directives</span>
            <span class="status-indicator" id="status-{fn}">No saved directives</span>
          </div>

          <textarea id="input-{fn}" class="user-textarea" placeholder="Type your specific instructions for this chapter (e.g., 'Add comparison table between X and Y', 'Focus on 11-marker diagram', 'Emphasize MP PESA 2022 notification rules', 'Remove dense legal jargon')..." oninput="markUnsaved('{fn}')"></textarea>

          <div class="quick-tags">
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Add 11-marker ballpoint sketch')">+ 11-Marker Sketch</button>
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Deepen 2023-2024 Gazette data')">+ 2024 Gazette Data</button>
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Simplify jargon with real-world analogy')">+ Everyday Analogy</button>
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Prioritize MPPSC 15-year past questions')">+ MPPSC 15-Yr Focus</button>
          </div>

          <div class="input-ctrl-row">
            <span style="font-size: 0.75rem; color: #64748b;">Saved in LocalStorage &amp; exportable to JSON</span>
            <button class="save-btn" onclick="saveSingleInput('{fn}')">Save Chapter Input</button>
          </div>
        </div>
      </div>
    </div>
    """
    html_content += card_html

# Footer and JavaScript
html_content += """
  </div>
</main>

<div id="toast">Directive saved successfully!</div>

<script>
const chapters = """ + json.dumps([ch["file"] for ch in chapters]) + """;

// Load saved inputs from localStorage on load
window.addEventListener('DOMContentLoaded', () => {
  let count = 0;
  chapters.forEach(fn => {
    const saved = localStorage.getItem('polity_input_' + fn);
    if (saved) {
      const textarea = document.getElementById('input-' + fn);
      const status = document.getElementById('status-' + fn);
      const card = document.getElementById('card-' + fn);
      if (textarea) textarea.value = saved;
      if (status) {
        status.innerText = '✅ Saved locally';
        status.style.color = '#34d399';
      }
      if (card) card.classList.add('has-user-input');
      count++;
    }
  });
  updateSavedCountDisplay();
});

function markUnsaved(fn) {
  const status = document.getElementById('status-' + fn);
  if (status) {
    status.innerText = '⏳ Unsaved changes...';
    status.style.color = '#fbbf24';
  }
}

function saveSingleInput(fn) {
  const textarea = document.getElementById('input-' + fn);
  const status = document.getElementById('status-' + fn);
  const card = document.getElementById('card-' + fn);
  if (textarea) {
    const val = textarea.value.trim();
    if (val) {
      localStorage.setItem('polity_input_' + fn, val);
      if (status) {
        status.innerText = '✅ Saved locally';
        status.style.color = '#34d399';
      }
      if (card) card.classList.add('has-user-input');
    } else {
      localStorage.removeItem('polity_input_' + fn);
      if (status) {
        status.innerText = 'No saved directives';
        status.style.color = '#94a3b8';
      }
      if (card) card.classList.remove('has-user-input');
    }
    showToast('Directives for ' + fn + ' saved!');
    updateSavedCountDisplay();
  }
}

function saveAllInputs() {
  chapters.forEach(fn => {
    const textarea = document.getElementById('input-' + fn);
    if (textarea && textarea.value.trim()) {
      localStorage.setItem('polity_input_' + fn, textarea.value.trim());
      const status = document.getElementById('status-' + fn);
      const card = document.getElementById('card-' + fn);
      if (status) {
        status.innerText = '✅ Saved locally';
        status.style.color = '#34d399';
      }
      if (card) card.classList.add('has-user-input');
    }
  });
  showToast('All chapter directives saved to LocalStorage!');
  updateSavedCountDisplay();
}

function appendTag(fn, tagText) {
  const textarea = document.getElementById('input-' + fn);
  if (textarea) {
    if (textarea.value.trim()) {
      textarea.value += ' | ' + tagText;
    } else {
      textarea.value = tagText;
    }
    markUnsaved(fn);
  }
}

function updateSavedCountDisplay() {
  let count = 0;
  chapters.forEach(fn => {
    if (localStorage.getItem('polity_input_' + fn)) count++;
  });
  const disp = document.getElementById('savedCountDisplay');
  if (disp) disp.innerText = count;
}

function showToast(msg) {
  const toast = document.getElementById('toast');
  toast.innerText = msg;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 2500);
}

function exportUserDirectives() {
  const exportData = {};
  let total = 0;
  chapters.forEach(fn => {
    const val = localStorage.getItem('polity_input_' + fn);
    if (val) {
      exportData[fn] = val;
      total++;
    }
  });

  if (total === 0) {
    alert('No directives have been entered yet! Type your notes into any chapter card and save before exporting.');
    return;
  }

  const jsonStr = JSON.stringify(exportData, null, 2);
  const blob = new Blob([jsonStr], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'polity_user_chapter_directives.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast('Exported ' + total + ' chapter directives as JSON!');
}

function filterChapters() {
  const search = document.getElementById('searchInput').value.toLowerCase();
  const unit = document.getElementById('unitFilter').value;
  const svg = document.getElementById('svgFilter').value;

  chapters.forEach(fn => {
    const card = document.getElementById('card-' + fn);
    if (!card) return;

    const cardUnit = card.getAttribute('data-unit');
    const svgs = parseInt(card.getAttribute('data-svgs') || '0', 10);
    const text = card.innerText.toLowerCase();
    const hasInput = localStorage.getItem('polity_input_' + fn) !== null;

    let matchSearch = text.includes(search);
    let matchUnit = (unit === 'ALL' || cardUnit.includes(unit));
    let matchSvg = true;

    if (svg === 'ZERO') matchSvg = (svgs === 0);
    else if (svg === 'HAS') matchSvg = (svgs > 0);
    else if (svg === 'HAS_INPUT') matchSvg = hasInput;

    if (matchSearch && matchUnit && matchSvg) {
      card.style.display = 'block';
    } else {
      card.style.display = 'none';
    }
  });
}
</script>
</body>
</html>
"""

# Save to disk
output_path = 'polity/work/POLITY-MASTER-CHAPTER-STUDIO.html'
with open(output_path, 'w', encoding='utf-8') as out:
    out.write(html_content)

print(f"Generated {output_path} successfully. Total chapters: {len(chapters)}")
