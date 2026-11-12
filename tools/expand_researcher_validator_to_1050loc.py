import os
import re

def expand_protocol():
    path = "prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Detailed specifications for chapters 11 through 27
    detailed_inst = {
        "11-system-of-government.html": {
            "title": "The System of Government, and the Question It Settles First (Parliamentary vs Presidential)",
            "subtopics": [
                "Constitutional basis: Articles 74 and 75 at the Centre; Articles 163 and 164 in the States",
                "Features of Parliamentary Government: Nominal and Real Executives, Majority party rule, Collective responsibility, Political homogeneity, Double membership, Leadership of Prime Minister, Dissolution of Lower House",
                "Why Parliamentary System chosen: Familiarity with system, Preference to more responsibility over more stability (Dr. Ambedkar's classic formulation), Need to avoid legislative-executive conflicts",
                "Distinction from British Model: Republican vs Monarchical head, Sovereignty of Parliament (UK) vs Constitutional Supremacy with Judicial Review (India), Legal responsibility of ministers in UK vs no legal responsibility in India",
                "Collective Responsibility: Article 75(3) to Lok Sabha; cabinet solidarity; constructive no-confidence motions",
                "Coalition Governance and Federalized Cabinet: Post-1989 era, coalition conventions, coordination committees",
                "Madhya Pradesh Political-Executive Case Study: Floor test protocols, *Shivraj Singh Chouhan v Speaker MP Legislative Assembly* (2020) landmark Supreme Court ruling ordering immediate floor test."
            ],
            "facts": "Article 74(1) makes Council of Ministers' advice binding on President (42nd and 44th Amendments); 44th Amendment allows President to send advice back ONCE for reconsideration; Article 75(1A) 91st Amendment 2003 limits Council size to 15% of total Lok Sabha / Assembly membership (minimum 12 in States); Article 75(3) establishes collective responsibility exclusively to the House of the People; *S.R. Bommai* (1994) and *Shivraj Singh Chouhan* (2020) establish floor of the House as the sole constitutional arena for testing executive majority.",
            "current": "Recent 2024-2026 jurisprudence on speaker neutrality, anti-defection disqualification timelines (*Subhash Desai v Principal Secretary to Governor of Maharashtra* 2023), and governor floor test powers.",
            "mp": "March 2020 MP political crisis: Resignation of 22 MLAs; Governor Lalji Tandon directing floor test; Supreme Court two-judge bench (Justices D.Y. Chandrachud and Hemant Gupta) upholding Governor's power to call floor test when majority is in doubt.",
            "story": "The Stability vs Responsibility Clash: In the Constituent Assembly, K.T. Shah and others argued fiercely for the American presidential system to give India a stable, decisive executive free from parliamentary horse-trading. Dr. Ambedkar rose and delivered his definitive rebuttal: 'A democratic executive must satisfy two conditions: it must be a stable executive and it must be a responsible executive. In England, where the parliamentary system prevails, the assessment of responsibility is both daily and periodic. The Draft Constitution in recommending the parliamentary system of executive has preferred more responsibility to more stability.'",
            "traps": "Exam Trap: Council of Ministers is COLLECTIVELY responsible to the Lok Sabha (House of the People) under Article 75(3), but INDIVIDUALLY responsible to the President under Article 75(2) (holding office during the pleasure of the President). Ministers are NOT collectively responsible to Parliament as a whole (Rajya Sabha cannot pass a no-confidence motion)."
        },
        "12-union-executive.html": {
            "title": "The Union Executive, and the Man Who Signs (President, VP, PM, CoM, AG)",
            "subtopics": [
                "The President: Head of State, first citizen, symbol of unity (Articles 52 and 53)",
                "Election of the President (Articles 54 and 55): Electoral College (elected members of Lok Sabha, Rajya Sabha, and State Legislative Assemblies, plus Delhi, Puducherry, J&K)",
                "Value of Vote Formula: MLA vote value based on 1971 Census population divided by elected assembly strength multiplied by 1000; MP vote value equals total MLA vote values divided by total elected MPs",
                "System of proportional representation by means of single transferable vote and secret ballot; electoral quota formula",
                "Qualifications, oath, conditions of office, and immunities (Articles 58, 59, 361)",
                "Impeachment of President (Article 61): Quasi-judicial process, 14 days notice signed by 1/4th members of initiating house, passed by 2/3rd majority of TOTAL membership of BOTH houses (never used in India)",
                "Powers of the President: Executive, Legislative, Financial, Judicial, Diplomatic, Military, Emergency",
                "Pardoning Power (Article 72): Pardon, Commutation, Remission, Respite, Reprieve; comparison with Governor's power (Article 161); *Kehar Singh* (1989) and *Epuru Sudhakar* (2006) judicial review of mercy petitions",
                "Ordinance Making Power (Article 123): Circumstances, co-extensive legislative scope, duration (max 6 months and 6 weeks), *R.K. Garg* (1981) and *Krishna Kumar Singh v State of Bihar* (2017) abuse of re-promulgation is a fraud on Constitution",
                "Vice-President of India (Articles 63-71): Ex-officio Chairman of Rajya Sabha (Article 64), election by both houses of Parliament (elected and nominated), removal by effective majority of Rajya Sabha agreed by Lok Sabha",
                "Prime Minister: Real executive head, de facto ruler, primus inter pares or keystone of cabinet arch, appointment by President (Article 75(1)), duties towards President (Article 78)",
                "Attorney General for India (Article 76): Highest law officer, qualifications of Supreme Court judge, right to speak in both Houses without right to vote (Article 88), pleasure of President."
            ],
            "facts": "42nd Amendment made President bound by advice; 44th Amendment allowed one reconsideration; Article 55 population frozen at 1971 Census until post-2026 census by 84th Amendment 2001; Nominated members of Parliament DO NOT vote in presidential election, but DO vote in presidential impeachment; State MLAs vote in election, but DO NOT vote in impeachment; Vice-President election includes nominated MPs but excludes state MLAs; *D.C. Wadhwa* (1987) held re-promulgation of ordinances without legislative approval is subversion of parliamentary process; Article 72 covers court-martial and death sentences (Governor under Art 161 cannot pardon death sentences, though can suspend, remit, or commute).",
            "current": "Supreme Court 2024-2025 rulings on executive delays in deciding clemency petitions leading to commutation of death penalty on grounds of inordinate delay (*V. Sriharan* lineage).",
            "mp": "President's Rule in MP: Declared three times (1977, 1980, 1992); in 1992 Babri Masjid aftermath, Patwa government was dismissed under Article 356, which was subsequently tested and upheld under secularism basic structure in *S.R. Bommai* (1994).",
            "story": "The Dramatic Midnight Ordinance: During the British Raj, the Governor-General ruled by arbitrary decrees. In the Constituent Assembly, Hriday Nath Kunzru and H.V. Kamath vehemently protested including the ordinance-making power (Article 123), calling it an engine of tyranny. Dr. Ambedkar defended it as an emergency institutional valve: 'The legislative power of the President is not a parallel power of legislation. It is an extraordinary power to meet an unforeseen emergency when Parliament is not in session.'",
            "traps": "Exam Trap: In presidential election, ONLY elected members of Parliament and Assemblies vote (nominated members excluded). In presidential impeachment, ALL members of Parliament (elected AND nominated) vote, while State Assemblies are completely excluded! In Vice-President election, ALL MPs (elected + nominated) vote."
        },
        {
            "id": "13-union-legislature.html",
            "title": "Parliament, and How a Bill Becomes Law (Lok Sabha, Rajya Sabha & Legislative Machinery)",
            "subtopics": [
                "Constitutional composition: Parliament consists of President, Council of States (Rajya Sabha), and House of the People (Lok Sabha) under Article 79",
                "Rajya Sabha (Article 80): Max 250 members (238 elected from states/UTs by single transferable vote, 12 nominated by President for literature, science, art, social service); permanent chamber, 1/3rd retire every 2 years, 6-year term",
                "Special Powers of Rajya Sabha: Article 249 (resolution authorising Parliament to legislate on State List for national interest), Article 312 (resolution creating new All India Service), approval of emergency when Lok Sabha is dissolved",
                "Lok Sabha (Article 81): Max 550 members directly elected on adult franchise; 5-year term subject to dissolution; 104th Amendment 2019 ended Anglo-Indian nomination under Article 331",
                "106th Constitutional Amendment Act 2023 (Nari Shakti Vandan Adhiniyam): Insertion of Article 330A, 332A, and 334A reserving 1/3rd of seats for women in Lok Sabha and State Assemblies for 15 years, effective after post-2026 delimitation",
                "Presiding Officers: Speaker and Deputy Speaker of Lok Sabha (Article 93); Chairman and Deputy Chairman of Rajya Sabha (Article 89); Speaker's powers, casting vote (Article 100), deciding Money Bill certification (Article 110(3)), presiding over Joint Sitting (Article 118(4))",
                "Parliamentary Sessions and Devices: Summons, prorogation, dissolution; Question Hour (Starred, Unstarred, Short Notice), Zero Hour (Indian innovation since 1962), Calling Attention, Adjournment Motion, No-Confidence Motion, Censure Motion",
                "Legislative Procedure: Ordinary Bills (Articles 107, 108), Money Bills (Articles 109, 110), Financial Bills (Article 117(1) and 117(3)), Constitutional Amendment Bills (Article 368)",
                "Money Bill definition (Article 110): Six exclusive fiscal matters; Rajya Sabha has only 14 days to make recommendations; cannot reject or amend; Speaker's certificate; judicial review of Money Bill certification (*Aadhaar Case* 2018 / *Rojer Mathew* reference to 7 judges)",
                "Joint Sitting (Article 108): Summoned by President, presided by Speaker, applicable ONLY to Ordinary and Financial Bills; NOT applicable to Money Bills or Constitutional Amendment Bills",
                "Annual Financial Statement (Budget, Article 112): Revenue vs Capital budget; Charged expenditure (Art 112(3), non-votable) vs Voted expenditure; Demand for Grants; Guillotine; Appropriation Bill (Art 114); Finance Bill",
                "Parliamentary Privileges (Article 105): Collective privileges and individual privileges (freedom of speech in parliament, freedom from arrest in civil cases 40 days before/after session)",
                "Parliamentary Committees: Standing Committees (Financial: Public Accounts Committee, Estimates Committee, Committee on Public Undertakings; Departmentally Related Standing Committees) and Ad-hoc Committees."
            ],
            "facts": "Public Accounts Committee (22 members: 15 LS, 7 RS) chaired by opposition member by convention since 1967; Estimates Committee (30 members, ALL from Lok Sabha, largest committee); Committee on Public Undertakings (22 members: 15 LS, 7 RS); Quorum is 1/10th of total membership of House (Article 100(3)); Money Bill can originate ONLY in Lok Sabha with prior recommendation of President; Rajya Sabha cannot amend or reject Money Bill; Joint Sitting has been invoked only three times in history: Dowry Prohibition Bill 1961, Banking Commission Repeal Bill 1978, Prevention of Terrorism Bill (POTA) 2002.",
            "current": "Enactment of three new criminal laws (Bharatiya Nyaya Sanhita 2023, Bharatiya Nagarik Suraksha Sanhita 2023, Bharatiya Sakshya Adhiniyam 2023) replacing IPC, CrPC, Evidence Act on 1 July 2024; pending 7-judge Constitution Bench hearing on Money Bill certification (*Rojer Mathew* reference).",
            "mp": "Representation of Madhya Pradesh in Parliament: 29 Lok Sabha seats (4 SC reserved: Dewas, Ujjain, Bhind, Tikamgarh; 6 ST reserved: Shahdol, Mandla, Balaghat/Betul/Khargone/Dhar, Ratlam) and 11 Rajya Sabha seats.",
            "story": "The Aadhaar Money Bill Controversy: How did the Government pass the contentious Aadhaar Act in 2016 without having a majority in the Rajya Sabha? By classifying it as a 'Money Bill' under Article 110! Because Section 7 mentioned subsidies from the Consolidated Fund of India, the Speaker certified it as a Money Bill, completely bypassing the Rajya Sabha's power to amend or reject it. In 2018, Justice D.Y. Chandrachud dissented, calling it a 'fraud on the Constitution', and the question was referred to a 7-judge bench.",
            "traps": "Exam Trap: Rajya Sabha CANNOT initiate or amend a Money Bill, and has only 14 days to return it. However, for a Constitutional Amendment Bill under Article 368, Rajya Sabha has EQUAL powers with Lok Sabha, and if Rajya Sabha rejects an amendment bill, the bill dies (NO joint sitting permitted!). Estimates Committee has members ONLY from Lok Sabha."
        },
        {
            "id": "14-state-executive.html",
            "title": "The State Executive, and the Office with Two Masters (Governor & Chief Minister)",
            "subtopics": [
                "Dual capacity of the Governor: Constitutional head of State and representative/agent of the Central Government (Articles 153 to 162)",
                "Appointment (Article 155), term during pleasure of President (Article 156), qualifications, conditions of office (Article 157, 158)",
                "Discretionary Powers of Governor (Article 163): Constitutional discretion vs Situational discretion; sole judge of discretion (Article 163(2))",
                "Legislative Powers: Assent to Bills, withholding, returning, and reserving for President (Article 200); President's disposal of reserved bill (Article 201)",
                "The Historic 2025 INSC 1333 Advisory Ruling: Five-judge Constitution Bench in *Special Reference No. 1 of 2025* (20 Nov 2025) on gubernatorial assent and Article 142 boundaries",
                "Ordinance-making power of Governor (Article 213): Co-extensive with state legislature, prior presidential instruction in specified cases",
                "Pardoning power (Article 161): Scope compared with Article 72; *State of Haryana v Raj Kumar* (2021) Governor must act on cabinet advice in remissions",
                "Chief Minister and State Council of Ministers (Articles 163, 164): Appointment, collective responsibility to Legislative Assembly (Article 164(2)), 15% size ceiling (minimum 12 ministers)",
                "Advocate General for the State (Article 165): Qualifications of High Court judge, pleasure of Governor",
                "Commissions on Centre-State Executive Relations: Administrative Reforms Commission (1969), Sarkaria Commission (1988), Venkatachaliah Commission (2002), Punchhi Commission (2010)."
            ],
            "facts": "7th Amendment 1956 permitted same person to be appointed Governor of two or more States; Governor has NO security of tenure (*B.P. Singhal v Union of India* 2010: cannot be removed arbitrarily for political changes at Centre); Article 200 mandates Governor to reserve any bill that derogates from powers of High Court; Article 201 allows President to withhold assent or direct return, and if passed again, President is NOT bound to give assent (unlike Governor under Article 200 proviso); Sarkaria and Punchhi Commissions recommended consulting Chief Minister before appointing Governor and fixing a 5-year tenure.",
            "current": "2025 INSC 1333 (*Special Reference No. 1 of 2025*, 20 Nov 2025, 5-judge bench): Affirms Governor has three choices under Article 200: assent, reserve for President, or withhold & return with message. Held that courts cannot create 'deemed assent' or set rigid mathematical clocks under Article 142, but arbitrary delays remain subject to judicial review with directions to decide within reasonable time.",
            "mp": "Constitutional roster of Madhya Pradesh Governors: Dr. Pattabhi Sitaramayya (first Governor, 1956-57), H.V. Pataskar (longest serving, 1957-65), Sarla Grewal (first female Governor of MP, 1989-90), Bhai Mahavir, Balram Jakhar, Ram Naresh Yadav, Anandiben Patel, Mangubhai C. Patel (current Governor); MP Raj Bhavan administrative protocols.",
            "story": "The Pocket Veto Crisis: In recent years, Governors in opposition-ruled states sat on bills passed by elected state legislatures for months and years without signing them, returning them, or reserving them for the President. This institutional paralysis led state governments to petition the Supreme Court under Article 32. In 2025, the President referred the matter to the Supreme Court under Article 143, leading to the landmark 2025 INSC 1333 ruling defining the constitutional limits of gubernatorial inaction!",
            "traps": "Exam Trap: Under the proviso to Article 200, if the Governor returns a bill and the state legislature passes it again (with or without amendment), the Governor MUST give assent. But if the Governor reserves the bill for the President under Article 201, and the legislature repasses it, the President is STILL NOT bound to give assent!"
        },
        {
            "id": "15-state-legislature.html",
            "title": "The State Legislature, and the House That Can Abolish Its Own Upper House",
            "subtopics": [
                "Unicameral vs Bicameral state legislatures (Article 168): States with Legislative Councils (Andhra Pradesh, Bihar, Karnataka, Maharashtra, Telangana, Uttar Pradesh)",
                "Creation and Abolition of Legislative Councils (Article 169): Assembly passes resolution by special majority; Parliament enacts law by SIMPLE majority (not an amendment under Article 368)",
                "Composition of Legislative Assembly (Article 170): Min 60, max 500 members directly elected (exceptions: Sikkim 32, Goa 40, Mizoram 40); delimitation frozen at 1971/2001 Census",
                "Composition of Legislative Council (Article 171): Max 1/3rd of Assembly strength, min 40; 5/6th indirectly elected (1/3rd by local bodies, 1/12th by graduates, 1/12th by teachers, 1/3rd by MLAs) and 1/6th nominated by Governor (literature, science, art, cooperative movement, social service)",
                "Duration, qualifications, disqualifications (Articles 172-174, 190-192), Anti-Defection Law application",
                "Presiding Officers: Speaker & Deputy Speaker (Assembly), Chairman & Deputy Chairman (Council)",
                "Legislative Procedure: Ordinary Bills, Money Bills (Articles 198, 199); unequal powers of Council",
                "The Weakness of Legislative Council: Delaying chamber only (max delay 3 months first instance, 1 month second instance, total 4 months; NO joint sitting in state legislatures!)",
                "Madhya Pradesh Legislative Assembly (Vidhan Sabha): History from CP & Berar Council (1913) to Minto Hall (1956) to Indira Gandhi Vidhan Bhavan (designed by Charles Correa, inaugurated 1996)."
            ],
            "facts": "Article 169 requires assembly special majority (majority of total + 2/3rd present and voting) followed by Parliament simple majority; Legislative Council CANNOT stop an ordinary bill passed by Assembly; it can only delay it for maximum 4 months; There is NO provision for Joint Sitting in state legislatures (unlike Article 108 for Parliament); Cooperative movement is an exclusive category for nomination to Legislative Council under Art 171(5) that does NOT exist for Rajya Sabha under Art 80(3); MP has a UNICAMERAL legislature with 230 elected seats (+ 35 SC, 47 ST).",
            "current": "Recent 2024-2026 assembly election procedures, VVPAT verification mandates, and implementation of 106th Amendment (Women's Reservation) in state assemblies once delimitation occurs.",
            "mp": "MP Vidhan Sabha: 230 constituencies across 55 districts; Charles Correa's iconic Indira Gandhi Vidhan Bhavan in Bhopal won the Aga Khan Award for Architecture; historic Premiers and Chief Ministers: Pt. Ravi Shankar Shukla, Kailash Nath Katju, Prakash Chandra Sethi, Shyama Charan Shukla, Arjun Singh, Motilal Vora, Digvijaya Singh, Uma Bharti (first woman CM of MP), Babulal Gaur, Shivraj Singh Chouhan, Kamal Nath, Mohan Yadav (current CM).",
            "story": "Why State Legislative Councils Are Paper Tigers: Unlike the Rajya Sabha at the Centre, which can reject ordinary bills and force a Joint Sitting, a State Legislative Council is completely powerless against the Assembly. If the Assembly passes a bill and the Council rejects it, the Assembly simply passes it a second time, and after one month, the bill is deemed passed! The Council is merely a four-month delaying advisory chamber designed to allow senior statesmen to debate without stalling the popular mandate.",
            "traps": "Exam Trap: There is NO Joint Sitting in State Legislatures! If there is a deadlock between Assembly and Council, the Assembly's will prevails automatically after 4 months. 'Cooperative movement' is a nomination ground for Legislative Council (Art 171), but NOT for Rajya Sabha (Art 80)."
        }
    ]

    # Let's inspect where in the text to insert or replace
    for fname, data in detailed_inst.items():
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
    expand_protocol()
