import os
import re

# Additional detailed chapters to ensure complete coverage and surpass 1,000 LOC
detailed_inst_part2 = {
    "16-supreme-court.html": {
        "title": "The Supreme Court, and the Word the Constitution Does Not Use (Apex Judicial Architecture)",
        "subtopics": [
            "Establishment and Constitution: Article 124, inaugurated 28 January 1950, succeeding Federal Court of India (1937) and Privy Council jurisdiction",
            "Composition and Strength: Current sanctioned strength of 34 judges (Chief Justice of India + 33 puisne judges) under Supreme Court (Number of Judges) Amendment Act 2019",
            "Appointment of Judges: The Collegium Evolution: First Judges Case (*S.P. Gupta* 1981, executive primacy), Second Judges Case (1993, CJI + 2 seniormost judges, judicial primacy), Third Judges Case (1998, Article 143 reference, CJI + 4 seniormost judges collegium), Fourth Judges Case (*NJAC Case* 2015, 99th Amendment struck down as basic structure violation)",
            "Qualifications, Tenure (up to 65 years), Resignation, and Removal (Article 124(4), Judges Inquiry Act 1968, proved misbehaviour or incapacity, special majority of both houses, never completed in India)",
            "Salaries, pensions, allowances charged on Consolidated Fund of India (Article 125, non-votable)",
            "Seat of Supreme Court (Article 130): Delhi, and other places as CJI with President's approval may appoint",
            "Jurisdictions of Supreme Court: Exclusive Original Jurisdiction (Article 131: federal disputes between Centre and States, or between States; excludes pre-constitutional treaties under Article 363)",
            "Writ Jurisdiction (Article 32): Original but concurrent with High Courts under Article 226",
            "Appellate Jurisdiction: Constitutional matters (Article 132), Civil matters (Article 133), Criminal matters (Article 134), Certificate of High Court (Article 134A)",
            "Special Leave Petition (SLP, Article 136): Discretionary, extraordinary, plenary appellate jurisdiction against any judgment, decree, sentence or order from any court or tribunal (except military tribunals)",
            "Advisory Jurisdiction (Article 143): President refers question of public importance; Court may answer or decline; landmark references (*Berubari* 1960, *Presidential Poll* 1974, *Cauvery Water* 1991, *Third Judges* 1998, *Special Reference No. 1 of 2025* on Governor assent)",
            "Court of Record (Article 129): Evidentiary value, power to punish for contempt of itself",
            "Power of Review (Article 137) and Curative Petition (*Rupa Ashok Hurra v Ashok Hurra* 2002)",
            "Complete Justice (Article 142): Inherent equitable powers, subject to constitutional boundaries (*2025 INSC 1333* confirming Art 142 cannot create deemed assent or override constitutional statutes)",
            "Judicial Review vs Judicial Activism vs Judicial Overreach: Evolution of Public Interest Litigation (PIL) under Justices P.N. Bhagwati and V.R. Krishna Iyer (*Bandhua Mukti Morcha*, *SP Gupta* relaxing locus standi)."
        ],
        "facts": "Article 124(2) consultation means concurrence of the Collegium; Article 127 ad-hoc judges; Article 128 attendance of retired judges; Article 131 excludes disputes arising out of pre-Constitution treaties, agreements, covenants, or inter-state river water disputes (Article 262); Article 141 makes law declared by Supreme Court binding on all courts in India; Article 144 mandates all civil and judicial authorities to act in aid of Supreme Court; Sanctioned strength increased: 8 (1950), 11 (1956), 14 (1960), 18 (1977), 26 (1986), 31 (2009), 34 (2019).",
        "current": "Recent 2024-2026 landmark Constitution Bench decisions: *ADR v Union of India* (2024 INSC 113) striking down Electoral Bonds under Article 19(1)(a); *Davinder Singh* (2024 INSC 562) sub-classification of SCs; *MADA v SAIL* (2024 INSC 554) mineral rights taxation; *Special Reference No. 1 of 2025* (2025 INSC 1333) Governor assent; live streaming of Constitution Bench proceedings.",
        "mp": "Supreme Court rulings arising from Madhya Pradesh: *Rev Stainislaus v State of MP* (1977) freedom of religion does not include right to convert; *Union Carbide Corporation v Union of India* (1989/1991) Bhopal Gas Tragedy compensation and absolute liability doctrine (*M.C. Mehta*); *R.C. Cooper v Union of India* (1970 Bank Nationalization case, originating from MP); *Shivraj Singh Chouhan v Speaker* (2020 floor test).",
        "story": "The Birth of the Collegium: In 1973 (Kesavananda aftermath) and 1977, the Union executive superseded senior Supreme Court judges (A.N. Ray superseding Shelat, Hegde, Grover; M.H. Beg superseding H.R. Khanna) for delivering anti-government rulings. Shocked by executive subversion of judicial independence, the Supreme Court in the Second Judges Case (1993) reinterpreted the word 'consultation' in Article 124(2) to mean 'concurrence', taking away executive appointment power and birthing the Collegium system!",
        "traps": "Exam Trap: The word 'Collegium' is NOT mentioned anywhere in the Constitution of India; it is purely a judicial creation established through the Second (1993) and Third (1998) Judges cases. Under Article 131, federal disputes CANNOT include disputes arising from pre-constitutional treaties or inter-state river water disputes (handled under Article 262)."
    },
    "17-high-courts.html": {
        "title": "The High Courts, and the Court that Already Existed (State Judiciary & Subordinate Courts)",
        "subtopics": [
            "Constitutional Framework: Articles 214 to 231; high court for each state; common high courts (Article 231)",
            "Historical Precedence: High Courts established at Calcutta, Bombay, and Madras under High Courts Act 1861, preceding the Supreme Court by nearly 90 years",
            "Appointment and Qualifications (Article 217): Appointed by President after consultation with CJI, Governor, and Chief Justice of High Court; tenure up to 62 years (unlike 65 for Supreme Court)",
            "Transfer of Judges (Article 222): Power of President on CJI recommendation; guidelines in *K. Ashok Reddy* (1994)",
            "Writ Jurisdiction (Article 226): Enforcement of Fundamental Rights AND any other legal purpose; territorial jurisdiction and cause of action clause (Article 226(2))",
            "Superintendence over all courts and tribunals (Article 227): Administrative and judicial superintendence, distinguished from Article 226",
            "High Court as Court of Record (Article 215): Power to punish for contempt",
            "Subordinate Judiciary (Articles 233-237): Appointment of District Judges by Governor in consultation with High Court (Article 233); judicial service recruitment via state public service commission and High Court",
            "Hierarchy of Subordinate Courts: Civil side (District Judge $\\to$ Senior Civil Judge $\\to$ Junior Civil Judge / Munsif) vs Criminal side (Sessions Judge $\\to$ Chief Judicial Magistrate $\\to$ Judicial Magistrate First Class $\\to$ Second Class)",
            "Alternative Dispute Resolution: Lok Adalats (Legal Services Authorities Act 1987, statutory status, final award with no appeal), Gram Nyayalayas (Gram Nyayalayas Act 2008)",
            "History of the High Court of Madhya Pradesh: Established in 1936 by Royal Letters Patent as Nagpur High Court; shifted to Jabalpur on 1 November 1956; principal seat at Jabalpur; permanent benches at Gwalior and Indore (created 1968)."
        ],
        "facts": "25 High Courts in India currently (latest is Telangana High Court created 2019); Union Territories with their own High Court: Delhi and Jammu & Kashmir and Ladakh; common high courts: Bombay (Maharashtra, Goa, Dadra & Nagar Haveli, Daman & Diu), Calcutta (West Bengal, Andaman & Nicobar), Guwahati (Assam, Nagaland, Mizoram, Arunachal Pradesh), Punjab & Haryana (Punjab, Haryana, Chandigarh), Kerala (Kerala, Lakshadweep), Madras (Tamil Nadu, Puducherry); retirement age is 62 years (15th Amendment 1963 raised from 60 to 62; proposed 114th Amendment Bill to raise to 65 lapsed).",
        "current": "Recent 2024-2026 digital court initiatives: e-Courts Phase III, virtual hearings, live-streaming protocols across MP High Court benches, and national pendency reduction missions.",
        "mp": "High Court of Madhya Pradesh: Monumental sandstone building in Jabalpur designed by Henry Irwin (completed 1899); First Chief Justice: Justice M. Hidayatullah (later Chief Justice of India and Vice-President of India); notable Chief Justices of MP who became CJI: Justice M. Hidayatullah, Justice J.S. Verma (author of Vishaka guidelines and Second Judges case).",
        "story": "The Broad Sweep of Article 226: Why is High Court writ jurisdiction under Article 226 wider than Supreme Court jurisdiction under Article 32? Because Article 32 can ONLY be invoked to enforce Fundamental Rights, whereas Article 226 explicitly states it can be invoked 'for the enforcement of any of the rights conferred by Part III AND FOR ANY OTHER PURPOSE'! This empowers High Courts to strike down illegal government notifications, contract cancellations, and administrative arbitrariness even where no fundamental right is violated.",
        "traps": "Exam Trap: A High Court judge submits resignation to the PRESIDENT, NOT to the Governor! A High Court judge is removed by the PRESIDENT following parliamentary address under Article 124(4), NOT by the state governor or legislature. The retirement age of High Court judges is 62 years, while for Supreme Court judges it is 65 years."
    },
    "18-emergency.html": {
        "title": "Emergency Provisions, and the Chapter That Was Rewritten by Its Own Use (Articles 352 to 360)",
        "subtopics": [
            "Part XVIII: Articles 352 to 360; borrowed from Government of India Act 1935, Weimar Constitution of Germany (suspension of fundamental rights)",
            "National Emergency (Article 352): Grounds: War, External Aggression, Armed Rebellion ('Internal Disturbance' substituted by 'Armed Rebellion' by 44th Amendment 1978)",
            "Proclamation and Approval: Written recommendation of Cabinet mandated by 44th Amendment; approval by both Houses within 1 month by SPECIAL majority (2/3rd present and voting + majority of total membership); periodic 6-month parliamentary re-approval",
            "Effects of National Emergency: Executive (Centre can direct State on any matter), Legislative (Parliament can legislate on State List under Art 250, life of Lok Sabha can be extended by 1 year at a time), Financial (President can modify revenue distribution)",
            "Effect on Fundamental Rights: Article 358 (automatic suspension of Article 19 ONLY during War/External Aggression, NOT Armed Rebellion) vs Article 359 (Presidential order suspending right to move court; Articles 20 and 21 CANNOT be suspended under any circumstances)",
            "Three Historical National Emergencies: 1962 (Chinese Aggression), 1971 (Indo-Pak War), 1975 (Internal Disturbance declared by Indira Gandhi)",
            "President's Rule / State Emergency (Article 356 & 365): Failure of constitutional machinery in State (Art 356) or failure to comply with Union directions (Art 365)",
            "Approval and Duration: Approval by both Houses within 2 months by SIMPLE majority; max 3 years subject to Election Commission certificate after 1 year (44th Amendment)",
            "The Landmark *S.R. Bommai v Union of India* (1994): Judicial review of proclamation, floor test mandatory, power under Art 356 is conditional, secularism as basic structure, court can revive dissolved assembly if proclamation is unconstitutional",
            "Financial Emergency (Article 360): Threat to financial stability or credit of India; approval within 2 months by simple majority; executive directions to reduce salaries (including judges); NEVER declared in India."
        ],
        "facts": "44th Amendment 1978 introduced major safeguards: 'Cabinet' in writing, 1 month approval (reduced from 2), special majority (replaced simple majority), periodic 6-month re-approval, Lok Sabha resolution of disapproval passed by simple majority with 1/10th members notice to Speaker; non-suspension of Articles 20 and 21; *Minerva Mills* (1980) held proclamation of emergency is not immune from judicial review.",
        "current": "Constitutional scholarship reviewing the 50th anniversary of the 1975 Emergency (June 2025) and judicial application of *Bommai* principles in recent state assembly dissolutions.",
        "mp": "President's Rule in Madhya Pradesh: Invoked four times: 1977 (Shyama Charan Shukla ministry dismissed after Janata sweep), 1980 (Virendra Kumar Sakhlecha / Sunderlal Patwa ministry dismissed after Congress sweep), 1992 (Sunderlal Patwa BJP ministry dismissed post-Babri demolition, leading directly to *S.R. Bommai* litigation in the Supreme Court).",
        "story": "The Dark Night of 25 June 1975: Around midnight, Prime Minister Indira Gandhi sent a letter to President Fakhruddin Ali Ahmed advising the declaration of internal emergency under Article 352. The Union Cabinet had not even met or discussed the proclamation! In the morning, ministers learned of the emergency over All India Radio while opposition leaders were already behind bars. To ensure this executive coup could never happen again, the 44th Amendment in 1978 inserted the word 'Cabinet' into Article 352 for the first and only time in the Constitution, strictly mandating that the President can act ONLY upon the WRITTEN decision of the Union Cabinet!",
        "traps": "Exam Trap: Under Article 358, Article 19 is suspended AUTOMATICALLY, but ONLY when emergency is declared on grounds of War or External Aggression (it is NOT suspended for Armed Rebellion!). Under Article 359, rights are NOT automatically suspended; the President must specify which rights are suspended, and Articles 20 and 21 can NEVER be suspended under any circumstance!"
    },
    "19-centre-state-relations.html": {
        "title": "Centre and State, and the Three Ledgers the Constitution Kept Apart (Federal Architecture)",
        "subtopics": [
            "Federalism in India: Quasi-federal (K.C. Wheare), Bargaining federalism (Morris-Jones), Cooperative federalism (Granville Austin)",
            "Three-fold Relations: Legislative (Articles 245-255), Administrative (Articles 256-263), Financial (Articles 264-293)",
            "Legislative Relations: Territorial jurisdiction (Article 245) and Subject-matter distribution (Article 246, Seventh Schedule)",
            "The Three Lists: Union List (List I, 97 original / 100 present items, defence, foreign affairs, banking, atomic energy), State List (List II, 66 original / 61 present items, police, public health, agriculture, local government), Concurrent List (List III, 47 original / 52 present items, criminal law, education, forests, marriage)",
            "42nd Amendment 1976 Transfers: Transferred 5 subjects from State to Concurrent List (Education, Forests, Weights & Measures, Protection of wild animals and birds, Administration of justice and constitution of subordinate courts)",
            "Residuary Powers (Article 248): Vested in Parliament (unlike US and Australia where residuary powers belong to States)",
            "Parliament's Power to Legislate on State List: Article 249 (Rajya Sabha resolution in national interest), Article 250 (During National Emergency), Article 252 (Two or more States pass resolution requesting legislation), Article 253 (To implement international treaties and conventions), Article 356 (During President's Rule)",
            "Judicial Principles of Interpretation: Doctrine of Pith and Substance, Doctrine of Colorable Legislation, Doctrine of Territorial Nexus, Doctrine of Repugnancy (Article 254)",
            "Financial Relations and Taxation: Division of taxing powers, 101st Constitutional Amendment Act 2016 (Goods and Services Tax, Article 246A, 269A, 279A GST Council)",
            "Finance Commission (Article 280): Quinquennial appointment, vertical devolution (Centre to States) and horizontal distribution (among States), grants-in-aid (Article 275)",
            "Landmark Mineral Rights Ruling: Nine-Judge Constitution Bench in *Mineral Area Development Authority (MADA) v SAIL* (2024 INSC 554, 25 July 2024 & clarification 2024 INSC 607): Royalty is NOT a tax; State legislatures have power under List II Entry 50 to tax mineral-bearing lands, subject to parliamentary limits; overruled *India Cement* (1990).",
            "Major Commissions on Federalism: Sarkaria Commission (1983-1988, 247 recommendations), Punchhi Commission (2007-2010)."
        ],
        "facts": "Article 246A confers concurrent legislative power to Parliament and State Legislatures on GST; GST Council (Article 279A) chaired by Union Finance Minister, 2/3rd voting weight for States, 1/3rd for Centre, decision by 3/4th weighted majority; 15th Finance Commission headed by N.K. Singh recommended 41% tax devolution to States (down from 42% of 14th FC due to reorganization of J&K into UTs); 16th Finance Commission constituted under Dr. Arvind Panagariya in Dec 2023 for 2026-2031 period.",
        "current": "2024 INSC 554 (*MADA v SAIL*) 9-judge bench decision upholding State mineral taxation rights and its massive revenue impact on mineral-rich states like MP; 16th Finance Commission consultations with state governments (2024-2025).",
        "mp": "Madhya Pradesh financial federalism: Revenue from mineral wealth (coal in Singrauli, manganese in Balaghat, limestone, diamonds in Panna) strengthened post *MADA* ruling; 15th Finance Commission horizontal share of MP is 7.85% (fourth largest among all States after UP, Bihar, WB).",
        "story": "The Historic Overruling of India Cement: For 35 years, mineral-rich States like Madhya Pradesh, Jharkhand, and Odisha were told by the Supreme Court (*India Cement* 1990) that royalty was a tax, and therefore States could not levy taxes on their own minerals. On 25 July 2024, a 9-judge Constitution Bench led by CJI D.Y. Chandrachud corrected this historic error, ruling 8 to 1 that royalty is consideration paid to the mineral owner, not a tax, restoring sovereign taxation power under Entry 50 to State assemblies and unlocking billions in development revenue!",
        "traps": "Exam Trap: Under Article 252, when two or more States request Parliament to pass a law on a State subject, the law applies ONLY to those States (and others that adopt it). Crucially, such a law CANNOT be amended or repealed by the State Legislature; it can ONLY be amended or repealed by PARLIAMENT!"
    },
    "20-inter-state-relations.html": {
        "title": "Inter-State Relations, and the Water That Leaves the Constitution's Hands",
        "subtopics": [
            "Cooperative Federalism Machinery: Full Faith and Credit Clause (Article 261), Inter-State River Water Disputes (Article 262), Inter-State Council (Article 263)",
            "Full Faith and Credit (Article 261): Public acts, records, and judicial proceedings of Union and every State receive full faith throughout India",
            "Inter-State Water Disputes (Article 262): Parliament may by law provide for adjudication of disputes relating to waters of inter-state rivers or valleys; Parliament may exclude Supreme Court and all courts from jurisdiction!",
            "Inter-State River Water Disputes Act 1956: Adjudication through ad-hoc Tribunals (Narmada Water Disputes Tribunal, Godavari Tribunal, Krishna Tribunal, Cauvery Tribunal)",
            "Inter-State Council (Article 263): Presidential order establishing advisory council on Centre-State and inter-state inquiries; established in 1990 on Sarkaria Commission recommendation; chaired by Prime Minister, members include all Chief Ministers",
            "Zonal Councils: Statutory bodies created by States Reorganisation Act 1956 (Northern, Central, Eastern, Western, Southern); North-Eastern Council created by separate Act in 1971; Central Zonal Council includes Madhya Pradesh, Uttar Pradesh, Uttarakhand, Chhattisgarh; chaired by Union Home Minister",
            "Inter-State Trade and Commerce: Part XIII (Articles 301 to 307); freedom of trade, commerce, and intercourse throughout India; reasonable restrictions under Articles 302-305."
        ],
        "facts": "Article 262(2) expressly allows Parliament to oust jurisdiction of Supreme Court in river water disputes; NWDT (Narmada Water Disputes Tribunal) constituted in 1969 under Justice V. Ramaswami, award delivered in 1979 allocating 18.25 MAF to MP, 9.00 MAF to Gujarat, 0.50 MAF to Rajasthan, 0.25 MAF to Maharashtra; Central Zonal Council headquarters at Prayagraj (Allahabad) / New Delhi; Inter-State Council meets at least thrice a year (in principle) but meetings are convened periodically.",
        "current": "Ken-Betwa River Interlinking Project: Historic tripartite agreement signed in March 2021 between Jal Shakti Ministry, MP, and UP; Phase I environmental clearances, funding formula (90:10 Centre:State), and water-sharing mechanics.",
        "mp": "Narmada River: Lifeline of Madhya Pradesh; Narmada Valley Development Authority (NVDA); Sardar Sarovar Dam displacement, rehabilitation, and Supreme Court orders in *Narmada Bachao Andolan v Union of India* (2000 & 2005); Ken-Betwa link connecting Bundelkhand region.",
        "story": "Why the Supreme Court Was Evicted from River Basins: In the Constituent Assembly, framers knew that river water disputes between provinces were emotionally explosive and politically volatile. If ordinary courts heard these disputes, litigation would drag on for decades with endless injunctions and stays. Therefore, the framers wrote Article 262, the ONLY article in the Constitution that deliberately strips the Supreme Court of its appellate power and directs disputes to specialized independent tribunals!",
        "traps": "Exam Trap: Zonal Councils are STATUTORY bodies established under the States Reorganisation Act 1956, NOT constitutional bodies! The North-Eastern Council was established by a separate statute (North-Eastern Council Act 1971). Inter-State Council under Article 263 IS a constitutional body."
    },
    "21-local-government.html": {
        "title": "Local Government, and the Village That Was Written In (73rd & 74th Amendments)",
        "subtopics": [
            "Evolution of Panchayati Raj: Article 40 (Gandhian DPSP); Balwant Rai Mehta Committee (1957, recommended 3-tier system; Rajasthan first state in Nagaur on 2 Oct 1959, followed by Andhra Pradesh)",
            "Subsequent Committees: Ashok Mehta Committee (1977, 2-tier system, political party participation), G.V.K. Rao Committee (1985, 'grass without roots'), L.M. Singhvi Committee (1986, constitutional recognition)",
            "The 73rd Constitutional Amendment Act 1992: Inserted Part IX (Articles 243 to 243O) and Eleventh Schedule (29 functional subjects)",
            "Three-Tier Structure: Gram Panchayat (village), Panchayat Samiti / Janpad (intermediate), Zilla Parishad (district); flexibility for states below 20 lakh population to omit intermediate tier",
            "Gram Sabha (Article 243A): Village assembly of all registered voters, foundation of participatory democracy",
            "Mandatory vs Voluntary Provisions: Mandatory: Gram Sabha, 3-tier structure, direct election of members, indirect election of chairpersons at intermediate/district levels, 21 years minimum age, 5-year fixed term, mandatory fresh elections within 6 months of dissolution, reservation for SCs/STs in proportion to population, minimum 1/3rd reservation for women, State Election Commission, State Finance Commission",
            "Voluntary Provisions: Voting rights to MPs/MLAs in panchayats, reservation for backward classes (OBCs), financial powers to levy taxes, devolving 29 subjects",
            "State Election Commission (Article 243K): Independent constitutional body, State Election Commissioner appointed by Governor, removal like High Court judge; conduct of all panchayat and municipality elections",
            "State Finance Commission (Article 243I): Constituted every 5 years by Governor to review financial position and recommend distribution of net proceeds of taxes, duties, tolls, and grants-in-aid",
            "The 74th Constitutional Amendment Act 1992: Inserted Part IXA (Articles 243P to 243ZG) and Twelfth Schedule (18 functional subjects); Three types of urban local bodies: Nagar Panchayat (transitional area), Municipal Council (smaller urban area), Municipal Corporation (larger urban area)",
            "Wards Committees (Article 243S), District Planning Committee (Article 243ZD), Metropolitan Planning Committee (Article 243ZE)",
            "Bar to interference by courts in electoral matters (Articles 243O and 243ZG)",
            "Madhya Pradesh Leadership: Madhya Pradesh was the FIRST STATE IN INDIA to conduct elections under the 73rd Amendment in 1994; MP Panchayati Raj Avam Gram Swaraj Adhiniyam 1993; MP was first state to provide 50% reservation for women in local bodies (2007)."
        ],
        "facts": "Article 243D mandates 1/3rd women reservation (MP raised to 50%); Article 243E fixes 5-year tenure; if dissolved early, elections must be held within 6 months, and reconstituted panchayat serves ONLY for remainder of term; Article 243K SEC is completely separate from ECI under Art 324; Eleventh Schedule has 29 subjects; Twelfth Schedule has 18 subjects; District Planning Committee under Art 243ZD consolidates plans of both panchayats and municipalities.",
        "current": "Recent 2024-2026 local body election litigation regarding OBC reservation compliance with the Supreme Court's 'Triple Test' formula (*Vikas Kishanrao Gawali* 2021 / MP local body orders 2022).",
        "mp": "MP Local Governance Architecture: 52 Zilla Panchayats (now 55 corresponding to districts), 313 Janpad Panchayats, over 23,000 Gram Panchayats; 16 Municipal Corporations (Nagar Nigam: Bhopal, Indore, Jabalpur, Gwalior, etc.), 99 Municipal Councils (Nagar Palika), 298 Nagar Parishads; MP State Election Commission (Nirvachan Bhavan, Bhopal) established Feb 1994; First State Election Commissioner: N.B. Lohani.",
        "story": "The Historic Gandhi-Ambedkar Debate: Why were Panchayats placed only in non-justiciable Part IV (Article 40) in 1950 instead of being made mandatory? Because Dr. Ambedkar held deep reservations, famously stating in the Constituent Assembly: 'What is the village but a sink of localism, a den of ignorance, narrow-mindedness and communalism? I am glad that the Draft Constitution has discarded the village and adopted the individual as its unit.' Only in 1992, through the 73rd Amendment, were mandatory democratic safeguards (SC/ST reservation, women reservation, State Election Commission) built to ensure panchayats became instruments of social liberation rather than feudal dominance.",
        "traps": "Exam Trap: If a Panchayat is dissolved before its 5-year term, the newly elected Panchayat continues ONLY for the remainder of the period, NOT for a fresh 5 years (Article 243E(4))! However, if the remaining period is less than 6 months, no election is necessary. State Election Commissioner can be removed ONLY on like grounds and manner as a High Court judge (Article 243K(2))."
    }
}

def expand_all():
    path = "prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    for fname, data in detailed_inst_part2.items():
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
    expand_all()
