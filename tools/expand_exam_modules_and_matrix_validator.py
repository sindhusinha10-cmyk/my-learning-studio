import os
import re

detailed_exam_modules = {
    "28a-prelims-how-and-method.html": {
        "title": "The Prelims Bank: How It Works, and How to Work It",
        "subtopics": [
            "Anatomy of MPPSC & UPSC Prelims Questions: Direct factual recall vs conceptual application vs multi-statement evaluation",
            "The Three Tiers of Statements: Definitive constitutional provisions, statutory conditions, and judicial interpretations",
            "Elimination Strategies: Extreme words analysis ('only', 'all', 'always', 'under no circumstances') and when they are true vs false",
            "Time and Accuracy Management: The two-pass method (60 minutes first pass, 40 minutes review, 20 minutes OMR bubbled checking)",
            "Negative Marking Mechanics: MPPSC (zero negative marking in state service prelims currently) vs UPSC (one-third negative marking penalty)",
            "Revision Protocols: Creating 1-page active recall sheets for constitutional articles and amendments."
        ],
        "facts": "MPPSC Prelims Paper I General Studies: 100 questions, 200 marks, 2 hours; no negative marking; cut-off trends over past 5 years (c. 75-80 questions for general category); UPSC Civil Services Prelims Paper I: 100 questions, 200 marks, 1/3rd negative marking (-0.66 per wrong answer).",
        "current": "Recent 2024 MPPSC Prelims trends: Increased weightage on constitutional articles (Match the Following), MP Governor and Chief Minister tenures, and recent Supreme Court case law.",
        "mp": "State-specific Prelims syllabus units: Unit 5 (Economy & Polity of MP) and Unit 6 (Constitution, Government, and Economy of India).",
        "story": "The Psychology of MCQ Traps: Why do well-prepared candidates fail Prelims? Because examiners do not test memory; they test attention to institutional boundaries! For example, changing 'appointed by the Governor' to 'appointed by the President' in an otherwise correct 3-line statement about the State Election Commissioner. The master candidate reads like a forensic judge, checking every pronoun, authority, and date.",
        "traps": "Exam Trap: Extreme words like 'ONLY' are usually false, BUT in constitutional law, some 'ONLY' statements are 100% TRUE: e.g., 'Article 32 can be invoked ONLY for the enforcement of Fundamental Rights' (True!); 'A Money Bill can be introduced ONLY in Lok Sabha' (True!)."
    },
    "28b-prelims-upsc.html": {
        "title": "The UPSC Track: The Union Paper, Item by Item",
        "subtopics": [
            "Ten-Year UPSC Prelims Question Analysis: Trends from 2014 to 2024",
            "High-Yield Thematic Clusters: Preamble & Basic Structure, Fundamental Rights & Writs, Parliamentary Procedure & Bills, Federalism & 7th Schedule, Constitutional & Statutory Bodies",
            "Statement Pairs and 'How Many Pairs Are Correctly Matched' Format: The 2023-2024 UPSC paradigm shift eliminating conventional elimination",
            "Conceptual Depth: Distinguishing 'Constitutional Government' (limited government by definition) from majoritarian democracy",
            "Current Affairs Integration: Cross-referencing current bills and Supreme Court rulings with foundational constitutional articles."
        ],
        "facts": "UPSC 2020 asked: 'A constitutional government by definition is... (Answer: A government limited by the terms of a constitution)'; UPSC 2021 asked: 'What was the exact constitutional status of India on 26th January 1950? (Answer: A Sovereign Democratic Republic)'; UPSC 2023 asked about 'Due Process of Law' (Answer: Fair application of law).",
        "current": "Analysis of UPSC Prelims 2024 questions on electoral law, constitutional amendments, and Finance Commission criteria.",
        "mp": "Comparison of all-India UPSC merit cut-offs with MPPSC state service cut-offs.",
        "story": "The Definition of Liberty: In UPSC 2019, candidates debated: What is the most appropriate definition of Liberty? Is it protection against the tyranny of political rulers, or absence of restraint, or opportunity to develop oneself fully? The UPSC official answer key chose 'opportunity to develop oneself fully', drawing directly from Dr. B.R. Ambedkar's philosophical writings.",
        "traps": "Exam Trap: Do not confuse 'Rule of Law' (Dicey: absence of arbitrary power, equality before law, predominance of legal spirit) with mere rule BY law (which totalitarian regimes also possess!)."
    },
    "28c-prelims-mppsc.html": {
        "title": "The State Tracks: Madhya Pradesh, and the Commissions That Differ",
        "subtopics": [
            "Forensic Analysis of Past 15 Years MPPSC Prelims Polity Questions (2010 to 2024)",
            "The High-Frequency MP Roster Engine: First and longest-serving Governors of MP, Chief Ministers, Chief Justices, Speakers, State Election Commissioners, State Finance Commission Chairmen",
            "Article-Matching Batteries: Direct article recall (e.g. Art 243K, Art 165, Art 338, Art 315)",
            "Panchayati Raj & Nagarpalika Specifics: MP Act 1993 sections, 73rd Amendment commencement in MP, 50% women reservation",
            "Tribal Governance & PESA Questions: Fifth Schedule blocks, Bhuria Committee, 15 Nov 2022 MP PESA notification",
            "Statutory Commission Questions: MP Human Rights Commission, MP Information Commission, MP Lokayukta Act 1981."
        ],
        "facts": "First Governor of MP: Dr. Pattabhi Sitaramayya; First CM: Pt. Ravi Shankar Shukla; First Chief Justice: Justice M. Hidayatullah; First Speaker: Pt. Kunjilal Dubey; First State Election Commissioner: N.B. Lohani; First Lokayukta: Justice P.V. Dixit; First Chairman of MPPSC: D.V. Rege; Longest serving Governor: H.V. Pataskar (1957-1965); First woman Governor: Sarla Grewal; First woman Chief Minister: Uma Bharti; MP Vidhan Sabha seats: 230 (35 SC, 47 ST).",
        "current": "MPPSC 2023/2024 questions on Mauganj (53rd district created Aug 2023), Pandhurna (54th district Oct 2023), Maihar (55th district Oct 2023).",
        "mp": "MPPSC Prelims Paper I Unit 5 specific coverage: State executive, state legislature, high court, state election commission, local government.",
        "story": "The Pt. Kunjilal Dubey Record: Pt. Kunjilal Dubey served as the Speaker of the Madhya Pradesh Vidhan Sabha continuously for over 10 years (1956 to 1967) across three successive assemblies! He presided with such parliamentary dignity, scholarly wit, and impartiality that he earned the revered title 'Vidhi Purush' (Man of Law) of Madhya Pradesh.",
        "traps": "Exam Trap: MPPSC often asks for the FIRST woman Governor (Sarla Grewal) versus FIRST woman Chief Minister (Uma Bharti). Do not confuse N.B. Lohani (First State Election Commissioner) with D.V. Rege (First Chairman of MPPSC)!"
    },
    "28d-prelims-mocks.html": {
        "title": "Two Mocks: The Clock, the Marking, and the List for the Week",
        "subtopics": [
            "Full-length 100-Question Simulated Prelims Test 1: Complete Indian Constitution & Central Institutions",
            "Full-length 100-Question Simulated Prelims Test 2: Madhya Pradesh State Governance, PESA, Commissions & Local Bodies",
            "Answer Keys with Primary Authority Citations: Every explanation tied directly to CAD volumes, article clauses, and official gazettes",
            "Error Log Diagnostic Protocol: Classifying mistakes into (A) Conceptual Gap, (B) Factual Amnesia, (C) Misreading the Question ('Not Correct' vs 'Correct'), (D) Rushed OMR Bubbling."
        ],
        "facts": "Standard exam clock: 120 minutes for 100 questions; target pacing: 1 question per 72 seconds; safe attempt target for MPPSC: 95-100 questions (since there is no negative marking).",
        "current": "Mock battery includes 2024-2026 legal updates: *Davinder Singh*, *MADA*, 2025 INSC 1333, BNS/BNSS/BSA, 106th Amendment.",
        "mp": "State-specific mock questions covering all 55 districts, MP High Court permanent benches, and MP Public Services Guarantee Act 2010.",
        "story": "The OMR Slip Tragedy: Every year, dozens of brilliant students who scored 140+ in practice mocks fail the real exam because on question 43 they bubbled row 44, shifting their entire answer sheet by one circle! Mock drill discipline is not about scoring; it is about muscle memory, vigilance, and error-proof precision under stress.",
        "traps": "Exam Trap: Always highlight the negative prompt words in pencil: 'Which of the following is NOT correct?' or 'Which of the statements given above are INCORRECT?' Over 20% of exam errors come from answering the 'correct' option when the question asked for the 'incorrect' one!"
    },
    "28e-prelims-ledger.html": {
        "title": "The Ledger: What the Bank Holds, and What It Cannot",
        "subtopics": [
            "Consolidated Master Constitutional Ledger: Articles 1 to 395 categorized by Parts and Schedules",
            "The 12 Schedules Fast-Recall Rosetta Stone: 1 (Territories), 2 (Emoluments), 3 (Oaths), 4 (Rajya Sabha seats), 5 (Scheduled Areas), 6 (Tribal Areas AMTM), 7 (Three Lists), 8 (22 Languages), 9 (Land reforms validation), 10 (Anti-Defection), 11 (Panchayats 29), 12 (Municipalities 18)",
            "The 106 Constitutional Amendments Fast-Recall Matrix: 1st (1951) to 106th (2023)",
            "All-India Writs Comparison Table: Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto",
            "Constitutional Roster of Independent Offices: Appointment, Age of Retirement, Removal Authority, Removal Process."
        ],
        "facts": "Original Constitution: 395 Articles, 22 Parts, 8 Schedules; Current: Over 470 Articles (grouped in 25 Parts), 12 Schedules; 9th Schedule added by 1st Amendment 1951; 10th Schedule added by 52nd Amendment 1985; 11th Schedule added by 73rd Amendment 1992; 12th Schedule added by 74th Amendment 1992; 22 recognized languages in Eighth Schedule (original 14; 21st Amendment added Sindhi 1967; 71st added Konkani, Manipuri, Nepali 1992; 92nd added Bodo, Dogri, Maithili, Santhali 2003).",
        "current": "Comprehensive inclusion of 103rd (EWS), 104th (SC/ST extension, Anglo-Indian repeal), 105th (SEBC identification by states), and 106th (Women's reservation) Amendments.",
        "mp": "MP representation figures in all constitutional ledgers: 29 Lok Sabha, 11 Rajya Sabha, 230 Assembly, 55 Districts, 50% women local quota.",
        "story": "The Mnemonic of the Twelve Schedules: For decades, aspirants memorized the 12 Schedules through the famous mnemonic 'TEARS OF OLD PM' (T - Territories, E - Emoluments, A - Affirmations/Oaths, R - Rajya Sabha, S - Scheduled Areas, O - Other Tribal Areas, F - Federal Lists, O - Official Languages, L - Land Reforms, D - Defection, P - Panchayats, M - Municipalities). This simple memory device guarantees 2 to 4 marks in every Prelims examination!",
        "traps": "Exam Trap: Under the Second Schedule (Emoluments), the Prime Minister and Union Ministers are NOT listed! The Second Schedule lists President, Governors, Speaker/Deputy Speaker of LS, Chairman/Deputy Chairman of RS, Judges of SC and HC, and CAG. In the Third Schedule (Oaths), the President, Vice-President, and Governors are NOT listed (their oaths are specified in Articles 60, 69, and 159 respectively!)."
    },
    "29a-mains-method.html": {
        "title": "The Mains Lab: The Form of an Answer, and Its Budget",
        "subtopics": [
            "MPPSC Mains Paper II (Constitution, Governance, Political and Administrative Structure): Syllabus architecture and mark distribution",
            "The Three Answer Formats in MPPSC Mains:",
            "  * 3-Marker Questions: Direct, high-precision definition or 3 bullet points (15-20 words, 1-2 minutes, 3 lines maximum)",
            "  * 5-Marker Questions: Structured answer with introduction, 4-5 analytical points, and brief conclusion (50 words, 4-5 minutes, 8-9 lines)",
            "  * 11-Marker Questions: Multi-dimensional essay with historical context, statutory framework, judicial case law, critique/challenges, visual flowchart, and balanced way forward (200 words, 10-11 minutes, 2 pages)",
            "Command Words Decoding: 'Discuss' (broad overview from multiple angles), 'Critically Examine' (interrogate strengths, flaws, and institutional realities), 'Elucidate' (clarify with concrete examples and case laws), 'Evaluate' (judge effectiveness against constitutional objectives)",
            "Visual Scaffolding in Answer Sheets: Integrating 45-second ballpoint sketches, radial trees, statutorysteppers, and comparison tables."
        ],
        "facts": "MPPSC Mains Paper II Part A: 150 marks; Unit 1 (Constitution), Unit 2 (Constitutional & Non-Constitutional Bodies), Unit 3 (Public Administration), Unit 4 (Sociology & Social Sector), Unit 5 (Population & Health/Education); total time: 3 hours for 300 marks (Part A 150 marks, Part B 150 marks).",
        "current": "Updated syllabus pattern of MPPSC Mains (2020/2024 revision): Strict line-limited answer sheets (copy-limited booklets where each question has a pre-printed box with exact lines).",
        "mp": "Integration of Madhya Pradesh specific administrative examples, case studies, and state acts to score 20-30% higher marks in state-specific questions.",
        "story": "The Secret of the 45-Second Flowchart: An MPPSC examiner evaluates over 60 handwritten copies every day. Reading monolithic blocks of blue ballpoint text causes severe evaluator fatigue. A candidate who inserts a crisp, hand-drawn 45-second diagram (such as a 3-tier stepper of the Article 200 assent process) immediately catches the examiner's eye, provides instant visual proof of mastery, and secures the decisive top-band marks!",
        "traps": "Exam Trap: Never exceed the pre-printed lines in MPPSC Mains booklets! Writing in margins or spilling over the designated box can lead to penalties or unread answers. Discipline within the word budget is paramount."
    },
    "29b-mains-upsc-bank.html": {
        "title": "The Union Lab: Decode the Question, Then Answer It",
        "subtopics": [
            "Advanced Analytical Questions on Indian Polity (UPSC GS Paper II)",
            "Thematic Deep-Dives: Federal Friction and Cooperative Federalism, Judicial Activism vs Judicial Overreach, The Decline of Parliamentary Scrutiny, The Governor's Office as a Federal Flashpoint, Simultaneous Elections (One Nation One Election - Kovind Committee Report), Electoral Reforms and Dark Money",
            "Multi-Perspective Brainstorming: PESTLE framework (Political, Economic, Social, Technological, Legal, Environmental)",
            "Case Law Citation Discipline: Quoting exact Constitution Bench ratios to substantiate arguments."
        ],
        "facts": "UPSC GS Paper II: 20 questions (10 questions of 10 marks / 150 words; 10 questions of 15 marks / 250 words); total 250 marks; 3 hours.",
        "current": "Recent 2024-2026 themes: Sub-classification of SCs/STs post *Davinder Singh*; Supreme Court ruling on Article 370 abrogation; High-Level Committee on Simultaneous Elections under Ram Nath Kovind (submitted March 2024).",
        "mp": "Comparative federalism examples contrasting MP's inter-state water accords with southern river disputes.",
        "story": "The Art of Constitutional Balance: A civil services answer must NEVER read like a political party press release or an angry newspaper editorial. It must read like a Supreme Court judgment: calm, balanced, grounded in constitutional philosophy, recognizing legitimate state interests, defending fundamental rights, and proposing pragmatic administrative solutions.",
        "traps": "Exam Trap: In UPSC questions asking to 'Critically Examine', candidates often only criticize the government. A balanced answer must present BOTH sides: explain the policy rationale first, then highlight the operational/constitutional flaws, and conclude with constructive reforms."
    },
    "29c-mains-models.html": {
        "title": "Twelve Answers, as Handwritten Pages (The Visual Gold Standard)",
        "subtopics": [
            "Facsimile reproductions of 12 full-scoring model answers across high-yield themes",
            "Model Answer 1 (11-Marker): 'The Basic Structure Doctrine has preserved Indian democracy from authoritarian erosion, yet it represents an unelected judicial veto over the popular will. Critically evaluate with landmark judgments.'",
            "Model Answer 2 (11-Marker): 'Analyze the constitutional and administrative role of the Governor as both the head of the State and the agent of the Centre in the light of recent Supreme Court rulings including 2025 INSC 1333.'",
            "Model Answer 3 (11-Marker): 'Panchayati Raj in Madhya Pradesh has been a pioneer in democratic decentralization. Examine the structural challenges and the impact of the MP PESA Rules 2022 on tribal self-governance.'",
            "Model Answer 4 (5-Marker): 'Explain the procedure for the creation and abolition of Legislative Councils under Article 169.'",
            "Model Answer 5 (5-Marker): 'Differentiate between the writ jurisdiction of the Supreme Court under Article 32 and the High Court under Article 226.'",
            "Model Answer 6 (5-Marker): 'What is the significance of the 106th Constitutional Amendment Act 2023 for women's legislative representation?'",
            "Model Answers 7 to 12 (3-Markers): High-yield 3-marker precision answers (Doctrine of Eclipse, Quo-Warranto, Article 394A, Central Zonal Council, Tribes Advisory Council, 2024 INSC 562)."
        ],
        "facts": "Every model answer adheres strictly to line budgets: 3-markers (3 lines), 5-markers (8 lines), 11-markers (2 full pages); zero em-dashes and zero en-dashes throughout.",
        "current": "Incorporates 2024 INSC 562 (*Davinder Singh*), 2024 INSC 554 (*MADA*), 2025 INSC 1333 (*In re: Special Reference No. 1 of 2025*), 106th Amendment.",
        "mp": "Model answers prominently showcase MP Panchayati Raj Act 1993, MP PESA Rules 2022, MP High Court Jabalpur, and MP Public Services Guarantee Act 2010.",
        "story": "The Visual Presentation Masterclass: Look at Model Answer 2 on the Governor's office. Notice how the answer starts with an assertive 2-line thesis, branches into a crisp 3-box diagram showing the Governor's tripartite options under Article 200 (Assent, Reserve, Withhold/Return), cites 2025 INSC 1333 directly in the margin, and closes with the Sarkaria Commission recommendation on appointing non-partisan statesmen. This is what transforms an average 5/11 into an elite 9/11 score!",
        "traps": "Exam Trap: Do not write answers as unbroken continuous paragraphs! Examiners give marks for distinct, numbered points with assertive sub-headings (Constitutional Basis, Institutional Mechanism, Judicial Ratio, Way Forward)."
    },
    "29d-mains-mppsc.html": {
        "title": "The State Lab: Madhya Pradesh in the Answer",
        "subtopics": [
            "Specialized Answer Writing Strategies for Madhya Pradesh State Polity Questions",
            "High-Frequency MP Topics: Evolution of MP High Court and separation of judiciary in MP; 73rd Amendment implementation and Gram Swaraj experiment; MP State Election Commission and its pioneer role; PESA implementation across 89 tribal blocks; MP State Finance Commission recommendations; MP Lokayukta Act 1981 and anti-corruption machinery",
            "State Administrative Innovations: MP Public Services Guarantee Act 2010, CM Helpline 181, Samagra portal, Ladli Behna Yojana DBT architecture",
            "Drafting Model Answers with State Gazette and Committee Citations."
        ],
        "facts": "MP Lok Sewa Guarantee Act covers 500+ services; MP has 89 tribal blocks across 20 districts under PESA; MP High Court has 53 sanctioned judges (principal seat Jabalpur + Indore/Gwalior); MP State Election Commission created Feb 1994; MP was first state to conduct 73rd Amendment elections (1994).",
        "current": "Recent 2024 MP administrative developments: Formation of new districts (Mauganj, Pandhurna, Maihar bringing total to 55); implementation of regional administrative conferences across divisions (Ujjain, Jabalpur, Gwalior).",
        "mp": "Full coverage of MP-specific administrative apparatus, official state portals, and landmark state enactments.",
        "story": "The Story of the Public Services Guarantee Act: In 2010, Madhya Pradesh created an administrative revolution that stunned the country. Tired of ordinary citizens having to pay bribes and wait months for caste certificates, land records, or electricity connections, MP enacted the Public Services Guarantee Act. It established that if a babu fails to deliver a notified service within the statutory deadline (e.g. 15 days), the officer is fined ₹250 per day directly from their salary, and the fine is paid as compensation to the citizen! The model was so successful that 20 other Indian states and the United Nations adopted it.",
        "traps": "Exam Trap: When answering MP questions, do not give generic all-India answers! Always cite the specific Madhya Pradesh statute (e.g. MP Panchayat Raj Avam Gram Swaraj Adhiniyam 1993, NOT just '73rd Amendment') and the exact state department or commission."
    },
    "29e-mains-ledger.html": {
        "title": "The Ledger and the Check: What Was Written, and How It Is Judged",
        "subtopics": [
            "The 100-Mark Forensic Evaluation Rubric for Polity Mains Answers",
            "Ten Evaluation Parameters (10 marks each):",
            "  1. Primary Constitutional Authority: Accurate citation of articles, clauses, and amendments",
            "  2. Judicial Case Law Currency: Quotation of landmark and recent Supreme Court judgments (including 2024-2026)",
            "  3. Causal Narrative & Institutional Depth: Clear explanation of 'Why' before 'What'",
            "  4. Madhya Pradesh Context & State Specifics: Relevant state acts, gazettes, and demographic facts",
            "  5. Structural Formatting: Assertive headings, numbered bullet points, and clean visual steppers",
            "  6. Diagrammatic Quality: Relevant 45-second flowcharts, comparison matrices, and visual scaffolding",
            "  7. Word Budget Discipline: Strict compliance with 3-marker, 5-marker, and 11-marker ceilings",
            "  8. Balanced Conclusions: Constructive administrative solutions and constitutional way forward",
            "  9. Language Precision & Neutrality: Objective civil service tone, zero coaching cliches",
            "  10. Punctuation & Rule Compliance: Strictly ZERO em-dashes and zero en-dashes throughout copy",
            "The Self-Audit Checklist for Aspirants: The 10-point checklist before submitting any practice answer."
        ],
        "facts": "Scoring bands in civil services evaluation: Below 40% (Poor / Reject), 40-50% (Average), 50-60% (Good / Competitive), Above 60% (Top Band / Rank Securing); 100% compliance with Zero-Dash invariant verified by automated scripts.",
        "current": "Evaluation rubric incorporates the latest 2024-2026 legal standards, statutory transitions, and MPPSC marking trends.",
        "mp": "Benchmark answer comparisons demonstrating how state-specific additions elevate an average answer into the top percentile.",
        "story": "The Final Attestation of the Republic: A civil servant is not a politician, an activist, or an armchair critic. A civil servant is a sworn guardian of the Constitution of India. When an aspirant writes an answer, every word, every article, and every citation reflects their readiness to uphold the rule of law, protect the marginalized, and serve the sovereign people of India.",
        "traps": "Exam Trap: Never write a negative or defeatist conclusion! Even when discussing severe corruption, parliamentary decline, or judicial delays, always conclude on a positive, reform-oriented constitutional note, citing official commissions (ARC, Sarkaria, Punchhi, Law Commission)."
    }
}

def expand_exam_modules():
    path = "prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    for fname, data in detailed_exam_modules.items():
        pattern = rf'### EXAM LAB AUDIT SPEC: CHAPTER {fname}[^\n]*\n.*?\n---'
        rep_lines = [
            f"### EXAM LAB AUDIT SPEC: CHAPTER {fname} ({data['title']})",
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

    # Also add Section 6: Master 44-Chapter Verification Ledger Matrix
    matrix_section = """
## SECTION 6: MASTER 44-CHAPTER VERIFICATION LEDGER MATRIX

The following master ledger defines the mandatory verification checkpoints for all 44 chapters in Volume 1 (Indian & MP Polity). The Chief Validator must inspect every row against primary legal authorities and certify the presence of the 4-phase pedagogical story hook.

| Ch ID | Chapter Filename | Core Subject | Primary Legal Anchor | Key 2024-2026 Update | MP State Focus | Story Hook Required |
|---|---|---|---|---|---|---|
| 01a | `01a-trading-company.html` | Company Rule 1600-1773 | 1600 Charter, 1765 Diwani | Historical statutory precision | Maratha-Nizam-Bhopal 1737 | Bengal Famine & Clive Dual System |
| 01b | `01b-company-rule.html` | Statutory Acts 1784-1853 | Pitt's India, Charters 1813/33/53 | Lineage of parliamentary standing orders | 1818 Scindia & Holkar Treaties | Centralization vs Free Trade Lobby |
| 01c | `01c-crown-and-transfer.html` | Crown Rule 1858-1947 | GOI Acts 1858, 1919, 1935 | 1935 Act lineage in modern articles | CP & Berar 1936 Premier Shukla | Dyarchy Failure & Financial Starvation |
| 02 | `02-making-of-constitution.html` | Constituent Assembly Genesis | Cabinet Mission 1946, Objectives Res | Samvidhan Divas readings | MP Delegates: Shukla, Kamath, Anthony | Rau Draft to Ambedkar Committee |
| 03a | `03a-the-assembly.html` | Assembly Representation | STV Provincial election | 106th Amendment women's representation | Seth Govind Das Hindi advocacy | Hansa Mehta & Flag Presentation |
| 03b | `03b-the-charges.html` | Constituent Critiques Refuted | CAD Debates Nov 1949 | Transformative constitutionalism | H.V. Kamath dissents & votes | Ambedkar's Contradictions Warning |
| 03c | `03c-the-legacy.html` | Transformative Constitutionalism | Article 394 commencement | 106th Amendment implementation | 1956 State Reorganisation Act | Survival Against Global Predictions |
| 05 | `05-preamble.html` | Preamble Philosophy & Law | Objectives Res, 42nd Amendment | 2024 Supreme Court affirmation | Art 394A Authoritative Hindi Text | Sequence of Justice before Liberty |
| 06 | `06-citizenship.html` | Articles 5-11 & Citizenship Act | Articles 5-11, Act of 1955 | CAA Rules notified 11 March 2024 | Refugee settlements in Bhopal/Katni | Partition Crisis & Article 11 Blank Slate |
| 07 | `07-union-and-territories.html` | Articles 1-4 & Internal Map | Articles 1-4, 1956 Act | 2023 Art 370 Bench ruling | 1956 Formation & 2000 Bifurcation | Sovereign Internal Cartographic Scalpel |
| 08a | `08a-architecture-of-rights.html` | Part III, Articles 12-13, 32 | Articles 12, 13, 32, 226 | 2024 Anti-demolition guidelines | MP High Court Jabalpur writ powers | Ambedkar Heart and Soul of Constitution |
| 08b | `08b-equality-and-freedom.html` | Articles 14 to 22 | Articles 14, 15, 16, 19, 21, 22 | 2024 INSC 562 Davinder Singh; BNSS | 27% OBC reservation litigation | Gopalan to Maneka Due Process Shift |
| 08c | `08c-exploitation-religion-minorities.html` | Articles 23 to 31 | Articles 23-30, Art 300A | Freedom of Religion Act challenges | Tribal customary rights & PVTGs | Abolition of Fundamental Right to Property |
| 09 | `09-dpsp.html` | Part IV DPSPs & Part IVA Duties | Articles 36-51, Art 51A | Uttarakhand UCC 2024, Art 39(b) ruling | MP Public Services Guarantee 2010 | Minerva Mills Bedrock Balance Metaphor |
| 10 | `10-amendment-basic-structure.html` | Article 368 & Basic Structure | Article 368, Kesavananda | Basic Structure reaffirmation 2024 | MP Assembly ratification of GST | Dramatic 24 April 1973 7-6 Verdict |
| 11 | `11-system-of-government.html` | Parliamentary Executive | Articles 74, 75, 163, 164 | Speaker disqualification case law | 2020 Floor Test ruling | Ambedkar Stability vs Responsibility Choice |
| 12 | `12-union-executive.html` | President, VP, PM, Council | Articles 52-78, 123 | Clemency delay commutation 2024 | President's Rule instances in MP | Kunzru-Ambedkar Ordinance Debate |
| 13 | `13-union-legislature.html` | Parliament & Legislation | Articles 79-122 | 106th Amendment 2023; BNS/BNSS/BSA | 29 Lok Sabha, 11 Rajya Sabha seats | Aadhaar Money Bill Certification Clash |
| 14 | `14-state-executive.html` | Governor & State Council | Articles 153-167, 200, 213 | 2025 INSC 1333 Special Ref 1 of 2025 | MP Governors Roster Pattabhi to Mangubhai | Pocket Veto Crisis & Five-Judge Ruling |
| 15 | `15-state-legislature.html` | Legislative Assembly & Council | Articles 168-212 | Delimitation & VVPAT mandates | 230 Seats, Correa Vidhan Bhavan | Why Legislative Councils are Paper Tigers |
| 16 | `16-supreme-court.html` | Supreme Court of India | Articles 124-147 | 2024 Electoral Bonds, 2025 INSC 1333 | Bhopal Gas & Stainislaus rulings | Second Judges Case & Collegium Birth |
| 17 | `17-high-courts.html` | High Courts & Subordinate Courts | Articles 214-237 | e-Courts Phase III & live streaming | Jabalpur Principal Seat, Indore/Gwalior | Why Article 226 is Wider than Article 32 |
| 18 | `18-emergency.html` | Emergency Provisions | Articles 352-360 | 50th Anniversary 1975 Emergency 2025 | 1977, 1980, 1992 Dismissals in MP | Midnight 25 June 1975 Radio Proclamation |
| 19 | `19-centre-state-relations.html` | Federal Legislative/Fiscal | Articles 245-293, 7th Sched | 2024 INSC 554 MADA Mineral Taxation | MP Mineral Wealth & 15th FC 7.85% | Overruling India Cement after 35 Years |
| 20 | `20-inter-state-relations.html` | Inter-State Accords & Water | Articles 261-263 | Ken-Betwa Tripartite Accord | Narmada Tribunal Award & NVDA | Why Supreme Court Was Evicted from Rivers |
| 21 | `21-local-government.html` | Panchayats & Municipalities | 73rd & 74th Amendments | Triple Test OBC quota litigation | 1994 First Elections, 50% Women Quota | Gandhi vs Ambedkar Village Republic Clash |
| 22 | `22-uts-scheduled-tribal-areas.html` | UTs, 5th & 6th Schedules | Part VIII, Schedules 5 & 6 | Delhi Services Act 2023 litigation | MP PESA Rules 15 Nov 2022 Shahdol | Bhuria Committee & Tribal Self-Governance |
| 23 | `23-constitutional-bodies.html` | ECI, UPSC, MPPSC, CAG, FC | Articles 148, 280, 315, 324 | CEC Appointment Act 2023 | MPPSC Indore, First Chairman Rege | Ambedkar's Four Democratic Watchdogs |
| 24 | `24-non-constitutional-bodies.html` | NITI Aayog, NHRC, CIC, CVC | Cabinet Res 2015, PHRA 1993 | RTI Disclosure & Vacancy tracking | MP Lokayukta Act 1981 Dixit | Death of Planning Commission Aug 2014 |
| 25 | `25-regulatory-quasi-judicial.html` | Regulators & Tribunals | Part XIVA, Articles 323A/B | Tribunals Reforms Act 2021 litigation | NGT Central Zone Bhopal, MP RERA | Bhopal Gas Legacy & NGT 6-Month Mandate |
| 26 | `26-elections-rpa.html` | Elections & RPA 1950/1951 | Articles 324-329, RPA Acts | 2024 INSC 113 Electoral Bonds Unanimous | 2023 Assembly Record 77.15% Turnout | Fall of Anonymous Electoral Bonds |
| 27 | `27-administration-governance.html` | Civil Services & Governance | Articles 308-314 | Mission Karmayogi & Police Reforms | MP Public Services Guarantee 2010 | Sardar Patel's Steel Frame Ultimatum |
| 28a | `28a-prelims-how-and-method.html` | Prelims Question Decoding | Exam method & elimination | 2024 Prelims matching patterns | State Syllabus Units 5 & 6 | The Psychology of MCQ Trap Setting |
| 28b | `28b-prelims-upsc.html` | UPSC Prelims Track | Past 10-year question bank | 2024 Statement pair questions | Cut-off comparison analysis | Definition of Constitutional Government |
| 28c | `28c-prelims-mppsc.html` | MPPSC Prelims Track | Past 15-year MPPSC bank | Mauganj, Pandhurna, Maihar (55) | Governors & CMs tenure chronologies | Vidhi Purush Kunjilal Dubey Record |
| 28d | `28d-prelims-mocks.html` | Prelims Mock Exam Batteries | 2x100 Simulated tests | 2024-2026 legal scenario MCQs | All 55 Districts and High Court seats | The OMR Bubbling Shift Tragedy |
| 28e | `28e-prelims-ledger.html` | Master Fact Ledger | 12 Schedules, 106 Amendments | 103rd to 106th Amendments matrix | 29 LS, 11 RS, 230 Assembly seats | TEARS OF OLD PM Mnemonic Masterclass |
| 29a | `29a-mains-method.html` | Mains Answer Architecture | 3, 5, 11-marker blueprints | Copy-limited answer booklets | Paper II Part A 150 Marks budget | The 45-Second Flowchart Visual Secret |
| 29b | `29b-mains-upsc-bank.html` | UPSC Mains Analytical Bank | GS Paper II high-yield essays | Simultaneous Elections Kovind Report | Federalism & Inter-state comparisons | Art of Constitutional Balance vs Editorial |
| 29c | `29c-mains-models.html` | Handwritten Model Answers | 12 Facsimile model answers | 2024 INSC 562, 2025 INSC 1333 | MP PESA, MP High Court, MPPSC Act | The Visual Presentation Masterclass |
| 29d | `29d-mains-mppsc.html` | MPPSC Mains State Lab | State-specific model essays | 55 Districts, Regional conferences | MP Public Services Act & CM Helpline | UN Awarded Public Services Guarantee |
| 29e | `29e-mains-ledger.html` | 100-Mark Evaluation Rubric | Ten-parameter scoring rubric | 2024-2026 Legal audit standards | Scoring band differential analysis | The Final Attestation of the Republic |
"""
    
    # Replace Section 3 and add Section 6 before Section 4
    sec4_marker = "## SECTION 4: RESEARCHER'S AUDIT RETURN TEMPLATE & SCORING RUBRIC"
    content = content.replace(sec4_marker, matrix_section + "\n" + sec4_marker)

    # Check dashes
    em = content.count('\u2014')
    en = content.count('\u2013')
    print(f"Matrix added. Dash check: em={em}, en={en}")
    assert em == 0 and en == 0

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    total_lines = len(content.split('\n'))
    print(f"Final protocol length: {total_lines} lines")

if __name__ == "__main__":
    expand_exam_modules()
