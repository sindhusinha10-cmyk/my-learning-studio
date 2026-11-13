# tools/build_master_blueprint_studio.py
# Generates the Master Blueprint Studio for Indian Polity:
# polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html
# Strictly adheres to Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

import json
import os
import re

PARTS_DATA = [
    {
        "part_id": "PART-1",
        "part_title": "Part 1: Constitutional History and Evolution (1600 to 1947)",
        "chapters": [
            {
                "chapter_id": "01A",
                "chapter_file": "01a-trading-company.html",
                "chapter_title": "The Trading Company (1600 to 1757)",
                "subtopics": [
                    {
                        "sub_id": "01A.1",
                        "title": "The Royal Charter of 1600 and The Surat Mercantile Foothold (1600-1615)",
                        "cognitive_flow": "1. Dutch pepper price hike (3s to 8s per lb) forcing London merchants to organize direct Asian trade -> 2. Elizabeth I Charter (31 Dec 1600: 15-year monopoly, 218 merchants, 68,373 pounds capital) -> 3. Battle of Swally (1612: Thomas Best shatters Portuguese naval myth) -> 4. Jahangir 1613 Imperial Farman establishing Surat permanent factory -> 5. Sir Thomas Roe embassy (1615-1619) securing empire-wide commercial access.",
                        "data_implementation": "Primary sources: Royal Charter 1600; Mughal Imperial Farman 1613; Roe's Journal (1615-1619). Key statutory facts: 24 Court of Committees directors, 68,373 pounds initial capital, Masulipatnam 1611, Surat 1612, Burhanpur subah transit trade. Target location: polity-New/01a-trading-company.html Section 1.1.",
                        "svg_implementation": "SVG Title: 1600 Charter Authority Split and Factory Network Map. Structure: Dual swimlane diagram (London Court of Directors to 6-month oceanic transit to Surat, Madras, Bombay independent presidencies). Coordinates: viewBox='0 0 800 450'. Includes full text description in sr-only visual-twin div.",
                        "image_implementation": "Omni Flow 16:9 Plate: Sir Thomas Roe presenting credentials to Emperor Jahangir at Ajmer court (1616). Prompt: Historical steel engraving of Sir Thomas Roe presenting credentials to Jahangir on elevated marble jharokha, Jacobean velvet ruff attire, Mughal courtiers in embroidered jamas, zero text, vintage fine art engraving style. Includes 4-point student observation guide.",
                        "current_affairs": "Deep standalone topic: Corporate Extraterritorial Sovereignty vs Modern Competition Act 2023 and DPDP Act 2023. Banning private currencies (1717 Farman vs RBI Central Bank Digital Currency e-Rupee 2022-2024).",
                        "mains_answers": "3-Marker: Battle of Swally 1612 (Date, Captain Thomas Best, broke Portuguese naval monopoly). 5-Marker: Significance of Sir Thomas Roe embassy in establishing EIC commercial foothold. 11-Marker: Trace the evolution of the East India Company from a chartered merchant voyage into a territorial corporation with 45-second chronological diagram sketch."
                    },
                    {
                        "sub_id": "01A.2",
                        "title": "The Farrukhsiyar Farman of 1717 and The Dastak Friction (1717-1757)",
                        "cognitive_flow": "1. John Surman embassy to Farrukhsiyar -> 2. The 1717 Farman granting duty-free trade in Bengal for Rs 3,000 annual payment -> 3. The Dastak pass mechanism and rampant abuse by EIC servants for private illicit trade -> 4. Severe revenue drain on Bengal subah treasury -> 5. Escalation under Alivardi Khan and Siraj-ud-Daulah leading directly to Plassey (June 1757).",
                        "data_implementation": "Primary sources: 1717 Imperial Farman text; Bengal Revenue Consultations. Exact numbers: Rs 3,000 annual Bengal duty exemption; Rs 10,000 Surat tribute; 38 villages around Calcutta; Bombay coins recognized across Mughal empire. Target: polity-New/01a-trading-company.html Section 1.2.",
                        "svg_implementation": "SVG Title: The Dastak Abuse Flowchart and Bengal Exchequer Depletion. Structure: Split flow showing legitimate company duty-free trade vs illegal private trade bypassing 4-8 percent customs duty, draining Nawab treasury.",
                        "image_implementation": "Omni Flow 16:9 Plate: Robert Clive meeting Mir Jafar after the Battle of Plassey (June 1757). Prompt: Historical engraving of Robert Clive meeting Mir Jafar under mango groves of Plassey, British redcoats and Nawab cavalry in background, formal diplomatic greeting, period-accurate uniform, zero text.",
                        "current_affairs": "Modern customs transit documentation and tax evasion mechanisms: The digital e-Way Bill system under GST as the contemporary institutional antidote to historical dastak abuse.",
                        "mains_answers": "3-Marker: Dastak (Definition, 1717 Farrukhsiyar origin, commercial misuse). 5-Marker: How did the 1717 Farman sow the seeds of confrontation between the British and the Nawabs of Bengal? 11-Marker: Analyze the economic and political factors that transformed Bengal from a sovereign Mughal province into a Company protectorate between 1717 and 1757."
                    }
                ]
            },
            {
                "chapter_id": "01B",
                "chapter_file": "01b-company-rule.html",
                "chapter_title": "Company Rule and Parliamentary Control (1765 to 1853)",
                "subtopics": [
                    {
                        "sub_id": "01B.1",
                        "title": "The 1765 Treaty of Allahabad, Diwani Settlement and Dual Government",
                        "cognitive_flow": "1. Battle of Buxar 1764 defeat of combined forces -> 2. Treaty of Allahabad (August 1765) signed by Robert Clive -> 3. Dual Government mechanism: Diwani (Revenue and Civil Justice to Company) vs Nizamat (Police and Criminal Justice to Nawab) -> 4. Famine of 1770 killing 10 million (one-third population) -> 5. Complete breakdown of public accountability.",
                        "data_implementation": "Statutory Treaty Text (12 Aug 1765). Financials: Rs 26 lakh annual tribute to Shah Alam II; Rs 53 lakh for Nizamat administration; Clive private fortune. Target: polity-New/01b-company-rule.html Section 1.3.",
                        "svg_implementation": "SVG Title: Clive Dual Government in Bengal (1765-1772). Structure: Two parallel vertical pillars showing Revenue/Diwani flowing to Company Treasury in Calcutta with zero public duty, while Nawab holds public policing responsibility with zero revenue.",
                        "image_implementation": "Omni Flow 16:9 Plate: Shah Alam II granting the Diwani of Bengal, Bihar, and Orissa to Robert Clive (August 1765). Prompt: Historical scene inside ceremonial military tent at Allahabad, Shah Alam on elevated throne handing scroll to Clive, sepoys and courtiers attending, zero text.",
                        "current_affairs": "Governance accountability: Separation of revenue authority from administrative responsibility as the root defect of governance; constitutional doctrine of ministerial responsibility under Article 75.",
                        "mains_answers": "3-Marker: Diwani of Bengal 1765 (Date, treaty, revenue authority). 5-Marker: Describe the structural defects of Clive Dual Government in Bengal. 11-Marker: 'The Dual Government established by Robert Clive in 1765 was a system of power without responsibility.' Critically analyze its impact on Bengal economy and administration."
                    },
                    {
                        "sub_id": "01B.2",
                        "title": "The Regulating Act of 1773 and The Crisis of 1774 to 1781",
                        "cognitive_flow": "1. Company debt crisis (1.4 million pounds loan request) and Lord North committee -> 2. Regulating Act 1773 statutory machinery (Governor-General Warren Hastings, 4-member council, casting vote) -> 3. Supreme Court at Calcutta 1774 (Elijah Impey) -> 4. Council deadlock (Hastings outvoted 3:2 by Francis, Clavering, Monson) -> 5. Supreme Court clash (Nandakumar trial, Cossijurah case) -> 6. Act of Settlement 1781 resolution.",
                        "data_implementation": "Act Citation: 13 Geo. III, c. 63. Salaries: GG 25,000 pounds, Council 10,000 pounds, CJ 8,000 pounds. Quorum: 3 members. Cossijurah writ of capias 1779. Target: polity-New/01b-company-rule.html Section 1.5 and 1.6.",
                        "svg_implementation": "SVG Title: Regulating Act 1773 Dual Deadlock and Resolution. Structure: Left chamber showing Council 3:2 deadlock; Right chamber showing Supreme Court vs Revenue Officer clash; Bottom bar showing Act of Settlement 1781 exemptions.",
                        "image_implementation": "Omni Flow 16:9 Plate: Trial of Raja Nandakumar before Chief Justice Elijah Impey in Calcutta (June 1775). Prompt: Historical courtroom scene in colonial Calcutta, judges in scarlet robes and wigs, Nandakumar in silk attire, British sepoys, zero text.",
                        "current_affairs": "Separation of judicial and executive powers (Article 50). Judicial-executive standoff over judicial appointments and Memorandum of Procedure (MoP 2022-2024).",
                        "mains_answers": "3-Marker: Act of Settlement 1781 (Purpose, exemption of Governor-General). 5-Marker: Distinguish between the Regulating Act of 1773 and Pitt's India Act of 1784. 11-Marker: Critically evaluate the Regulating Act of 1773 as the first legislative step toward parliamentary control, highlighting its operational breakdown and rectification."
                    },
                    {
                        "sub_id": "01B.3",
                        "title": "Pitt's India Act of 1784 to Charter Act of 1853: Progressive Centralization",
                        "cognitive_flow": "1. Pitt's India Act 1784 Dual Control (Court of Directors vs 6-member Board of Control) -> 2. Charter Act 1786 (Cornwallis veto power) -> 3. Charter Act 1813 (End of commercial monopoly except tea and China; 1 lakh rupees education) -> 4. Charter Act 1833 (Governor-General of India Lord William Bentinck; Macaulay Law Member; end of all commercial trade) -> 5. Charter Act 1853 (Separation of legislative/executive functions; open civil service competition Macaulay Committee 1854).",
                        "data_implementation": "Statutory citations: 24 Geo. III, c. 25 (1784); 53 Geo. III, c. 155 (1813); 3 and 4 Will. IV, c. 85 (1833); 16 and 17 Vict., c. 95 (1853). Target: polity-New/01b-company-rule.html Sections 1.7 to 1.10.",
                        "svg_implementation": "SVG Title: Evolution of Dual Control to Legislative Separation (1784-1853). Structure: 4-stage chronological stepper mapping institutional mutation of executive council into miniature parliament.",
                        "image_implementation": "Omni Flow 16:9 Plate: Lord Macaulay seated with Indian Law Commissioners drafting the first penal code manuscript in Calcutta (1837). Prompt: Book-lined colonial library in Calcutta, punkah swinging overhead, Macaulay dictating to scribes, leather volumes stacked on mahogany table, zero text.",
                        "current_affairs": "Open competitive civil service recruitment (Article 315) and contemporary lateral entry policy debates (UPSC 2024).",
                        "mains_answers": "3-Marker: Macaulay Committee 1854 (Civil services open competition). 5-Marker: How did the Charter Act of 1833 centralize legislative authority in India? 11-Marker: Trace the evolution of the Governor-General Council from an advisory executive body in 1773 to a differentiated legislature in 1853."
                    }
                ]
            },
            {
                "chapter_id": "01C",
                "chapter_file": "01c-crown-and-transfer.html",
                "chapter_title": "Crown Rule and Constitutional Devolution (1858 to 1947)",
                "subtopics": [
                    {
                        "sub_id": "01C.1",
                        "title": "The Government of India Act 1858 and The Indian Councils Acts of 1861 and 1892",
                        "cognitive_flow": "1. 1857 Revolt aftermath and abolition of EIC -> 2. Government of India Act 1858 (Crown direct rule, Secretary of State with 15-member council, Viceroy Lord Canning) -> 3. Councils Act 1861 (Portfolio system, non-official Indian members, ordinance power, legislative devolution) -> 4. Councils Act 1892 (Indirect election principle, budget discussion rights).",
                        "data_implementation": "1858 Act: 21 and 22 Vict., c. 106. 1861 Act: 24 and 25 Vict., c. 67. First Indian nominated members 1861: Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao. Target: polity-New/01c-crown-and-transfer.html Part 1.",
                        "svg_implementation": "SVG Title: Imperial Governance Ladder: Whitehall to District Magistrate (1858-1892). Structure: Vertical authority pyramid from British Crown to Secretary of State to Viceroy in Council to Provincial Governors to District Collectors.",
                        "image_implementation": "Omni Flow 16:9 Plate: Lord Canning reading Queen Victoria Proclamation at Allahabad Darbar (1 November 1858). Prompt: Grand ceremonial open-air durbar, royal shamiana, British and Indian nobility gathered, ceremonial troops, zero text.",
                        "current_affairs": "Ordinance-making powers under Article 123 (President) and Article 213 (Governor) derived from Section 30 of Councils Act 1861; D.C. Wadhwa (1987) anti-repromulgation rule.",
                        "mains_answers": "3-Marker: Portfolio System (Introduced by Canning 1859, sanctioned by 1861 Act). 5-Marker: What powers were granted to non-official members under the Indian Councils Act of 1892? 11-Marker: Critically evaluate the transition from corporate commercial rule to direct Crown governance under the Government of India Act 1858 and Councils Act 1861."
                    },
                    {
                        "sub_id": "01C.2",
                        "title": "Morley-Minto Reforms 1909 to Montagu-Chelmsford Reforms 1919 (Dyarchy)",
                        "cognitive_flow": "1. Morley-Minto 1909: Separate electorates for Muslims (Father of Communal Electorate Lord Minto), Satyendra Prasad Sinha first Indian in executive council -> 2. Government of India Act 1919: Provincial Dyarchy (Transferred subjects under ministers vs Reserved under Governor) -> 3. Bicameralism at Centre (Council of State and Legislative Assembly) -> 4. Central Public Service Commission 1926.",
                        "data_implementation": "1909 Act: 9 Edw. VII, c. 4. 1919 Act: 9 and 10 Geo. V, c. 101. Dyarchy subject lists: Reserved (Law and order, land revenue, irrigation); Transferred (Education, health, local self-government). Target: polity-New/01c-crown-and-transfer.html Part 2.",
                        "svg_implementation": "SVG Title: Provincial Dyarchy under Government of India Act 1919. Structure: Split diagram showing Governor at apex with two executive arms: Responsible Ministers (dependent on legislative confidence) vs Irresponsible Executive Councillors.",
                        "image_implementation": "Omni Flow 16:9 Plate: First Indian Legislative Assembly meeting in Old Secretariat Delhi (1921). Prompt: High ceiling legislative chamber, Sir Frederick Whyte presiding in speaker chair, elected Indian members in formal attire, zero text.",
                        "current_affairs": "Communal representation versus secular single electoral rolls under Article 325 of the Constitution. Dyarchy legacy in modern distribution of legislative powers (Seventh Schedule).",
                        "mains_answers": "3-Marker: Dyarchy (Definition, 1919 Act provincial application, dual subject lists). 5-Marker: Describe the structural defects of Provincial Dyarchy under the Government of India Act 1919. 11-Marker: 'The Government of India Act 1919 introduced the seeds of parliamentary democracy while crippling it with dyarchy and communal electorates.' Critically discuss."
                    },
                    {
                        "sub_id": "01C.3",
                        "title": "The Government of India Act 1935 and Indian Independence Act 1947",
                        "cognitive_flow": "1. Simon Commission 1927, Nehru Report 1928, Round Table Conferences 1930-32, Poona Pact 1932 -> 2. Government of India Act 1935: All-India Federation (never materialized), Provincial Autonomy, Dyarchy at Centre, Three Legislative Lists, Federal Court 1937, RBI 1935 -> 3. Mountbatten Plan 3 June 1947 -> 4. Indian Independence Act 1947: Two independent dominions, sovereign Constituent Assemblies.",
                        "data_implementation": "1935 Act: 25 and 26 Geo. V, c. 42 (longest British act: 321 sections, 10 schedules). 1947 Act: 10 and 11 Geo. VI, c. 30. Section 8 of 1947 Act (sovereign constituent power). Target: polity-New/01c-crown-and-transfer.html Part 3.",
                        "svg_implementation": "SVG Title: 1935 Three Legislative Lists vs Seventh Schedule of the Constitution. Structure: 3-column comparative mapping (Federal/Union, Provincial/State, Concurrent) showing exact statutory continuity.",
                        "image_implementation": "Omni Flow 16:9 Plate: Lord Mountbatten presenting the 3 June 1947 partition plan to Jawaharlal Nehru, Muhammad Ali Jinnah, and Sardar Baldev Singh seated around conference table, zero text.",
                        "current_affairs": "Concordance between Government of India Act 1935 and Constitution of India (Articles 246, 254, 352, 356, Federal Court to Supreme Court Art 135).",
                        "mains_answers": "3-Marker: Provincial Autonomy under 1935 Act (Abolished dyarchy in provinces, responsible cabinet government). 5-Marker: Explain how Section 8 of the Indian Independence Act 1947 made the Constituent Assembly fully sovereign. 11-Marker: 'The Constitution of India is structurally the Government of India Act 1935 with the addition of Fundamental Rights and Directive Principles.' Critically examine."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-2",
        "part_title": "Part 2: The Constituent Assembly and Foundational Values",
        "chapters": [
            {
                "chapter_id": "02",
                "chapter_file": "02-making-of-constitution.html",
                "chapter_title": "Making of the Constitution (1946 to 1949)",
                "subtopics": [
                    {
                        "sub_id": "02.1",
                        "title": "Cabinet Mission Plan to Assembly Elections: Representation Mathematics",
                        "cognitive_flow": "1. Demand history (M.N. Roy 1934, INC 1935, Cripps 1942) -> 2. Cabinet Mission Plan 16 May 1946 (389 seats, 1 seat per 1 million population, 3 communities: General, Muslim, Sikh) -> 3. Indirect election by provincial MLAs via PR-STV -> 4. Election results (Congress 208, League 73) -> 5. Partition rupture reducing seats to 299 (229 Provinces, 70 States).",
                        "data_implementation": "Cabinet Mission Members: Pethick-Lawrence, Cripps, Alexander. Exact counts: 389 total -> 296 British India, 93 States. Post-partition: 299 total -> 229 Provinces (UP 55, Madras 49, CP and Berar 17), 70 States. Target: polity-New/02-making-of-constitution.html Section 2.1.",
                        "svg_implementation": "SVG Title: Constituent Assembly 389 to 299 Seat Mutation Tree. Structure: Visual decomposition tree tracing Cabinet Mission quota to Partition split to Final state-by-state allocation.",
                        "image_implementation": "Omni Flow 16:9 Plate: Dr. Sachchidananda Sinha presiding over the inaugural sitting of the Constituent Assembly on 9 December 1946 in Constitution Hall, 211 members seated, zero text.",
                        "current_affairs": "Proportional Representation by Single Transferable Vote (PR-STV) in modern Rajya Sabha and Presidential elections (Articles 55 and 80).",
                        "mains_answers": "3-Marker: Cabinet Mission Seat Formula (1 seat per 1 million, 3 communities). 5-Marker: How did partition alter the composition and territorial representation of the Constituent Assembly? 11-Marker: Critically evaluate the representative character and election method of the Constituent Assembly of India."
                    },
                    {
                        "sub_id": "02.2",
                        "title": "The Drafting Process, Committees and Enactment (1947-1949)",
                        "cognitive_flow": "1. Objectives Resolution 13 Dec 1946 (Jawaharlal Nehru) -> 2. Dual role of Assembly post-independence (Constituent Body under Rajendra Prasad vs Dominion Parliament under G.V. Mavalankar) -> 3. Drafting Committee 29 August 1947 (7 members, Dr. B.R. Ambedkar Chairman) -> 4. Three Readings (7,653 amendments tabled, 2,473 debated) -> 5. Final adoption on 26 November 1949 (Constitution Day, 284 members signed on 24 Jan 1950).",
                        "data_implementation": "Drafting Committee 7 members: Ambedkar (Chairman), Ayyangar, Iyer, Munshi, Saadullah, Madhava Rau (replaced Mitter), T.T. Krishnamachari (replaced Khaitan). Time taken: 2 yrs, 11 months, 18 days. Total expenditure: Rs 64 lakh. Target: polity-New/02-making-of-constitution.html Section 2.2.",
                        "svg_implementation": "SVG Title: Drafting Committee Sieve and Three Readings Timeline. Structure: Flowchart tracing B.N. Rau preliminary draft to Drafting Committee 214-day revision to First, Second, Third Readings on Assembly floor.",
                        "image_implementation": "Omni Flow 16:9 Plate: Dr. B.R. Ambedkar presenting the final signed copy of the Constitution of India to Dr. Rajendra Prasad on 26 November 1949, period attire, Central Hall dome, zero text.",
                        "current_affairs": "Constitution Day (Samvidhan Divas) institutionalization since 2015. Supreme Court citation of CAD debates in landmark constitution benches (Article 370 case 2023, Electoral Bonds case 2024).",
                        "mains_answers": "3-Marker: Drafting Committee (Appointed 29 August 1947, 7 members, Dr. Ambedkar Chairman). 5-Marker: Describe the dual functioning of the Constituent Assembly between August 1947 and January 1950. 11-Marker: 'The Indian Constitution was crafted through consensus, accommodation, and forensic scrutiny rather than majoritarian steamrolling.' Discuss with reference to the three readings of the draft."
                    }
                ]
            },
            {
                "chapter_id": "03A",
                "chapter_file": "03a-the-assembly.html",
                "chapter_title": "The Assembly Architecture and Debates",
                "subtopics": [
                    {
                        "sub_id": "03A.1",
                        "title": "Key Personalities, Philosophical Anchors and Major Committees",
                        "cognitive_flow": "1. The Oligarchy in the Assembly (Austin thesis: Nehru, Patel, Prasad, Azad) -> 2. Division of Labor across 8 Major Committees -> 3. Ambedkar constitutional synthesism vs Patel administrative realism -> 4. Fundamental Rights Sub-Committee (J.B. Kripalani) and Advisory Committee (Vallabhbhai Patel) -> 5. Consensus decision-making protocol.",
                        "data_implementation": "8 Major Committees: Union Powers (Nehru), Union Constitution (Nehru), Provincial Constitution (Patel), Drafting (Ambedkar), Advisory on FR/Minorities (Patel), Rules of Procedure (Prasad), States Committee (Nehru), Steering Committee (Prasad). Target: polity-New/03a-the-assembly.html Section 3A.1.",
                        "svg_implementation": "SVG Title: Major vs Minor Committees Radial Authority Graph. Structure: Concentric hub-and-spoke showing Steering/Drafting core surrounded by 8 Major thematic committees and 13 minor procedural committees.",
                        "image_implementation": "Omni Flow 16:9 Plate: Sardar Patel, Jawaharlal Nehru, and Dr. Rajendra Prasad in discussion around committee draft tables in Constitution Hall, manuscripts spread out, zero text.",
                        "current_affairs": "Role of specialized parliamentary committees in modern lawmaking (Departmentally Related Standing Committees vs non-referral of key bills 2020-2024).",
                        "mains_answers": "3-Marker: Advisory Committee on Fundamental Rights (Chaired by Sardar Patel, parent of FR and Minorities sub-committees). 5-Marker: Evaluate Granville Austin assessment of the 'Oligarchy' in the Constituent Assembly. 11-Marker: Examine the committee system of the Constituent Assembly and demonstrate how it enabled consensus on contentious constitutional provisions."
                    },
                    {
                        "sub_id": "03A.2",
                        "title": "Debates on National Language, Secularism and Uniform Civil Code",
                        "cognitive_flow": "1. The Language Conundrum: Hindi in Devanagari vs Hindustani vs English -> 2. The Munshi-Ayyangar Formula (Hindi official language, English continuation for 15 years, international numerals) -> 3. Secularism debate (K.T. Shah amendment to include 'Secular' rejected by Ambedkar as redundant) -> 4. Article 44 Uniform Civil Code debate (Munshi and Ambedkar defense vs Muslim members concerns).",
                        "data_implementation": "CAD Vol. IX (Language debates Sept 1949). CAD Vol. VII (Articles on Secularism and UCC Nov-Dec 1948). Verbatim quotes of K.M. Munshi and Dr. Ambedkar on personal law vs public order. Target: polity-New/03a-the-assembly.html Section 3A.2.",
                        "svg_implementation": "SVG Title: The Munshi-Ayyangar Language Compromise Matrix. Structure: Decision tree showing split between Official Language of Union, State official languages, and 15-year English transition bridge.",
                        "image_implementation": "Omni Flow 16:9 Plate: K.M. Munshi addressing the Constituent Assembly from the rostrum during the language debate, assembly members listening intently, zero text.",
                        "current_affairs": "Uttarakhand Uniform Civil Code (UCC) Act 2024 as first post-independence state UCC; Law Commission 22nd Report consultations on UCC (2023-2024).",
                        "mains_answers": "3-Marker: Munshi-Ayyangar Formula (Language compromise, Hindi official, English 15-year bridge). 5-Marker: Why did Dr. Ambedkar oppose including the word 'Secular' in the draft Constitution in 1948? 11-Marker: Critically analyze the Constituent Assembly debates on Article 44 (Uniform Civil Code) and assess its contemporary constitutional trajectory."
                    }
                ]
            },
            {
                "chapter_id": "03B",
                "chapter_file": "03b-the-charges.html",
                "chapter_title": "Charges, Criticisms and Forensic Defense",
                "subtopics": [
                    {
                        "sub_id": "03B.1",
                        "title": "Churchill Charges and The Forensic Assembly Defense",
                        "cognitive_flow": "1. Winston Churchill critique ('A body of Hindus', unrepresentative of minorities) -> 2. Lord Simon critique ('A body of caste Hindus') -> 3. Lawyer-Politician dominance charge (Sir Ivor Jennings: 'A lawyer paradise') -> 4. Carbon copy charge (borrowed 1935 Act without original genius) -> 5. Forensic rebuttal by Ambedkar, Austin, and Santhanam.",
                        "data_implementation": "Primary sources: House of Commons debates 1946-1947; Dr. Ambedkar reply on 25 Nov 1949. Seat stats: Minority representation in Assembly (Sikhs 4, Muslims post-partition 31, Scheduled Castes 33, Christians 7, Parsis 3, Anglo-Indians 3). Target: polity-New/03b-the-charges.html Section 3B.1.",
                        "svg_implementation": "SVG Title: Two-Column Critique vs Forensic Rebuttal Matrix. Structure: High-contrast comparison table mapping 5 imperial charges against constitutional and factual rebuttals.",
                        "image_implementation": "Omni Flow 16:9 Plate: Vintage 1946 editorial caricature depicting British parliamentary critics gazing through binoculars at Indian Constituent Assembly, zero text, political engraving style.",
                        "current_affairs": "Substantive representation versus formal representation: Supreme Court rulings on descriptive vs substantive representation of marginalized groups (Jarnail Singh 2018, 2022).",
                        "mains_answers": "3-Marker: 'Lawyer's Paradise' charge (Sir Ivor Jennings critique on legalistic complexity). 5-Marker: How did Dr. Ambedkar refute the charge that the Indian Constitution was merely a carbon copy of the 1935 Act? 11-Marker: Critically evaluate the major criticisms leveled against the Constituent Assembly and examine how far they hold historical and legal validity."
                    }
                ]
            },
            {
                "chapter_id": "03C",
                "chapter_file": "03c-the-legacy.html",
                "chapter_title": "The Constitutional Legacy and Living Document",
                "subtopics": [
                    {
                        "sub_id": "03C.1",
                        "title": "The Living Constitution and Transformative Constitutionalism",
                        "cognitive_flow": "1. Meaning of Transformative Constitutionalism (Karl Klare origin, Indian judicial adoption) -> 2. Shifting society from colonial hierarchy to egalitarian democracy -> 3. Flexibility vs Rigidity balance in Article 368 -> 4. Expanding horizons of Article 21 and Part III -> 5. The Indian Constitution as a living social document.",
                        "data_implementation": "Navtej Singh Johar (2018) 1 SCC 791; Joseph Shine (2019) 3 SCC 39; Justice K.S. Puttaswamy (2017) 10 SCC 1. Target: polity-New/03c-the-legacy.html Section 3C.1.",
                        "svg_implementation": "SVG Title: Transformative Constitutionalism Vector Ladder. Structure: Evolutionary staircase showing shift from text-bound colonial jurisprudence (A.K. Gopalan 1950) to transformative constitutionalism (Puttaswamy 2017 to 2024).",
                        "image_implementation": "Omni Flow 16:9 Plate: The Constitution of India illuminated manuscript resting on ceremonial velvet pedestal, rays of light radiating across diverse Indian citizens, zero text.",
                        "current_affairs": "Supreme Court 2024 constitutional jurisprudence applying transformative constitutionalism to marriage equality, gender rights, and climate justice (MK Ranjitsinhji 2024 right against climate change).",
                        "mains_answers": "3-Marker: Transformative Constitutionalism (Definition, constitutional tool to dismantle historical hierarchies). 5-Marker: Explain how the Indian Constitution functions as a 'Living Document'. 11-Marker: 'The Indian Constitution is not a static legal charter but a transformative social document.' Elucidate with reference to landmark judicial pronouncements."
                    }
                ]
            },
            {
                "chapter_id": "05",
                "chapter_file": "05-preamble.html",
                "chapter_title": "The Preamble",
                "subtopics": [
                    {
                        "sub_id": "05.1",
                        "title": "Textual Architecture, Sovereign Values and 42nd Amendment",
                        "cognitive_flow": "1. Origin in Objectives Resolution (13 Dec 1946) -> 2. Textual dissection: Source (We the People) to Nature (Sovereign, Socialist, Secular, Democratic, Republic) to Objectives (Justice, Liberty, Equality, Fraternity) to Date (26 Nov 1949) -> 3. 42nd Amendment Act 1976 additions (Socialist, Secular, Integrity) -> 4. Indian positive secularism vs Western secularism -> 5. Democratic socialism vs Marxist socialism.",
                        "data_implementation": "Full textual verbatim. 42nd CAA 1976 Section 2. Primary sources: CAD Vol. X (Preamble debates October 1949). Target: polity-New/05-preamble.html Section 5.1.",
                        "svg_implementation": "SVG Title: Preamble Four-Pillar Architecture and 1976 Amendments. Structure: Visual pediment showing Source, Nature, Objectives, Adoption Date with distinct color highlights on 42nd CAA additions.",
                        "image_implementation": "Omni Flow 16:9 Plate: Calligrapher Prem Behari Narain Raizada writing the Constitution in flowing italic style with illuminated borders by Beohar Rammanohar Sinha, artist studio, zero text.",
                        "current_affairs": "Supreme Court 2024 rulings rejecting petitions to delete 'Secular' and 'Socialist' from Preamble, holding both concepts were intrinsic basic features even before 1976.",
                        "mains_answers": "3-Marker: Positive Secularism (Definition, equal respect for all religions, Art 25-28). 5-Marker: Explain the four core components of the Preamble of the Indian Constitution. 11-Marker: Discuss the philosophical foundations of the Indian Constitution as reflected in the Preamble, and examine its amenability under Article 368."
                    },
                    {
                        "sub_id": "05.2",
                        "title": "The Legal Status of the Preamble: Berubari to Kesavananda and Beyond",
                        "cognitive_flow": "1. Berubari Union 1960 (Key to open minds of makers, but NOT part of Constitution and not enforceable) -> 2. Kesavananda Bharati 1973 (Overruled Berubari, held Preamble IS part of Constitution, subject to basic structure) -> 3. LIC of India 1995 (Reaffirmed integral part) -> 4. Legal limitations: Neither a source of power nor a limitation; non-justiciable in court.",
                        "data_implementation": "Case citations: In re Berubari Union (1960) 3 SCR 250; Kesavananda Bharati (1973) 4 SCC 225; LIC of India (1995) 5 SCC 482. Target: polity-New/05-preamble.html Section 5.2.",
                        "svg_implementation": "SVG Title: Judicial Evolution of the Preamble (1960-1995). Structure: Chronological judicial decision scale showing shift from excluded preface to unalterable basic structure cornerstone.",
                        "image_implementation": "Omni Flow 16:9 Plate: Thirteen judges of the Supreme Court of India in Kesavananda Bharati hearing senior advocates in 1973, piles of law reports, intense judicial debate, zero text.",
                        "current_affairs": "Basic structure doctrine invocations in contemporary high-stakes legislation (NJAC review, Election Commissioner appointment challenges 2023-2024).",
                        "mains_answers": "3-Marker: In re Berubari Union 1960 (Ruled Preamble is not part of Constitution). 5-Marker: How did the Kesavananda Bharati judgment redefine the legal status of the Preamble? 11-Marker: Trace the judicial evolution regarding the constitutional status of the Preamble from 1960 to 1995, evaluating its role in constitutional interpretation."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-3",
        "part_title": "Part 3: Citizenship and Territorial Reorganization",
        "chapters": [
            {
                "chapter_id": "06",
                "chapter_file": "06-citizenship.html",
                "chapter_title": "Citizenship (Articles 5 to 11)",
                "subtopics": [
                    {
                        "sub_id": "06.1",
                        "title": "Constitutional Provisions at Commencement (Articles 5 to 11)",
                        "cognitive_flow": "1. Partition crisis and refugee influx -> 2. Domicile citizenship (Article 5) -> 3. Migrants from Pakistan (Article 6: 19 July 1948 permit rule) -> 4. Migrants to Pakistan returning to India (Article 7) -> 5. Persons of Indian origin residing abroad (Article 8) -> 6. Single citizenship principle and termination (Article 9, 10) -> 7. Parliamentary plenary power (Article 11).",
                        "data_implementation": "Constitution of India Articles 5-11. Permit system ordinance 1948. CAD Vol. IX (Citizenship debates August 1949). Target: polity-New/06-citizenship.html Section 6.1.",
                        "svg_implementation": "SVG Title: Constitutional Citizenship Matrix at 26 January 1950. Structure: Decision tree categorizing entitlement paths under Articles 5, 6, 7, and 8 with timeline cutoff dates.",
                        "image_implementation": "Omni Flow 16:9 Plate: 1948 refugee registration camp at Kurukshetra, displaced families presenting documents to Indian civil registration officers, zero text.",
                        "current_affairs": "Single Citizenship principle vs Overseas Citizenship of India (OCI) rights and recent MHA notification updates (2021-2024).",
                        "mains_answers": "3-Marker: Article 11 (Parliament plenary power to regulate citizenship by law). 5-Marker: Distinguish between citizenship rights under Article 6 and Article 7 of the Indian Constitution. 11-Marker: Critically examine the constitutional scheme of citizenship under Articles 5 to 11 and explain why the framers left detailed rules to Parliament."
                    },
                    {
                        "sub_id": "06.2",
                        "title": "Citizenship Act 1955, CAA 2019 and The 2024 Rules Implementation",
                        "cognitive_flow": "1. 5 Modes of Acquisition (Birth, Descent, Registration, Naturalization, Incorporation) -> 2. 3 Modes of Loss (Renunciation, Termination, Deprivation) -> 3. Citizenship Amendment Act 2019 (Section 2(1)(b) proviso for 6 non-Muslim persecuted minorities from Pak, Bang, Afg entering before 31 Dec 2014) -> 4. Citizenship Amendment Rules notified 11 March 2024 -> 5. Supreme Court Section 6A Assam Accord judgment (October 2024).",
                        "data_implementation": "Citizenship Act 1955 (Act No. 57 of 1955); CAA 2019 (Act No. 47 of 2019); Citizenship Amendment Rules 2024 Gazette Notification (11 March 2024); Supreme Court 5-judge Constitution Bench ruling upholding Section 6A of Citizenship Act (17 Oct 2024). Target: polity-New/06-citizenship.html Section 6.2.",
                        "svg_implementation": "SVG Title: 5 Acquisition Modes and CAA 2019/2024 Statutory Flow. Structure: Comprehensive flow diagram mapping normal naturalization path (11+1 years) vs CAA fast-track path (5+1 years, 31 Dec 2014 cutoff) and Sixth Schedule / ILP exemptions.",
                        "image_implementation": "Omni Flow 16:9 Plate: Modern digital citizenship processing desk in Delhi with biometric scanners and Indian gazette registers, official seal of India, zero text.",
                        "current_affairs": "Detailed standalone analysis: Supreme Court 4:1 landmark verdict on Section 6A Assam Accord (17 Oct 2024) upholding 25 March 1971 cutoff date for Assam citizenship; notification of CAA Rules on 11 March 2024 and online portal portal.citizenship.gov.in.",
                        "mains_answers": "3-Marker: Section 6A Citizenship Act (Special provision for Assam, 1966 and 1971 cutoff dates). 5-Marker: What are the exemptions provided under the Citizenship Amendment Act 2019 for tribal and border areas? 11-Marker: 'The Citizenship Amendment Act 2019 and the Supreme Court 2024 judgment on Section 6A reflect the delicate constitutional balance between humanitarian sanctuary and demographic protection.' Critically evaluate."
                    }
                ]
            },
            {
                "chapter_id": "07",
                "chapter_file": "07-union-and-territories.html",
                "chapter_title": "Union and its Territory (Articles 1 to 4)",
                "subtopics": [
                    {
                        "sub_id": "07.1",
                        "title": "Territorial Organization, Cession and Article 3 Safeguards",
                        "cognitive_flow": "1. 'India, that is Bharat, shall be a Union of States' (Article 1: indestructible Union of destructible States) -> 2. Admission or establishment of new States (Article 2) -> 3. Formation of new States, alteration of boundaries/names (Article 3: Presidential recommendation, State legislature referral) -> 4. Article 4 (Laws made under Art 2 and 3 not deemed constitutional amendments under Art 368) -> 5. Berubari Union 1960 (Cession of territory requires Art 368 amendment) -> 6. 100th CAA 2015 (India-Bangladesh Land Boundary Agreement).",
                        "data_implementation": "Articles 1-4. In re Berubari Union (1960) 3 SCR 250; Ram Kishore Sen (1966); 100th CAA 2015. Target: polity-New/07-union-and-territories.html Section 7.1.",
                        "svg_implementation": "SVG Title: Article 3 Lawmaking Stepper and Article 368 Cession Exception. Structure: Process flow showing Cabinet proposal to Presidential reference to State Assembly (non-binding views) to Simple Majority in Parliament vs Berubari 368 requirement for cession.",
                        "image_implementation": "Omni Flow 16:9 Plate: Prime Minister Jawaharlal Nehru addressing Parliament during the debate on the States Reorganisation Bill (1956), maps of reorganized states unrolled on tables, zero text.",
                        "current_affairs": "Demand for new states (Ladakh Sixth Schedule/Statehood movement 2024; creation of Telangana 2014 precedent).",
                        "mains_answers": "3-Marker: Indestructible Union of Destructible States (Meaning, constitutional basis in Articles 1 and 3). 5-Marker: Describe the procedural prerequisites for introducing an Article 3 bill in Parliament. 11-Marker: 'Parliament power to alter state boundaries under Article 3 is extensive but subject to distinct constitutional conventions.' Analyze in light of judicial interpretations and the 100th Constitutional Amendment."
                    },
                    {
                        "sub_id": "07.2",
                        "title": "State Reorganization: 1956 to J&K Reorganization and 2023 SC Verdict",
                        "cognitive_flow": "1. Integration of Princely States (Sardar Patel and V.P. Menon, 552 states, 3 exceptions: Junagadh, Hyderabad, Kashmir) -> 2. Linguistic state committees (SK Dhar 1948, JVP 1948, Potti Sreeramulu fast and Andhra 1953) -> 3. Fazal Ali Commission 1953 and States Reorganisation Act 1956 (14 states, 6 UTs) -> 4. Evolution of Madhya Pradesh (1 Nov 1956 merging Madhya Bharat, Vindhya Pradesh, Bhopal, Mahakoshal; 1 Nov 2000 Chhattisgarh split) -> 5. Jammu and Kashmir Reorganisation Act 2019 -> 6. Supreme Court Constitution Bench verdict (11 Dec 2023) upholding Abrogation of Article 370 and directing restoration of statehood.",
                        "data_implementation": "States Reorganisation Act 1956; Madhya Pradesh Reorganisation Act 2000 (Act No. 28 of 2000); Jammu and Kashmir Reorganisation Act 2019 (Act No. 34 of 2019); Supreme Court In re Article 370 of the Constitution (2023) verdict. Target: polity-New/07-union-and-territories.html Section 7.2.",
                        "svg_implementation": "SVG Title: Linguistic Reorganization to J&K 2019/2023 Evolution Tree. Structure: Visual timeline tree mapping 1950 4-fold classification to 1956 Fazal Ali model to 2000 MP/CG bifurcation to 2019 J&K bifurcation.",
                        "image_implementation": "Omni Flow 16:9 Plate: Sardar Vallabhbhai Patel examining the accession documents of princely states alongside V.P. Menon in New Delhi (1947), map of unified India on wall, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court 5-judge Constitution Bench ruling on Article 370 (11 Dec 2023): validity of CO 272 and CO 273, internal sovereignty of J&K extinguished upon accession, Election Commission ordered to conduct assembly elections by 30 Sept 2024 (successfully held October 2024).",
                        "mains_answers": "3-Marker: Fazal Ali Commission (Appointed 1953, members Fazal Ali, Panikkar, Kunzru, rejected one language one state). 5-Marker: Trace the creation of modern Madhya Pradesh on 1 November 1956. 11-Marker: Critically examine the constitutional and federal implications of the Supreme Court 2023 judgment on the abrogation of Article 370 and the reorganization of Jammu and Kashmir."
                    }
                ]
            }
        ]
    },
    {
        "part_id": "PART-4",
        "part_title": "Part 4: Fundamental Rights, Directive Principles and Basic Structure",
        "chapters": [
            {
                "chapter_id": "08A",
                "chapter_file": "08a-architecture-of-rights.html",
                "chapter_title": "Architecture of Rights (Articles 12 and 13)",
                "subtopics": [
                    {
                        "sub_id": "08A.1",
                        "title": "Definition of State under Article 12 and Judicial Expansion",
                        "cognitive_flow": "1. Purpose of Article 12: Identifying against whom Fundamental Rights are enforceable -> 2. The four statutory categories: Government and Parliament of India, Government and Legislature of States, Local Authorities, Other Authorities -> 3. The doctrine of Ejusdem Generis and its rejection -> 4. The Agency or Instrumentality test (Ramana Dayaram Shetty 1979, Ajay Hasia 1981) -> 5. Private bodies performing public functions (Zee Telefilms 2005, Kaushal Kishor 2023).",
                        "data_implementation": "Constitution Article 12. Key precedents: Rajasthan Electricity Board (1967); Sukhdev Singh (1975); R.D. Shetty (1979); Ajay Hasia (1981) 6-point test; Pradeep Kumar Biswas (2002); Kaushal Kishor (2023) expanding Art 19/21 against private entities. Target: polity-New/08a-architecture-of-rights.html Section 8A.1.",
                        "svg_implementation": "SVG Title: Article 12 Instrumentality Radial Test. Structure: 6-factor radial wheel based on Ajay Hasia (entire share capital, financial assistance, monopoly status, deep state control, public importance functions, department transfer).",
                        "image_implementation": "Omni Flow 16:9 Plate: Supreme Court of India courtroom with five judges listening to constitutional arguments regarding state instrumentality, law books open, zero text.",
                        "current_affairs": "Application of Article 12 to Tech Giants, AI platforms, and private utility providers: Kaushal Kishor (2023) ruling holding Fundamental Rights under Articles 19 and 21 enforceable horizontally against non-state actors.",
                        "mains_answers": "3-Marker: Ajay Hasia 6-Point Test (Formula to determine whether a body is an instrumentality of State under Art 12). 5-Marker: Is the judiciary included within the definition of 'State' under Article 12? Explain. 11-Marker: Trace the judicial expansion of the term 'Other Authorities' under Article 12 from restrictive ejusdem generis to comprehensive state instrumentality, and evaluate its horizontal application."
                    },
                    {
                        "sub_id": "08A.2",
                        "title": "Judicial Review, Doctrine of Eclipse and Severability under Article 13",
                        "cognitive_flow": "1. Article 13 as the bulwark of Fundamental Rights -> 2. Article 13(1) Pre-constitutional laws: Doctrine of Eclipse (Bhikaji Narain Dhakras 1955) -> 3. Doctrine of Severability (Article 13(1) and 13(2): A.K. Gopalan 1950, R.M.D. Chamarbaugwalla 1957) -> 4. Meaning of 'Law' under Article 13(3): ordinances, orders, bye-laws, customs -> 5. Article 13(4) vs Article 368 clash: Shankari Prasad, Sajjan Singh, Golaknath, 24th CAA, Kesavananda Bharati.",
                        "data_implementation": "Constitution Article 13. Case citations: Bhikaji Narain (1955) 2 SCR 589; State of Gujarat v. Ambica Mills (1974); Golaknath (1967) 2 SCR 762; Kesavananda (1973). Target: polity-New/08a-architecture-of-rights.html Section 8A.2.",
                        "svg_implementation": "SVG Title: The Article 13 Sieve and Doctrinal Toolset. Structure: Visual filter showing unconstitutional pre-constitutional law eclipsed by FR shadow, and post-constitutional void law severed into valid and invalid segments.",
                        "image_implementation": "Omni Flow 16:9 Plate: An antique judicial scales of justice balancing a parchment scroll of statutory law against the Fundamental Rights chapter of the Constitution, zero text.",
                        "current_affairs": "Judicial striking down of statutory provisions under Article 13: Supreme Court 2024 judgment striking down Electoral Bonds Scheme as violative of Article 19(1)(a).",
                        "mains_answers": "3-Marker: Doctrine of Eclipse (Pre-constitutional law overshadowed by FR, dormant but not dead). 5-Marker: Explain the Doctrine of Severability with reference to Article 13(2). 11-Marker: 'Article 13 is the protective umbrella and the engine of judicial review in the Indian Constitution.' Analyze its operational doctrines and its historic clash with Article 368."
                    }
                ]
            },
            {
                "chapter_id": "08B",
                "chapter_file": "08b-equality-and-freedom.html",
                "chapter_title": "Equality and Freedom (Articles 14 to 22)",
                "subtopics": [
                    {
                        "sub_id": "08B.1",
                        "title": "Right to Equality (Articles 14 to 18) and Affirmative Action",
                        "cognitive_flow": "1. Article 14: Equality before Law (British negative concept) vs Equal Protection of the Laws (American positive concept) -> 2. Traditional reasonable classification test (Intelligible Differentia and Rational Nexus: Anwar Ali Sarkar 1952) -> 3. New doctrine of equality against arbitrariness (E.P. Royappa 1974, Maneka Gandhi 1978) -> 4. Article 15: Non-discrimination and affirmative action (15(4) First CAA 1951, 15(5) 93rd CAA 2005, 15(6) 103rd CAA 2019 EWS) -> 5. Article 16: Public employment, Mandal Case 1992 (Indra Sawhney 50 percent cap, creamy layer) -> 6. Abolition of Untouchability (Article 17, Protection of Civil Rights Act 1955, SC/ST Prevention of Atrocities Act 1989) -> 7. Abolition of Titles (Article 18, Balaji Raghavan 1996).",
                        "data_implementation": "Articles 14-18. Indra Sawhney (1992) Supp (3) SCC 217; Janhit Abhiyan v. UOI (2022) upholding 103rd CAA EWS; State of Punjab v. Davinder Singh (7-judge bench, 1 Aug 2024) permitting sub-classification within Scheduled Castes and creamy layer application. Target: polity-New/08b-equality-and-freedom.html Section 8B.1.",
                        "svg_implementation": "SVG Title: The Equality Pediment and Affirmative Action Balance. Structure: Twin pillar showing Reasonable Classification (Differentia + Nexus) alongside Non-Arbitrariness (Rule of Law), supporting Article 15 and 16 affirmative action tiers.",
                        "image_implementation": "Omni Flow 16:9 Plate: Dr. B.R. Ambedkar addressing a massive assembly on social equality and constitutional safeguards in 1949, diverse citizens in audience, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court 7-judge Constitution Bench landmark verdict in State of Punjab v. Davinder Singh (1 Aug 2024) upholding states power to create sub-quotas within SC/ST categories and endorsing creamy layer exclusion for SC/ST reservations.",
                        "mains_answers": "3-Marker: Intelligible Differentia (Classification based on real, distinct characteristic). 5-Marker: What did the Supreme Court rule in Davinder Singh (2024) regarding SC sub-classification? 11-Marker: 'The concept of equality under Article 14 has evolved from a formalistic reasonable classification doctrine into an activist guarantee against state arbitrariness.' Critically examine with reference to affirmative action under Articles 15 and 16."
                    },
                    {
                        "sub_id": "08B.2",
                        "title": "Six Fundamental Freedoms (Article 19) and Reasonable Restrictions",
                        "cognitive_flow": "1. Six democratic freedoms: 19(1)(a) Speech and expression, (b) Peaceful assembly, (c) Associations and unions, (d) Free movement, (e) Residence, (g) Profession/Trade -> 2. The architecture of reasonable restrictions (19(2) to 19(6)) -> 3. Freedom of Press and Right to Information (Romesh Thappar 1950, Indian Express 1985, ADR 2002) -> 4. Strike down of Section 66A IT Act (Shreya Singhal 2015) -> 5. Internet access as fundamental freedom (Anuradha Bhasin 2020) -> 6. Strike down of Electoral Bonds (ADR 2024: Right to know of voters under 19(1)(a)).",
                        "data_implementation": "Article 19. Case citations: Romesh Thappar (1950); Shreya Singhal (2015) 5 SCC 1; Anuradha Bhasin (2020) 3 SCC 637; Association for Democratic Reforms v. UOI (Electoral Bonds, 15 Feb 2024) 5-judge bench. Target: polity-New/08b-equality-and-freedom.html Section 8B.2.",
                        "svg_implementation": "SVG Title: Article 19 Six Freedoms vs Statutory Restriction Gateways. Structure: Hexagonal matrix mapping each of the 6 freedoms to its specific constitutional grounds of restriction (sovereignty, public order, morality, contempt, defamation).",
                        "image_implementation": "Omni Flow 16:9 Plate: A public town hall in colonial India with an Indian orator speaking freely to citizens, parchment copies of free press newspapers being distributed, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court unanimous 5-judge Constitution Bench judgment in ADR v. Union of India (15 Feb 2024) striking down the Electoral Bond Scheme as unconstitutional for violating the voter Right to Information under Article 19(1)(a).",
                        "mains_answers": "3-Marker: Anuradha Bhasin (2020) (Declared freedom of speech and trade via internet protected under Art 19(1)(a) and 19(1)(g)). 5-Marker: Describe the grounds of reasonable restriction on freedom of speech under Article 19(2). 11-Marker: Analyze the constitutional jurisprudence of freedom of speech and expression in India, focusing on how judicial interpretation has incorporated freedom of press, commercial speech, and the right to information."
                    },
                    {
                        "sub_id": "08B.3",
                        "title": "Protection of Life, Liberty and Due Process (Articles 20, 21, 22)",
                        "cognitive_flow": "1. Article 20 protection against conviction: Ex-post facto law (20(1)), Double jeopardy (20(2)), Self-incrimination (20(3), Selvi 2010 narco-analysis) -> 2. Article 21 textual origin: 'Procedure established by law' vs CAD debate on 'Due process of law' -> 3. A.K. Gopalan 1950 literalist stance overruled in Maneka Gandhi 1978 (Procedure must be just, fair, and reasonable) -> 4. Golden Triangle synthesis (Articles 14, 19, 21 mutual inter-relationship) -> 5. Expansive rights under Article 21 (Puttaswamy 2017 privacy, Right to clean environment M.C. Mehta, Right against climate change MK Ranjitsinhji 2024) -> 6. Article 21A Right to Education (86th CAA 2002) -> 7. Article 22: Punitive vs Preventive detention safeguards (D.K. Basu guidelines).",
                        "data_implementation": "Articles 20, 21, 21A, 22. Case citations: A.K. Gopalan (1950); Maneka Gandhi (1978) 1 SCC 248; Selvi (2010); K.S. Puttaswamy (2017) 10 SCC 1; M.K. Ranjitsinhji v. UOI (21 March 2024) recognizing right to be free from adverse effects of climate change under Art 21. Target: polity-New/08b-equality-and-freedom.html Section 8B.3.",
                        "svg_implementation": "SVG Title: The Golden Triangle (Articles 14, 19, 21) and Due Process Sieve. Structure: Tripartite interlocking Venn diagram showing how a law depriving personal liberty must simultaneously pass the non-arbitrariness test of Article 14, the reasonable restriction test of Article 19, and the fair procedure test of Article 21.",
                        "image_implementation": "Omni Flow 16:9 Plate: Maneka Gandhi holding her impounded passport before a judicial magistrate, Supreme Court judges debating constitutional due process in upper chamber, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court 3-judge bench ruling in MK Ranjitsinhji v. UOI (March 2024) expanding Article 21 and Article 14 to include the fundamental right to be free from the adverse effects of climate change; D.K. Basu compliance in preventive detention cases (2023-2024).",
                        "mains_answers": "3-Marker: Golden Triangle (Doctrine of interrelationship between Articles 14, 19, and 21 established in Maneka Gandhi). 5-Marker: What safeguards are guaranteed against preventive detention under Article 22? 11-Marker: 'Article 21 has proven to be the most fertile seed of human rights jurisprudence in the Indian constitutional order.' Trace its transformation from A.K. Gopalan to Maneka Gandhi and contemporary climate justice."
                    }
                ]
            },
            {
                "chapter_id": "08C",
                "chapter_file": "08c-exploitation-religion-minorities.html",
                "chapter_title": "Exploitation, Religion, Culture and Remedies (Articles 23 to 35)",
                "subtopics": [
                    {
                        "sub_id": "08C.1",
                        "title": "Anti-Exploitation and Freedom of Religion (Articles 23 to 28)",
                        "cognitive_flow": "1. Articles 23 and 24: Prohibition of traffic in human beings, begar, forced labor, and child labor (PUDR 1982 minimum wages, M.C. Mehta child labor guidelines) -> 2. Freedom of conscience and free profession, practice, propagation of religion (Article 25) -> 3. Collective religious freedom: Freedom to manage religious affairs (Article 26) -> 4. Freedom from religious taxation (Article 27) and religious instruction in state-aided schools (Article 28) -> 5. The Essential Religious Practices (ERP) doctrine: Shirur Mutt 1954 origin, Sabarimala 2018, Hijab case 2022.",
                        "data_implementation": "Articles 23-28. Commissioner Hindu Religious Endowments Madras v. Sri Shirur Mutt (1954) SCR 1005; Indian Young Lawyers Association (Sabarimala, 2018) 11 SCC 1; Shayara Bano (Triple Talaq, 2017). Target: polity-New/08c-exploitation-religion-minorities.html Section 8C.1.",
                        "svg_implementation": "SVG Title: The Article 25 vs Article 26 Jurisprudential Balance. Structure: Split diagram comparing individual freedom of conscience (Art 25 subject to public order, morality, health, and other Part III rights) vs religious denomination corporate rights (Art 26 subject only to public order, morality, health).",
                        "image_implementation": "Omni Flow 16:9 Plate: Diverse Indian citizens of Hindu, Muslim, Sikh, Christian, Jain, and Buddhist faiths standing peacefully before an illuminated Constitution of India, zero text.",
                        "current_affairs": "ERP doctrine debate: Reference of Sabarimala review and ERP criteria to a 9-judge Constitution Bench (Kantaru Rajeevaru); High Court and Supreme Court split on educational dress code restrictions (2022-2024).",
                        "mains_answers": "3-Marker: Essential Religious Practices (ERP) Test (Shirur Mutt 1954 doctrine determining core vs non-essential religious rituals). 5-Marker: How does Article 25 balance religious freedom with state regulatory power for social reform? 11-Marker: Critically examine the evolution of the Essential Religious Practices doctrine in Indian constitutional jurisprudence, evaluating whether it leads to judicial clerisy."
                    },
                    {
                        "sub_id": "08C.2",
                        "title": "Cultural Rights, Minority Rights and Constitutional Remedies (Articles 29 to 32)",
                        "cognitive_flow": "1. Article 29: Protection of language, script, culture of any section of citizens -> 2. Article 30: Right of religious and linguistic minorities to establish and administer educational institutions (St. Stephen 1992, T.M.A. Pai 2002, P.A. Inamdar 2005) -> 3. Difference between Article 29 (any section) and Article 30 (minorities only) -> 4. Article 32: Right to Constitutional Remedies (Ambedkar: 'Heart and soul of the Constitution') -> 5. Five prerogative writs: Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto -> 6. Articles 33, 34 (Armed forces, martial law) and 35 (Parliament exclusive lawmaking power for Part III).",
                        "data_implementation": "Articles 29-35. T.M.A. Pai Foundation (2002) 8 SCC 481; P.A. Inamdar (2005) 6 SCC 537; Supreme Court 7-judge Constitution Bench in Aligarh Muslim University (AMU) minority status verdict (8 Nov 2024). Target: polity-New/08c-exploitation-religion-minorities.html Section 8C.2.",
                        "svg_implementation": "SVG Title: Five Prerogative Writs Command Matrix. Structure: 5-column comparative matrix detailing for each writ: Latin meaning, against whom it lies, against whom it does not lie, and locus standi rules.",
                        "image_implementation": "Omni Flow 16:9 Plate: Dr. B.R. Ambedkar passionately explaining Article 32 to the Constituent Assembly, gesturing toward the parchment script of the Five Writs, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court 7-judge Constitution Bench landmark judgment in AMU Minority Status Case (8 Nov 2024) overruling S. Azeez Basha (1967) and establishing that mere incorporation by statute does not strip an educational institution of its minority character under Article 30.",
                        "mains_answers": "3-Marker: Quo-Warranto (By what authority, writ challenging illegal usurpation of public office). 5-Marker: Distinguish between the writ of Prohibition and the writ of Certiorari. 11-Marker: 'Article 32 is not merely a fundamental right but the keystone of the constitutional arch.' Discuss the nature and scope of the five prerogative writs and their contemporary evolution through PIL."
                    }
                ]
            },
            {
                "chapter_id": "09",
                "chapter_file": "09-dpsp.html",
                "chapter_title": "Directive Principles of State Policy (Part IV)",
                "subtopics": [
                    {
                        "sub_id": "09.1",
                        "title": "Classification, Philosophical Triad and Non-Justiciable Primacy",
                        "cognitive_flow": "1. Origin in Irish Constitution and 1935 Instrument of Instructions -> 2. Philosophical classification: Socialistic (Articles 38, 39, 39A, 41, 42, 43, 43A, 47), Gandhian (Articles 40, 43, 43B, 46, 47, 48), Liberal-Intellectual (Articles 44, 45, 48, 48A, 49, 50, 51) -> 3. Article 37: Non-justiciable in court but fundamental in the governance of the country -> 4. Directives outside Part IV: Article 335 (SC/ST claims to services), Article 350A (Mother tongue instruction), Article 351 (Spread of Hindi).",
                        "data_implementation": "Constitution Articles 36-51, 335, 350A, 351. 42nd CAA 1976 (added 39A, 43A, 48A); 44th CAA 1978 (added 38(2)); 86th CAA 2002 (modified 45); 97th CAA 2011 (added 43B). Target: polity-New/09-dpsp.html Section 9.1.",
                        "svg_implementation": "SVG Title: DPSP Three-Pillar Philosophical Triad. Structure: Classical tripartite pediment grouping the 16 Directive Principles under Socialistic, Gandhian, and Liberal-Intellectual categories with amendment tag markers.",
                        "image_implementation": "Omni Flow 16:9 Plate: Mahatma Gandhi spinning khadi on a charkha, in background an Indian village panchayat meeting under a banyan tree, symbolizing Gandhian constitutional principles, zero text.",
                        "current_affairs": "Implementation of Article 44 (Uniform Civil Code) in Uttarakhand (2024); Supreme Court 9-judge bench ruling on Article 39(b) material resources of the community (5 Nov 2024).",
                        "mains_answers": "3-Marker: Article 37 (DPSP non-justiciable but fundamental in governance, duty of State to apply). 5-Marker: Classify the Directive Principles of State Policy into Socialistic, Gandhian, and Liberal-Intellectual groups. 11-Marker: 'Directive Principles of State Policy represent the conscience of the Constitution and the blueprint of a welfare state.' Analyze their implementation through major statutory and constitutional measures."
                    },
                    {
                        "sub_id": "09.2",
                        "title": "Fundamental Rights vs DPSP: Harmonious Construction Odyssey",
                        "cognitive_flow": "1. Champakam Dorairajan 1951 (FR absolute primacy, DPSP subsidiary) -> 2. 25th CAA 1971 inserting Article 31C (Primacy to 39(b) and 39(c) over Articles 14, 19, 31) -> 3. Kesavananda Bharati 1973 (Upheld first part of 31C, struck down judicial review bar) -> 4. 42nd CAA 1976 (Attempted blanket primacy to all DPSPs) -> 5. Minerva Mills 1980 (Struck down blanket primacy; doctrine of harmonious balance between Part III and Part IV as basic feature) -> 6. Supreme Court 9-judge bench Property Article 39(b) verdict (5 Nov 2024).",
                        "data_implementation": "State of Madras v. Champakam Dorairajan (1951) SCR 525; Kesavananda Bharati (1973); Minerva Mills v. UOI (1980) 3 SCC 625; Property Owners Association v. State of Maharashtra (9-judge bench, 5 Nov 2024). Target: polity-New/09-dpsp.html Section 9.2.",
                        "svg_implementation": "SVG Title: The Chariot of the Indian Constitution: FR and DPSP Harmonious Wheels. Structure: Two-wheel chariot visual showing Part III (Fundamental Rights) and Part IV (DPSP) as twin wheels connected by the axle of judicial review and basic structure.",
                        "image_implementation": "Omni Flow 16:9 Plate: Chief Justice Y.V. Chandrachud delivering the Minerva Mills judgment in 1980, emphasizing the twin wheels of Fundamental Rights and Directive Principles, zero text.",
                        "current_affairs": "Deep standalone topic: Supreme Court 9-judge Constitution Bench landmark verdict in Property Owners Association v. State of Maharashtra (5 Nov 2024) holding 7:2 that not all privately owned property constitutes 'material resources of the community' under Article 39(b), overruling Justice Krishna Iyer 1970s socialist doctrine.",
                        "mains_answers": "3-Marker: Article 31C (Shields laws giving effect to Art 39(b) and 39(c) from challenge under Art 14 and 19). 5-Marker: Explain the doctrine of Harmonious Construction between Fundamental Rights and DPSP formulated in Minerva Mills. 11-Marker: Trace the judicial conflict and reconciliation between Fundamental Rights and Directive Principles from Champakam Dorairajan (1951) to the 9-judge bench ruling on Article 39(b) in 2024."
                    }
                ]
            },
            {
                "chapter_id": "10",
                "chapter_file": "10-amendment-basic-structure.html",
                "chapter_title": "Amendment of the Constitution and Basic Structure (Article 368)",
                "subtopics": [
                    {
                        "sub_id": "10.1",
                        "title": "Article 368 Procedure, Special Majorities and Federal Ratification",
                        "cognitive_flow": "1. Constituent power vs Ordinary legislative power -> 2. Three amendment methods: Simple majority (outside Art 368: Arts 2, 3, 169), Special majority under Art 368(2) (majority of total membership + two-thirds present and voting), Special majority with state ratification (half of state legislatures) -> 3. Non-applicability of joint sitting (Article 108) to constitutional amendment bills -> 4. Presidential assent mandatory (24th CAA 1971: President 'shall give his assent').",
                        "data_implementation": "Constitution Article 368. Rules of Procedure in Lok Sabha and Rajya Sabha. Federal provisions requiring state ratification: Articles 54, 55, 73, 162, 241, Chapter IV of Part V, Chapter V of Part VI, Chapter I of Part XI, Seventh Schedule, representation in Parliament, Article 368 itself. Target: polity-New/10-amendment-basic-structure.html Section 10.1.",
                        "svg_implementation": "SVG Title: Article 368 Three-Tier Amendment Filter. Structure: 3-column comparative gate showing Simple Majority vs Special Majority vs Special Majority + 50 percent State Ratification with exact voting threshold equations.",
                        "image_implementation": "Omni Flow 16:9 Plate: Indian Parliament voting chamber during a division vote on a Constitution Amendment Bill, illuminated electronic voting board displaying green yeas and red nays, zero text.",
                        "current_affairs": "Recent Constitutional Amendments: 104th CAA 2019 (SC/ST reservation extension), 105th CAA 2021 (OBC state list restoration), 106th CAA 2023 (Nari Shakti Vandan Adhiniyam 33 percent women reservation).",
                        "mains_answers": "3-Marker: 24th Amendment Act 1971 (Made Presidential assent mandatory for constitutional amendment bills). 5-Marker: Which provisions of the Constitution require ratification by half of state legislatures under Article 368? 11-Marker: 'The amending procedure under Article 368 strikes a fine balance between flexibility and rigidity.' Analyze the procedural stages, voting thresholds, and federal safeguards."
                    },
                    {
                        "sub_id": "10.2",
                        "title": "The Basic Structure Odyssey: Shankari Prasad to Kesavananda and 2024 Benches",
                        "cognitive_flow": "1. Shankari Prasad 1951 (Parliament can amend any part including FR) -> 2. Sajjan Singh 1965 (Hidayatullah and Mudholkar doubts on fundamental features) -> 3. Golaknath 1967 (FR given transcendental position, Parliament cannot amend Part III) -> 4. 24th CAA 1971 (Overruled Golaknath) -> 5. Kesavananda Bharati 1973 (7:6 majority: Parliament has plenary constituent power to amend any article but cannot alter the Basic Structure) -> 6. Post-Kesavananda consolidations: Indira Gandhi 1975 (democracy, free elections), Minerva Mills 1980 (judicial review, harmony), Waman Rao 1981 (24 April 1973 cutoff date for Ninth Schedule), I.R. Coelho 2007 (Ninth Schedule subject to basic structure), NJAC 2015 (judicial independence).",
                        "data_implementation": "Shankari Prasad (1951) SCR 89; Golaknath (1967) 2 SCR 762; Kesavananda Bharati (1973) 4 SCC 225; Indira Nehru Gandhi v. Raj Narain (1975) Supp SCC 1; Minerva Mills (1980); I.R. Coelho (2007) 2 SCC 1; Supreme Court 2024 judgments on basic structure.",
                        "svg_implementation": "SVG Title: The 53-Year Basic Structure Constitutional Timeline. Structure: Chronological judicial ping-pong timeline mapping judicial rulings (1951, 1965, 1967, 1973, 1975, 1980, 2007, 2015, 2024) against parliamentary constitutional amendments.",
                        "image_implementation": "Omni Flow 16:9 Plate: Senior Advocate Nani Palkhivala addressing the 13-judge bench of the Supreme Court of India in Kesavananda Bharati in 1973, stacks of comparative law treatises, intense judicial assembly, zero text.",
                        "current_affairs": "Contemporary debates on Basic Structure: Vice-President Jagdeep Dhankhar critique of NJAC judgment (2023) vs Chief Justice D.Y. Chandrachud defense of Basic Structure as the 'North Star' of constitutional governance; Supreme Court 2024 basic structure reviews.",
                        "mains_answers": "3-Marker: Waman Rao Case 1981 (Established 24 April 1973 as the prospective cutoff date for Basic Structure review of Ninth Schedule laws). 5-Marker: Enumerate any five elements recognized as part of the Basic Structure by the Supreme Court. 11-Marker: 'The Basic Structure doctrine was a judicial invention that rescued Indian constitutional democracy from executive dominance.' Trace its origin, evolution, and constitutional legitimacy."
                    }
                ]
            }
        ]
    }
]

print(f"Loaded {len(PARTS_DATA)} master parts covering core curriculum.")

