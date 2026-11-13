# tools/generate_full_blueprint_studio.py
# Generates the Complete Master Blueprint Studio for Indian Polity:
# polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html
# Strictly adheres to Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

import json
import os
import re

from build_master_blueprint_studio import PARTS_DATA

# Now append Parts 5 to 10
PARTS_5_TO_10 = [
    {
        "part_id": "PART-5",
        "part_title": "Part 5: System of Government and Executive Machinery",
        "chapters": [
            {
                "chapter_id": "11",
                "chapter_file": "11-system-of-government.html",
                "chapter_title": "System of Government (Westminster vs Presidential)",
                "subtopics": [
                    {
                        "sub_id": "11.1",
                        "title": "Parliamentary vs Presidential Architecture (Westminster Adaptation)",
                        "cognitive_flow": "1. Collective responsibility to Lok Sabha (Article 75(3)) as the pivot -> 2. Nominal executive (President) vs Real executive (Prime Minister in Council) -> 3. Fusion of executive and legislative powers vs Strict separation of powers (US system) -> 4. Why India chose parliamentary system: Familiarity with 1919/1935 machinery, preference for accountability over stability (Ambedkar CAD thesis) -> 5. Indian adaptations: Republican head instead of monarch, sovereignty of Constitution over parliamentary sovereignty.",
                        "data_implementation": "Articles 74, 75, 78. CAD Vol. VII (Dr. Ambedkar defense of parliamentary democracy). Target: polity-New/11-system-of-government.html Section 11.1.",
                        "svg_implementation": "SVG Title: Parliamentary Fusion vs Presidential Separation Matrix. Structure: Dual side-by-side architecture diagram showing Westminster legislative-executive overlap vs US water-tight tripartite separation.",
                        "image_implementation": "Omni Flow 16:9 Plate: The Central Hall of Parliament with Indian Constitution framing members engaged in vigorous debate over the choice of government system in 1948, zero text.",
                        "current_affairs": "Debates on Westminster stability vs hung assemblies; coalition governance dynamics in 18th Lok Sabha (2024).",
                        "mains_answers": "3-Marker: Collective Responsibility (Pivot of parliamentary democracy, Article 75(3), Council falls if Lok Sabha passes no-confidence motion). 5-Marker: Why did the framers of the Indian Constitution prefer the British parliamentary model over the American presidential model? 11-Marker: 'The Indian parliamentary system is an adapted Westminster model with significant republican and federal departures.' Critically analyze."
                    },
                    {
                        "sub_id": "11.2",
                        "title": "Federal vs Unitary Dynamics (Quasi-Federal Matrix and Cooperative Federalism)",
                        "cognitive_flow": "1. Federal features: Dual polity, written constitution, division of powers (Seventh Schedule), supremacy of constitution, rigid constitution, independent judiciary, bicameralism -> 2. Unitary features: Single constitution, single citizenship, integrated judiciary, All India Services, emergency provisions, appointment of Governor -> 3. Academic classifications: K.C. Wheare ('Quasi-federal'), Granville Austin ('Cooperative federalism'), Morris-Jones ('Bargaining federalism') -> 4. S.R. Bommai 1994 (Federalism declared part of Basic Structure) -> 5. Asymmetric federalism (Special provisions Articles 371 to 371J).",
                        "data_implementation": "K.C. Wheare Federal Government (1946); S.R. Bommai v. UOI (1994) 3 SCC 1; State of West Bengal v. UOI (1963). Target: polity-New/11-system-of-government.html Section 11.2.",
                        "svg_implementation": "SVG Title: The Indian Federal-Unitary Balance Scale. Structure: High-contrast balance scale with 7 federal weights on left pan and 7 unitary counter-weights on right pan, with Basic Structure fulcrum.",
                        "image_implementation": "Omni Flow 16:9 Plate: Sardar Patel addressing the Conference of Prime Ministers of Provinces in New Delhi (1948) on administrative unity and provincial autonomy, maps on wall, zero text.",
                        "current_affairs": "Tension areas in cooperative federalism: Fiscal federalism under GST Council, terms of reference of 16th Finance Commission (2024), and disputes over Governor role in state legislation (2023-2024).",
                        "mains_answers": "3-Marker: Cooperative Federalism (Concept of Centre and States working in tandem, Granville Austin formulation). 5-Marker: How does the Indian Constitution embody 'Asymmetric Federalism'? 11-Marker: 'Federalism in India is not a contract between sovereign states but a constitutional architecture designed for territorial unity.' Discuss the federal and unitary characteristics of the Indian polity."
                    }
                ]
            },
            {
                "chapter_id": "12",
                "chapter_file": "12-union-executive.html",
                "chapter_title": "Union Executive (President, VP, PM and Council)",
                "subtopics": [
                    {
                        "sub_id": "12.1",
                        "title": "The President of India: Election Mathematics, Pardoning and Ordinance Powers",
                        "cognitive_flow": "1. Head of State and supreme commander of armed forces (Article 52, 53) -> 2. Electoral College (Article 54: Elected members of Lok Sabha, Rajya Sabha, State Assemblies, Delhi, Puducherry) -> 3. Seat value mathematics: MLA vote value formula (State Population / Total MLAs * 1000) and MP vote value -> 4. Method: Proportional Representation by Single Transferable Vote (PR-STV, Article 55) -> 5. Pardoning power (Article 72: Kehar Singh, Epuru Sudhakar judicial review) -> 6. Ordinance-making power (Article 123: Recess of Parliament, immediate action necessity, D.C. Wadhwa, Krishna Kumar Singh 2017).",
                        "data_implementation": "Articles 52-73, 123. Kehar Singh (1989) 1 SCC 204; Epuru Sudhakar (2006) 8 SCC 161; Krishna Kumar Singh v. State of Bihar (2017) 3 SCC 1 (Ordinance repromulgation is a fraud on the Constitution). Target: polity-New/12-union-executive.html Section 12.1.",
                        "svg_implementation": "SVG Title: Presidential Electoral College Mathematics and PR-STV Quota. Structure: Flowchart displaying 1971 census formula for MLA vote value, MP vote value derivation, and single transferable vote elimination quota formula: (Total Votes / 2) + 1.",
                        "image_implementation": "Omni Flow 16:9 Plate: Rashtrapati Bhavan Darbar Hall during the swearing-in ceremony of the President of India, Chief Justice administering the oath in presence of Prime Minister and Cabinet, zero text.",
                        "current_affairs": "Election of Droupadi Murmu as 15th President of India (2022); Supreme Court scrutiny of delay in Presidential assent to state bills reserved by Governors (2023-2024).",
                        "mains_answers": "3-Marker: Article 123 (President ordinance power, valid only during recess of Parliament, 6-week parliamentary review ceiling). 5-Marker: Explain the method of election of the President of India through PR-STV. 11-Marker: 'The President of India is not a mere figurehead, nor an absolute monarch, but the constitutional conscience of the republic.' Critically examine the discretionary powers and constitutional position of the President under Articles 74 and 75."
                    },
                    {
                        "sub_id": "12.2",
                        "title": "Prime Minister, Council of Ministers and Real Executive Authority",
                        "cognitive_flow": "1. Prime Minister as the keystone of the Cabinet arch (Article 75(1): Appointed by President) -> 2. Article 74: Council of Ministers with PM at the head to aid and advise the President (42nd CAA made advice binding; 44th CAA added one-time reconsideration) -> 3. Collective responsibility (Article 75(3)) and Individual responsibility (Article 75(2): Pleasure of President) -> 4. 91st CAA 2003: 15 percent ceiling on Council of Ministers size -> 5. Cabinet Committees: Appointments Committee, Cabinet Committee on Security (CCS), Economic Affairs (CCEA).",
                        "data_implementation": "Constitution Articles 74, 75, 77, 78. 91st CAA 2003 (Article 75(1A)); Shamsher Singh v. State of Punjab (1974) 2 SCC 831 (Constitutional head must act on ministerial advice). Target: polity-New/12-union-executive.html Section 12.2.",
                        "svg_implementation": "SVG Title: The Keystone Cabinet Architecture: PM, Council and Presidential Advice Loop. Structure: Concentric diagram with Prime Minister at centre, Cabinet Ministers inner ring, Ministers of State middle ring, Deputy Ministers outer ring, with two-way advice and reconsideration loop to President.",
                        "image_implementation": "Omni Flow 16:9 Plate: Cabinet Secretariat meeting room in South Block, Prime Minister presiding over the Cabinet Committee on Security with Union Ministers and National Security Advisor, zero text.",
                        "current_affairs": "Council of Ministers composition post-2024 general election (71 ministers including PM, adhering to 15 percent ceiling); Functioning of Cabinet Committees in 2024.",
                        "mains_answers": "3-Marker: 91st Amendment Act 2003 (Capped Council of Ministers at 15 percent of total Lok Sabha / Assembly membership). 5-Marker: Describe the duties of the Prime Minister in respect of furnishing information to the President under Article 78. 11-Marker: 'The Prime Minister of India is first among equals (primus inter pares) in theory, but the focal point of executive hegemony in practice.' Critically analyze with reference to constitutional provisions and evolving political conventions."
                    }
                ]
            },
            {
                "chapter_id": "13",
                "chapter_file": "13-union-legislature.html",
                "chapter_title": "Union Legislature (Two Houses, Lawmaking and Committees)",
                "subtopics": [
                    {
                        "sub_id": "13.1",
                        "title": "Two Houses of Parliament: Composition, Representation and Federal Balance",
                        "cognitive_flow": "1. Bicameral Parliament (Article 79: President + Council of States + House of the People) -> 2. Rajya Sabha: 250 max seats (238 elected via state MLAs PR-STV, 12 nominated by President under Art 80(3) for literature, science, art, social service), permanent chamber, one-third retiring every 2 years -> 3. Special powers of Rajya Sabha: Article 249 (State list legislation), Article 312 (All India Services), Article 67 (VP removal initiation) -> 4. Lok Sabha: 543 elected seats, direct election by adult suffrage (Article 326), 104th CAA 2019 (Abolished Anglo-Indian nomination) -> 5. Delimitation freeze: 84th CAA 2001 (Frozen at 1971 census till 2026), upcoming post-2026 delimitation challenges.",
                        "data_implementation": "Articles 79-88. 84th CAA 2001; 87th CAA 2003; 104th CAA 2019 (repealed Art 331). Target: polity-New/13-union-legislature.html Section 13.1.",
                        "svg_implementation": "SVG Title: Rajya Sabha vs Lok Sabha Structural and Power Matrix. Structure: Split comparison showing composition, tenure, election method, exclusive powers (Art 249, 312 for RS vs Money Bills, No-Confidence for LS).",
                        "image_implementation": "Omni Flow 16:9 Plate: The majestic new Parliament House Lok Sabha chamber in New Delhi with peacock motif design, Speaker in elevated chair presiding over members, zero text.",
                        "current_affairs": "Inauguration of New Parliament Building (May 2023); Post-2026 Delimitation debates: North-South representation equity and 106th CAA 2023 (Women reservation 33 percent linked to next delimitation).",
                        "mains_answers": "3-Marker: Article 249 (Rajya Sabha power to authorize Parliament to make laws on State List by two-thirds majority in national interest). 5-Marker: What are the constitutional grounds for disqualification of an MP under Article 102? 11-Marker: 'Rajya Sabha is neither a mere secondary chamber nor a redundant obstruction, but a vital federal safety valve.' Critically evaluate its role, special powers, and utility in Indian democracy."
                    },
                    {
                        "sub_id": "13.2",
                        "title": "Parliamentary Lawmaking, Money Bills and Budgetary Procedure",
                        "cognitive_flow": "1. Ordinary Bills (Articles 107, 108): Three readings in each House, joint sitting mechanism (Article 108: Summons by President, presided by Speaker, simple majority) -> 2. Money Bills (Article 110: Speaker certification conclusive, RS 14-day delay power only, no joint sitting) -> 3. Financial Bills Category I (Art 117(1)) vs Category II (Art 117(3)) -> 4. Annual Financial Statement / Budget (Article 112): Consolidated Fund of India (Art 266), Contingency Fund (Art 267), Charged expenditure vs Voted expenditure -> 5. Guillotine, Cut Motions (Policy, Economy, Token), and Appropriation Bill (Article 114).",
                        "data_implementation": "Articles 107-117. Speaker certification under Art 110(3). Target: polity-New/13-union-legislature.html Section 13.2.",
                        "svg_implementation": "SVG Title: Parliamentary Bill Passage and Budget Cycle Pipeline. Structure: Detailed flowchart showing 6 stages of budget passage (Presentation, General Discussion, Scrutiny by DRSCs, Voting on Demands for Grants, Appropriation Bill, Finance Bill) with guillotine trigger.",
                        "image_implementation": "Omni Flow 16:9 Plate: Union Finance Minister holding the red budget ledger briefcase outside Parliament House, entering to present the Annual Financial Statement, zero text.",
                        "current_affairs": "Supreme Court 7-judge Constitution Bench referral on Money Bill Certification (Challenge to Finance Act 2017 amendments to tribunals and Aadhaar Act 2018 majority view); Interim Budget and Full Budget 2024.",
                        "mains_answers": "3-Marker: Money Bill Definition (Article 110, deals exclusively with taxation, borrowing, and CFI expenditure). 5-Marker: Distinguish between Charged Expenditure and Voted Expenditure in the Union Budget. 11-Marker: 'The power of the purse belongs to the House of the People, but procedural bypasses have strained bicameral scrutiny.' Trace the constitutional procedure of budget passage and examine the controversy surrounding Money Bill certification."
                    },
                    {
                        "sub_id": "13.3",
                        "title": "Parliamentary Committees and Tenth Schedule Anti-Defection Machinery",
                        "cognitive_flow": "1. Parliamentary Committees as miniature parliaments: Financial Committees (Public Accounts Committee, Estimates Committee, Committee on Public Undertakings) and Departmentally Related Standing Committees (24 DRSCs) -> 2. PAC: 22 members (15 LS, 7 RS), Chairman by convention from Opposition, examines CAG reports -> 3. Estimates Committee: 30 members (all LS), largest committee, suggestions on economy in expenditure -> 4. Anti-Defection Law (Tenth Schedule, 52nd CAA 1985, 91st CAA 2003 removing split exception) -> 5. Grounds for disqualification: Voluntarily giving up membership, voting against party whip -> 6. Kihoto Hollohan 1992 (Speaker decision subject to judicial review) -> 7. Maharashtra political crisis judgment (Subhash Desai 2023) and Nabam Rebia review.",
                        "data_implementation": "Tenth Schedule Articles 102(2) and 191(2). 52nd CAA 1985; 91st CAA 2003; Kihoto Hollohan (1992) Supp (2) SCC 651; Subhash Desai v. Principal Secretary to Governor of Maharashtra (2023) 7 SCC 1. Target: polity-New/13-union-legislature.html Section 13.3.",
                        "svg_implementation": "SVG Title: Tenth Schedule Disqualification Sieve and Judicial Review Gateways. Structure: Flowchart mapping voluntary giving up of membership and whip violation to Speaker adjudication, followed by Kihoto Hollohan post-decision judicial review filter.",
                        "image_implementation": "Omni Flow 16:9 Plate: Public Accounts Committee members seated around an oval conference table in Parliament Annexe, examining audit files presented by the Comptroller and Auditor General, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court Constitution Bench ruling in Subhash Desai (2023) on Tenth Schedule: Speaker cannot recognize split in legislative party, whip belongs to political party not legislative party; Speaker Maharashtra disqualification rulings (Jan 2024).",
                        "mains_answers": "3-Marker: Public Accounts Committee (22 members: 15 LS, 7 RS; examines CAG reports; assisted by CAG as friend, philosopher, guide). 5-Marker: What constitute the grounds for disqualification under the Tenth Schedule? 11-Marker: 'The Anti-Defection Law was enacted to curb political opportunism, but has inadvertently crippled inner-party democracy and empowered partisan Speakers.' Critically evaluate Tenth Schedule jurisprudence from Kihoto Hollohan to Subhash Desai (2023)."
                    }
                ]
            },
            {
                "chapter_id": "14",
                "chapter_file": "14-state-executive.html",
                "chapter_title": "State Executive (Governor, CM and Advocate General)",
                "subtopics": [
                    {
                        "sub_id": "14.1",
                        "title": "The Governor: Constitutional Role, Discretionary Powers and Bill Assent Stand-offs",
                        "cognitive_flow": "1. Dual role of Governor: Constitutional head of State + Agent of the Central Government (Article 153, 154) -> 2. Appointment by President (Article 155), pleasure of President (Article 156: B.P. Singhal 2010 criteria) -> 3. Discretionary powers under Article 163 (Constitutional discretion vs Situational discretion) -> 4. Bill Assent (Article 200: Give assent, withhold assent, return bill, reserve for President) -> 5. State-Governor stand-offs over bill pendency (Punjab, Tamil Nadu, Kerala 2023-2024 SC verdicts) -> 6. Special responsibilities under Article 371 (e.g. Vidarbha, Marathwada, Saurashtra, tribal areas).",
                        "data_implementation": "Articles 153-167, 200, 201. Shamsher Singh (1974); B.P. Singhal (2010) 6 SCC 331; State of Punjab v. Principal Secretary to Governor (2023) SC 983; State of Tamil Nadu v. Governor (2024). Target: polity-New/14-state-executive.html Section 14.1.",
                        "svg_implementation": "SVG Title: Article 200 Governor Assent Workflow and Judicial Review Ceilings. Structure: Flow diagram mapping Governor 4 choices under Art 200 with Supreme Court 2023 ruling that withholding assent mandates immediate return of bill to legislature ('as soon as possible').",
                        "image_implementation": "Omni Flow 16:9 Plate: Raj Bhavan grand study with Governor seated at mahogany desk reviewing state legislative bills with Chief Minister and Advocate General, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court rulings in State of Punjab (Nov 2023) and State of Tamil Nadu (2024) holding that Governors cannot sit indefinitely on bills passed by elected state legislatures, must return bills 'as soon as possible', and cannot withhold assent without returning.",
                        "mains_answers": "3-Marker: Article 200 (Governor assent to bills passed by state legislature, 4 options including reservation for President). 5-Marker: Describe the grounds on which a Governor can reserve a state bill for Presidential consideration under Article 201. 11-Marker: 'The office of the Governor has emerged as the most contested fault-line in Indian federalism.' Critically evaluate the constitutional powers, discretionary authority, and recent judicial mandates governing the office of Governor."
                    },
                    {
                        "sub_id": "14.2",
                        "title": "Chief Minister, State Council of Ministers and Advocate General",
                        "cognitive_flow": "1. Chief Minister as real executive head of State (Article 164(1): Appointed by Governor) -> 2. State Council of Ministers collective responsibility to Vidhan Sabha (Article 164(2)) -> 3. 91st CAA 2003 state caps: Minimum 12 ministers, maximum 15 percent of Vidhan Sabha strength -> 4. Advocate General for the State (Article 165: Qualification same as High Court judge, pleasure of Governor, right to speak in state legislature without right to vote).",
                        "data_implementation": "Constitution Articles 163-167. Target: polity-New/14-state-executive.html Section 14.2.",
                        "svg_implementation": "SVG Title: State Executive Matrix: CM, Cabinet and Advocate General Constitutional Nexus. Structure: 3-column functional grid comparing appointment, tenure, functions, and constitutional status of CM vs Cabinet vs Advocate General.",
                        "image_implementation": "Omni Flow 16:9 Plate: State Secretariat Mantralaya Vallabh Bhavan Bhopal, Chief Minister chairing State Cabinet meeting on state development policies, zero text.",
                        "current_affairs": "Madhya Pradesh state administration: Composition of MP Council of Ministers following 2023 Assembly elections; role of Advocate General in defending state reservation policies in High Court of MP.",
                        "mains_answers": "3-Marker: Article 165 (Advocate General for the State, appointed by Governor, highest law officer of the state). 5-Marker: What is the constitutional relationship between the Governor and the Chief Minister under Article 167? 11-Marker: Compare and contrast the constitutional position, powers, and functions of the Union Prime Minister with the State Chief Minister."
                    }
                ]
            },
            {
                "chapter_id": "15",
                "chapter_file": "15-state-legislature.html",
                "chapter_title": "State Legislature (Vidhan Sabha and Vidhan Parishad)",
                "subtopics": [
                    {
                        "sub_id": "15.1",
                        "title": "Vidhan Sabha vs Vidhan Parishad: Creation, Abolition and Power Imbalance",
                        "cognitive_flow": "1. Unicameral vs Bicameral states (only 6 states have Legislative Councils: UP, Bihar, Maharashtra, Karnataka, Andhra Pradesh, Telangana) -> 2. Creation and Abolition of Vidhan Parishad (Article 169: Resolution passed by Assembly by special majority + Parliament simple majority law) -> 3. Composition of Legislative Council (Article 171: 1/3 elected by MLAs, 1/3 by local bodies, 1/12 by graduates, 1/12 by teachers, 1/6 nominated by Governor for literature, science, art, cooperative movement, social service) -> 4. Subordinate position of Council: Cannot reject bills, maximum delay of 4 months (3 months first time + 1 month second time), no power on Money Bills (14 days), no joint sitting mechanism in states.",
                        "data_implementation": "Articles 168-177. Article 169 resolution mechanism. 6 bicameral states breakdown. Target: polity-New/15-state-legislature.html Section 15.1.",
                        "svg_implementation": "SVG Title: Vidhan Parishad Creation Pipeline and Legislative Power Asymmetry. Structure: Two-tier diagram showing Article 169 passage route and comparative delay limits (Assembly sovereign vs Council 4-month suspensive veto).",
                        "image_implementation": "Omni Flow 16:9 Plate: Historic Vidhan Sabha chamber in Bhopal, Speaker presiding from elevated podium, members raising debate on state budget, zero text.",
                        "current_affairs": "Resolution of Andhra Pradesh and West Bengal regarding abolition and creation of Legislative Councils; MP Vidhan Sabha procedures and digital sansad initiatives.",
                        "mains_answers": "3-Marker: Article 169 (Procedure for abolition or creation of Legislative Council in a State). 5-Marker: Explain the composition of the State Legislative Council under Article 171. 11-Marker: 'The State Legislative Council is a dilatory chamber with no veto power over the Legislative Assembly.' Critically compare the constitutional relationship between the two houses of a state legislature with the two houses of Parliament."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-6",
        "part_title": "Part 6: The Integrated Judiciary",
        "chapters": [
            {
                "chapter_id": "16",
                "chapter_file": "16-supreme-court.html",
                "chapter_title": "The Supreme Court of India",
                "subtopics": [
                    {
                        "sub_id": "16.1",
                        "title": "Composition, Appointment (Collegium vs NJAC) and Removal of Judges",
                        "cognitive_flow": "1. Single integrated judicial hierarchy -> 2. Strength: CJI + 33 Judges (Supreme Court Number of Judges Amendment Act 2019) -> 3. Appointment of Judges: Textual Article 124 ('after consultation') -> 4. Three Judges Cases: First Judges Case 1981 (S.P. Gupta: consultation is not concurrence), Second Judges Case 1993 (Advocates-on-Record: consultation means concurrence, CJI + 2 senior-most judges Collegium), Third Judges Case 1998 (Presidential Reference: expanded to CJI + 4 senior-most judges) -> 5. 99th CAA and NJAC Act 2014 -> 6. Fourth Judges Case 2015 (Struck down NJAC, restored Collegium, mandated MoP revision) -> 7. Removal of Judges (Article 124(4), Judges Inquiry Act 1968: Impeachment address by special majority).",
                        "data_implementation": "Article 124. First Judges Case (1981); Second Judges Case (1993) 4 SCC 441; Third Judges Case (1998) 7 SCC 739; Supreme Court Advocates-on-Record Association v. UOI (NJAC, 2016) 5 SCC 1. Judges Inquiry Act 1968. Target: polity-New/16-supreme-court.html Section 16.1.",
                        "svg_implementation": "SVG Title: The 4-Judges Cases Collegium Evolution Timeline. Structure: Chronological judicial decision scale showing shift from executive primacy (1981) to judicial primacy (1993/1998) to strike down of NJAC (2015) and Memorandum of Procedure negotiations.",
                        "image_implementation": "Omni Flow 16:9 Plate: The majestic Supreme Court of India building in New Delhi, statue of Mother India sheltering young Republic on lawn, law advocates in black gowns on steps, zero text.",
                        "current_affairs": "Ongoing tension between Union Law Ministry and Collegium over judicial appointments; Memorandum of Procedure (MoP) revision status (2023-2024); live streaming of Constitution Bench proceedings.",
                        "mains_answers": "3-Marker: Third Judges Case 1998 (Established collegium of CJI + 4 senior-most judges for SC appointments). 5-Marker: Explain the procedure for removal of a Supreme Court judge under the Judges Inquiry Act 1968. 11-Marker: 'The Collegium system is an extra-constitutional judicial innovation designed to safeguard judicial independence from executive dominance.' Trace the history of judicial appointments in India and evaluate the NJAC debate."
                    },
                    {
                        "sub_id": "16.2",
                        "title": "Jurisdictional Matrix: Original, Appellate, Advisory and Curative Jurisdiction",
                        "cognitive_flow": "1. Original Jurisdiction (Article 131: Federal disputes between Centre and States, exclusive) -> 2. Writ Jurisdiction (Article 32) -> 3. Appellate Jurisdiction: Constitutional matters (Art 132), Civil (Art 133), Criminal (Art 134), Special Leave Petition (Article 136: Plenary discretionary power) -> 4. Advisory Jurisdiction (Article 143: Presidential Reference, non-binding opinion: Re Berubari 1960, Cauvery 1992, Ayodhya 1993) -> 5. Court of Record (Article 129: Power to punish for contempt) -> 6. Curative Petition (Rupa Ashok Hurra 2002: Remedy after review dismissed).",
                        "data_implementation": "Articles 129-143. State of Karnataka v. UOI (1977); Rupa Ashok Hurra v. Ashok Hurra (2002) 4 SCC 388. Target: polity-New/16-supreme-court.html Section 16.2.",
                        "svg_implementation": "SVG Title: Supreme Court Jurisdictional Matrix. Structure: 4-quadrant radial map connecting Supreme Court apex to Original (Art 131), Appellate (Arts 132-136), Advisory (Art 143), and Review/Curative (Arts 137, Rupa Hurra).",
                        "image_implementation": "Omni Flow 16:9 Plate: Constitution Bench of five Supreme Court judges seated under the Ashoka emblem in Courtroom 1, hearing arguments from Senior Advocates, zero text.",
                        "current_affairs": "Article 131 federal suits filed by Kerala, Punjab, and West Bengal against Central legislations (CAA, Farm Laws, CBI jurisdiction) (2020-2024); Curative petitions in commercial arbitration matters (2024).",
                        "mains_answers": "3-Marker: Article 136 (Special Leave Petition, plenary discretionary power of Supreme Court to grant leave to appeal from any court/tribunal). 5-Marker: Distinguish between the scope of Advisory Jurisdiction under Article 143(1) and Article 143(2). 11-Marker: Analyze the multifaceted jurisdiction of the Supreme Court of India, highlighting how Article 136 and Article 142 have made it the most powerful apex court in the world."
                    }
                ]
            },
            {
                "chapter_id": "17",
                "chapter_file": "17-high-courts.html",
                "chapter_title": "High Courts and Subordinate Courts",
                "subtopics": [
                    {
                        "sub_id": "17.1",
                        "title": "High Courts: Writ Jurisdiction (Art 226 vs Art 32) and Supervisory Control",
                        "cognitive_flow": "1. High Court at head of State judicial administration (Article 214) -> 2. Total 25 High Courts in India (latest Andhra Pradesh High Court at Amaravati 2019) -> 3. High Court of Madhya Pradesh (Principal seat Jabalpur, benches at Gwalior and Indore; historic establishment 1 Nov 1956) -> 4. Appointment and transfer of judges (Articles 217, 222) -> 5. Writ Jurisdiction (Article 226 vs Article 32: Article 226 is broader, lies for FR as well as any other legal right; Art 32 is itself a FR while Art 226 is discretionary) -> 6. Power of Superintendence over all subordinate courts and tribunals (Article 227).",
                        "data_implementation": "Articles 214-231. L. Chandra Kumar v. UOI (1997) 3 SCC 261 (High Court writ jurisdiction under Art 226/227 part of Basic Structure). Target: polity-New/17-high-courts.html Section 17.1.",
                        "svg_implementation": "SVG Title: Article 32 vs Article 226 Comparative Venn Diagram. Structure: Comparative diagram showing Article 32 (Narrower territorial scope, restricted to FRs, mandatory) vs Article 226 (Wider subject scope, includes ordinary legal rights, discretionary remedy).",
                        "image_implementation": "Omni Flow 16:9 Plate: The historic red brick Victorian building of the High Court of Madhya Pradesh at Jabalpur, law books lined in corridors, lawyers in black coats walking under arches, zero text.",
                        "current_affairs": "Subordinate judiciary vacancies and All India Judicial Service (AIJS) debate (2023-2024); High Court of MP judgments on OBC 27 percent reservation.",
                        "mains_answers": "3-Marker: Article 227 (High Court power of superintendence over all courts and tribunals throughout its territorial jurisdiction). 5-Marker: Compare the writ jurisdiction of the Supreme Court under Article 32 with that of the High Court under Article 226. 11-Marker: 'The High Courts in India are not subordinate to the Supreme Court except in appellate hierarchy, but independent constitutional courts of plenary power.' Discuss with reference to Articles 215, 226, and 227."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-7",
        "part_title": "Part 7: Federalism, Inter-State Relations and Emergency",
        "chapters": [
            {
                "chapter_id": "18",
                "chapter_file": "18-emergency.html",
                "chapter_title": "Emergency Provisions (Articles 352, 356 and 360)",
                "subtopics": [
                    {
                        "sub_id": "18.1",
                        "title": "National Emergency (Article 352) and The 44th Amendment Firewall",
                        "cognitive_flow": "1. Three Grounds: War, External Aggression, Armed Rebellion (substituted for 'internal disturbance' by 44th CAA 1978) -> 2. Proclamation procedure: Written advice of the Union Cabinet (not PM alone) -> 3. Parliamentary approval: 1 month by Special Majority in each House (majority of total membership + 2/3 present and voting); periodic 6-month renewal -> 4. Revocation: Resolution of disapproval passed by simple majority of Lok Sabha (Article 352(8)) -> 5. Effect on Federal Structure: Legislative power extends to State List (Article 250); Executive directions to States on any matter (Article 353) -> 6. Effect on Fundamental Rights: Article 358 (Automatic suspension of Article 19 on war/external aggression only); Article 359 (Presidential suspension of enforcement of other FRs EXCEPT Articles 20 and 21).",
                        "data_implementation": "Articles 352, 353, 354, 358, 359. 44th CAA 1978; Minerva Mills (1980) (Proclamation of emergency subject to judicial review on mala fide grounds). Target: polity-New/18-emergency.html Section 18.1.",
                        "svg_implementation": "SVG Title: The 44th Amendment Emergency Firewall Matrix. Structure: Two-column before-after table mapping 1975 Emergency vulnerabilities against 44th CAA 1978 statutory protections (cabinet written advice, armed rebellion substitution, 1-month special majority, non-suspension of Arts 20 and 21).",
                        "image_implementation": "Omni Flow 16:9 Plate: Lok Sabha chamber in 1978 during the debate on the 44th Constitutional Amendment Bill, Law Minister Shanti Bhushan addressing members on safeguarding civil liberties, zero text.",
                        "current_affairs": "50th Anniversary reflections on the 1975 National Emergency (declared 25 June 1975, observing Constitution Hatya Diwas 2024); contemporary application of Article 355 in ethnic violence contexts.",
                        "mains_answers": "3-Marker: Article 358 vs Article 359 (Art 358 suspends Art 19 automatically on external emergency; Art 359 suspends enforcement of specified FRs by order, Arts 20 and 21 inviolable). 5-Marker: What safeguards were introduced by the 44th Constitutional Amendment Act 1978 to prevent misuse of Article 352? 11-Marker: 'Emergency provisions transform a federal polity into a unitary state at the turn of a switch.' Critically analyze the constitutional procedure, federal impact, and judicial scrutiny of a National Emergency under Article 352."
                    },
                    {
                        "sub_id": "18.2",
                        "title": "President's Rule (Article 356) and The S.R. Bommai Landmark Shield",
                        "cognitive_flow": "1. Grounds: Breakdown of constitutional machinery in State (Article 356: Governor report or otherwise; Article 365: Non-compliance with Union directions) -> 2. Parliamentary approval: 2 months by Simple Majority; max 3 years (beyond 1 year requires Election Commission certificate and national emergency) -> 3. S.R. Bommai v. Union of India 1994 landmark guidelines: Proclamation subject to judicial review, floor test mandatory for testing majority, Assembly cannot be dissolved until Parliament approves, Secularism is basic feature -> 4. Historic misuse: Invoked over 120 times since 1950, drastically curbed post-Bommai.",
                        "data_implementation": "Articles 356, 357, 365. S.R. Bommai v. UOI (1994) 3 SCC 1 (9-judge bench); Rameshwar Prasad v. UOI (2006) 2 SCC 1 (Bihar Assembly dissolution declared unconstitutional). Target: polity-New/18-emergency.html Section 18.2.",
                        "svg_implementation": "SVG Title: The S.R. Bommai 1994 Judicial Shield Workflow. Structure: Decision tree mapping Governor report to Union Cabinet advice to Presidential proclamation to Mandatory Floor Test, with Assembly kept under suspended animation until parliamentary approval.",
                        "image_implementation": "Omni Flow 16:9 Plate: Nine judges of the Supreme Court of India on elevated dais delivering the landmark S.R. Bommai verdict in 1994, federal state seals visible in background, zero text.",
                        "current_affairs": "Decline in Article 356 invocations post-1994 due to judicial review; Article 356 in J&K (2018-2019) and debates over constitutional crisis interventions.",
                        "mains_answers": "3-Marker: S.R. Bommai Case 1994 (9-judge SC bench: President Rule subject to judicial review, floor test mandatory, assembly cannot be dissolved before parliamentary approval). 5-Marker: Distinguish between Article 356 and Article 365. 11-Marker: 'Article 356, described by Dr. Ambedkar as a dead letter, became a deadly weapon of political centralism until disarmed by S.R. Bommai.' Critically evaluate."
                    }
                ]
            },
            {
                "chapter_id": "19",
                "chapter_file": "19-centre-state-relations.html",
                "chapter_title": "Centre-State Relations (Legislative, Administrative and Financial)",
                "subtopics": [
                    {
                        "sub_id": "19.1",
                        "title": "Legislative Relations and Seventh Schedule Subject Distribution",
                        "cognitive_flow": "1. Territorial jurisdiction (Article 245) -> 2. Subject matter distribution (Article 246, Seventh Schedule): List I Union (100 items), List II State (61 items), List III Concurrent (52 items) -> 3. Residuary powers (Article 248: Vested exclusively in Parliament, unlike US/Australia) -> 4. Parliamentary legislation on State List: Articles 249 (Rajya Sabha resolution), 250 (National Emergency), 252 (Two or more states request), 253 (International agreements), 356 (President Rule) -> 5. Doctrinal interpretation: Doctrine of Pith and Substance, Doctrine of Colorable Legislation, Doctrine of Repugnancy (Article 254: Presidential assent exception).",
                        "data_implementation": "Articles 245-255. Prafulla Kumar Mukherjee v. Bank of Commerce Khulna (1947); State of Bombay v. F.N. Balsara (1951); K.C. Gajapati Narayan Deo (1953); M. Karunanidhi v. UOI (1979). Target: polity-New/19-centre-state-relations.html Section 19.1.",
                        "svg_implementation": "SVG Title: Seventh Schedule Subject Triad and Doctrinal Bridges. Structure: 3-column comparative mapping (Union, State, Concurrent) connected by doctrinal bridges: Pith and Substance, Repugnancy (Art 254), and Article 248 Residuary Pillar.",
                        "image_implementation": "Omni Flow 16:9 Plate: Framers of the Indian Constitution examining the Government of India Act 1935 three legislative lists, drafting the Seventh Schedule in Constitution Hall, zero text.",
                        "current_affairs": "Centre-State friction over Concurrent List legislations (Electricity Amendment Bill, Forest Conservation Amendment Act 2023, Bharatiya Nyaya Sanhita 2023 implementation).",
                        "mains_answers": "3-Marker: Doctrine of Pith and Substance (Examines true nature and character of a law to determine legislative competence when overlapping with other list). 5-Marker: Under what circumstances can Parliament enact legislation on subjects enumerated in the State List? 11-Marker: Analyze the distribution of legislative powers between the Union and the States under Chapter I of Part XI of the Constitution, highlighting the operational principles of Pith and Substance and Repugnancy."
                    },
                    {
                        "sub_id": "19.2",
                        "title": "Financial Relations: GST Council and 16th Finance Commission Dynamics",
                        "cognitive_flow": "1. Division of tax powers and Article 268-281 architecture -> 2. 101st CAA 2016 (GST regime: Concurrent taxing power under Article 246A, GST Council under Article 279A) -> 3. Mohit Minerals 2022 (GST Council recommendations are not binding on States, have persuasive value) -> 4. Finance Commission (Article 280: Quasi-judicial body, appointed every 5 years, vertical and horizontal devolution) -> 5. 16th Finance Commission constituted Dec 2023 under Dr. Arvind Panagariya (terms of reference, disaster management financing, performance-based incentives).",
                        "data_implementation": "Articles 268-281. 101st CAA 2016; Union of India v. Mohit Minerals Pvt Ltd (2022) 10 SCC 700; Presidential Notification appointing 16th Finance Commission (31 Dec 2023). Target: polity-New/19-centre-state-relations.html Section 19.2.",
                        "svg_implementation": "SVG Title: GST Council Voting Formula and Finance Commission Devolution Tree. Structure: Split diagram showing GST Council weighted voting matrix (Centre 1/3, all States combined 2/3, 3/4 threshold) vs Finance Commission 41 percent vertical devolution formula.",
                        "image_implementation": "Omni Flow 16:9 Plate: The GST Council in session with Union Finance Minister presiding, State Finance Ministers seated around horseshoe conference table with electronic voting consoles, zero text.",
                        "current_affairs": "Deep standalone topic: 16th Finance Commission consultations with States (2024); Mohit Minerals (2022) cooperative federalism principle; compensation cess expiration debates; vertical share of states (41 percent under 15th FC).",
                        "mains_answers": "3-Marker: Article 279A (GST Council, constitutional body for goods and services tax, chaired by Union Finance Minister, 75 percent decision threshold). 5-Marker: Explain the terms of reference and significance of the 16th Finance Commission. 11-Marker: 'The introduction of GST transformed Indian fiscal federalism from legislative separation to cooperative pooling of sovereignty, but structural frictions remain.' Critically examine."
                    }
                ]
            },
            {
                "chapter_id": "20",
                "chapter_file": "20-inter-state-relations.html",
                "chapter_title": "Inter-State Relations and Zonal Councils",
                "subtopics": [
                    {
                        "sub_id": "20.1",
                        "title": "Inter-State Water Disputes and Zonal Councils",
                        "cognitive_flow": "1. Full faith and credit clause (Article 261: Public acts, records, and judicial proceedings) -> 2. Inter-State River Water Disputes (Article 262: Parliament may exclude Supreme Court jurisdiction; Inter-State River Water Disputes Act 1956) -> 3. Inter-State Council (Article 263: Set up on Sarkaria Commission recommendation in 1990 by Presidential Order) -> 4. Zonal Councils: Statutory bodies created under States Reorganisation Act 1956 (5 Zonal Councils: Northern, Central, Eastern, Western, Southern; chaired by Union Home Minister) -> 5. North-Eastern Council (Created by separate North-Eastern Council Act 1971).",
                        "data_implementation": "Articles 261-263. Inter-State River Water Disputes Act 1956; States Reorganisation Act 1956 Part III. Central Zonal Council composition: MP, UP, Uttarakhand, Chhattisgarh. Target: polity-New/20-inter-state-relations.html Section 20.1.",
                        "svg_implementation": "SVG Title: Inter-State Water Dispute Tribunal Mechanism vs Article 262. Structure: Flowchart showing state complaint to central government negotiation to tribunal constitution (1-year deadline) to award having force of Supreme Court decree under 1956 Act.",
                        "image_implementation": "Omni Flow 16:9 Plate: Union Home Minister chairing the Central Zonal Council meeting in Bhopal with Chief Ministers of Madhya Pradesh, Uttar Pradesh, Chhattisgarh, and Uttarakhand, zero text.",
                        "current_affairs": "Central Zonal Council meeting in Bhopal (2023-2024) discussing power grid connectivity, river linking projects (Ken-Betwa link project implementation), and rural banking.",
                        "mains_answers": "3-Marker: Article 262 (Parliament power to adjudicate inter-state river water disputes and bar jurisdiction of Supreme Court). 5-Marker: Describe the composition and functions of the Central Zonal Council. 11-Marker: Critically evaluate the constitutional and statutory mechanisms for resolving inter-state water disputes in India, explaining why tribunals often face prolonged delays."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-8",
        "part_title": "Part 8: Local Self-Government and Tribal Administration",
        "chapters": [
            {
                "chapter_id": "21",
                "chapter_file": "21-local-government.html",
                "chapter_title": "Local Government (Panchayats, Municipalities and PESA)",
                "subtopics": [
                    {
                        "sub_id": "21.1",
                        "title": "The 73rd Amendment Act 1992: Three-Tier Panchayati Raj Architecture",
                        "cognitive_flow": "1. Evolution: Balwant Rai Mehta 1957 (3-tier Panchayati Raj), Ashok Mehta 1977 (2-tier), G.V.K. Rao 1985, L.M. Singhvi 1986 (constitutional recognition recommendation) -> 2. 73rd CAA 1992: Added Part IX (Articles 243 to 243O) and Eleventh Schedule (29 functional subjects) -> 3. Gram Sabha as foundational assembly (Article 243A) -> 4. Three-Tier Structure: Gram, Intermediate (Block/Janpad), District (Zila) (Article 243B) -> 5. Mandatory vs Voluntary provisions -> 6. Reservations: SC/ST proportional (Article 243D), Women minimum 1/3 (50 percent in Madhya Pradesh) -> 7. State Election Commission (Article 243K) and State Finance Commission (Article 243I).",
                        "data_implementation": "Constitution Articles 243-243O, Eleventh Schedule. MP Panchayati Raj Avam Gram Swaraj Adhiniyam 1993; MP 50 percent reservation for women in PRIs (2007 amendment). Target: polity-New/21-local-government.html Section 21.1.",
                        "svg_implementation": "SVG Title: 73rd Amendment Three-Tier PRI Structure and 29-Subject Umbrella. Structure: Hierarchical pyramid showing Gram Panchayat at base, Janpad Panchayat middle tier, Zila Panchayat apex, flanked by SEC and SFC pillars and Eleventh Schedule subjects.",
                        "image_implementation": "Omni Flow 16:9 Plate: A village Gram Sabha meeting under a banyan tree in rural Madhya Pradesh, female sarpanch presiding with village elders and youth voting on water conservation plans, zero text.",
                        "current_affairs": "50 percent reservation for women in PRIs in Madhya Pradesh; Panchayati Raj Day (24 April); digitalization of panchayats via e-GramSwaraj portal.",
                        "mains_answers": "3-Marker: Gram Sabha (Article 243A, village body consisting of all registered voters, foundation of PRIs). 5-Marker: Distinguish between Mandatory and Voluntary provisions under the 73rd Constitutional Amendment Act. 11-Marker: 'The 73rd Constitutional Amendment decentralized political power on paper, but financial starvation and bureaucratic control hamper true local self-governance.' Critically analyze."
                    },
                    {
                        "sub_id": "21.2",
                        "title": "74th Amendment Act Municipalities and PESA Act 1996 (MP PESA Rules 2022)",
                        "cognitive_flow": "1. 74th CAA 1992: Added Part IXA (Articles 243P to 243ZG) and Twelfth Schedule (18 functional subjects) -> 2. Three types of Municipalities: Nagar Panchayat (transitional), Municipal Council (smaller urban), Municipal Corporation (larger urban) -> 3. Wards Committees (Art 243S) and District Planning Committees (Art 243ZD) -> 4. PESA Act 1996 (Bhuria Committee recommendations: Extension of Part IX to Fifth Schedule areas with customary rights protection) -> 5. PESA powers: Gram Sabha ownership of Minor Forest Produce (MFP), mandatory consultation on land acquisition, licensing of minor minerals, regulation of liquor -> 6. Madhya Pradesh PESA Rules notified on 15 November 2022 (Janjatiya Gaurav Diwas).",
                        "data_implementation": "Articles 243P-243ZG, Twelfth Schedule. Provisions of the Panchayats (Extension to the Scheduled Areas) Act 1996 (Act No. 40 of 1996); Madhya Pradesh PESA Rules 2022 Gazette Notification (15 Nov 2022). Target: polity-New/21-local-government.html Section 21.2.",
                        "svg_implementation": "SVG Title: PESA Gram Sabha Sovereign Domain Matrix. Structure: Hexagonal wheel showing PESA Gram Sabha authority: MFP ownership, land alienation prevention, water bodies management, money lending regulation, intoxicant control, village market management.",
                        "image_implementation": "Omni Flow 16:9 Plate: Tribal Gram Sabha meeting in a Gond or Bhil village in Mandla district of Madhya Pradesh, tribal elders in traditional turbans making decisions on forest produce marketing, zero text.",
                        "current_affairs": "Deep standalone topic: Implementation of Madhya Pradesh PESA Rules 2022 across 89 tribal blocks in 20 districts: Peace Committees (Shanti Samiti), Forest Resources Management Committees, and recognition of customary gram sabha rights; Janjatiya Gaurav Diwas (Birsa Munda birth anniversary 15 Nov).",
                        "mains_answers": "3-Marker: Bhuria Committee (Recommended PESA Act 1996 to extend Panchayati Raj to Fifth Schedule tribal areas). 5-Marker: Highlight the key features of the Madhya Pradesh PESA Rules notified in November 2022. 11-Marker: 'The PESA Act 1996 is an organic instrument for participatory tribal self-determination rather than top-down developmentalism.' Discuss its statutory architecture and implementation bottlenecks in Madhya Pradesh."
                    }
                ]
            },
            {
                "chapter_id": "22",
                "chapter_file": "22-uts-scheduled-tribal-areas.html",
                "chapter_title": "Union Territories and Scheduled/Tribal Areas",
                "subtopics": [
                    {
                        "sub_id": "22.1",
                        "title": "Fifth and Sixth Schedules: Tribal Advisory Councils vs Autonomous District Councils",
                        "cognitive_flow": "1. Constitutional protection for indigenous populations (Article 244) -> 2. Fifth Schedule (Article 244(1)): Applies to 10 States (including Madhya Pradesh), Governor executive power to direct laws not apply, Tribes Advisory Council (TAC: max 20 members, 3/4 ST MLAs) -> 3. Sixth Schedule (Article 244(2)): Applies to 4 North-Eastern States (Assam, Meghalaya, Tripura, Mizoram - 'AMTM'), Autonomous District Councils (ADCs: legislative, executive, and judicial powers) -> 4. Key difference: ADCs have legislative lawmaking powers, TACs are advisory bodies -> 5. Union Territories administration (Articles 239, 239AA: Special provisions for Delhi, GNCTD Amendment Act 2023 and SC Constitution Bench rulings).",
                        "data_implementation": "Article 244, Fifth Schedule, Sixth Schedule, Articles 239-241. Government of National Capital Territory of Delhi (Amendment) Act 2023; Supreme Court GNCTD v. UOI (2023) 5-judge bench. Target: polity-New/22-uts-scheduled-tribal-areas.html Section 22.1.",
                        "svg_implementation": "SVG Title: Fifth Schedule vs Sixth Schedule Architectural Comparison. Structure: Split 2-column comparative diagram contrasting Fifth Schedule (Governor + Tribes Advisory Council in 10 states) with Sixth Schedule (Autonomous District Councils with legislative power in 4 AMTM states).",
                        "image_implementation": "Omni Flow 16:9 Plate: Autonomous District Council hall in Meghalaya with Khasi, Jaintia, and Garo tribal representatives debating community land preservation rules, zero text.",
                        "current_affairs": "Tribal areas in Madhya Pradesh (6th most populated ST state, 21.1 percent ST population); Demands for Sixth Schedule status in Ladakh (Sonam Wangchuk climate fast 2024); GNCTD Services Act 2023 constitutional challenges.",
                        "mains_answers": "3-Marker: Tribes Advisory Council (Constitutional advisory body under Fifth Schedule, up to 20 members, 3/4 ST MLAs). 5-Marker: Distinguish between the administrative framework of the Fifth Schedule and the Sixth Schedule. 11-Marker: 'The Fifth and Sixth Schedules establish distinct constitutional paradigms of asymmetric tribal autonomy.' Critically compare their powers, institutional structures, and efficacy in protecting tribal rights."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-9",
        "part_title": "Part 9: Constitutional, Statutory and Regulatory Bodies",
        "chapters": [
            {
                "chapter_id": "23",
                "chapter_file": "23-constitutional-bodies.html",
                "chapter_title": "Constitutional Bodies (ECI, CAG, UPSC, Finance Commission, SPSC)",
                "subtopics": [
                    {
                        "sub_id": "23.1",
                        "title": "Election Commission of India (Article 324) and The 2023 Appointment Act",
                        "cognitive_flow": "1. Mandate: Superintendence, direction, and control of elections to Parliament, State Legislatures, President, and VP (Article 324) -> 2. Composition: Chief Election Commissioner and Election Commissioners (multi-member body since 1993, equal status and salary to SC judge) -> 3. Removal: CEC removed like SC judge (Article 324(5)); ECs removed on recommendation of CEC -> 4. Landmark judgment: Anoop Baranwal v. UOI (March 2023: 5-judge bench ordered appointment panel of PM, CJI, Leader of Opposition) -> 5. Legislative response: Chief Election Commissioner and other Election Commissioners (Appointment, Conditions of Service and Term of Office) Act 2023 (Panel: PM, Union Minister, Leader of Opposition; replaced CJI with Minister).",
                        "data_implementation": "Article 324. CEC and other ECs Act 2023 (Act No. 49 of 2023); Anoop Baranwal v. UOI (2023) 6 SCC 161; T.N. Seshan v. UOI (1995) 4 SCC 611. Target: polity-New/23-constitutional-bodies.html Section 23.1.",
                        "svg_implementation": "SVG Title: ECI Selection Committee Evolution (Constitutional Silence to Baranwal to 2023 Act). Structure: 3-step evolutionary stepper showing Pre-2023 Executive Primacy to March 2023 SC Judicial Panel (PM + CJI + LoP) to Dec 2023 Statutory Panel (PM + Minister + LoP).",
                        "image_implementation": "Omni Flow 16:9 Plate: Nirvachan Sadan headquarters in New Delhi, Chief Election Commissioner and Election Commissioners addressing a packed press conference announcing general election schedule, zero text.",
                        "current_affairs": "Deep standalone topic: Enactment of the CEC and ECs Act 2023; appointment of new Election Commissioners under the 2023 statutory panel in March 2024; conduct of 18th Lok Sabha General Elections (April-June 2024) across 7 phases.",
                        "mains_answers": "3-Marker: Article 324(5) (Protection of tenure for CEC, removable only like a Supreme Court judge on grounds of proved misbehavior or incapacity). 5-Marker: What was the Supreme Court ruling in Anoop Baranwal (2023) regarding the appointment of Election Commissioners? 11-Marker: 'The independence of the Election Commission of India is vital for the survival of democracy, but its appointment mechanism has sparked acute constitutional contestation.' Discuss in light of recent legislative and judicial developments."
                    },
                    {
                        "sub_id": "23.2",
                        "title": "Comptroller and Auditor General of India (Articles 148 to 151)",
                        "cognitive_flow": "1. Guardian of the Public Purse and friend, philosopher, guide to PAC (Ambedkar: 'Most important officer in the Constitution') -> 2. Appointment by President (Article 148), oath, tenure of 6 years or 65 years, ineligibility for further office -> 3. Duties and Powers (Article 149, CAG DPC Act 1971): Audits receipts and expenditure of Union, States, PSUs, and bodies substantially financed by government -> 4. Three Audit Types: Appropriation audit, Regulatory/Compliance audit, Performance/Propriety audit -> 5. Reports (Article 151: Union reports submitted to President who causes them to be laid before Parliament; State reports to Governor).",
                        "data_implementation": "Articles 148-151. CAG (Duties, Powers and Conditions of Service) Act 1971; CAD Vol. VIII (Dr. Ambedkar remarks on CAG). Target: polity-New/23-constitutional-bodies.html Section 23.2.",
                        "svg_implementation": "SVG Title: The Accountability Cycle: CAG Audit to PAC Scrutiny. Structure: Circular loop diagram showing Public Funds Expenditure to CAG Audit to Article 151 Tabling to Public Accounts Committee Hearing to Action Taken Report.",
                        "image_implementation": "Omni Flow 16:9 Plate: The Comptroller and Auditor General examining audit registers in office, Ashoka emblem on wall, stacks of central and state financial ledger files, zero text.",
                        "current_affairs": "Recent CAG performance audit reports on infrastructure projects, highway construction costs, and digital health mission (2023-2024); CAG audits of local body accounts.",
                        "mains_answers": "3-Marker: Article 151 (CAG audit reports relating to Union accounts submitted to President, State accounts to Governor). 5-Marker: Explain the three types of audits conducted by the Comptroller and Auditor General of India. 11-Marker: 'The Comptroller and Auditor General is the linchpin of financial accountability in a parliamentary democracy.' Critically examine the constitutional status, independence, and operational challenges of the CAG."
                    },
                    {
                        "sub_id": "23.3",
                        "title": "UPSC, MP SPSC (Articles 315 to 323) and National Commissions (SC, ST, BC)",
                        "cognitive_flow": "1. Public Service Commissions (Article 315: UPSC for Union, SPSC for States, Joint PSC for two or more states) -> 2. Composition and Tenure (Article 316: UPSC 6 yrs / 65 yrs; SPSC 6 yrs / 62 yrs; removal by President only after SC inquiry under Art 317) -> 3. Functions (Article 320: Conduct examinations, consultation on recruitment/disciplinary matters; non-binding advice) -> 4. Madhya Pradesh Public Service Commission (MPPSC: Formed 1 Nov 1956 under Section 118(3) of States Reorganisation Act 1956, headquarters Indore) -> 5. National Commissions: NCSC (Article 338), NCST (Article 338A, 89th CAA 2003), NCBC (Article 338B, 102nd CAA 2018).",
                        "data_implementation": "Articles 315-323, 338, 338A, 338B. States Reorganisation Act 1956 Section 118(3). 89th CAA 2003; 102nd CAA 2018. Target: polity-New/23-constitutional-bodies.html Section 23.3.",
                        "svg_implementation": "SVG Title: Constitutional Commissions Framework: UPSC vs MPPSC vs National Commissions (SC/ST/BC). Structure: 3-column comparative matrix detailing constitutional article, composition, appointing authority, removal procedure, and advisory vs quasi-judicial powers.",
                        "image_implementation": "Omni Flow 16:9 Plate: Dholpur House UPSC headquarters in New Delhi with civil service aspirants walking up the steps, and MPPSC headquarters in Residency Area Indore, zero text.",
                        "current_affairs": "MPPSC examinations calendar and reforms (2024); Supreme Court rulings on lateral entry vs reservation rosters; working of NCBC under 102nd CAA (2023-2024).",
                        "mains_answers": "3-Marker: MPPSC Establishment (Constitutional basis Article 315, statutory notification 1 Nov 1956 under States Reorganisation Act, HQ Indore). 5-Marker: Describe the constitutional safeguards that protect the independence of Public Service Commissions under Articles 316 to 319. 11-Marker: Compare the constitutional mandates, institutional composition, and powers of the National Commission for Scheduled Castes (Article 338) and the National Commission for Scheduled Tribes (Article 338A)."
                    }
                ]
            },
            {
                "chapter_id": "24",
                "chapter_file": "24-non-constitutional-bodies.html",
                "chapter_title": "Non-Constitutional and Statutory Bodies (NITI, NHRC, CIC, CVC, Lokpal)",
                "subtopics": [
                    {
                        "sub_id": "24.1",
                        "title": "NITI Aayog: Cooperative Federalism, Team India and Think Tank Architecture",
                        "cognitive_flow": "1. Replacement of Planning Commission (Cabinet Resolution 1 Jan 2015: Shift from command economy top-down five-year plans to bottom-up strategic think tank) -> 2. Composition: Chairperson (PM), Governing Council (all CMs and LGs), Vice-Chairperson, CEO, Full-time and Part-time members -> 3. Twin Hubs: Team India Hub (Centre-State interface) and Knowledge and Innovation Hub (Think tank capabilities) -> 4. Key Initiatives: Aspirational Districts Programme (ADP), Aspirational Blocks Programme (ABP), SDG India Index, Composite Water Management Index, Atal Innovation Mission -> 5. Critique: Absence of financial allocation powers (unlike erstwhile Planning Commission).",
                        "data_implementation": "Cabinet Resolution No. 511/2/1/2015-Cab (1 Jan 2015). Target: polity-New/24-non-constitutional-bodies.html Section 24.1.",
                        "svg_implementation": "SVG Title: Planning Commission vs NITI Aayog Paradigm Shift. Structure: Comparative diagram contrasting top-down command model (central plan allocation) with collaborative hub-and-spoke model (Team India Hub + Governing Council).",
                        "image_implementation": "Omni Flow 16:9 Plate: NITI Aayog Governing Council meeting in New Delhi with Prime Minister and State Chief Ministers seated at a grand round conference table reviewing national development agenda, zero text.",
                        "current_affairs": "Aspirational Blocks Programme rollout across 500 blocks (including MP aspirational blocks); Viksit Bharat 2047 vision document drafting by NITI Aayog (2024).",
                        "mains_answers": "3-Marker: Team India Hub (NITI Aayog wing that leads engagement between States and Central Ministries). 5-Marker: Distinguish between the structure and functions of NITI Aayog and the erstwhile Planning Commission. 11-Marker: 'NITI Aayog was envisioned as an institutional catalyst for cooperative federalism.' Critically evaluate its achievements and limitations over the past decade."
                    },
                    {
                        "sub_id": "24.2",
                        "title": "Anti-Corruption and Rights Machinery: Lokpal, CVC, CIC and NHRC",
                        "cognitive_flow": "1. Lokpal and Lokayuktas Act 2013: Statutory anti-corruption ombudsman, jurisdiction over PM (with safeguards), Ministers, MPs, Group A/B/C/D officers, selection committee (PM, CJI, Speaker, LoP, eminent jurist) -> 2. Central Vigilance Commission (CVC Act 2003: Santhanam Committee origin, apex vigilance body, supervisory control over CBI in corruption cases) -> 3. Central Information Commission (RTI Act 2005, 2019 RTI Amendment altering tenure and salary) -> 4. National Human Rights Commission (Protection of Human Rights Act 1993, 2019 Amendment: Chaired by former CJI or SC Judge, statutory civil court powers).",
                        "data_implementation": "Lokpal and Lokayuktas Act 2013 (Act No. 1 of 2014); CVC Act 2003; RTI Act 2005 (amended 2019); Protection of Human Rights Act 1993 (amended 2019). MP Lokayukta Adhiniyam 1981. Target: polity-New/24-non-constitutional-bodies.html Section 24.2.",
                        "svg_implementation": "SVG Title: Integrity Architecture: Lokpal, CVC and CBI Tripartite Oversight. Structure: Interlocking institutional flowchart showing citizen complaint to Lokpal inquiry to CVC superintendence to CBI investigation and Special Court trial.",
                        "image_implementation": "Omni Flow 16:9 Plate: The Lokpal bench seated in court formation in New Delhi, judicial and non-judicial members reviewing an inquiry dossier, Ashoka pillar crest above bench, zero text.",
                        "current_affairs": "Appointment of Justice A.M. Khanwilkar as Lokpal Chairperson (March 2024); DPDP Act 2023 interface with RTI Act Section 8(1)(j) personal information exemptions.",
                        "mains_answers": "3-Marker: Central Vigilance Commission (Statutory apex vigilance body, Santhanam Committee origin, CVC Act 2003). 5-Marker: Describe the composition and jurisdiction of the Lokpal under the Lokpal and Lokayuktas Act 2013. 11-Marker: Critically evaluate the institutional efficacy of the anti-corruption apparatus in India, focusing on the coordination between Lokpal, CVC, and CBI."
                    }
                ]
            },
            {
                "chapter_id": "25",
                "chapter_file": "25-regulatory-quasi-judicial.html",
                "chapter_title": "Regulatory and Quasi-Judicial Bodies (CCI, NGT, TRAI, SEBI)",
                "subtopics": [
                    {
                        "sub_id": "25.1",
                        "title": "Regulatory Authorities: CCI, SEBI, TRAI and The National Green Tribunal (NGT)",
                        "cognitive_flow": "1. Rise of the Regulatory State post-1991 liberalization -> 2. Competition Commission of India (Competition Act 2002, Competition Amendment Act 2023: Deal value threshold, settlement and commitment mechanism) -> 3. Securities and Exchange Board of India (SEBI Act 1992: Quasi-legislative, quasi-judicial, and quasi-executive powers) -> 4. National Green Tribunal (NGT Act 2010: Article 21 right to healthy environment mandate, Principle of Sustainable Development, Precautionary Principle, Polluter Pays Principle, 6-month disposal deadline) -> 5. Tribunals Reforms Act 2021 and judicial scrutiny over tribunal independence.",
                        "data_implementation": "Competition Act 2002 (amended 2023); SEBI Act 1992; NGT Act 2010 (Act No. 19 of 2010); Madras Bar Association v. UOI (2021) 7 SCC 369. Central Zone NGT Bench at Bhopal. Target: polity-New/25-regulatory-quasi-judicial.html Section 25.1.",
                        "svg_implementation": "SVG Title: The Regulatory Triad: Market, Environment and Telecom Oversight. Structure: 3-column comparative grid showing CCI (Market competition) vs NGT (Environmental protection) vs SEBI (Capital markets) with statutory parent act, appellate forum, and enforcement powers.",
                        "image_implementation": "Omni Flow 16:9 Plate: National Green Tribunal courtroom at Central Zone Bench in Bhopal, judicial and expert members hearing arguments on environmental forest clearance, zero text.",
                        "current_affairs": "NGT Central Zone Bench rulings in Bhopal regarding river conservation (Narmada, Betwa) and mining regulation; CCI antitrust penalties on big tech digital market monopolies (2022-2024).",
                        "mains_answers": "3-Marker: NGT 3 Principles (Sustainable Development, Precautionary Principle, Polluter Pays Principle; mandated under Section 20 of NGT Act 2010). 5-Marker: Describe the composition and jurisdiction of the National Green Tribunal. 11-Marker: 'The National Green Tribunal has emerged as a specialized environmental court blending judicial expertise with scientific rigor.' Critically examine its functioning and the challenges posed by tribunalization."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-10",
        "part_title": "Part 10: Elections, Good Governance and MPPSC Exam Laboratories",
        "chapters": [
            {
                "chapter_id": "26",
                "chapter_file": "26-elections-rpa.html",
                "chapter_title": "Elections, RPA and Electoral Reforms",
                "subtopics": [
                    {
                        "sub_id": "26.1",
                        "title": "Representation of the People Acts (RPA 1950 vs RPA 1951) and Disqualifications",
                        "cognitive_flow": "1. Constitutional framework: Articles 324-329 -> 2. RPA 1950 (Voters qualifications, preparation of electoral rolls, delimitation of constituencies, allocation of seats) -> 3. RPA 1951 (Conduct of elections, qualifications/disqualifications of MPs/MLAs, corrupt practices, disputes) -> 4. Section 8 Disqualifications: Section 8(1) specified offenses (6 years from release), Section 8(3) conviction with imprisonment not less than 2 years (immediate disqualification + 6 years after release) -> 5. Lily Thomas v. UOI 2013 (Struck down Section 8(4) protection for sitting MPs/MLAs) -> 6. Model Code of Conduct (MCC): Origin 1960 Kerala, consensus nature, enforceability through statutory provisions.",
                        "data_implementation": "Representation of the People Act 1950 (Act No. 43 of 1950); Representation of the People Act 1951 (Act No. 43 of 1951); Lily Thomas (2013) 7 SCC 653; Public Interest Foundation v. UOI (2018) criminalization of politics guidelines. Target: polity-New/26-elections-rpa.html Section 26.1.",
                        "svg_implementation": "SVG Title: RPA 1950 vs RPA 1951 Statutory Distinction Matrix. Structure: Split 2-column comparative table clearly dividing Pre-Election Roll Architecture (RPA 1950) from Post-Election Conduct and Disqualification Machinery (RPA 1951).",
                        "image_implementation": "Omni Flow 16:9 Plate: An Indian polling booth with a queue of diverse voters showing voter ID cards, polling officers checking electoral roll register, EVM and VVPAT machine on ballot table, zero text.",
                        "current_affairs": "Disqualification and reinstatement of MPs under Section 8(3) of RPA 1951 following conviction and stay of sentence by appellate courts (2023-2024); VVPAT 100 percent cross-verification PIL judgment (April 2024).",
                        "mains_answers": "3-Marker: Lily Thomas Case 2013 (Struck down Section 8(4) RPA 1951, resulting in immediate disqualification of convicted MPs/MLAs sentenced to 2+ years). 5-Marker: Distinguish between the scope and subject matter of RPA 1950 and RPA 1951. 11-Marker: 'Criminalization of politics remains the gravest threat to Indian electoral democracy despite legislative safeguards and judicial activism.' Discuss with reference to Section 8 of RPA 1951 and landmark Supreme Court directives."
                    },
                    {
                        "sub_id": "26.2",
                        "title": "Electoral Reforms, Simultaneous Elections (Kovind Committee) and Electoral Bonds",
                        "cognitive_flow": "1. Landmark electoral reforms: EVMs introduction (1982 pilot, full use 2004), VVPAT introduction (Subramanian Swamy 2013), NOTA option (PUCL 2013), candidate criminal disclosure (ADR 2002) -> 2. Strike down of Electoral Bonds: Supreme Court ADR v. UOI (15 Feb 2024: 5-judge bench unanimous ruling that non-disclosure of political funding violates Art 19(1)(a)) -> 3. Simultaneous Elections ('One Nation, One Election'): High-Level Committee on Simultaneous Elections headed by former President Ram Nath Kovind (Report submitted 14 March 2024) -> 4. Kovind Committee recommendations: Two-stage simultaneous transition (Lok Sabha + Assemblies first, Municipalities/Panchayats within 100 days), Constitutional amendment bills, common electoral roll.",
                        "data_implementation": "High-Level Committee on Simultaneous Elections (HLC) Report (14 March 2024); ADR v. UOI (Electoral Bonds, 2024); Union Cabinet approval of Kovind Committee recommendations (Sept 2024). Target: polity-New/26-elections-rpa.html Section 26.2.",
                        "svg_implementation": "SVG Title: Kovind Committee Simultaneous Elections 2-Stage Roadmap. Structure: Flowchart mapping Stage 1 (Synchronization of Lok Sabha and State Legislative Assemblies) to Stage 2 (Local Body Elections synchronization within 100 days) with Article 83, 172, and 325 amendment gates.",
                        "image_implementation": "Omni Flow 16:9 Plate: High-Level Committee on Simultaneous Elections presenting its multi-volume report to the President of India at Rashtrapati Bhavan, committee members standing formally, zero text.",
                        "current_affairs": "Deep standalone topic: Union Cabinet approval of Kovind Committee report on 'One Nation, One Election' (18 Sept 2024); Supreme Court unanimous verdict striking down Electoral Bonds Scheme (Feb 2024) and SBI disclosure of electoral bond purchase and redemption data.",
                        "mains_answers": "3-Marker: NOTA (None of the Above, introduced pursuant to PUCL v. UOI 2013 to protect secret negative voting right). 5-Marker: What are the key recommendations of the Ram Nath Kovind High-Level Committee on Simultaneous Elections (2024)? 11-Marker: Critically evaluate the proposal for Simultaneous Elections in India, analyzing the constitutional amendments required, federal arguments, and administrative feasibility."
                    }
                ]
            },
            {
                "chapter_id": "27",
                "chapter_file": "27-administration-governance.html",
                "chapter_title": "Public Administration, Good Governance and DPI",
                "subtopics": [
                    {
                        "sub_id": "27.1",
                        "title": "Citizen's Charter, Sevottam Model and Digital Public Infrastructure (DPI)",
                        "cognitive_flow": "1. Good Governance parameters (World Bank 1992: Voice and accountability, political stability, government effectiveness, regulatory quality, rule of law, control of corruption) -> 2. Citizen Charter: 6 Principles (Vision, standards, choice, non-discrimination, grievance redressal, value for money; UK origin 1991, India adoption 1997) -> 3. Sevottam Model: 3 Modules (Citizen Charter delivery, Public Grievance redressal, Service Delivery capability) -> 4. Digital Public Infrastructure (DPI): The India Stack (Identity: Aadhaar, Payments: UPI, Data Sharing: Account Aggregator, DigiLocker, UMANG) -> 5. Madhya Pradesh Public Services Guarantee Act 2010 (MP Lok Sewa Guarantee Adhiniyam: First state in India to guarantee statutory time-bound service delivery with penalties on erring officials).",
                        "data_implementation": "Madhya Pradesh Lok Sewaon ke Pradan ki Guarantee Adhiniyam 2010 (MP Act No. 24 of 2010); 2nd ARC 12th Report 'Citizen Centric Administration'. Target: polity-New/27-administration-governance.html Section 27.1.",
                        "svg_implementation": "SVG Title: The Sevottam Governance Framework and MP Lok Sewa Guarantee Pipeline. Structure: Tripartite pediment showing Sevottam 3 components resting on the statutory foundation of MP Public Services Guarantee Act 2010 with escalation timeline.",
                        "image_implementation": "Omni Flow 16:9 Plate: A modern district Lok Sewa Kendra in Madhya Pradesh with citizens receiving computerized certificates at single-window digital counters under the Public Services Guarantee Act, zero text.",
                        "current_affairs": "Madhya Pradesh Lok Sewa Kendra expansion to over 500 public services; Global recognition of India Digital Public Infrastructure (DPI) at G20 New Delhi Leaders Declaration (2023).",
                        "mains_answers": "3-Marker: MP Public Services Guarantee Act 2010 (Pioneering legislation guaranteeing time-bound delivery of notified public services with penalty for delay). 5-Marker: Describe the three core pillars of the Sevottam Model of public service delivery. 11-Marker: 'Digital Public Infrastructure (DPI) has transformed citizen-centric governance from an aspirational slogan into an enforceable reality.' Discuss with special reference to service delivery reforms in Madhya Pradesh."
                    },
                    {
                        "sub_id": "27.2",
                        "title": "Right to Information (RTI Act 2005) and The DPDP Act 2023 Interface",
                        "cognitive_flow": "1. Constitutional genesis: Derived from Article 19(1)(a) freedom of speech (State of UP v. Raj Narain 1975: Citizens have right to know every public act done by public functionaries) -> 2. RTI Act 2005 architecture: Section 3 (Right to information), Section 4 (Suo motu proactive disclosure), Section 6 (Application process: 30 days normal, 48 hours for life and liberty), Section 7 (Fees and disposal) -> 3. Section 8 Exemption Gateways: National security, cabinet papers, commercial confidence, personal information (Section 8(1)(j)) -> 4. Digital Personal Data Protection Act 2023 (DPDP Act): Amended Section 8(1)(j) to remove public interest override, raising concerns over transparency -> 5. RTI Amendment Act 2019: Centralized control over tenure and salaries of Information Commissioners.",
                        "data_implementation": "Right to Information Act 2005 (Act No. 22 of 2005); RTI (Amendment) Act 2019; Digital Personal Data Protection Act 2023 (Act No. 22 of 2023) Section 44; Central Information Commission rules. Target: polity-New/27-administration-governance.html Section 27.2.",
                        "svg_implementation": "SVG Title: RTI Lawmaking Architecture vs Section 8 Exemption Filter. Structure: Process flow showing RTI request submission to PIO 30-day clock to First Appellate Authority to Information Commission, with Section 8 exemption gateway filter.",
                        "image_implementation": "Omni Flow 16:9 Plate: Citizen presenting an RTI application form to a Public Information Officer at a government secretariat desk, official registers open, zero text.",
                        "current_affairs": "Deep standalone topic: The tension between the Right to Information Act 2005 and the Digital Personal Data Protection Act 2023: Section 44 of DPDP Act amending Section 8(1)(j) of RTI Act to introduce blanket exemptions for personal data, debated extensively in 2023-2024.",
                        "mains_answers": "3-Marker: Section 4(1)(b) RTI Act (Mandatory proactive public disclosure of 17 categories of organizational information). 5-Marker: What changes were introduced to the Right to Information Act by the DPDP Act 2023? 11-Marker: 'The Right to Information Act 2005 empowered the common citizen to hold the state accountable, but legislative amendments and implementation backlogs threaten to dilute its transformative potential.' Critically evaluate."
                    }
                ]
            },
            {
                "chapter_id": "28",
                "chapter_file": "28-prelims-lab.html",
                "chapter_title": "Prelims Exam Laboratory (Methodology and PYQ Trends)",
                "subtopics": [
                    {
                        "sub_id": "28.1",
                        "title": "Prelims Elimination Architecture and MPPSC Past 15-Year Trend Matrix",
                        "cognitive_flow": "1. Examination pattern: 100 objective questions, 200 marks, no negative marking in MPPSC State Services Prelims Paper 1 -> 2. Trend analysis of Polity questions (average 12-16 questions annually) -> 3. High-yield recurrent themes: Constitutional development acts (1919, 1935), Constituent Assembly dates and committees, Fundamental Rights articles and exceptions, Governor powers and articles, Panchayati Raj and MP PESA, MPPSC and SPSC statutory provisions -> 4. Elimination methodologies: Identifying extreme absolute words ('all', 'never', 'only'), identifying chronological anomalies, verifying statutory numerical thresholds -> 5. 50 Most Frequently Tested Articles in MPPSC Prelims.",
                        "data_implementation": "MPPSC Past 15-Year Prelims Papers (2010 to 2024); Official Answer Keys; Syllabus Mapping for MPPSC General Studies Paper 1 Unit 5 (Constitutional System of MP) and Unit 6 (Constitution, Governance and Economy of India). Target: polity-New/28-prelims-lab.html Section 28.1.",
                        "svg_implementation": "SVG Title: MPPSC 15-Year Polity Question Distribution Matrix. Structure: Heatmap chart displaying question distribution across 10 syllabus themes over 2010-2024 exam cycles, highlighting top 3 hotspot units.",
                        "image_implementation": "Omni Flow 16:9 Plate: An MPPSC candidate sitting at examination desk marking OMR answer sheet with black ballpoint pen, question booklet open, clock on wall, zero text.",
                        "current_affairs": "Analysis of MPPSC Prelims 2023 and 2024 exam questions; elimination of disputed questions through revised official answer keys.",
                        "mains_answers": "3-Marker: Article 243K (State Election Commission, superintendence and conduct of all panchayat elections). 5-Marker: Analyze the distribution of Polity questions in MPPSC Prelims over the past five years. 11-Marker: Formulate a comprehensive preparation strategy for scoring 90 percent accuracy in Indian Polity questions in MPPSC State Services Preliminary Examination."
                    }
                ]
            },
            {
                "chapter_id": "29",
                "chapter_file": "29-mains-lab.html",
                "chapter_title": "Mains Answer Writing Laboratory (3, 5 and 11 Markers)",
                "subtopics": [
                    {
                        "sub_id": "29.1",
                        "title": "3-Marker, 5-Marker and 11-Marker Execution Frameworks with Strict Word Limits",
                        "cognitive_flow": "1. MPPSC Paper 2 Part A (Constitution, Governance, Political and Administrative Structure) -> 2. 3-Marker Framework: Direct, precise, fact-heavy, 3 bullet lines / 15-20 words, zero filler sentences (Article/Date, Key Provision, Significance/Case) -> 3. 5-Marker Framework: Structured micro-answer, 50-60 words / 5-6 lines, 1-line introduction, 3-4 structured analytical points, 1-line conclusion or article pin -> 4. 11-Marker Framework: Comprehensive analytical answer, 200 words / 2 pages, standard 3-tier structure: Crisp constitutional introduction with Article/CAD reference (25 words), Core analytical body with subheadings, comparative tables, and mandatory 45-second ballpoint diagram sketch (140 words), Forward-looking constitutional conclusion with Supreme Court precedent (35 words).",
                        "data_implementation": "MPPSC State Services Examination Revised Syllabus and Marking Scheme for Paper 2 Part A; Official sample answer copy dimensions (ruled line spacing). Target: polity-New/29-mains-lab.html Section 29.1.",
                        "svg_implementation": "SVG Title: 3-Marker, 5-Marker and 11-Marker Answer Architecture Layout. Structure: Visual side-by-side template showing exact spatial allocation of ruled lines in official MPPSC answer sheet for 3-marker (3 lines), 5-marker (8 lines), and 11-marker (2 full pages with diagram box).",
                        "image_implementation": "Omni Flow 16:9 Plate: Top-down view of an MPPSC Mains examination answer booklet with neat handwriting in blue and black ink, a clean hand-drawn flowchart diagram centered on the page, zero text.",
                        "current_affairs": "Application of 2024 Supreme Court Constitution Bench rulings (Electoral Bonds, Section 6A Assam, SC Sub-classification, Article 39(b) Property) as concluding value-addition in 11-marker answers.",
                        "mains_answers": "3-Marker: Doctrine of Territorial Nexus (Parliament extra-territorial lawmaking under Article 245(2) valid if substantial nexus exists). 5-Marker: Demonstrate the 5-point answering formula for a 5-marker question on 'Role of the Finance Commission under Article 280'. 11-Marker: Model 11-marker answer on 'The basic structure doctrine has maintained the constitutional balance between parliamentary sovereignty and judicial supremacy.' Complete with hand-drawn diagram sketch and exact 200-word constraint."
                    }
                ]
            }
        ]
    }
]

# Merge all parts
ALL_PARTS = PARTS_DATA + PARTS_5_TO_10

print(f"Total Parts assembled: {len(ALL_PARTS)}")
total_subtopics = sum(len(ch["subtopics"]) for p in ALL_PARTS for ch in p["chapters"])
print(f"Total Sub-Topic Blueprints assembled: {total_subtopics}")

# Save full syllabus structure as JSON
with open('polity/work/polity_master_blueprint_inventory.json', 'w', encoding='utf-8') as f:
    json.dump(ALL_PARTS, f, indent=2)

print("Saved polity/work/polity_master_blueprint_inventory.json successfully.")

