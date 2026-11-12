import os
import re

detailed_inst_part3 = {
    "22-uts-scheduled-tribal-areas.html": {
        "title": "Union Territories, and the Areas the Ordinary Law Does Not Reach (Part VIII & Schedules 5 and 6)",
        "subtopics": [
            "Part VIII: Administration of Union Territories (Articles 239 to 241)",
            "Administration: Appointed by President as Administrator or Lieutenant Governor (Article 239)",
            "Special provisions for National Capital Territory of Delhi (Article 239AA, 69th Amendment 1991): Legislative Assembly, Council of Ministers, exclusion of Police, Public Order, and Land",
            "The Great Delhi Governance Struggle: *GNCTD v Union of India* (2018, 5 judges) $\\to$ *GNCTD v Union of India* (2023, 5 judges on civil service control) $\\to$ Government of NCT of Delhi (Amendment) Act 2023 creating National Capital Civil Service Authority (NCCSA)",
            "Legislative Assembly of Puducherry (Article 239A) and Jammu & Kashmir (J&K Reorganisation Act 2019)",
            "High Courts for Union Territories (Article 241): Delhi has its own High Court (1966); J&K & Ladakh common High Court",
            "Fifth Schedule (Article 244(1)): Administration and control of Scheduled Areas and Scheduled Tribes in 10 States (including Madhya Pradesh)",
            "Tribes Advisory Council (TAC): Max 20 members (at least 3/4th representatives of STs in State Assembly); Governor's power to direct that an Act of Parliament or State Legislature shall NOT apply or apply with exceptions/modifications to Scheduled Area",
            "Sixth Schedule (Article 244(2) & 275(1)): Administration of Tribal Areas in 4 North-Eastern States (Assam, Meghalaya, Tripura, Mizoram - AMTM)",
            "Autonomous District Councils (ADCs) and Regional Councils: Law-making, judicial, and taxation powers; 30 members (26 elected, 4 nominated); much wider autonomy than Fifth Schedule",
            "Provisions of the Panchayats (Extension to Scheduled Areas) Act, 1996 (PESA Act 1996): Extension of Part IX to Fifth Schedule areas; Dilip Singh Bhuria Committee recommendations",
            "Core PESA Principles: Recognizing customary law, traditional management of community resources, Gram Sabha as sovereign custodian of tribal traditions",
            "Mandatory Powers of Gram Sabha under PESA: Mandatory consultation before land acquisition or resettlement; mandatory recommendation for mining leases for minor minerals; power to enforce prohibition or regulate intoxicants; ownership of Minor Forest Produce (MFP); management of village markets; control over money lending to STs",
            "Madhya Pradesh PESA Implementation: Notification of Madhya Pradesh Panchayat Provisions (Extension to Scheduled Areas) Rules on 15 November 2022 (Janjatiya Gaurav Divas) at Shahdol in presence of President Droupadi Murmu; applicable across 89 tribal development blocks in 20 districts of MP."
        ],
        "facts": "Fifth Schedule covers 10 States: Andhra Pradesh, Telangana, Jharkhand, Chhattisgarh, Gujarat, Himachal Pradesh, Madhya Pradesh, Maharashtra, Odisha, Rajasthan; Governor reports annually to President regarding administration of Scheduled Areas; Sixth Schedule covers 10 Autonomous Councils in Assam (3), Meghalaya (3), Mizoram (3), Tripura (1); PESA Act passed on 24 Dec 1996; MP PESA Rules notified 15 Nov 2022; MP has the highest tribal population in India (1.53 crore as per Census 2011, 21.1% of state population); 43 recognized Scheduled Tribes in MP (Bhil, Gond, Baiga, Sahariya, Korku, Kol, Bharia).",
        "current": "2024-2026 ground-level implementation of MP PESA Rules 2022: Peace and dispute resolution committees at village level, Tendu patta collection and profit distribution by Gram Sabhas; Supreme Court ongoing challenge to Delhi Services Act 2023.",
        "mp": "Special Particularly Vulnerable Tribal Groups (PVTGs) of MP: Baiga (Mandla, Dindori, Balaghat), Bharia (Patalkot, Chhindwara), Sahariya (Gwalior, Chambal division); dedicated state development agencies and habitat rights under Forest Rights Act 2006 (FRA).",
        "story": "The Living Soul of PESA: For centuries, colonial and post-colonial forest laws treated tribal communities as encroachers on their own ancestral lands. Mining companies and dam projects displaced entire villages overnight without warning. In 1996, the Bhuria Committee told Parliament that democracy cannot be imposed from New Delhi down to the forest; democracy must rise from the forest floor! PESA made the Gram Sabha the ultimate sovereign authority, legally mandating that not an inch of tribal land can be acquired and not a single mineral pebble extracted without the prior consent of the village council.",
        "traps": "Exam Trap: Sixth Schedule applies ONLY to the four North-Eastern states: Assam, Meghalaya, Tripura, Mizoram (mnemonic: AMTM). It does NOT apply to Manipur, Nagaland, or Arunachal Pradesh! Fifth Schedule applies to 10 States, including Madhya Pradesh. Autonomous District Councils (Sixth Schedule) have legislative powers, while Tribes Advisory Councils (Fifth Schedule) are purely consultative."
    },
    "23-constitutional-bodies.html": {
        "title": "The Constitutional Bodies, and the Test That Sorts Them (ECI, UPSC, MPPSC, CAG, FC, SCSC, STC, BCC)",
        "subtopics": [
            "Definition and Nature: Bodies deriving authority directly from specific articles of the Constitution of India; cannot be altered or abolished without a constitutional amendment under Article 368",
            "Election Commission of India (Article 324): Composition (Chief Election Commissioner and other Election Commissioners), appointment by President, conditions of service",
            "The 2023 Statutory Shift: *Anoop Baranwal v Union of India* (March 2023, 5 judges) ordering Selection Committee of PM, CJI, Leader of Opposition $\\to$ Chief Election Commissioner and other Election Commissioners (Appointment, Conditions of Service and Term of Office) Act 2023 replacing CJI with a Union Cabinet Minister; Supreme Court declining interim stay in early 2024",
            "Tenure and Removal: 6 years or 65 years age; CEC can be removed ONLY on like manner and grounds as Supreme Court judge; other Election Commissioners cannot be removed except on recommendation of CEC",
            "Union Public Service Commission (Articles 315 to 323): Composition, appointment by President, tenure 6 years or 65 years; removal by President on grounds of misbehaviour after inquiry by Supreme Court (binding advice under Art 317(1))",
            "State Public Service Commissions (Articles 315 to 323): Appointed by GOVERNOR, but can be removed ONLY by the PRESIDENT! Tenure 6 years or 62 years (unlike 65 for UPSC)",
            "Joint State Public Service Commission (Article 315(2)): Created by Act of PARLIAMENT (Statutory body, not constitutional!), members appointed by President",
            "Comptroller and Auditor General of India (Articles 148 to 151): Guardian of the Public Purse, friend, philosopher, and guide of Public Accounts Committee; appointment by President, removal like Supreme Court judge; ineligible for further office; audits all expenditure from Consolidated Fund of India and States",
            "Finance Commission (Article 280): Quinquennial, Chairman + 4 members, qualifications prescribed by Parliament (Finance Commission Act 1951), recommendations are advisory in nature",
            "National Commission for Scheduled Castes (Article 338): 65th Amendment 1990 created multi-member commission; 89th Amendment 2003 bifurcated into NCSC (Art 338) and NCST (Art 338A)",
            "National Commission for Scheduled Tribes (Article 338A): Chairperson, Vice-Chairperson, 3 members (at least 1 woman), civil court powers under CPC",
            "National Commission for Backward Classes (Article 338B): 102nd Constitutional Amendment Act 2018 granted constitutional status (previously statutory under 1993 Act)",
            "Special Officer for Linguistic Minorities (Article 350B): 7th Amendment 1956, appointed by President, reports to President",
            "Advocate General of the State (Article 165): Appointed by Governor, qualifications of High Court judge, pleasure of Governor."
        ],
        "facts": "MPPSC (Madhya Pradesh Public Service Commission): Headquarters at Indore (established 1 Nov 1956 under Section 118(3) of States Reorganisation Act 1956); First Chairman: D.V. Rege; composition: Chairman and members; tenure 6 years or 62 years age; submits annual report to Governor; CAG reports under Article 151: Appropriation accounts, Finance accounts, Commercial undertakings; CAG cannot question the policy of government, only execution and financial propriety.",
        "current": "Supreme Court scrutiny of the CEC Appointment Act 2023 in 2024 (*Jaya Thakur v Union of India*); 16th Finance Commission consultations with NCSC, NCST, and state fiscal departments (2024-2025).",
        "mp": "MPPSC examination reforms, interview marking guidelines, and reservation formula implementation under MP State Public Service Rules.",
        "story": "Dr. Ambedkar's Four Watchdogs: In the Constituent Assembly, Dr. Ambedkar declared that democracy in India rests upon four indispensable institutional pillars, without which freedom would perish: (1) The Supreme Court of India, (2) The Election Commission of India, (3) The Comptroller and Auditor General of India, and (4) The Union Public Service Commission. He ensured that each of these four watchdogs was endowed with absolute constitutional independence, fixed salaries charged on the consolidated fund, and removal procedures shielded against executive vengeance!",
        "traps": "Exam Trap: Members of a State Public Service Commission (e.g. MPPSC) are appointed by the GOVERNOR, but they CANNOT be removed by the Governor! They can be removed ONLY by the PRESIDENT of India after a reference to the Supreme Court under Article 317! A Joint State Public Service Commission is a STATUTORY body created by Parliament, NOT a constitutional body."
    },
    "24-non-constitutional-bodies.html": {
        "title": "The Non Constitutional Bodies, and the Difference Between Advising and Stopping",
        "subtopics": [
            "Classification: Statutory Bodies (created by Act of Parliament or State Legislature) vs Extra-Constitutional / Non-Statutory / Executive Bodies (created by cabinet resolution)",
            "NITI Aayog (National Institution for Transforming India): Created by Cabinet Resolution on 1 January 2015, replacing 65-year-old Planning Commission (1950) and National Development Council (NDC)",
            "NITI Aayog Architecture: Chairperson (Prime Minister), Governing Council (all CMs and Lt. Governors, cooperative federalism), Vice-Chairperson (Cabinet rank), Full-time members, Ex-officio members, CEO; Bottom-up approach vs top-down planning; Think tank role, SDG India Index, Aspirational Districts Programme",
            "National Human Rights Commission (NHRC): Statutory body under Protection of Human Rights Act 1993 (amended 2019); Composition: Chairperson (retired CJI or Supreme Court Judge) + members; Selection Committee of 6 (PM, Speaker, Home Minister, Leaders of Opposition in LS & RS, Deputy Chairman of RS); Recommendatory powers only",
            "State Human Rights Commission (SHRC): Under PHRA 1993; MP State Human Rights Commission (Bhopal, established Sept 1995); Selection Committee: CM, Speaker, State Home Minister, Leader of Opposition in Assembly",
            "Central Information Commission (CIC) & State Information Commissions (SIC): Statutory bodies under Right to Information Act 2005; RTI Amendment Act 2019 (tenure and salary determined by Central Government); MP State Information Commission (Suchna Bhavan, Bhopal)",
            "Central Vigilance Commission (CVC): Created 1964 on Santhanam Committee recommendation; statutory status granted by CVC Act 2003; apex integrity institution; Selection Committee: PM, Home Minister, Leader of Opposition in Lok Sabha",
            "Central Bureau of Investigation (CBI): Derives police investigation powers from Delhi Special Police Establishment (DSPE) Act 1946; general consent issues by opposition-ruled States",
            "Lokpal and Lokayuktas: Lokpal and Lokayuktas Act 2013; First Lokpal Justice P.C. Ghose (2019); Lokpal jurisdiction covers Prime Minister (with exceptions), Ministers, MPs, Group A/B/C/D officers; Madhya Pradesh Lokayukta established under MP Lokayukta Avam Up-Lokayukta Adhiniyam 1981 (one of the earliest in India; office at Bhopal); First Lokayukta of MP: Justice P.V. Dixit."
        ],
        "facts": "NITI Aayog is NEITHER a constitutional body NOR a statutory body (created purely by executive resolution); NHRC recommendations are NOT binding on government; government must inform NHRC of action taken within 1 month; CVC has no investigating wing of its own, relies on CBI and departmental vigilance officers; CBI is NOT a statutory body (it is an attached office of Ministry of Personnel deriving investigation powers from DSPE Act 1946).",
        "current": "Supreme Court rulings on enforcement of RTI Act disclosure mandates, filling vacancies in Central and State Information Commissions, and CBI general consent withdrawal disputes.",
        "mp": "Madhya Pradesh Lokayukta: Special Police Establishment (SPE) operating as the anti-corruption investigating arm; MP State Information Commission disposal rates and digital RTI portal.",
        "story": "The Death of the Planning Commission: On 15 August 2014, in his maiden Independence Day address from the ramparts of the Red Fort, Prime Minister Narendra Modi announced the abolition of the 64-year-old Soviet-style Planning Commission. For decades, the Planning Commission operated as a 'Super Cabinet', dictating centralized five-year plans and discretionary financial grants to Chief Ministers who queued up in New Delhi like supplicants. On 1 January 2015, NITI Aayog was born with a radically different philosophy: 'Cooperative Federalism', where States are equal shareholders in national development.",
        "traps": "Exam Trap: NITI Aayog is NOT a statutory body! It was established by an executive resolution of the Union Cabinet. The Central Bureau of Investigation (CBI) is also NOT a statutory body! The National Human Rights Commission (NHRC) and Central Information Commission (CIC) ARE statutory bodies created by Acts of Parliament."
    },
    "25-regulatory-quasi-judicial.html": {
        "title": "Regulators, Tribunals, and the Power the Constitution Never Named (Tribunalisation & Independent Regulators)",
        "subtopics": [
            "The Rise of the Regulatory State: Post-1991 liberalization transition from command-and-control state to arm's length independent regulatory oversight",
            "Constitutional Framework for Tribunals: 42nd Constitutional Amendment Act 1976 inserted Part XIVA (Articles 323A and 323B)",
            "Administrative Tribunals (Article 323A): Parliament only may establish tribunals for public service disputes of Union, States, local bodies; Central Administrative Tribunal (CAT, established 1985 under Administrative Tribunals Act 1985); State Administrative Tribunals (SAT, MP SAT abolished in 2003)",
            "Tribunals for other matters (Article 323B): Taxation, foreign exchange, industrial disputes, land reforms, ceiling on urban property, elections to parliament/state assemblies; can be established by BOTH Parliament and State Legislatures",
            "The Landmark *L. Chandra Kumar v Union of India* (1997, 7 judges): Article 323A(2)(d) and 323B(3)(d) excluding High Court judicial review under Articles 226/227 held unconstitutional; tribunals are subject to High Court writ jurisdiction",
            "Tribunals Reforms Act 2021: Search-cum-selection committees, 4-year tenure, minimum age 50 years; ongoing friction with Supreme Court (*Madras Bar Association* lineage)",
            "National Green Tribunal (NGT): Statutory body under NGT Act 2010; specialized environmental court; mandate to dispose of cases within 6 months; Principal Bench New Delhi, Central Zonal Bench at BHOPAL (covering Madhya Pradesh, Chhattisgarh, Rajasthan); right to healthy environment under Article 21",
            "Economic Regulators: Telecom Regulatory Authority of India (TRAI Act 1997) & TDSAT; Competition Commission of India (Competition Act 2002); Securities and Exchange Board of India (SEBI Act 1992); Insolvency and Bankruptcy Board of India (IBBI under IBC 2016); Real Estate Regulatory Authority (RERA under Real Estate Act 2016; MP RERA headquartered at Bhopal)."
        ],
        "facts": "Article 323A applies ONLY to public service matters and can be enacted ONLY by Parliament; Article 323B applies to specified commercial/civil matters and can be enacted by Parliament OR State Legislatures; *L. Chandra Kumar* established that appeals from CAT/tribunals must lie before a Division Bench of the High Court under Article 226 before approaching Supreme Court under Article 136; NGT is bound by principles of Natural Justice, NOT by the Code of Civil Procedure (CPC) 1908 or Indian Evidence Act 1872; NGT guided by Precautionary Principle and Polluter Pays Principle.",
        "current": "Recent 2024-2026 NGT Central Zone Bench (Bhopal) orders on illegal sand mining in the Narmada and Chambal rivers, protection of Son Gharial sanctuary, and municipal solid waste compliance across MP cities.",
        "mp": "Bhopal Central Zone Bench of NGT: Jurisdiction across central India; MP Real Estate Regulatory Authority (MP-RERA) established in Bhopal, one of the most active in consumer grievance redressal.",
        "story": "The Bhopal Legacy of Environmental Justice: Why was one of the four zonal benches of the National Green Tribunal specifically located in Bhopal? Because the 1984 Bhopal Gas Tragedy, which killed thousands and maimed tens of thousands in the world's worst industrial disaster, demonstrated that ordinary civil courts taking 25 years to award damages were completely incapable of delivering ecological justice. The NGT was built specifically to ensure that environmental disputes are decided by specialized judicial and scientific experts within a strict 6-month statutory deadline.",
        "traps": "Exam Trap: Under Article 323A, an Administrative Tribunal can be created ONLY by Parliament, NOT by a State Legislature! Under Article 323B, tribunals can be created by Parliament OR State Legislatures. Decisions of tribunals CANNOT bypass High Courts to go directly to Supreme Court (*L. Chandra Kumar* 1997)."
    },
    "26-elections-rpa.html": {
        "title": "The Law of Elections, and the Six Articles That Leave It to Parliament (Electoral Systems & RPA)",
        "subtopics": [
            "Part XV: Articles 324 to 329 (Electoral machinery and principles)",
            "Article 324: Superintendence, direction, and control of elections vested in Election Commission of India",
            "Article 325: Single general electoral roll for every territorial constituency; no person ineligible on grounds only of religion, race, caste, sex",
            "Article 326: Elections to Lok Sabha and State Assemblies to be on the basis of Adult Suffrage; 61st Constitutional Amendment Act 1988 lowered voting age from 21 to 18 years (effective 28 March 1989)",
            "Article 327 & 328: Power of Parliament and State Legislatures to make provision with respect to elections",
            "Article 329: Bar to interference by courts in electoral matters; election petitions (decided by High Courts under RPA 1951)",
            "Representation of the People Act, 1950 (RPA 1950): Allocation of seats in Parliament and Assemblies, delimitation of constituencies, qualifications of voters, preparation of electoral rolls, Chief Electoral Officer (CEO), District Election Officer (DEO), Electoral Registration Officer (ERO)",
            "Representation of the People Act, 1951 (RPA 1951): Qualifications and disqualifications for membership; notification of elections; administrative machinery (Returning Officer, Presiding Officer); conduct of elections; election offences; election disputes",
            "Disqualification under Section 8 of RPA 1951: Conviction for specified offences; Section 8(3) automatic disqualification on conviction of 2 years or more; *Lily Thomas v Union of India* (2013) striking down Section 8(4) protection for sitting MPs/MLAs",
            "The Anti-Defection Law: Tenth Schedule inserted by 52nd Amendment 1985; 91st Amendment 2003 deleted split defense (one-third); grounds for disqualification: voluntary giving up of membership, voting contrary to party whip; decided by Chairman/Speaker; *Kihoto Hollohan v Zachillhu* (1992) Speaker's decision is subject to judicial review",
            "Landmark Electoral Reforms & Supreme Court Judgments: *Association for Democratic Reforms (ADR)* (2002) mandatory disclosure of criminal antecedents and assets; *PUCL v Union of India* (2013) introduction of NOTA (None of the Above); *Subramanian Swamy* (2013) introduction of VVPAT (Voter Verifiable Paper Audit Trail); *ADR v Union of India* (2024 INSC 113) Electoral Bonds Scheme struck down as unconstitutional under Article 19(1)(a)."
        ],
        "facts": "Model Code of Conduct (MCC) is NOT statutory; it is an agreed code of conventions formulated with political parties in Kerala (1960) and nationalized in 1968, enforced through ECI powers under Article 324; Section 123 of RPA 1951 defines corrupt practices (bribery, undue influence, appeal on grounds of religion *Abhiram Singh* 2017); 104th Amendment 2019 extended SC/ST reservation in legislatures for 10 years up to 2030, but ended Anglo-Indian nomination; Delimitation Commissions constituted four times: 1952, 1962, 1972, 2002 (Justice Kuldip Singh); seat counts frozen until post-2026 census by 84th Amendment 2001.",
        "current": "2024 INSC 113 (*ADR v Union of India*, 15 Feb 2024, 5 judges unanimous): Struck down the Electoral Bonds Scheme and amendments to Companies Act and RPA, holding that secret corporate political donations violate the voter's fundamental right to information under Article 19(1)(a); Supreme Court ruling on 100% VVPAT paper slip cross-verification (April 2024).",
        "mp": "Madhya Pradesh electoral dynamics: State Assembly election 2023 voter turnout (77.15%, highest in state history); voter demographics across 55 districts; postal ballots for senior citizens (80+) and PwDs; SVEEP (Systematic Voters' Education and Electoral Participation) campaigns in tribal belts.",
        "story": "The Fall of the Electoral Bonds: In 2017, the Union Government created Electoral Bonds: anonymous promissory notes allowing corporations to donate unlimited sums of money to political parties without anyone knowing who paid whom. For six years, citizens voted in darkness while political coffers swelled by over 16,000 crore rupees. On 15 February 2024, Chief Justice D.Y. Chandrachud delivered a unanimous constitutional verdict: money buys influence, corporate contributions are not equal to individual citizen donations, and a voter has an inviolable fundamental right to know who finances the parties seeking power!",
        "traps": "Exam Trap: The Model Code of Conduct (MCC) does NOT have statutory backing; it is enforced by ECI under its plenary constitutional powers under Article 324 (*Mohinder Singh Gill* 1978). Under the Tenth Schedule, the Speaker's decision on disqualification is subject to judicial review (*Kihoto Hollohan* 1992), but courts CANNOT intervene before the Speaker makes a decision!"
    },
    "27-administration-governance.html": {
        "title": "The Civil Service, the Commissions, and the Counter the Citizen Stands At (Part XIV & Good Governance)",
        "subtopics": [
            "Part XIV: Services under the Union and the States (Articles 308 to 314)",
            "All India Services (Article 312): Common to Union and States; Indian Administrative Service (IAS) and Indian Police Service (IPS) recognized at commencement; Indian Forest Service (IFoS) created in 1966 under All India Services Act 1951; Rajya Sabha's exclusive power to pass resolution by 2/3rd majority present and voting",
            "Constitutional Safeguards for Civil Servants (Article 311): No dismissal or removal by authority subordinate to appointing authority (Art 311(1)); Mandatory inquiry with reasonable opportunity of being heard (Art 311(2)); Three exceptions to inquiry: conviction on criminal charge, impracticable to hold inquiry (reasons recorded in writing), interest of security of State (President/Governor satisfaction)",
            "Doctrine of Pleasure (Article 310): Civil servants hold office during pleasure of President/Governor, subject to Article 311 restrictions and fundamental rights (*Tulsiram Patel* 1985)",
            "Role of Civil Services in Democracy: Permanent executive, administrative continuity, policy advice, neutral implementation, steel frame of India (Sardar Patel's address on 21 April 1947, celebrated as National Civil Services Day)",
            "Civil Service Reforms: Hota Committee (2004), Second Administrative Reforms Commission (2nd ARC, 2005-2009, 15 reports under Veerappa Moily), Mission Karmayogi (National Programme for Civil Services Capacity Building)",
            "Good Governance Framework: 8 characteristics (Participatory, Consensus-oriented, Accountable, Transparent, Responsive, Effective & Efficient, Equitable & Inclusive, Rule of Law)",
            "Citizen's Charters: Principles, limitations, Sevottam Model (service delivery capability)",
            "Right to Public Services Legislation: Madhya Pradesh Public Services Guarantee Act 2010 (MP Lok Sewa Guarantee Adhiniyam, FIRST IN INDIA, historic administrative innovation guaranteeing time-bound delivery of government services with penal fines on delinquent officials)",
            "E-Governance Innovations in MP: MPOnline portal (pioneer PPP citizen portal), Samagra Social Security Mission (single comprehensive family registry), CM Helpline 181 (citizen grievance resolution call centre), Lok Seva Kendras across all tehsils."
        ],
        "facts": "Article 312 requires Rajya Sabha resolution supported by not less than two-thirds of members present and voting; Article 311 applies ONLY to members of civil services of Union, All-India services, civil service of a State, or holders of civil posts (does NOT apply to defense personnel or military posts); MP Public Services Guarantee Act passed on 18 August 2010, won United Nations Public Service Award (UNPSA) in 2012 for excellence in public service delivery.",
        "current": "Mission Karmayogi digital training on iGOT platform; lateral entry debates and UPSC recruitment notifications (2024); Supreme Court directives on police reforms (*Prakash Singh v Union of India* 2006 compliance tracking).",
        "mp": "RCVP Noronha Academy of Administration and Management (Bhopal, apex training academy for state civil services); MP Lok Sewa Guarantee: 500+ notified public services across 40 departments with legally mandated service delivery timelines; CM Helpline 181 handling over 1.5 lakh calls daily.",
        "story": "Sardar Patel's Steel Frame Defense: In October 1949, when Constituent Assembly members fiercely attacked the colonial civil service and wanted to abolish constitutional protections for bureaucrats, Sardar Vallabhbhai Patel stood up in anger and issued an ultimatum to the Assembly: 'Do not quarrel with the instruments with which you want to work. It is by their cooperation that you have managed the country... Remove them and I see nothing but a picture of chaos all over the country. If you do not adopt this course, I will take my resignation and leave!' The Assembly surrendered, and Article 311 was written into the Constitution.",
        "traps": "Exam Trap: Constitutional protections under Article 311 apply ONLY to CIVIL servants; they do NOT apply to members of the armed forces (Army, Navy, Air Force) or defense civilian employees! A new All India Service can be created ONLY after the RAJYA SABHA passes a resolution by 2/3rd majority present and voting under Article 312."
    }
}

def expand_all_remaining():
    path = "prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    for fname, data in detailed_inst_part3.items():
        pattern = rf'### MODULE AUDIT SPEC: CHAPTER {fname}[^\n]*\n.*?\n---'
        rep_lines = [
            f"### MODULE AUDIT SPEC: CHAPTER {fname} ({data['title']})",
            f"- **Chapter Filename**: `polity/book/src/{fname}`",
            "- **Exhaustive Subtopic Inventory**:"
        ]
        for st in data["subtopics"]:
            rep_lines.append(f"  * {st}")
        rep_lines.append(f"- **Primary Constitutional & Legal Facts**: {data['facts']}")
        rep_lines.append(f"- **Current Affairs (2024-2026) Validation**: {data['current']}")
        rep_lines.append(f"- **Madhya Pradesh Administrative & Statutory Context**: {data['mp']}")
        rep_lines.append(f"- **The Causal Storyline Hook**: {data['story']}")
        rep_lines.append(f"- **Forensic Exam Traps (MPPSC & UPSC)**: {data['traps']}")
        rep_lines.append("\n---")
        
        replacement = "\n".join(rep_lines)
        if re.search(pattern, content, re.DOTALL):
            content = re.sub(pattern, replacement, content, count=1, flags=re.DOTALL)
            print(f"Expanded audit spec for {fname}")
        else:
            print(f"Pattern not found for {fname}")

    # Check dash rules
    em = content.count('\u2014')
    en = content.count('\u2013')
    print(f"Dash check: em={em}, en={en}")
    assert em == 0 and en == 0

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    total_lines = len(content.split('\n'))
    print(f"Updated protocol length: {total_lines} lines")

if __name__ == "__main__":
    expand_all_remaining()
