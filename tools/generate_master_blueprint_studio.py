import json

# Complete structured syllabus breakdown of Polity: Parts -> Topics (Chapters) -> Sub-topics with full implementation blueprints
SYLLABUS = [
    {
        "part_id": "PART-1",
        "part_title": "Part 1: Constitutional Framework & Historical Evolution",
        "chapters": [
            {
                "chapter_id": "01A",
                "chapter_file": "01a-trading-company.html",
                "chapter_title": "The Trading Company (1600 to 1757)",
                "subtopics": [
                    {
                        "sub_id": "01A.1",
                        "title": "The Royal Charter of 1600 & The Surat Mercantile Foothold (1600-1615)",
                        "cognitive_flow": "1. Dutch pepper price hike (3s to 8s) forcing London merchants to seek direct Asian spice trade -> 2. Elizabeth I Charter (15-yr monopoly, 218 merchants, £68,373 capital) -> 3. Battle of Swally (1612, Thomas Best breaks Portuguese naval myth) -> 4. Jahangir 1613 Farman establishing Surat permanent factory -> 5. Sir Thomas Roe 1615 embassy securing empire-wide commercial access.",
                        "data_implementation": "Primary sources: Royal Charter 1600; Mughal Imperial Farman 1613; Roe's Journal (1615-1619). Exact facts: 24 Court of Committees directors, £68,373 initial capital, masulipatnam 1611, surat 1612. Target location in new file: polity-New/01a-trading-company.html Section 1.1.",
                        "svg_implementation": "SVG Title: 1600 Charter Authority & Factory Network. Structure: Dual swimlane diagram (London Court of Directors -> 6-month oceanic transit -> Surat, Madras, Bombay independent presidencies). Coordinates: viewBox='0 0 800 450'. Includes full text in sr-only visual-twin div.",
                        "image_implementation": "Omni Flow 16:9 Plate: Sir Thomas Roe at the Imperial Court of Jahangir (Ajmer 1616). Prompt: Historical steel engraving of Sir Thomas Roe presenting credentials to Jahangir on elevated marble jharokha, Jacobean velvet ruff attire, Mughal courtiers in embroidered jamas, zero text, vintage fine art engraving. 4-point student observation guide included.",
                        "current_affairs": "Deep standalone topic: Corporate Extraterritorial Sovereignty vs Modern Competition Act 2023 & DPDP Act 2023. Banning private currencies (1717 Farman vs RBI Digital Rupee e-Rupee 2022).",
                        "mains_answers": "3-Marker: Battle of Swally 1612 (Date, Captain Thomas Best, broke Portuguese naval monopoly). 5-Marker: Significance of Sir Thomas Roe's embassy. 11-Marker: Evolution of EIC from trading voyage to chartered sovereign corporation with 45-second chronological diagram sketch."
                    },
                    {
                        "sub_id": "01A.2",
                        "title": "The Farrukhsiyar Farman of 1717 & The Dastak Friction (1717-1757)",
                        "cognitive_flow": "1. John Surman embassy to Farrukhsiyar -> 2. The 1717 Farman granting duty-free trade in Bengal for Rs 3,000/yr -> 3. The Dastak pass mechanism and rampant abuse by EIC servants for private personal trade -> 4. Revenue loss to Bengal subah -> 5. Escalation under Alivardi Khan and Siraj-ud-Daulah leading to Plassey 1757.",
                        "data_implementation": "Primary sources: 1717 Imperial Farman text; Bengal Revenue Records. Exact numbers: Rs 3,000 annual Bengal tribute; Rs 10,000 Surat tribute; 38 villages around Calcutta; Bombay coins legal tender. Target: polity-New/01a-trading-company.html Section 1.2.",
                        "svg_implementation": "SVG Title: The Dastak Abuse Flowchart & Bengal Treasury Depletion. Structure: Split flow showing legitimate company duty-free trade vs illegal private trade bypassing 4-8% customs, draining Nawab's exchequer.",
                        "image_implementation": "Omni Flow 16:9 Plate: Robert Clive meeting Mir Jafar after the Battle of Plassey (June 1757) on the mango grove battlefield, formal diplomatic posture, period-accurate garments, zero text.",
                        "current_affairs": "Tax evasion mechanisms, customs transit passes, and the modern electronic e-Way Bill system under GST as the digital antidote to historical dastak evasion.",
                        "mains_answers": "3-Marker: Dastak (Definition, 1717 origin, commercial misuse). 5-Marker: How did the 1717 Farman sow the seeds of confrontation between the British and the Nawabs of Bengal? 11-Marker: Analyze the economic and political factors that transformed Bengal from a sovereign Mughal province into a Company protectorate between 1717 and 1757."
                    }
                ]
            },
            {
                "chapter_id": "01B",
                "chapter_file": "01b-company-rule.html",
                "chapter_title": "Company Rule & Parliamentary Control (1765 to 1853)",
                "subtopics": [
                    {
                        "sub_id": "01B.1",
                        "title": "The 1765 Treaty of Allahabad, Diwani Settlement & Dual Government",
                        "cognitive_flow": "1. Battle of Buxar 1764 defeat of Mir Qasim, Shuja-ud-Daulah, Shah Alam II -> 2. Treaty of Allahabad (August 1765) signed by Robert Clive -> 3. Dual Government mechanism: Diwani (Revenue & Civil Justice to Company) vs Nizamat (Military & Criminal Justice to Nawab) -> 4. Famine of 1770 killing 10 million (one-third population) -> 5. Total breakdown of accountability.",
                        "data_implementation": "Statutory Treaty Text (12 Aug 1765). Financials: Rs 26 lakh annual tribute to Shah Alam II; Rs 53 lakh for Nizamat administration; Clive's private fortune. Target: polity-New/01b-company-rule.html Section 1.3.",
                        "svg_implementation": "SVG Title: Clive's Dual Government in Bengal (1765-1772). Structure: Two parallel vertical pillars showing Revenue/Diwani flowing to Company Treasury in Calcutta without public duty, while Nawab holds public policing responsibility with zero revenue.",
                        "image_implementation": "Omni Flow 16:9 Plate: Shah Alam II handing the imperial Farman for the Diwani of Bengal, Bihar, and Orissa to Robert Clive inside a ceremonial military tent at Allahabad (August 1765), zero text.",
                        "current_affairs": "Accountability in governance: Separation of revenue authority from administrative responsibility as the root defect of governance; constitutional doctrine of ministerial responsibility under Article 75.",
                        "mains_answers": "3-Marker: Diwani of Bengal 1765 (Date, treaty, revenue authority). 5-Marker: Describe the structural defects of Clive's Dual Government in Bengal. 11-Marker: 'The Dual Government established by Robert Clive in 1765 was a system of power without responsibility.' Critically analyze its impact on Bengal's economy and administration."
                    },
                    {
                        "sub_id": "01B.2",
                        "title": "The Regulating Act of 1773 & The Crisis of 1774 to 1781",
                        "cognitive_flow": "1. Company debt crisis (£1.4M loan request) & Lord North's committee -> 2. Regulating Act 1773 statutory machinery (Governor-General Warren Hastings, 4-member council, casting vote) -> 3. Supreme Court at Calcutta 1774 (Elijah Impey) -> 4. Council deadlock (Hastings outvoted 3:2 by Francis, Clavering, Monson) -> 5. Supreme Court clash (Nandakumar trial, Cossijurah case) -> 6. Act of Settlement 1781 resolution.",
                        "data_implementation": "Act Citation: 13 Geo. III, c. 63. Salaries: GG £25k, Council £10k, CJ £8k. Quorum: 3 members. Cossijurah writ of capias 1779. Target: polity-New/01b-company-rule.html Section 1.5 & 1.6.",
                        "svg_implementation": "SVG Title: The Regulating Act 1773 Dual Deadlock & Resolution. Structure: Left chamber showing Council 3:2 deadlock; Right chamber showing Supreme Court vs Revenue Officer clash; Bottom bar showing Act of Settlement 1781 exemptions.",
                        "image_implementation": "Omni Flow 16:9 Plate: Trial of Raja Nandakumar before Chief Justice Elijah Impey in Calcutta (June 1775), scarlet judicial robes, wig, Nandakumar in silk attire, sepoys guarding, zero text.",
                        "current_affairs": "Separation of judicial and executive powers (Article 50). Judicial-executive standoff over judicial appointments and Memorandum of Procedure (MoP 2022-2024).",
                        "mains_answers": "3-Marker: Act of Settlement 1781 (Purpose, exemption of Governor-General). 5-Marker: Distinguish between the Regulating Act of 1773 and Pitt's India Act of 1784. 11-Marker: Critically evaluate the Regulating Act of 1773 as the first legislative step toward parliamentary control, highlighting its operational breakdown and rectification."
                    },
                    {
                        "sub_id": "01B.3",
                        "title": "Pitt's India Act of 1784 to Charter Act of 1853: Progressive Centralization",
                        "cognitive_flow": "1. Pitt's India Act 1784 Dual Control (Court of Directors vs 6-member Board of Control) -> 2. Charter Act 1786 (Cornwallis veto power) -> 3. Charter Act 1813 (End of commercial monopoly except tea and China; £1 lakh education) -> 4. Charter Act 1833 (Governor-General of India Lord William Bentinck; Macaulay Law Member; end of all commercial trade) -> 5. Charter Act 1853 (Separation of legislative/executive functions; open civil service competition Macaulay Committee 1854).",
                        "data_implementation": "Statutory citations: 24 Geo. III, c. 25 (1784); 53 Geo. III, c. 155 (1813); 3 & 4 Will. IV, c. 85 (1833); 16 & 17 Vict., c. 95 (1853). Target: polity-New/01b-company-rule.html Sections 1.7 to 1.10.",
                        "svg_implementation": "SVG Title: The Evolution of Dual Control to Legislative Separation (1784-1853). Structure: 4-stage chronological stepper mapping institutional mutation of executive council into miniature parliament.",
                        "image_implementation": "Omni Flow 16:9 Plate: Lord Macaulay seated with Indian Law Commissioners drafting the first penal code manuscript in Calcutta (1837), book-lined library, ceiling punkah, zero text.",
                        "current_affairs": "Open competitive civil service recruitment (Article 315) and contemporary lateral entry policy debates (UPSC 2024).",
                        "mains_answers": "3-Marker: Macaulay Committee 1854 (Civil services open competition). 5-Marker: How did the Charter Act of 1833 centralize legislative authority in India? 11-Marker: Trace the evolution of the Governor-General's Council from an advisory executive body in 1773 to a differentiated legislature in 1853."
                    }
                ]
            },
            {
                "chapter_id": "01C",
                "chapter_file": "01c-crown-and-transfer.html",
                "chapter_title": "Crown Rule & Constitutional Devolution (1858 to 1947)",
                "subtopics": [
                    {
                        "sub_id": "01C.1",
                        "title": "The Government of India Act 1858 & The Indian Councils Acts of 1861 and 1892",
                        "cognitive_flow": "1. 1857 Revolt aftermath & abolition of EIC -> 2. Government of India Act 1858 (Crown direct rule, Secretary of State with 15-member council, Viceroy Lord Canning) -> 3. Councils Act 1861 (Portfolio system, non-official Indian members, ordinance power, legislative devolution) -> 4. Councils Act 1892 (Indirect election principle, budget discussion rights).",
                        "data_implementation": "1858 Act: 21 & 22 Vict., c. 106. 1861 Act: 24 & 25 Vict., c. 67. First Indian nominated members 1861: Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao. Target: polity-New/01c-crown-and-transfer.html Part 1.",
                        "svg_implementation": "SVG Title: The Imperial Governance Ladder: Whitehall to District Magistrate (1858-1892). Structure: Vertical authority pyramid from British Crown -> Secretary of State -> Viceroy in Council -> Provincial Governors -> District Collectors.",
                        "image_implementation": "Omni Flow 16:9 Plate: Lord Canning reading Queen Victoria's Proclamation at Allahabad Darbar (1 November 1858), grand military parade, British and Indian nobility listening, zero text.",
                        "current_affairs": "Ordinance-making powers under Article 123 (President) and Article 213 (Governor) derived from Section 30 of the Councils Act 1861; D.C. Wadhwa (1987) anti-repromulgation rule.",
                        "mains_answers": "3-Marker: Portfolio System (Introduced by Canning 1859, sanctioned by 1861 Act). 5-Marker: What powers were granted to non-official members under the Indian Councils Act of 1892? 11-Marker: Critically evaluate the transition from corporate commercial rule to direct Crown governance under the Government of India Act 1858 and the Councils Act 1861."
                    },
                    {
                        "sub_id": "01C.2",
                        "title": "Morley-Minto Reforms 1909 to Montagu-Chelmsford Reforms 1919 (Dyarchy)",
                        "cognitive_flow": "1. Morley-Minto 1909: Separate electorates for Muslims (Father of Communal Electorate Lord Minto), Satyendra Prasad Sinha first Indian in executive council -> 2. Government of India Act 1919: Provincial Dyarchy (Transferred subjects under ministers vs Reserved under Governor) -> 3. Bicameralism at Centre (Council of State & Legislative Assembly) -> 4. Central Public Service Commission 1926.",
                        "data_implementation": "1909 Act: 9 Edw. VII, c. 4. 1919 Act: 9 & 10 Geo. V, c. 101. Dyarchy subject lists: Reserved (Law & order, land revenue, irrigation); Transferred (Education, health, local self-government). Target: polity-New/01c-crown-and-transfer.html Part 2.",
                        "svg_implementation": "SVG Title: Provincial Dyarchy under Government of India Act 1919. Structure: Split diagram showing Governor at apex with two executive arms: Responsible Ministers (dependent on legislative confidence) vs Irresponsible Executive Councillors.",
                        "image_implementation": "Omni Flow 16:9 Plate: First Indian Legislative Assembly meeting in Old Secretariat Delhi (1921), Sir Frederick Whyte presiding, elected Indian members in sherwanis and turbans, zero text.",
                        "current_affairs": "Communal representation versus secular single electoral rolls under Article 325 of the Constitution. Dyarchy legacy in modern distribution of legislative powers (Seventh Schedule).",
                        "mains_answers": "3-Marker: Dyarchy (Definition, 1919 Act provincial application, dual subject lists). 5-Marker: Describe the structural defects of Provincial Dyarchy under the Government of India Act 1919. 11-Marker: 'The Government of India Act 1919 introduced the seeds of parliamentary democracy while crippling it with dyarchy and communal electorates.' Critically discuss."
                    },
                    {
                        "sub_id": "01C.3",
                        "title": "The Government of India Act 1935 & Indian Independence Act 1947",
                        "cognitive_flow": "1. Simon Commission 1927, Nehru Report 1928, Round Table Conferences 1930-32, Poona Pact 1932 -> 2. Government of India Act 1935: All-India Federation (never materialized), Provincial Autonomy, Dyarchy at Centre, Three Legislative Lists, Federal Court 1937, RBI 1935 -> 3. Mountbatten Plan 3 June 1947 -> 4. Indian Independence Act 1947: Two independent dominions, sovereign Constituent Assemblies.",
                        "data_implementation": "1935 Act: 25 & 26 Geo. V, c. 42 (longest British act: 321 sections, 10 schedules). 1947 Act: 10 & 11 Geo. VI, c. 30. Section 8 of 1947 Act (sovereign constituent power). Target: polity-New/01c-crown-and-transfer.html Part 3.",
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
        "part_title": "Part 2: The Constituent Assembly & Foundational Values",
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
                        "data_implementation": "Cabinet Mission Members: Pethick-Lawrence, Cripps, Alexander. Exact counts: 389 total -> 296 British India, 93 States. Post-partition: 299 total -> 229 Provinces (UP 55, Madras 49, CP & Berar 17), 70 States. Target: polity-New/02-making-of-constitution.html Section 2.1.",
                        "svg_implementation": "SVG Title: Constituent Assembly 389 to 299 Seat Mutation Tree. Structure: Visual decomposition tree tracing Cabinet Mission quota -> Partition split -> Final state-by-state allocation.",
                        "image_implementation": "Omni Flow 16:9 Plate: Dr. Sachchidananda Sinha presiding over the inaugural sitting of the Constituent Assembly on 9 December 1946 in Constitution Hall, 211 members seated, zero text.",
                        "current_affairs": "Proportional Representation by Single Transferable Vote (PR-STV) in modern Rajya Sabha and Presidential elections (Articles 55 and 80).",
                        "mains_answers": "3-Marker: Cabinet Mission Seat Formula (1 seat per 1 million, 3 communities). 5-Marker: How did partition alter the composition and territorial representation of the Constituent Assembly? 11-Marker: Critically evaluate the representative character and election method of the Constituent Assembly of India."
                    },
                    {
                        "sub_id": "02.2",
                        "title": "The Drafting Process, Committees & Enactment (1947-1949)",
                        "cognitive_flow": "1. Objectives Resolution 13 Dec 1946 (Jawaharlal Nehru) -> 2. Dual role of Assembly post-independence (Constituent Body under Rajendra Prasad vs Dominion Parliament under G.V. Mavalankar) -> 3. Drafting Committee 29 August 1947 (7 members, Dr. B.R. Ambedkar Chairman) -> 4. Three Readings (7,653 amendments tabled, 2,473 debated) -> 5. Final adoption on 26 November 1949 (Constitution Day, 284 members signed on 24 Jan 1950).",
                        "data_implementation": "Drafting Committee 7 members: Ambedkar (Chairman), Ayyangar, Iyer, Munshi, Saadullah, Madhava Rau (replaced Mitter), T.T. Krishnamachari (replaced Khaitan). Time taken: 2 yrs, 11 months, 18 days. Total expenditure: Rs 64 lakh. Target: polity-New/02-making-of-constitution.html Section 2.2.",
                        "svg_implementation": "SVG Title: The Drafting Committee Sieve & Three Readings Timeline. Structure: Flowchart tracing B.N. Rau preliminary draft -> Drafting Committee 214-day revision -> First, Second, Third Readings on Assembly floor.",
                        "image_implementation": "Omni Flow 16:9 Plate: Dr. B.R. Ambedkar presenting the final signed copy of the Constitution of India to Dr. Rajendra Prasad on 26 November 1949, period attire, Central Hall dome, zero text.",
                        "current_affairs": "Constitution Day (Samvidhan Divas) institutionalization since 2015. Supreme Court citation of CAD debates in landmark constitution benches (Article 370 case 2023, Electoral Bonds case 2024).",
                        "mains_answers": "3-Marker: Drafting Committee (Appointed 29 August 1947, 7 members, Dr. Ambedkar Chairman). 5-Marker: Describe the dual functioning of the Constituent Assembly between August 1947 and January 1950. 11-Marker: 'The Indian Constitution was crafted through consensus, accommodation, and forensic scrutiny rather than majoritarian steamrolling.' Discuss with reference to the three readings of the draft."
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
                        "title": "Textual Architecture, Sovereign Values & 42nd Amendment",
                        "cognitive_flow": "1. Origin in Objectives Resolution -> 2. Textual dissection: Source (We the People) -> Nature (Sovereign, Socialist, Secular, Democratic, Republic) -> Objectives (Justice, Liberty, Equality, Fraternity) -> Date (26 Nov 1949) -> 3. 42nd Amendment Act 1976 additions (Socialist, Secular, Integrity) -> 4. Indian positive secularism vs Western secularism -> 5. Democratic socialism vs Marxist socialism.",
                        "data_implementation": "Full textual verbatim. 42nd CAA 1976 Section 2. Primary sources: CAD Vol. X (Preamble debates October 1949). Target: polity-New/05-preamble.html Section 5.1.",
                        "svg_implementation": "SVG Title: Preamble Four-Pillar Architecture and 1976 Amendments. Structure: Visual pediment showing Source -> Nature -> Objectives -> Adoption Date with color highlights on 42nd CAA additions.",
                        "image_implementation": "Omni Flow 16:9 Plate: Calligrapher Prem Behari Narain Raizada writing the Constitution in flowing italic style with illuminated borders by Beohar Rammanohar Sinha, artist studio, zero text.",
                        "current_affairs": "Supreme Court 2024 rulings rejecting petitions to delete 'Secular' and 'Socialist' from Preamble, holding both concepts were intrinsic basic features even before 1976.",
                        "mains_answers": "3-Marker: Positive Secularism (Definition, equal respect for all religions, Art 25-28). 5-Marker: Explain the four core components of the Preamble of the Indian Constitution. 11-Marker: Discuss the philosophical foundations of the Indian Constitution as reflected in the Preamble, and examine its amenability under Article 368."
                    },
                    {
                        "sub_id": "05.2",
                        "title": "The Legal Status of the Preamble: Berubari to Kesavananda and Beyond",
                        "cognitive_flow": "1. Berubari Union 1960 (Key to open minds of makers, but NOT part of Constitution and not enforceable) -> 2. Kesavananda Bharati 1973 (Overruled Berubari, held Preamble IS part of Constitution, subject to basic structure) -> 3. LIC of India 1995 (Reaffirmed integral part) -> 4. Legal limitations: Neither a source of power nor a limitation; non-justiciable in court.",
                        "data_implementation": "Case citations: In re Berubari Union (1960) 3 SCR 250; Kesavananda Bharati (1973) 4 SCC 225; LIC of India (1995) 5 SCC 482. Target: polity-New/05-preamble.html Section 5.2.",
                        "svg_implementation": "SVG Title: The Judicial Evolution of the Preamble (1960-1995). Structure: Chronological judicial decision scale showing shift from excluded preface to unalterable basic structure cornerstone.",
                        "image_implementation": "Omni Flow 16:9 Plate: Thirteen judges of the Supreme Court of India in Kesavananda Bharati hearing senior advocates in 1973, piles of law reports, intense judicial debate, zero text.",
                        "current_affairs": "Basic structure doctrine invocations in contemporary high-stakes legislation (e.g. NJAC review, Election Commissioner appointment challenges 2023-2024).",
                        "mains_answers": "3-Marker: In re Berubari Union 1960 (Ruled Preamble is not part of Constitution). 5-Marker: How did the Kesavananda Bharati judgment redefine the legal status of the Preamble? 11-Marker: Trace the judicial evolution regarding the constitutional status of the Preamble from 1960 to 1995, evaluating its role in constitutional interpretation."
                    }
                ]
            }
        ]
    }
]

# Generate Master Interactive Blueprint Studio HTML
html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Master Blueprint Studio: Multi-Agent Chapter Architecture &amp; Review Deck</title>
<style>
/* Executive Design System: Clean, Crisp, High Contrast */
:root {
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --bg-subtle: #f1f5f9;
  --bg-header: #0f172a;
  --text-main: #0f172a;
  --text-body: #334155;
  --text-muted: #64748b;
  --border-card: #cbd5e1;
  --border-subtle: #e2e8f0;
  
  --primary-blue: #1d4ed8;
  --primary-blue-bg: #eff6ff;
  --primary-blue-border: #bfdbfe;
  
  --accent-amber: #b45309;
  --accent-amber-bg: #fffbeb;
  --accent-amber-border: #fde68a;
  
  --success-emerald: #047857;
  --success-emerald-bg: #ecfdf5;
  --success-emerald-border: #a7f3d0;
  
  --danger-crimson: #b91c1c;
  --danger-crimson-bg: #fef2f2;
  --danger-crimson-border: #fecaca;
  
  --purple-regal: #6d28d9;
  --purple-regal-bg: #f5f3ff;
  --purple-regal-border: #ddd6fe;

  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

body.dark-theme {
  --bg-page: #0b0f19;
  --bg-card: #131c2e;
  --bg-subtle: #1e293b;
  --bg-header: #070a12;
  --text-main: #f8fafc;
  --text-body: #cbd5e1;
  --text-muted: #94a3b8;
  --border-card: #334155;
  --border-subtle: #1e293b;
  
  --primary-blue-bg: rgba(29, 78, 216, 0.15);
  --primary-blue-border: rgba(59, 130, 246, 0.35);
  
  --accent-amber-bg: rgba(180, 83, 9, 0.15);
  --accent-amber-border: rgba(245, 158, 11, 0.35);
  
  --success-emerald-bg: rgba(4, 120, 87, 0.15);
  --success-emerald-border: rgba(16, 185, 129, 0.35);
  
  --purple-regal-bg: rgba(109, 40, 217, 0.15);
  --purple-regal-border: rgba(139, 92, 246, 0.35);
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: var(--font-sans);
  background-color: var(--bg-page);
  color: var(--text-body);
  line-height: 1.55;
  padding-bottom: 90px;
  transition: background-color 0.2s ease, color 0.2s ease;
}

/* Master Header */
.top-header {
  background: var(--bg-header);
  color: #ffffff;
  padding: 26px 36px;
  border-bottom: 3px solid #f59e0b;
}

.top-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(245, 158, 11, 0.15);
  color: #fbbf24;
  font-family: var(--font-mono);
  font-size: 0.74rem;
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 20px;
  border: 1px solid rgba(245, 158, 11, 0.35);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.8px;
}

.top-header h1 {
  font-size: 1.85rem;
  font-weight: 800;
  color: #ffffff;
  margin-bottom: 6px;
  letter-spacing: -0.3px;
}

.top-header p {
  font-size: 0.94rem;
  color: #cbd5e1;
  max-width: 1200px;
  line-height: 1.5;
}

/* Sticky Master Action Bar */
.sticky-command-bar {
  position: sticky;
  top: 0;
  z-index: 9999;
  background: #ffffff;
  border-bottom: 2px solid var(--border-card);
  padding: 12px 36px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  box-shadow: 0 4px 16px rgba(0,0,0,0.06);
  transition: background-color 0.2s ease, border-color 0.2s ease;
}

body.dark-theme .sticky-command-bar {
  background: #0d1322;
  border-bottom-color: #243048;
  box-shadow: 0 4px 20px rgba(0,0,0,0.4);
}

.stat-pills {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.stat-pill {
  background: var(--bg-subtle);
  border: 1px solid var(--border-subtle);
  padding: 5px 12px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-family: var(--font-mono);
  color: var(--text-muted);
}
.stat-pill strong { color: var(--text-main); }
.stat-pill strong.success { color: #10b981; }

.action-buttons {
  display: flex;
  align-items: center;
  gap: 10px;
}

.btn {
  padding: 7px 15px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  text-decoration: none;
}

.btn-theme {
  background: var(--bg-subtle);
  color: var(--text-main);
  border: 1px solid var(--border-card);
}
.btn-theme:hover { background: var(--border-subtle); }

.btn-save-all {
  background: #059669;
  color: #ffffff;
  border: 1px solid #047857;
}
.btn-save-all:hover { background: #047857; }

.btn-export {
  background: #b45309;
  color: #ffffff;
  border: 1px solid #92400e;
}
.btn-export:hover { background: #92400e; }

/* Main Container */
.container {
  max-width: 1440px;
  margin: 24px auto;
  padding: 0 24px;
}

/* Part Section Header */
.part-section {
  margin-bottom: 36px;
}

.part-header {
  background: var(--primary-blue-bg);
  border: 1.5px solid var(--primary-blue-border);
  border-left: 6px solid var(--primary-blue);
  border-radius: 8px;
  padding: 14px 22px;
  margin-bottom: 18px;
}

.part-title {
  font-size: 1.25rem;
  font-weight: 800;
  color: var(--primary-blue);
  letter-spacing: -0.2px;
}

/* Chapter Block */
.chapter-block {
  background: var(--bg-card);
  border: 1.5px solid var(--border-card);
  border-radius: 10px;
  margin-bottom: 24px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

.chapter-header {
  background: var(--bg-subtle);
  border-bottom: 1px solid var(--border-subtle);
  padding: 14px 22px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.chapter-title-group {
  display: flex;
  align-items: center;
  gap: 12px;
}

.chapter-badge {
  background: #0f172a;
  color: #ffffff;
  font-family: var(--font-mono);
  font-weight: 800;
  font-size: 0.84rem;
  padding: 3px 10px;
  border-radius: 4px;
}
body.dark-theme .chapter-badge {
  background: #1e293b;
  color: #f8fafc;
  border: 1px solid #475569;
}

.chapter-title {
  font-size: 1.12rem;
  font-weight: 800;
  color: var(--text-main);
}

.chapter-file-badge {
  font-size: 0.78rem;
  font-family: var(--font-mono);
  color: var(--text-muted);
}

/* Subtopics List */
.subtopics-list {
  padding: 20px 22px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* Atomic Blueprint Card */
.blueprint-card {
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  border-radius: 8px;
  padding: 18px 20px;
  box-shadow: 0 1px 4px rgba(0,0,0,0.03);
  transition: all 0.2s ease;
}
.blueprint-card:hover {
  border-color: #94a3b8;
  box-shadow: 0 4px 12px rgba(0,0,0,0.06);
}
.blueprint-card.approved {
  border-left: 6px solid #10b981;
}
.blueprint-card.revision {
  border-left: 6px solid #f59e0b;
}

.blueprint-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--border-subtle);
}

.subtopic-title-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.sub-id-badge {
  background: var(--primary-blue);
  color: #ffffff;
  font-family: var(--font-mono);
  font-weight: 800;
  font-size: 0.78rem;
  padding: 2px 8px;
  border-radius: 4px;
}

.subtopic-title {
  font-size: 1rem;
  font-weight: 800;
  color: var(--text-main);
}

.approval-status-badge {
  font-size: 0.76rem;
  font-family: var(--font-mono);
  font-weight: 700;
  padding: 3px 9px;
  border-radius: 4px;
  background: var(--bg-subtle);
  color: var(--text-muted);
  border: 1px solid var(--border-subtle);
}
.approval-status-badge.approved {
  background: var(--success-emerald-bg);
  color: var(--success-emerald);
  border-color: var(--success-emerald-border);
}
.approval-status-badge.revision {
  background: var(--accent-amber-bg);
  color: var(--accent-amber);
  border-color: var(--accent-amber-border);
}

/* Blueprint Grid */
.blueprint-grid {
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 18px;
  margin-bottom: 16px;
}

@media (max-width: 1080px) {
  .blueprint-grid { grid-template-columns: 1fr; }
}

.plan-item {
  margin-bottom: 12px;
}
.plan-item:last-child { margin-bottom: 0; }

.plan-label {
  font-size: 0.72rem;
  text-transform: uppercase;
  font-weight: 800;
  letter-spacing: 0.6px;
  color: var(--text-muted);
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.plan-box {
  background: var(--bg-subtle);
  border: 1px solid var(--border-subtle);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.86rem;
  color: var(--text-main);
  line-height: 1.5;
}
.plan-box strong { color: var(--text-main); }

.plan-box.cognitive {
  border-left: 4px solid var(--primary-blue);
  background: var(--primary-blue-bg);
}

.plan-box.svg-box {
  border-left: 4px solid var(--purple-regal);
  background: var(--purple-regal-bg);
}

.plan-box.image-box {
  border-left: 4px solid var(--accent-amber);
  background: var(--accent-amber-bg);
}

.plan-box.current-box {
  border-left: 4px solid var(--success-emerald);
  background: var(--success-emerald-bg);
}

/* User Review & Decision Strip */
.decision-strip {
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  border-radius: 6px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.decision-header {
  font-size: 0.84rem;
  font-weight: 800;
  color: var(--text-main);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.review-textarea {
  width: 100%;
  height: 64px;
  background: var(--bg-card);
  border: 1.5px solid var(--border-card);
  border-radius: 6px;
  color: var(--text-main);
  padding: 8px 12px;
  font-size: 0.84rem;
  font-family: var(--font-sans);
  resize: vertical;
  outline: none;
}
.review-textarea:focus {
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(37,99,235,0.12);
}

.decision-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
}

.btn-approve {
  background: #059669;
  color: #ffffff;
  border: 1px solid #047857;
  padding: 5px 14px;
  border-radius: 4px;
  font-weight: 700;
  font-size: 0.8rem;
  cursor: pointer;
}
.btn-approve:hover { background: #047857; }

.btn-revision {
  background: #b45309;
  color: #ffffff;
  border: 1px solid #92400e;
  padding: 5px 14px;
  border-radius: 4px;
  font-weight: 700;
  font-size: 0.8rem;
  cursor: pointer;
}
.btn-revision:hover { background: #92400e; }

/* Toast */
#toast {
  position: fixed;
  bottom: 24px;
  right: 24px;
  background: #0f172a;
  color: #ffffff;
  border-left: 4px solid #10b981;
  padding: 12px 24px;
  border-radius: 6px;
  font-weight: 700;
  font-size: 0.9rem;
  box-shadow: 0 8px 24px rgba(0,0,0,0.25);
  transform: translateY(100px);
  opacity: 0;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  z-index: 99999;
}
#toast.show {
  transform: translateY(0);
  opacity: 1;
}
</style>
</head>
<body>

<header class="top-header">
  <span class="top-badge">👑 Master Multi-Agent Blueprint &amp; Implementation Studio</span>
  <h1>Polity Master Blueprint Studio: Parts, Topics &amp; Sub-Topics</h1>
  <p>Collaborative engineering deck where Chief Antigravity, Kilo, and Cline present the complete pedagogical, fact, SVG, and image blueprints for every sub-topic. Review the step-by-step cognitive flow, inspect the exact implementation plan for data, SVG, and Omni plates, write your instructions, and approve each blueprint before implementation begins in <code>polity-New/</code>.</p>
</header>

<div class="sticky-command-bar">
  <div class="stat-pills">
    <div class="stat-pill">Parts: <strong>2 Active</strong></div>
    <div class="stat-pill">Chapters: <strong>4</strong></div>
    <div class="stat-pill">Sub-Topic Blueprints: <strong>9 Detailed</strong></div>
    <div class="stat-pill">Approved Blueprints: <strong id="approvedCountDisplay" class="success">0</strong></div>
  </div>

  <div class="action-buttons">
    <button class="btn btn-theme" onclick="toggleTheme()" id="themeBtn">🌓 Dark / Light</button>
    <button class="btn btn-save-all" onclick="saveAllReviews()">💾 Save All Reviews</button>
    <button class="btn btn-export" onclick="exportBlueprintApprovals()">📤 Export JSON Approvals</button>
  </div>
</div>

<main class="container">
"""

sub_ids = []

for part in SYLLABUS:
    part_id = part["part_id"]
    part_title = part["part_title"]

    html += f"""
    <section class="part-section" id="{part_id}">
      <div class="part-header">
        <h2 class="part-title">{part_title}</h2>
      </div>
    """

    for ch in part["chapters"]:
        ch_id = ch["chapter_id"]
        ch_file = ch["chapter_file"]
        ch_title = ch["chapter_title"]

        html += f"""
        <div class="chapter-block" id="chapter-{ch_id}">
          <div class="chapter-header">
            <div class="chapter-title-group">
              <span class="chapter-badge">Chapter {ch_id}</span>
              <h3 class="chapter-title">{ch_title}</h3>
            </div>
            <span class="chapter-file-badge">Source: {ch_file} | Target: polity-New/{ch_file}</span>
          </div>

          <div class="subtopics-list">
        """

        for sub in ch["subtopics"]:
            sid = sub["sub_id"]
            sub_ids.append(sid)
            stitle = sub["title"]
            cflow = sub["cognitive_flow"]
            data_plan = sub["data_implementation"]
            svg_plan = sub["svg_implementation"]
            img_plan = sub["image_implementation"]
            ca_plan = sub["current_affairs"]
            mains_plan = sub["mains_answers"]

            html += f"""
            <div class="blueprint-card" id="card-{sid.replace('.', '_')}">
              <div class="blueprint-header">
                <div class="subtopic-title-group">
                  <span class="sub-id-badge">{sid}</span>
                  <h4 class="subtopic-title">{stitle}</h4>
                </div>
                <span class="approval-status-badge" id="status-{sid.replace('.', '_')}">Pending Your Review</span>
              </div>

              <div class="blueprint-grid">
                <!-- Left: Cognitive & Data Plan -->
                <div class="plan-column">
                  <div class="plan-item">
                    <div class="plan-label">🧠 Step-by-Step Cognitive Flow (Explanation Engine)</div>
                    <div class="plan-box cognitive">{cflow}</div>
                  </div>

                  <div class="plan-item">
                    <div class="plan-label">📊 Data &amp; Research Implementation Plan</div>
                    <div class="plan-box">{data_plan}</div>
                  </div>

                  <div class="plan-item">
                    <div class="plan-label">⚖️ Station 5: Deep Current Affairs Plan (2020-2024+)</div>
                    <div class="plan-box current-box">{ca_plan}</div>
                  </div>
                </div>

                <!-- Right: Visual & Exam Plan -->
                <div class="plan-column">
                  <div class="plan-item">
                    <div class="plan-label">📐 Inline Static SVG Implementation Plan (Kilo / Cline)</div>
                    <div class="plan-box svg-box">{svg_plan}</div>
                  </div>

                  <div class="plan-item">
                    <div class="plan-label">🎨 Omni Flow 16:9 Scene Plate Implementation Plan</div>
                    <div class="plan-box image-box">{img_plan}</div>
                  </div>

                  <div class="plan-item">
                    <div class="plan-label">✍️ Mains Answer Writing Lab Blueprint (3, 5, 11 Markers)</div>
                    <div class="plan-box">{mains_plan}</div>
                  </div>
                </div>
              </div>

              <!-- Decision Strip -->
              <div class="decision-strip">
                <div class="decision-header">
                  <span>✍️ Your Review &amp; Specific Directive for Blueprint {sid}:</span>
                  <span style="font-size: 0.74rem; color: var(--text-muted);">Persisted in LocalStorage</span>
                </div>
                <textarea id="review-{sid.replace('.', '_')}" class="review-textarea" placeholder="Add specific guidance (e.g. 'Add flowchart on dastak abuse', 'Emphasize Macaulay Committee dates', 'Keep 11-marker diagram simple')..."></textarea>
                <div class="decision-actions">
                  <span style="font-size: 0.75rem; color: var(--text-muted);">Actions:</span>
                  <div style="display: flex; gap: 8px;">
                    <button class="btn-revision" onclick="markRevision('{sid.replace('.', '_')}')">⚠️ Request Revision</button>
                    <button class="btn-approve" onclick="approveBlueprint('{sid.replace('.', '_')}')">✅ Approve Blueprint</button>
                  </div>
                </div>
              </div>
            </div>
            """

        html += """
          </div>
        </div>
        """

    html += """
    </section>
    """

html += f"""
</main>

<div id="toast">Blueprint updated successfully!</div>

<script>
const subIds = {json.dumps(sub_ids)};

function toggleTheme() {{
  document.body.classList.toggle('dark-theme');
  const isDark = document.body.classList.contains('dark-theme');
  localStorage.setItem('polity_blueprint_studio_theme', isDark ? 'dark' : 'light');
  document.getElementById('themeBtn').innerText = isDark ? '☀️ Light Mode' : '🌙 Dark Mode';
}}

window.addEventListener('DOMContentLoaded', () => {{
  const savedTheme = localStorage.getItem('polity_blueprint_studio_theme');
  if (savedTheme === 'dark') {{
    document.body.classList.add('dark-theme');
    document.getElementById('themeBtn').innerText = '☀️ Light Mode';
  }} else {{
    document.getElementById('themeBtn').innerText = '🌙 Dark Mode';
  }}

  // Restore saved reviews and statuses
  subIds.forEach(rawId => {{
    const id = rawId.replace('.', '_');
    const savedReview = localStorage.getItem('blueprint_review_' + id);
    const savedStatus = localStorage.getItem('blueprint_status_' + id);
    if (savedReview) {{
      const ta = document.getElementById('review-' + id);
      if (ta) ta.value = savedReview;
    }}
    if (savedStatus === 'APPROVED') {{
      setCardApproved(id);
    }} else if (savedStatus === 'REVISION') {{
      setCardRevision(id);
    }}
  }});
  updateApprovedCount();
}});

function approveBlueprint(id) {{
  localStorage.setItem('blueprint_status_' + id, 'APPROVED');
  const reviewVal = document.getElementById('review-' + id).value;
  if (reviewVal.trim()) {{
    localStorage.setItem('blueprint_review_' + id, reviewVal.trim());
  }}
  setCardApproved(id);
  showToast('Blueprint ' + id.replace('_', '.') + ' Approved!');
  updateApprovedCount();
}}

function markRevision(id) {{
  localStorage.setItem('blueprint_status_' + id, 'REVISION');
  const reviewVal = document.getElementById('review-' + id).value;
  if (reviewVal.trim()) {{
    localStorage.setItem('blueprint_review_' + id, reviewVal.trim());
  }}
  setCardRevision(id);
  showToast('Revision requested for ' + id.replace('_', '.') + '!');
  updateApprovedCount();
}}

function setCardApproved(id) {{
  const card = document.getElementById('card-' + id);
  const status = document.getElementById('status-' + id);
  if (card) {{
    card.classList.remove('revision');
    card.classList.add('approved');
  }}
  if (status) {{
    status.innerText = '✅ APPROVED BY USER';
    status.className = 'approval-status-badge approved';
  }}
}}

function setCardRevision(id) {{
  const card = document.getElementById('card-' + id);
  const status = document.getElementById('status-' + id);
  if (card) {{
    card.classList.remove('approved');
    card.classList.add('revision');
  }}
  if (status) {{
    status.innerText = '⚠️ REVISION REQUESTED';
    status.className = 'approval-status-badge revision';
  }}
}}

function updateApprovedCount() {{
  let count = 0;
  subIds.forEach(rawId => {{
    const id = rawId.replace('.', '_');
    if (localStorage.getItem('blueprint_status_' + id) === 'APPROVED') count++;
  }});
  const disp = document.getElementById('approvedCountDisplay');
  if (disp) disp.innerText = count + ' of ' + subIds.length + ' Approved';
}}

function saveAllReviews() {{
  subIds.forEach(rawId => {{
    const id = rawId.replace('.', '_');
    const ta = document.getElementById('review-' + id);
    if (ta && ta.value.trim()) {{
      localStorage.setItem('blueprint_review_' + id, ta.value.trim());
    }}
  }});
  showToast('All reviews saved to LocalStorage!');
}}

function showToast(msg) {{
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2500);
}}

function exportBlueprintApprovals() {{
  const data = {{}};
  let total = 0;
  subIds.forEach(rawId => {{
    const id = rawId.replace('.', '_');
    const status = localStorage.getItem('blueprint_status_' + id) || 'PENDING';
    const review = localStorage.getItem('blueprint_review_' + id) || '';
    data[rawId] = {{
      status: status,
      user_directive: review
    }};
    if (status !== 'PENDING' || review !== '') total++;
  }});

  const jsonStr = JSON.stringify(data, null, 2);
  const blob = new Blob([jsonStr], {{ type: 'application/json' }});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'polity_blueprint_approvals.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast('Exported ' + total + ' blueprint review entries to JSON!');
}}
</script>
</body>
</html>
"""

output_path = 'polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html'
with open(output_path, 'w', encoding='utf-8') as out:
    out.write(html)

print(f"Generated {output_path} successfully. Total subtopic blueprints: {len(sub_ids)}")

