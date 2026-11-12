import os

def expand_to_1100():
    path = "prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    section7 = """
## SECTION 7: HIGH-YIELD SUBTOPIC DEEP-DIVE AUDIT CHECKLISTS

The Chief Polity Validator must apply the following forensic checklists to the most tested, time-sensitive, and legally complex subtopics across the 44 chapters:

### 7.1 The 2024-2026 Constitutional Jurisprudence Checklist
1. **State of Punjab v Davinder Singh (2024 INSC 562, 1 August 2024, 7 Judges, 6 to 1)**:
   - Check Chapter 08b (Equality & Reservation) and Chapter 22 (Scheduled Areas).
   - Verify that the majority holding is correctly articulated: States have constitutional competence under Articles 15(4) and 16(4) to sub-classify Scheduled Castes for preferential quota benefits based on empirical data showing inadequate representation within the group.
   - Verify that the text clearly distinguishes sub-classification from amending the Presidential List: States CANNOT tinker with, add, or subtract castes from the Presidential notification under Article 341.
   - Flag any claim stating *E.V. Chinnaiah* (2005) is still good law; *E.V. Chinnaiah* was expressly overruled.
   - Note the separate concurring opinions regarding the applicability of the 'creamy layer' principle to Scheduled Castes, ensuring it is identified as obiter/concurrence rather than the operative statutory holding.

2. **Mineral Area Development Authority (MADA) v SAIL (2024 INSC 554, 25 July 2024 & Clarification 2024 INSC 607, 9 Judges, 8 to 1)**:
   - Check Chapter 19 (Centre-State Relations) and Chapter 25 (Regulators & Tribunals).
   - Verify that royalty under Section 9 of the Mines and Minerals (Development and Regulation) Act 1957 (MMDR Act) is correctly defined as contractual/statutory consideration paid to the owner of mineral rights, NOT a tax.
   - Verify that State Legislatures possess legislative competence under List II Entry 50 to levy taxes on mineral-bearing lands, subject to any limitations enacted by Parliament under List I Entry 54.
   - Ensure the text notes that *India Cement v State of Tamil Nadu* (1990) was overruled.
   - Note the prospective/retrospective clarification of 14 August 2024: States are permitted to recover tax arrears accrued from 25 July 1989 onwards, payable in staggered installments over 12 years without penal interest.

3. **In re: Assent, Withholding or Reservation of Bills by Governor and President (2025 INSC 1333, Special Reference No. 1 of 2025, 20 November 2025, 5 Judges)**:
   - Check Chapter 14 (State Executive), Chapter 15 (State Legislature), and Chapter 16 (Supreme Court).
   - Confirm that the Governor's tripartite options under Article 200 are stated: (1) Assent, (2) Reserve for consideration of President, or (3) Withhold assent and return with a message (except Money Bills).
   - Ensure the text states unequivocally that the judiciary CANNOT prescribe rigid mathematical deadlines or manufacture 'deemed assent' under Article 142.
   - Confirm that prolonged and unexplained gubernatorial inaction remains subject to limited judicial review, empowering courts to issue directions to decide within a reasonable period.
   - Check that the proviso to Article 200 is explained: if the State Legislature repasses the returned bill, the Governor MUST give assent.

4. **ADR v Union of India (2024 INSC 113, 15 February 2024, 5 Judges Unanimous)**:
   - Check Chapter 26 (Elections & RPA) and Chapter 08b (Article 19).
   - Verify that the Electoral Bonds Scheme was struck down as unconstitutional for violating the voter's fundamental right to information under Article 19(1)(a).
   - Verify that amendments to the Companies Act 2013 (allowing unlimited corporate donations without declaring profit thresholds) and the Representation of the People Act 1951 were declared void.
   - Check that State Bank of India was directed to disclose all donor and recipient details to the Election Commission of India for public dissemination.

### 7.2 The Criminal Law Transition Checklist (Effective 1 July 2024)
1. **Bharatiya Nyaya Sanhita, 2023 (BNS, Act 45 of 2023)**:
   - Check Chapters 08b (Article 20/21/22), 13 (Parliament), and 27 (Civil Services).
   - Replaces the Indian Penal Code (IPC) 1860.
   - Verify that BNS Section 358 contains the repeal and savings clauses for pending trials.
   - Ensure Section 106(2) (hit-and-run enhanced punishment) is explicitly flagged as NOT commenced on 1 July 2024 due to ongoing consultations with transport associations.
   - Verify new provisions: Community service as a recognized form of punishment for 6 minor offences (e.g. defamation, public misconduct by drunken person, small theft under 5,000 rupees).
   - Verify repeal of sedition (old Section 124A IPC) and its replacement by Section 152 BNS (acts endangering sovereignty, unity, and integrity of India).

2. **Bharatiya Nagarik Suraksha Sanhita, 2023 (BNSS, Act 46 of 2023)**:
   - Check Chapter 08b (Article 22 Arrest Safeguards) and Chapter 17 (Subordinate Judiciary).
   - Replaces the Code of Criminal Procedure (CrPC) 1973.
   - Verify that Section 173 BNSS governs First Information Reports (FIRs), formally codifying Zero FIR (registration irrespective of territorial jurisdiction) and Electronic FIR (e-FIR).
   - Verify Section 35 BNSS on arrest procedures: prior permission of an officer not below Deputy Superintendent of Police (DSP) required for arresting senior citizens (60+) or persons accused of offences punishable with less than 3 years imprisonment.
   - Verify mandatory forensic investigation under Section 176(3) BNSS for offences punishable with 7 years or more imprisonment.
   - Verify trial in absentia under Section 356 BNSS for proclaimed offenders who have absconded.

3. **Bharatiya Sakshya Adhiniyam, 2023 (BSA, Act 47 of 2023)**:
   - Check Chapter 16 (Supreme Court) and Chapter 17 (High Courts).
   - Replaces the Indian Evidence Act 1872.
   - Verify that Section 57 BSA recognizes electronic and digital records as primary evidence on equal footing with paper documents.
   - Verify electronic certificates and hash algorithms for digital evidence admissibility.

### 7.3 The Madhya Pradesh Governance & Administrative Matrix
1. **55 Legally Constituted Districts of Madhya Pradesh**:
   - Check Chapter 07 (Union & Territories), Chapter 14 (State Executive), Chapter 21 (Local Government), and Chapter 28c (MPPSC Track).
   - Confirm the count is exactly **55 districts** (as verified in Government of India official directory October 2026).
   - Confirm the three newest districts created in 2023:
     * 53rd District: Mauganj (carved from Rewa, effective August 2023).
     * 54th District: Pandhurna (carved from Chhindwara, effective October 2023).
     * 55th District: Maihar (carved from Satna, effective October 2023).
   - Ensure the text warns against counting Chachaura (Guna) or Nagda (Ujjain) as constituted districts; these have only received cabinet announcements and lack final gazette boundaries.

2. **Madhya Pradesh PESA Rules 2022 Implementation**:
   - Check Chapter 21 (Local Government) and Chapter 22 (Scheduled & Tribal Areas).
   - Confirm official notification date: 15 November 2022 (Janjatiya Gaurav Divas) at Shahdol by President Droupadi Murmu.
   - Coverage: Applicable across 89 tribal development blocks in 20 districts of Madhya Pradesh.
   - Gram Sabha statutory powers:
     * Full ownership and collection rights of Minor Forest Produce (MFP) including Tendu patta, Mahua flowers, and Harra.
     * Mandatory prior consultation before any land acquisition in scheduled villages.
     * Recommendation mandatory before grant of prospecting license or mining lease for minor minerals.
     * Power of Gram Sabha to regulate village markets and enforce prohibition or control liquor outlets.
     * Dispute resolution: Village Peace and Dispute Resolution Committees (Shanti Nivaran Samiti) resolving petty civil and customary disputes without police intervention.

3. **High-Yield State Institutions and Statutory Portfolios**:
   - MP Public Services Guarantee Act 2010 (MP Lok Sewa Guarantee Adhiniyam): Enacted 18 August 2010; guaranteed time-bound delivery of 500+ services; daily fine of 250 rupees on non-compliant designated officers paid as compensation to applicants.
   - MP High Court: Principal Bench Jabalpur (established 1956); permanent benches at Indore and Gwalior (established 1968 under High Court of Madhya Pradesh Order); sanctioned strength of 53 judges.
   - MP State Election Commission: First in India established under Article 243K in February 1994; Nirvachan Bhavan, Arera Hills, Bhopal; First Commissioner: N.B. Lohani.
   - MP Lokayukta: Established under MP Lokayukta Avam Up-Lokayukta Adhiniyam 1981; Special Police Establishment (SPE) as anti-corruption enforcement arm; First Lokayukta: Justice P.V. Dixit.
   - Mukhyamantri Ladli Behna Yojana: Launched 2023; DBT assistance updated to 1,500 rupees per month for eligible married, widowed, divorced women aged 21 to 60 years.

---
"""

    # Insert Section 7 before Section 5
    sec5_marker = "## SECTION 5: THE 10 COMMANDMENTS OF THE CHIEF POLITY VALIDATOR"
    content = content.replace(sec5_marker, section7 + "\n" + sec5_marker)

    # Check dashes
    em = content.count('\u2014')
    en = content.count('\u2013')
    print(f"Section 7 added. Dash check: em={em}, en={en}")
    assert em == 0 and en == 0

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    total_lines = len(content.split('\n'))
    print(f"Final protocol length: {total_lines} lines")

if __name__ == "__main__":
    expand_to_1100()
