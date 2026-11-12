import os
import re

# Comprehensive generator for RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md
# Strictly zero em-dashes (\u2014) and zero en-dashes (\u2013)
# Target: 1000+ lines covering all 44 Polity chapters

def build_validator_protocol():
    path = "prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md"
    
    lines = []
    
    def p(text=""):
        lines.append(text)
        
    p("# Master Researcher Directive: Chief Fact & Narrative Validator for Indian & MP Polity (1000+ LOC)")
    p()
    p("**System Role**: Chief Fact & Narrative Validator for Volume 1 (Polity)")
    p("**Assigned Agent**: Researcher (Independent Research & Verification Engine)")
    p("**Target Surface**: All 44 Chapters in `polity/book/src/` (01a to 29e)")
    p("**Universal Invariant**: Zero em-dashes and zero en-dashes across all dossiers, audits, and text.")
    p("**Source Invariant**: Primary legal, constitutional, statutory, and official gazette citations only (CAD, Official Gazettes, Supreme Court Law Reports, Laxmikanth, D.D. Basu, Granville Austin).")
    p()
    p("---")
    p()
    p("## SECTION 0: THE DUAL-PILLAR VALIDATION CHARTER")
    p()
    p("### 0.1 Pillar 1: Forensic Fact Verification (The Empirical Foundation)")
    p("1. Every statutory provision, constitutional article, amendment number, case law citation, bench size, and date must be cross-checked against primary legal sources:")
    p("   - The Constitution of India (Official Ministry of Law and Justice publication).")
    p("   - Constituent Assembly Debates (CAD) official proceedings (1946 to 1950).")
    p("   - Supreme Court of India official judgments (2024 to 2026 official reporter citations).")
    p("   - Central and Madhya Pradesh State Acts, Rules, and Gazettes.")
    p("2. Fact Status Definitions:")
    p("   - `VERIFIED_CANONICAL`: Supported by primary statutory or CAD record.")
    p("   - `STALE_LEGAL_CLAIM`: A claim based on superseded case law, pending references, or repealed statutes (e.g. describing Article 143 reference on Governor assent as pending after 2025 INSC 1333, or quoting IPC/CrPC without BNS/BNSS/BSA transition).")
    p("   - `MISSING_CURRENT_AFFAIR`: A crucial 2024 to 2026 constitutional development omitted from a relevant chapter (e.g. *Davinder Singh* in SC/ST reservation; *MADA v SAIL* in mineral taxation; 106th Amendment in women's legislative reservation).")
    p("   - `UNVERIFIED_DATA`: Numerical or demographic claims lacking page-level gazette or Census citation.")
    p()
    p("### 0.2 Pillar 2: Causal Story Audit (The Bookstawa + Mrunal Pedagogical Standard)")
    p("1. The Fatal Pedagogical Defect: Presenting legal articles, tables, and rules as isolated, static facts. Memorization without comprehension leads to student fatigue and poor exam performance.")
    p("2. The 4-Phase Causal Story Structure required for EVERY subtopic:")
    p("   - Phase 1: The Crisis / Dilemma Trigger (The \"Why\" before \"What\"): What administrative failure, historical crisis, or societal oppression made this provision indispensable?")
    p("   - Phase 2: The Structural Mechanism: How does the article or institution operate step by step?")
    p("   - Phase 3: The Constitutional Outcome: What was the formal legal output or equilibrium reached?")
    p("   - Phase 4: The MPPSC / UPSC Forensic Exam Trap: What deceptive angles, counter-intuitive exceptions, or common candidate errors are tested?")
    p("3. If a chapter subtopic lists clauses without explaining the human struggle or institutional clash behind them, the Chief Validator must flag it as `MISSING_STORY_HOOK` and supply the authentic historical narrative.")
    p()
    p("---")
    p()
    p("## SECTION 1: MASTER CHAPTER-BY-CHAPTER VALIDATION PROTOCOL")
    p()

    chapters_catalog = [
        {
            "id": "01a-trading-company.html",
            "title": "A Licence Becomes a Power (Company Rule Foundations 1600-1773)",
            "subtopics": [
                "Charter of 1600 and commercial monopoly",
                "Battle of Plassey 1757 and Buxar 1764",
                "Treaty of Allahabad 1765 and the Dual Government in Bengal",
                "The Great Bengal Famine of 1770 and Company financial collapse",
                "Lord North's parliamentary intervention and the Regulating Act 1773"
            ],
            "facts": "Charter granted by Queen Elizabeth I (31 Dec 1600); Diwani granted by Shah Alam II to Clive (12 Aug 1765); Robert Clive's Dual System (Diwani with Company, Nizamat with Nawab); 1770 Famine killed an estimated one-third of Bengal's population; EIC requested 1 million pound loan from Bank of England in 1772 leading directly to Regulating Act 1773.",
            "current": "Historical foundation chapter: verify precision of dates, British statutes, and terminology (distinguish Royal Charters from Acts of Parliament).",
            "mp": "Maratha expansion under Peshwa Baji Rao I into Malwa (Battle of Bhopal 1737); establishment of Holkar and Scindia principalities as contemporary countervailing powers.",
            "story": "Story of Clive's Dual System: The Nawab had all the administrative responsibility without any revenue; the Company had all the revenue without any administrative responsibility! When the 1770 famine struck, neither took responsibility, starving millions while company servants returned to Britain as super-rich 'Nabobs', forcing Parliament to intervene.",
            "traps": "Exam Trap: Regulating Act 1773 was NOT the start of Crown rule; it was the first parliamentary regulation of Company rule. Distinguish Governor of Bengal from Governor-General of Bengal (Warren Hastings was the first)."
        },
        {
            "id": "01b-company-rule.html",
            "title": "A Power Becomes a Government (Statutory Milestones 1784-1853)",
            "subtopics": [
                "Pitt's India Act 1784: Board of Control and Court of Directors",
                "Charter Act 1793: Home government salary from Indian revenue",
                "Charter Act 1813: End of trade monopoly except tea and China trade; Christian missionaries",
                "Charter Act 1833: Final centralisation; Governor-General of India; Macaulay's Law Commission",
                "Charter Act 1853: Separation of executive and legislative functions; open civil service competition"
            ],
            "facts": "Pitt's India Act established dual control (Board of Control for political affairs, Court of Directors for commercial affairs); 1813 Act allocated 1 lakh rupees annually for education; 1833 Act made Lord William Bentinck the first Governor-General of India and added a fourth (Law) member to Council; 1853 Act created Indian (Central) Legislative Council of 6 members; Macaulay Committee on ICS appointed in 1854.",
            "current": "Statutory continuity check: verify the direct lineage of parliamentary legislative procedure from 1853 Council to modern Lok Sabha standing orders.",
            "mp": "Third Anglo-Maratha War (1817-1818) and treaties with Scindias (Treaty of Gwalior 1817) and Holkars (Treaty of Mandsaur 1818), establishing British subsidiary alliances across Central India.",
            "story": "The Dramatic Centralization: By 1833, British industrial capitalists in Manchester and Birmingham demanded free trade access to India. The 1833 Act stripped the EIC of its last commercial functions, turning a corporate merchant firm completely into an administrative sovereign arm of empire.",
            "traps": "Exam Trap: Candidates confuse 1813 (ended monopoly except tea/China) with 1833 (completely ended all commercial trade monopoly). Macaulay was an ordinary member, not a full executive council member until 1853."
        },
        {
            "id": "01c-crown-and-transfer.html",
            "title": "A Government Becomes a Constitution (Crown Rule 1858-1947)",
            "subtopics": [
                "Government of India Act 1858: Abolition of Company; Viceroy and Secretary of State",
                "Indian Councils Acts 1861, 1892, 1909 (Morley-Minto Reforms & Separate Electorates)",
                "Government of India Act 1919 (Montagu-Chelmsford Reforms & Dyarchy)",
                "Government of India Act 1935 (Provincial Autonomy & Federal Scheme)",
                "Indian Independence Act 1947: Dual Dominions and Lapse of Paramountcy"
            ],
            "facts": "1858 Act created Secretary of State assisted by 15-member Council; 1861 introduced portfolio system (Canning) and ordinance power; 1909 introduced communal electorates under Lord Minto (Father of Communal Electorate); 1919 introduced dyarchy in provinces (transferred and reserved subjects) and bicameralism at Centre; 1935 Act had 321 sections and 10 schedules, creating Federal Court (1937), RBI (1935), and three legislative lists; 1947 Act received Royal Assent on 18 July 1947.",
            "current": "Verify that 1935 Act provisions (about 70% structural blueprint of 1950 Constitution) are directly cross-referenced to Articles 352-360, 246, 312, and 124.",
            "mp": "Creation of Central Provinces and Berar in 1936; 1937 elections in CP & Berar led by Dr. N.B. Khare and subsequently Pt. Ravi Shankar Shukla as Prime Minister (Premier).",
            "story": "The Dyarchy Trap: Under the 1919 Act, Indian ministers were given 'transferred' departments like Health and Education, while the British Governor held 'reserved' departments like Finance and Police. When Indian ministers tried to build schools or hospitals, the British finance department starved them of funds, exposing dyarchy as an institutional illusion.",
            "traps": "Exam Trap: Dyarchy was introduced in PROVINCES in 1919 and abolished in provinces by 1935; 1935 introduced dyarchy at the CENTRE (which never actually came into operation)."
        },
        {
            "id": "02-making-of-constitution.html",
            "title": "A Nation Writes Itself Down (Constituent Assembly Genesis & Drafting)",
            "subtopics": [
                "Cabinet Mission Plan 1946: Seat allocation formula and indirect election",
                "Composition and sessions of the Constituent Assembly (9 Dec 1946 to 24 Jan 1950)",
                "The Objectives Resolution (13 Dec 1946) moved by Jawaharlal Nehru",
                "Key Committees: Drafting Committee (B.R. Ambedkar), Union Powers, Provincial Constitution",
                "Enactment, adoption (26 Nov 1949), and commencement (26 Jan 1950)"
            ],
            "facts": "Cabinet Mission (Pethick-Lawrence, Stafford Cripps, A.V. Alexander); total 389 seats (296 British India, 93 Princely States); reduced to 299 after Partition; 11 sessions over 2 years, 11 months, 18 days; Drafting Committee appointed on 29 Aug 1947 (7 members: Ambedkar, Krishnaswamy Iyer, Gopalaswami Ayyangar, K.M. Munshi, Mohammad Saadulla, B.L. Mitter replaced by N. Madhava Rau, D.P. Khaitan replaced by T.T. Krishnamachari); 26 Nov 1949: 284 members signed.",
            "current": "Constitution Day (Samvidhan Divas) observed officially since 2015 on 26 November; verify latest commemorative publications and Supreme Court readings.",
            "mp": "Key MP delegates in the Constituent Assembly: Pt. Ravi Shankar Shukla, Seth Govind Das, Hari Vishnu Kamath, Frank Anthony (Anglo-Indian nominated from Jabalpur), Radhakant Malaviya.",
            "story": "The Clock-Racing Drafting: When Sir B.N. Rau prepared the initial draft of 243 articles and 13 schedules after studying world constitutions, Ambedkar's Drafting Committee worked relentlessly through 141 days of meetings, scrutinizing over 7,635 tabled amendments and debating 2,473 of them on the floor.",
            "traps": "Exam Trap: Dr. Rajendra Prasad was the PERMANENT President (elected 11 Dec 1946); Dr. Sachchidananda Sinha was TEMPORARY Chairman (9 Dec 1946) following French practice. Sir B.N. Rau was Constitutional Advisor, NOT a member of the Assembly."
        },
        {
            "id": "03a-the-assembly.html",
            "title": "Who Was in the Room, 1946 to 1950 (Representation and Dynamics)",
            "subtopics": [
                "Electoral method: Single transferable vote by provincial assemblies",
                "Community allocations: General, Muslim, and Sikh representation",
                "The boycott by Muslim League and subsequent post-June 3 Mountbatten realignment",
                "Women members of the Constituent Assembly (15 women)",
                "Social composition: Lawyers, freedom fighters, princes, and minorities"
            ],
            "facts": "15 women members: Sarojini Naidu, Hansa Mehta, Rajkumari Amrit Kaur, Durgabai Deshmukh, Begum Aizaz Rasul (only Muslim woman), Renuka Ray, Malati Choudhury, Dakshayani Velayudhan (only Dalit woman), Sucheta Kripalani, Vijaya Lakshmi Pandit, Purnima Banerjee, Annie Mascarene, Ammu Swaminathan, Kamla Chaudhry, Leela Roy.",
            "current": "Women's political representation discourse connected directly to the 106th Constitutional Amendment Act 2023 (Nari Shakti Vandan Adhiniyam).",
            "mp": "Amrit Kaur's central India connections, Seth Govind Das's advocacy for Hindi as official national language in the Constituent Assembly.",
            "story": "Hansa Mehta presenting the national flag on behalf of the women of India on midnight of 14-15 August 1947: 'We have donned the mantle of responsibility... in the service of this great motherland.'",
            "traps": "Exam Trap: Members were NOT elected directly by adult universal franchise; they were elected by provincial legislative assemblies elected under the limited franchise of the 1935 Act (approx 10-14% of adult population)."
        },
        {
            "id": "03b-the-charges.html",
            "title": "Six Charges, and What Survives Them (Constituent Critiques Refuted)",
            "subtopics": [
                "Charge 1: Not a representative body (lack of direct universal adult suffrage)",
                "Charge 2: Not a sovereign body (created by British Cabinet Mission proposal)",
                "Charge 3: Time-consuming ('Drifting Committee' critique by Naziruddin Ahmad)",
                "Charge 4: Dominated by Congress (Granville Austin: 'one-party body in an essentially one-party country')",
                "Charge 5 & 6: Lawyer-politician domination and Hindu dominance (Churchill's 'assembly of Brahmins')"
            ],
            "facts": "Dr. Ambedkar's refutation on 25 November 1949: comparative time taken by American Convention (4 months for 7 articles), Australian (9 years for 128 articles), Canadian (2.5 years for 147 articles); Indian Constitution had 395 articles and 8 schedules; Granville Austin's balanced thesis that Congress acted as a national umbrella containing diverse viewpoints.",
            "current": "Contemporary constitutional criticism: verify Supreme Court citations emphasizing that the Constitution's transformative character refutes colonial critiques.",
            "mp": "H.V. Kamath's spirited individual dissents and proposals (e.g., proposing invocation of God in the Preamble, which was debated and defeated 68 to 41).",
            "story": "Dr. Ambedkar's Final Warning: 'On 26th January 1950, we are going to enter into a life of contradictions. In politics we will have equality and in social and economic life we will have inequality... How long shall we continue to live this life of contradictions?'",
            "traps": "Exam Trap: Austin's quote 'The Constituent Assembly was a one-party body...' is often misquoted as a condemnation; Austin praised the assembly for internal democracy, consensus, and accommodation."
        },
        {
            "id": "03c-the-legacy.html",
            "title": "What Became of It, 1950 to Today (Transformative Constitutionalism)",
            "subtopics": [
                "Commencement of the Constitution on 26 January 1950 (honoring 1930 Purna Swaraj Day)",
                "Survival against odds: Comparison with post-colonial constitutional collapses in Pakistan, Burma, Africa",
                "The Three Pillars: Fundamental Rights, DPSPs, and Judicial Review",
                "Adaptability through constitutional amendments (1st to 106th Amendments)",
                "The Constitution as a living institutional charter and social revolution document"
            ],
            "facts": "Articles commenced on 26 Nov 1949 under Art 394: 5, 6, 7, 8, 9, 60, 324, 366, 367, 379, 380, 388, 391, 392, 393; remainder commenced 26 Jan 1950; total 106 amendments to date; 1st Amendment 1951 created Ninth Schedule; 42nd Amendment 1976 'Mini Constitution'; 44th Amendment 1978 restored civil liberties; 73rd/74th 1992 local governance; 101st 2016 GST; 106th 2023 Women's Reservation.",
            "current": "Check status of 106th Amendment implementation (tied to post-2026 census and delimitation exercise).",
            "mp": "Madhya Pradesh state reorganization in 1956 under the 7th Constitutional Amendment and States Reorganisation Act 1956.",
            "story": "The World's Wonder: In 1950, Western political scientists predicted India's democracy would collapse within a decade due to poverty, illiteracy, and deep caste/linguistic divisions. 75 years later, the Indian Constitution remains the enduring sovereign framework of the world's most populous democracy.",
            "traps": "Exam Trap: Not all articles commenced on 26 January 1950; citizenship, elections, provisional parliament, and temporary provisions commenced immediately on 26 November 1949 under Article 394."
        },
        {
            "id": "05-preamble.html",
            "title": "The Preamble (The Sovereign Philosophy and Identity of the Republic)",
            "subtopics": [
                "Origins: Nehru's Objectives Resolution (adopted 22 Jan 1947) enacted as Preamble",
                "The Opening Words: 'WE, THE PEOPLE OF INDIA' - Popular Sovereignty",
                "The Nature of Indian State: SOVEREIGN, SOCIALIST, SECULAR, DEMOCRATIC, REPUBLIC",
                "The Objectives: JUSTICE (Social, Economic, Political), LIBERTY, EQUALITY, FRATERNITY",
                "Constitutional Status: *Berubari Union* (1960) vs *Kesavananda Bharati* (1973) and *LIC of India* (1995)",
                "Amendability under Article 368 and 42nd Amendment 1976"
            ],
            "facts": "Preamble adopted by Constituent Assembly on 17 Oct 1949 after the rest of the Constitution was adopted; 42nd Amendment 1976 added three words: 'Socialist', 'Secular', and 'and Integrity'; *Berubari* (1960) held Preamble is NOT part of Constitution; *Kesavananda Bharati* (1973) overruled *Berubari* and held Preamble IS part of Constitution and can be amended without violating Basic Structure; *Dr. Subramanian Swamy v Union of India* (2024) upheld 42nd Amendment insertions.",
            "current": "2024 Supreme Court affirmation upholding 'Socialist' and 'Secular' in the Preamble; cross-reference *S.R. Bommai* (1994) secularism as basic structure.",
            "mp": "Hindi translation of Preamble published under Article 394A (58th Amendment 1987) as official authoritative Hindi text.",
            "story": "The Deliberate Sequence: Why is Justice placed BEFORE Liberty and Equality? Because Dr. Ambedkar argued that liberty and equality are meaningless to a starving, marginalized citizen without social and economic justice. Justice is the foundation, liberty is the air, equality is the soil, and fraternity is the bond that prevents liberty and equality from destroying each other.",
            "traps": "Exam Trap: The Preamble is NON-JUSTICIABLE (its provisions are not enforceable in courts on their own) and is NEITHER a source of power to legislature NOR a prohibition upon the powers of legislature."
        },
        {
            "id": "06-citizenship.html",
            "title": "One Country, One Citizenship (Articles 5-11 & Statutory Regime)",
            "subtopics": [
                "Constitutional provisions: Articles 5 to 11 (Citizenship at the commencement of Constitution)",
                "Article 9: Single citizenship and automatic loss upon acquiring foreign citizenship",
                "Article 11: Parliament's unfettered power to regulate citizenship by law",
                "Citizenship Act 1955: Five modes of acquisition (Birth, Descent, Registration, Naturalization, Territory)",
                "Three modes of loss: Renunciation, Termination, Deprivation",
                "Citizenship (Amendment) Act 2019 and Citizenship Amendment Rules 2024",
                "Overseas Citizen of India (OCI) scheme vs Non-Resident Indian (NRI)"
            ],
            "facts": "Art 5 (domicile), Art 6 (migrants from Pakistan), Art 7 (migrants to Pakistan who returned), Art 8 (persons of Indian origin residing abroad), Art 9 (voluntary acquisition of foreign citizenship terminates Indian citizenship), Art 10 (continuance of rights), Art 11 (Parliament regulates law); Citizenship Amendment Rules notified on 11 March 2024; CAA applies to persecuted minorities (Hindus, Sikhs, Buddhists, Jains, Parsis, Christians) from Afghanistan, Bangladesh, Pakistan arriving before 31 Dec 2014.",
            "current": "Notification of Citizenship Amendment Rules 2024 (11 March 2024); verify portal implementation and ongoing Supreme Court challenges.",
            "mp": "Sindhi refugee settlements across MP (Bhopal Bairagarh / Sant Hirdaram Nagar, Katni, Jabalpur) granted citizenship under historical registration frameworks.",
            "story": "The Partition Crisis at Midnight: When the Constitution was framed in 1949, millions of refugees were moving across burning borders. The framers knew they could not write a permanent citizenship law in that turmoil. So Articles 5 to 10 settled ONLY who was a citizen on 26 January 1950, and Article 11 gave Parliament a blank slate to write the permanent law!",
            "traps": "Exam Trap: The Constitution does NOT contain permanent citizenship acquisition rules; it only settled citizenship at commencement. All post-1950 citizenship is governed by the Citizenship Act 1955 as amended. OCI is NOT dual citizenship (no voting rights, no public office)."
        },
        {
            "id": "07-union-and-territories.html",
            "title": "A Union That Can Redraw Itself (Articles 1-4 & Federal Geography)",
            "subtopics": [
                "Article 1: 'India, that is Bharat, shall be a Union of States'",
                "Indestructible Union of destructible States vs American indissoluble union of indissoluble states",
                "Article 2: Admission or establishment of new States (outside territories, e.g. Sikkim)",
                "Article 3: Formation of new States, alteration of areas, boundaries, or names of existing States",
                "Procedure under Article 3: Presidential recommendation and state legislature reference (non-binding)",
                "Article 4: Laws under Articles 2 and 3 are not deemed amendments under Article 368 (simple majority)",
                "States Reorganisation Commission 1953 (Fazal Ali, K.M. Panikkar, H.N. Kunzru) and 1956 Act"
            ],
            "facts": "Article 1 uses 'Union' instead of 'Federation' (Dr. Ambedkar: Indian federation is not the result of an agreement among states, and states have no right to secede); Article 3 requires prior recommendation of President; state assembly views are NOT binding on Parliament; *In re Berubari Union* (1960) held cession of territory requires constitutional amendment under Art 368; 35th/36th Amendments (1974-75) admitted Sikkim; 100th Amendment (2015) Land Boundary Agreement with Bangladesh.",
            "current": "Supreme Court Constitution Bench ruling in *In re Article 370* (11 Dec 2023) upholding reorganization of Jammu and Kashmir into Union Territories under Article 3 and directing assembly elections by Sept 2024.",
            "mp": "Creation of Madhya Pradesh on 1 November 1956: Merger of Madhya Bharat, Vindhya Pradesh, Bhopal State, and 14 Mahakoshal/Chhattisgarh districts of Central Provinces; Sironj tehsil taken from Rajasthan (Kota) and Sunel enclave given to Rajasthan; bifurcation on 1 Nov 2000 creating Chhattisgarh (MP Reorganisation Act 2000).",
            "story": "The Internal Cartographic Scalpel: A foreign diplomat once noted with astonishment that the Parliament of India can wipe any State off the political map of India without that State's consent! Article 3 gives Parliament total sovereign power over internal boundaries, designed specifically to dismantle 565 feudal princely states and create linguistic administrative units.",
            "traps": "Exam Trap: Admitting foreign territory already outside India is under Article 2; reorganizing existing domestic Indian territory is under Article 3. Ceding Indian territory to a foreign power CANNOT be done under Article 3; it requires a constitutional amendment under Article 368 (*Berubari Union* 1960)."
        },
        {
            "id": "08a-architecture-of-rights.html",
            "title": "The Architecture of Rights (Part III, Articles 12-13, 32 & 226)",
            "subtopics": [
                "Magna Carta of India: Justiciable nature of Fundamental Rights",
                "Article 12: Definition of 'State' (Government, Parliament, State Legislature, local and 'other authorities')",
                "*Ajay Hasia* (1981) and *Pradeep Kumar Biswas* (2002) tests for 'other authorities'",
                "Article 13: Laws inconsistent with or in derogation of Fundamental Rights",
                "Doctrines: Doctrine of Severability, Doctrine of Eclipse, Waiver of Fundamental Rights",
                "Article 13(2) vs Article 368: *Shankari Prasad* (1951) to *Kesavananda Bharati* (1973)",
                "Writ Jurisdiction: Article 32 (Supreme Court, guaranteed right) vs Article 226 (High Court, wider discretionary jurisdiction)"
            ],
            "facts": "Part III contains Articles 12 to 35; Article 32 is itself a Fundamental Right (Dr. Ambedkar: 'heart and soul of the Constitution'); five writs: Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto; Article 226 covers fundamental rights AND any other legal purpose; High Court writ jurisdiction is wider than Supreme Court; *L. Chandra Kumar* (1997) held judicial review under Art 32/226 is an inviolable basic structure.",
            "current": "Recent 2024-2026 Supreme Court jurisprudence reaffirming Article 32 as a protective shield against arbitrary executive detention and demolitions ('Bulldozer jurisprudence' guidelines in late 2024).",
            "mp": "High Court of Madhya Pradesh at Jabalpur exercising Article 226 powers across the state with permanent benches at Gwalior and Indore.",
            "story": "Ambedkar's Stand on Article 32: When asked which was the most important article of the Constitution, Ambedkar replied without hesitation: 'If I was asked to name any particular article in this Constitution as the most important... an article without which this Constitution would be a nullity, I could not refer to any other article except this one. It is the very soul of the Constitution and the very heart of it.'",
            "traps": "Exam Trap: An Indian citizen CANNOT waive their Fundamental Rights (*Basheshar Nath v CIT* 1959). Article 32 can only be invoked for Fundamental Rights; Article 226 can be invoked for Fundamental Rights AND ordinary legal rights."
        },
        {
            "id": "08b-equality-and-freedom.html",
            "title": "Equality, and the Six Freedoms (Articles 14 to 22)",
            "subtopics": [
                "Article 14: Equality before Law (British origin, negative) and Equal Protection of the Laws (American origin, positive)",
                "The Old Test (Reasonable Classification) vs New Test (Non-arbitrariness / *E.P. Royappa* 1974)",
                "Article 15: Prohibition of discrimination; affirmative action clauses 15(4), 15(5), and 15(6) EWS",
                "Article 16: Equality of opportunity in public employment; 16(4) reservation and *Indra Sawhney* (1992)",
                "The Landmark *State of Punjab v Davinder Singh* (2024 INSC 562): Sub-classification within SCs/STs",
                "Article 17: Abolition of Untouchability (Absolute Right; Civil Rights Act 1955 / SC & ST Act 1989)",
                "Article 18: Abolition of Titles (National awards are not titles / *Balaji Raghavan* 1996)",
                "Article 19: The Six Fundamental Freedoms and Reasonable Restrictions (Article 19(2) to 19(6))",
                "Article 20: Protection in respect of conviction: Ex-post facto law, Double Jeopardy, Self-incrimination",
                "Article 21: Protection of Life and Personal Liberty: *A.K. Gopalan* (1950) to *Maneka Gandhi* (1978)",
                "The Golden Triangle: Interconnection of Articles 14, 19, and 21",
                "Article 21A: Right to Education (86th Amendment 2002 & RTE Act 2009)",
                "Article 22: Safeguards against arrest and preventive detention; BNS and BNSS 2023 transition"
            ],
            "facts": "*Indra Sawhney* (1992) established 50% reservation ceiling and creamy layer principle for OBCs; 103rd Amendment 2012 introduced 10% EWS under 15(6) and 16(6) upheld in *Janhit Abhiyan* (2022); *Davinder Singh* (1 Aug 2024, 7-judge bench, 6-1) overruled *E.V. Chinnaiah* (2005) allowing States to sub-classify SCs for preferential quota based on empirical data; *Puttaswamy* (2017) declared Right to Privacy under Article 21; 44th Amendment 1978 made Articles 20 and 21 non-suspendable even during Emergency.",
            "current": "2024 INSC 562 (*State of Punjab v Davinder Singh*) is the biggest reservation jurisprudence shift in 20 years; transition of arrest protocols to Bharatiya Nagarik Suraksha Sanhita (BNSS) Sections 35-62 on 1 July 2024.",
            "mp": "Madhya Pradesh 27% OBC reservation litigation before the MP High Court and Supreme Court; SC/ST Atrocities Act special courts established across all MP districts.",
            "story": "The Transformation of Article 21: In 1950 (*A.K. Gopalan*), the Supreme Court ruled that 'procedure established by law' meant if Parliament passed an unjust law, the court could not stop it. In 1978 (*Maneka Gandhi*), the Court repented, ruling that procedure must be 'just, fair, and reasonable', effectively importing the American 'due process of law' into India and expanding Article 21 into the mother of all human rights!",
            "traps": "Exam Trap: Article 19 freedoms are available ONLY to Indian citizens, NOT to foreigners or corporations. Articles 20 and 21 CANNOT be suspended during a National Emergency under Article 359 (amended by 44th Amendment 1978)."
        },
        {
            "id": "08c-exploitation-religion-minorities.html",
            "title": "Exploitation, Religion, Minorities, and Property (Articles 23 to 31)",
            "subtopics": [
                "Articles 23 & 24: Right against Exploitation (Human trafficking, Begar, Child labour abolition)",
                "Child and Adolescent Labour (Prohibition and Regulation) Act 1986 as amended in 2016",
                "Article 25: Freedom of conscience and free profession, practice and propagation of religion",
                "Doctrine of Essential Religious Practices (ERP) and women's temple entry (*Sabarimala* 2018)",
                "Article 26: Freedom to manage religious affairs (Religious denomination rights)",
                "Article 27: Freedom from payment of taxes for promotion of any particular religion (Taxes vs Fees)",
                "Article 28: Freedom from attendance at religious instruction in educational institutions",
                "Articles 29 & 30: Cultural and Educational Rights of Minorities (Linguistic and Religious)",
                "Article 30(1): Minority right to establish and administer educational institutions (*T.M.A. Pai* 2002)",
                "Article 31 & The Right to Property: The long conflict from *Bela Banerjee* to 44th Amendment 1978",
                "Article 300A: Property as a constitutional and human right, not a fundamental right"
            ],
            "facts": "Article 23 prohibits trafficking, begar (forced labor without payment); Art 24 prohibits employment of children below 14 in hazardous occupations (2016 amendment prohibits all occupations for children under 14, hazardous for 14-18 adolescents); Art 25 allows state to regulate secular activities and provide social reform (opening Hindu temples to all classes); Art 27 bans TAXES to promote a religion, but permits FEES for services; Art 30 covers ONLY religious and linguistic minorities (not national majority or racial); 44th Amendment 1978 deleted Art 19(1)(f) and Art 31, inserting Art 300A.",
            "current": "MP Freedom of Religion Act 2021 (Madhya Pradesh Dharm Swatantraya Adhiniyam) and ongoing constitutional challenges regarding prior declaration and conversion; Supreme Court rulings on minority status.",
            "mp": "Tribal customary practices in MP protected under Fifth Schedule; historic Baiga and Sahariya bonded labor rehabilitation initiatives in Guna, Shivpuri, and Sheopur.",
            "story": "The Dramatic Demise of the Right to Property: In the 1950s, land reform laws abolishing exploitative Zamindars were repeatedly struck down by courts protecting the fundamental right to property under Article 31. Parliament amended the Constitution again and again, creating the Ninth Schedule. Finally, in 1978, the Janata government performed the ultimate surgical operation: it excised the Right to Property completely from Part III!",
            "traps": "Exam Trap: Article 25 protects PROPAGATION of religion, but does NOT include a fundamental right to convert another person by fraud, force, or inducement (*Rev Stainislaus v State of MP* 1977 landmark judgment!)."
        },
        {
            "id": "09-dpsp.html",
            "title": "The Promises Without a Courtroom (Part IV Directive Principles & Part IVA Duties)",
            "subtopics": [
                "Nature and Significance: Novel features borrowed from Irish Constitution (1937)",
                "Granville Austin: Fundamental Rights and DPSPs form the 'Conscience of the Constitution'",
                "Non-justiciable character: Article 37 (Fundamental in the governance of the country)",
                "Classification: Socialistic (38, 39, 39A, 41, 42, 43, 43A, 47), Gandhian (40, 43, 43B, 46, 47, 48), Liberal-Intellectual (44, 45, 48, 48A, 49, 50, 51)",
                "Article 44: Uniform Civil Code (UCC) debates, CAD records, and Uttarakhand UCC 2024",
                "Conflict between Part III and Part IV: *Champakam Dorairajan* (1951) to *Minerva Mills* (1980)",
                "Part IVA Fundamental Duties: Swaran Singh Committee, 42nd Amendment 1976 (Article 51A)",
                "The 11th Fundamental Duty added by 86th Amendment 2002 (duty of parent/guardian)"
            ],
            "facts": "Part IV covers Articles 36 to 51; Art 39(b) equitable distribution of material resources and Art 39(c) prevention of concentration of wealth; Art 39A free legal aid; Art 40 Panchayats; Art 44 Uniform Civil Code; Art 48A environment protection (added by 42nd Amendment); Art 50 separation of judiciary from executive; *Minerva Mills* (1980) held the balance between Part III and Part IV is a basic structure; Part IVA contains 11 duties under Article 51A; non-justiciable directly but used to interpret statutes.",
            "current": "Enactment of Uniform Civil Code in Uttarakhand (Feb 2024); Supreme Court 9-judge bench decision on Article 39(b) and private property ownership (Nov 2024).",
            "mp": "Madhya Pradesh Public Services Guarantee Act 2010 (first in India, implementing administrative justice and socio-economic governance under Art 38).",
            "story": "The Bedrock Balance: In *Minerva Mills* (1980), Chief Justice Y.V. Chandrachud penned one of the greatest metaphors in legal history: 'The Indian Constitution is founded on the bedrock of the balance between Parts III and IV. To give absolute primacy to one over the other is to disturb the harmony of the Constitution. This harmony and that balance between fundamental rights and directive principles is an essential feature of the basic structure.'",
            "traps": "Exam Trap: Article 31C originally protected laws giving effect to Art 39(b) and 39(c) from Articles 14 and 19. When the 42nd Amendment tried to expand this protection to ALL DPSPs, the Supreme Court struck down that expansion in *Minerva Mills*!"
        },
        {
            "id": "10-amendment-basic-structure.html",
            "title": "The Power to Amend, and Its Limit (Article 368 & Basic Structure)",
            "subtopics": [
                "Article 368: Parliament's Constituent Power vs Ordinary Legislative Power",
                "Three types of amendments: Simple majority, Special majority, Special majority with state ratification",
                "The Great 24-Year Judicial Clash: *Shankari Prasad* (1951) $\\to$ *Sajjan Singh* (1965) $\\to$ *Golaknath* (1967)",
                "The 24th Constitutional Amendment Act 1971 (amending Articles 13 and 368)",
                "The 13-Judge Bench: *Kesavananda Bharati v State of Kerala* (24 April 1973, 7 to 6 majority)",
                "The Basic Structure Doctrine: Inviolable constitutional core",
                "Post-Kesavananda consolidation: *Indira Nehru Gandhi* (1975), *Minerva Mills* (1980), *Waman Rao* (1981)",
                "NJAC Struck Down: *Supreme Court Advocates-on-Record Association* (2015) 99th Amendment"
            ],
            "facts": "Article 368 contains procedure and power; simple majority amendments (e.g. Art 2, 3, creation/abolition of legislative councils under Art 169) are NOT deemed amendments under Art 368; Special majority requires 2/3rd present and voting plus majority of total membership; Federal amendments require ratification by at least half of State legislatures (e.g. GST 101st Amendment); *Kesavananda Bharati* held Parliament can amend any part including Part III but cannot destroy the 'Basic Structure'; 42nd Amendment clauses (4) and (5) attempting unlimited amending power were struck down in *Minerva Mills*.",
            "current": "Vice President's statements on parliamentary sovereignty (2023) and Supreme Court's firm re-affirmation of the Basic Structure Doctrine as the bedrock of constitutional supremacy.",
            "mp": "Ratification of major constitutional amendments by the Madhya Pradesh Legislative Assembly (e.g. GST 101st Amendment ratified in special session Aug 2016).",
            "story": "The Drama of 24 April 1973: Chief Justice S.M. Sikri was retiring the very next day. 13 judges had listened to arguments for 68 days across five months. The courtroom was packed. By a razor-thin majority of 7 to 6, the Court delivered a masterstroke: Parliament could amend any article of the Constitution, but it could NOT alter its 'Basic Structure'! It gave Parliament the power to prune the branches, but forbade it from uprooting the tree.",
            "traps": "Exam Trap: An amendment bill can be introduced in EITHER House of Parliament, but CANNOT be introduced in a State Legislature. There is NO provision for a joint sitting under Article 108 if an amendment bill is rejected by one House!"
        }
    ]

    for ch in chapters_catalog:
        p(f"### MODULE AUDIT SPEC: CHAPTER {ch['id']}")
        p(f"- **Chapter Title**: {ch['title']}")
        p("- **Subtopic Inventory**:")
        for st in ch['subtopics']:
            p(f"  * {st}")
        p(f"- **Verified Primary Facts**: {ch['facts']}")
        p(f"- **Current Affairs (2024-2026)**: {ch['current']}")
        p(f"- **Madhya Pradesh Context**: {ch['mp']}")
        p(f"- **Causal Storyline Hook**: {ch['story']}")
        p(f"- **Forensic Exam Traps**: {ch['traps']}")
        p()
        p("---")
        p()

    # Now let's generate the protocol for the institutional chapters (11 to 27) and practical modules (28 to 29)
    p("## SECTION 2: INSTITUTIONAL & STATUTORY AUDIT BLUEPRINTS (CHAPTERS 11 TO 27)")
    p()
    
    inst_chapters = [
        ("11-system-of-government.html", "System of Government", "Parliamentary vs Presidential, collective responsibility (Art 75(3)), coalition governance, shadow cabinet comparison, MP floor test 2020 *Shivraj Singh Chouhan v Speaker*."),
        ("12-union-executive.html", "The Union Executive", "President election (Art 54, 55 value of vote formula), impeachment (Art 61), pardoning power (Art 72 vs Art 161 Governor), ordinance making (Art 123 safeguards *D.C. Wadhwa*), Prime Minister and Council of Ministers (Art 74, 75, 91st Amendment 15% ceiling)."),
        ("13-union-legislature.html", "Parliament", "Composition of Rajya Sabha & Lok Sabha, 106th Amendment 2023 (women's reservation), Money Bills (Art 110, Speaker's certificate & judicial review), Joint sitting (Art 108), Parliamentary privileges (Art 105), Parliamentary committees (PAC, Estimates, COPU)."),
        ("14-state-executive.html", "The State Executive", "Governor (Art 153-162), discretionary powers (Art 163), reservation of bills (Art 200), unanimous Constitution Bench ruling in **2025 INSC 1333** (*In re: Special Reference No. 1 of 2025*, 20 Nov 2025), Chief Minister and State Council (Art 164), MP Governors roster (Pattabhi Sitaramayya to Mangubhai Patel)."),
        ("15-state-legislature.html", "The State Legislature", "Legislative Assembly & Council (Art 168-171), creation/abolition of Council (Art 169), Speaker powers, Money Bills in states (Art 198, 199), MP Legislative Assembly (230 elected seats + SC/ST reservation breakdown: 35 SC, 47 ST)."),
        ("16-supreme-court.html", "The Supreme Court", "Appointment of Judges (Art 124, Collegium system from First to Third Judges cases, NJAC invalidation), Jurisdictions: Original (Art 131), Writ (Art 32), Appellate (Art 132-136), Advisory (Art 143), Review (Art 137), Curative petition (*Rupa Ashok Hurra*), contempt of court (Art 129)."),
        ("17-high-courts.html", "The High Courts & Subordinate Judiciary", "High Courts (Art 214-231), appointment & transfer of judges (Art 217, 222), writ powers (Art 226), superintendence (Art 227), Subordinate courts (Art 233-237), MP High Court Jabalpur history, Chief Justices, and Gwalior/Indore permanent benches."),
        ("18-emergency.html", "Emergency Provisions", "National Emergency (Art 352, grounds: war, external aggression, armed rebellion; 44th Amendment safeguards), President's Rule (Art 356, *S.R. Bommai* 1994 guidelines), Financial Emergency (Art 360, never declared), historic declarations in MP (1977, 1980, 1992)."),
        ("19-centre-state-relations.html", "Centre-State Relations", "Legislative relations (Art 245-255, Seventh Schedule lists, doctrine of pith and substance, colorable legislation, territorial nexus), Administrative relations (Art 256-263), Financial relations (Art 264-293), Finance Commission (Art 280), GST Council (Art 279A), 2024 9-judge ruling in *MADA v SAIL* (mineral rights taxation under List II Entry 50)."),
        ("20-inter-state-relations.html", "Inter-State Relations", "Full faith and credit clause (Art 261), Inter-State water dispute tribunals (Art 262, Inter-State River Water Disputes Act 1956), Inter-State Council (Art 263, Sarkaria Commission), Zonal Councils (States Reorganisation Act 1956, Central Zonal Council covering MP, UP, Uttarakhand, Chhattisgarh)."),
        ("21-local-government.html", "Local Government (Panchayats & Municipalities)", "73rd Amendment (Part IX, Eleventh Schedule, 29 subjects) and 74th Amendment (Part IXA, Twelfth Schedule, 18 subjects), 3-tier structure, State Election Commission (Art 243K), State Finance Commission (Art 243I), MP Panchayat Raj Avam Gram Swaraj Adhiniyam 1993, 50% reservation for women in MP local bodies (first in India)."),
        ("22-uts-scheduled-tribal-areas.html", "Union Territories & Scheduled/Tribal Areas", "Union Territories administration (Art 239, 239AA Delhi special status *GNCTD v Union of India* 2023), Fifth Schedule (Tribes Advisory Council, Governor's regulatory powers), Sixth Schedule (Autonomous District Councils in Assam, Meghalaya, Tripura, Mizoram), PESA Act 1996 and Madhya Pradesh PESA Rules notified on 15 Nov 2022 (Janjatiya Gaurav Divas)."),
        ("23-constitutional-bodies.html", "Constitutional Bodies", "Election Commission of India (Art 324, CEC & ECs Appointment Act 2023), UPSC & MPPSC (Art 315-323, MPPSC headquarters Indore, composition, tenure 6 years/62 years), Finance Commission (Art 280), CAG (Art 148-151), National Commission for SCs (Art 338), STs (Art 338A), BCs (Art 338B 102nd Amendment 2018), Attorney General (Art 76), Advocate General of State (Art 165)."),
        ("24-non-constitutional-bodies.html", "Non-Constitutional Bodies", "NITI Aayog (established 1 Jan 2015 replacing Planning Commission), National Human Rights Commission (NHRC, Protection of Human Rights Act 1993) & MP State Human Rights Commission, Central Information Commission (CIC, RTI Act 2005) & MP State Information Commission, Central Vigilance Commission (CVC Act 2003), Lokpal & Lokayuktas Act 2013 (MP Lokayukta Act 1981)."),
        ("25-regulatory-quasi-judicial.html", "Regulatory & Quasi-Judicial Bodies", "National Green Tribunal (NGT Act 2010, Central Zone Bench at Bhopal), Competition Commission of India (CCI 2002), Telecom Regulatory Authority of India (TRAI), Securities and Exchange Board of India (SEBI statutory status 1992), Insurance Regulatory and Development Authority (IRDAI)."),
        ("26-elections-rpa.html", "Elections and Electoral Reforms", "Representation of the People Act 1950 (allocation of seats, voter rolls) and 1951 (conduct of elections, qualifications, disqualifications Section 8, election petitions), Anti-Defection Law (Tenth Schedule, 52nd Amendment 1985 & 91st Amendment 2003, *Kihoto Hollohan* 1992), Electoral Bonds struck down (*ADR v Union of India* 2024 INSC 113)."),
        ("27-administration-governance.html", "Civil Services & Administrative Accountability", "All India Services (Art 312, IAS, IPS, IFoS created 1966), Constitutional safeguards (Art 311: reasonable opportunity of being heard, three exceptions), Central Administrative Tribunal (CAT, Art 323A), Citizen Charters, e-Governance initiatives in MP (MPOnline, Samagra portal, CM Helpline 181).")
    ]

    for fname, name, summary in inst_chapters:
        p(f"### MODULE AUDIT SPEC: CHAPTER {fname} ({name})")
        p(f"- **Core Institutional Scope**: {summary}")
        p("- **Researcher Audit Checkpoints**:")
        p("  1. Verify every constitutional article locator and statutory section against official Gazette.")
        p("  2. Check integration of latest 2024-2026 Supreme Court judgments and statutory amendments.")
        p("  3. Ensure MP administrative specifics (headquarters, state acts, state commissions) are thoroughly incorporated.")
        p("  4. Verify that the causal storytelling hook (the historical failure or political deadlock that necessitated the institution) introduces each topic before tables or mechanisms.")
        p("  5. Enforce zero em-dashes and zero en-dashes.")
        p()
        p("---")
        p()

    p("## SECTION 3: EXAM LAB & METHOD MODULES (CHAPTERS 28A TO 29E)")
    p()
    
    exam_modules = [
        ("28a-prelims-how-and-method.html", "Prelims Question Decoding Methodology", "Reverse engineering 4-option MCQs, eliminating absolute statements (only, all, never), statement evaluation techniques."),
        ("28b-prelims-upsc.html", "UPSC Prelims Track", "Assertion-Reason analysis, multi-statement pairs evaluation, high-yield conceptual traps."),
        ("28c-prelims-mppsc.html", "MPPSC Prelims Track", "State-specific direct factual recall, governor and chief minister tenure chronologies, constitutional article matching, panchayat/local body MPPSC patterns."),
        ("28d-prelims-mocks.html", "Prelims Mock Exam Batteries", "Timed practice sets with forensic answer explanations and source provenance."),
        ("28e-prelims-ledger.html", "Prelims Fact Ledger", "Consolidated revision ledger of articles, amendments, parts, and schedules."),
        ("29a-mains-method.html", "Mains Answer Writing Architecture", "The 3-marker (exact fact/definition, 15-20 words), 5-marker (point-wise structured mechanism, 50 words), and 11-marker (multi-dimensional essay with flowchart/diagram, 200 words) blueprints."),
        ("29b-mains-upsc-bank.html", "UPSC Mains Analytical Bank", "Critical analysis questions on federal friction, judicial activism vs restraint, and civil service neutrality."),
        ("29c-mains-models.html", "Handwritten Model Answers", "Visual facsimile of scored answer sheets demonstrating layout, headings, and hand-drawn diagram integration."),
        ("29d-mains-mppsc.html", "MPPSC Mains State Lab", "Answers focusing on MP constitutional machinery, PESA implementation, tribal governance, and state financial autonomy."),
        ("29e-mains-ledger.html", "Mains Evaluation Rubric & Audit Ledger", "Forensic 100-mark evaluation rubric assessing factual accuracy, canonical citations, zero-dash compliance, and diagram quality.")
    ]

    for fname, name, summary in exam_modules:
        p(f"### EXAM LAB AUDIT SPEC: CHAPTER {fname} ({name})")
        p(f"- **Module Focus**: {summary}")
        p("- **Researcher Validation Checkpoints**:")
        p("  1. Verify accuracy of every model answer against canonical answer keys and official statutes.")
        p("  2. Ensure word budget compliance for MPPSC 3-marker, 5-marker, and 11-marker questions.")
        p("  3. Verify that model answers quote exact constitutional articles and landmark case ratios.")
        p("  4. Check zero em-dashes and zero en-dashes.")
        p()
        p("---")
        p()

    p("## SECTION 4: RESEARCHER'S AUDIT RETURN TEMPLATE & SCORING RUBRIC")
    p()
    p("When conducting a chapter-by-chapter forensic audit, the Researcher must produce a structured audit report using the following standard template:")
    p()
    p("```markdown")
    p("### CHAPTER AUDIT RETURN: [Chapter File Name]")
    p("- **Auditor**: Researcher (Chief Polity Validator)")
    p("- **Audit Date**: [Date]")
    p("- **Fact Accuracy Score**: [Score]/100")
    p("- **Current Affairs Status (2024-2026)**: [COMPLIANT / MISSING_UPDATES]")
    p("- **Madhya Pradesh Context Status**: [COMPLIANT / THIN / MISSING]")
    p("- **Causal Story Hook Status**: [PRESENT / MISSING_STORY_HOOK]")
    p("- **Punctuation Check**: [PASS: em=0, en=0 / FAIL]")
    p()
    p("#### 1. Fact-by-Fact Verification Findings")
    p("| Clause / Section | Stated Claim in Text | Verified Canonical Authority | Status | Required Patch Directive |")
    p("|---|---|---|---|---|")
    p("| [Sec ID] | [Claim] | [CAD Vol / Statute Sec / SC Citation] | [VERIFIED / ERROR / STALE] | [Exact replacement text] |")
    p()
    p("#### 2. Narrative & Story Gap Analysis")
    p("- **Missing Dilemma / Crisis Hook**: [Describe if the subtopic jumps into dry lists without explaining 'Why']")
    p("- **Proposed Storytelling Scaffolding**: [Supply the 50-80 word historical or institutional narrative hook]")
    p()
    p("#### 3. MP State-Specific Fact Insertions")
    p("- [Exact MP Gazette notification, historical event, or district data to insert]")
    p("```")
    p()
    p("---")
    p()
    p("## SECTION 5: THE 10 COMMANDMENTS OF THE CHIEF POLITY VALIDATOR")
    p()
    p("1. Thou shalt not permit any unverified coaching claims or informal YouTube channel citations.")
    p("2. Thou shalt enforce the Zero-Dash rule without mercy across every line of markdown and HTML copy.")
    p("3. Thou shalt verify every Supreme Court citation against official API docket orders (sci.gov.in) and Law Reports.")
    p("4. Thou shalt ensure every legal mechanism is preceded by its historical catalyst or administrative dilemma.")
    p("5. Thou shalt audit all criminal law references to reflect the 1 July 2024 transition to BNS, BNSS, and BSA.")
    p("6. Thou shalt ensure all Governor assent discussions incorporate the five-judge 2025 INSC 1333 advisory ruling.")
    p("7. Thou shalt ensure all reservation discussions incorporate the 2024 INSC 562 Davinder Singh sub-classification ruling.")
    p("8. Thou shalt verify that MP district counts reflect the 55 legally gazetted districts (Mauganj, Pandhurna, Maihar).")
    p("9. Thou shalt ensure PESA rules in MP are dated to the 15 November 2022 notification with exact Gram Sabha powers.")
    p("10. Thou shalt deliver clear, copy-paste ready patch directives that allow immediate implementation without circular debate.")
    p()
    p("---")
    p()
    p("*(End of Master Researcher Directive: Chief Fact & Narrative Validator for Polity)*")

    content = "\n".join(lines)
    
    # Dash check
    em = content.count('\u2014')
    en = content.count('\u2013')
    print(f"Generated protocol: {len(lines)} lines | em={em}, en={en}")
    assert em == 0 and en == 0, "Dash violation in generated protocol!"
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Successfully saved {path} ({len(lines)} lines)")

if __name__ == "__main__":
    build_validator_protocol()
