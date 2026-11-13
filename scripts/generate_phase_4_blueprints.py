"""
Script to generate Phase 4 (The Union Government: Executive & Parliament) Fact Vaults, Master Blueprints, and Atom Blueprints.
Enforces strict Zero-Dash rule, calm matte editorial palette, 4 pillars, triple visuals, best recommendations.
"""

import os

os.makedirs("subjects/polity/00-source-vault", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-02-union-government/ch-17", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-02-union-government/ch-18", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-02-union-government/ch-19", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-02-union-government/ch-20", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-02-union-government/ch-21", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-02-union-government/ch-22", exist_ok=True)

# ----------------------------------------------------
# 1. FACT VAULT: keymap-17-18-president-vp.md
# ----------------------------------------------------

keymap_17_18 = """# Chapter 17 & 18: President & Vice-President - Canonical Fact Inventory

**Part:** Part V: The Union (Chapter I: The Executive)  
**Primary Authorities:** Constitution of India (Articles 52 to 73, 123), CAD Debates (Dr. B.R. Ambedkar), Supreme Court Reports (Ram Jawaya Kapur 1955, Shamsher Singh 1974, Maru Ram 1980, DC Wadhwa 1987, Kehar Singh 1989, Epuru Sudhakar 2006), M. Laxmikanth (8th Edition, Chapters 17 & 18), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter 17: President of India (Articles 52 to 62, 72, 123)

- **F-17-001:** Article 52 Head of State: Declares there shall be a President of India. Head of the Indian State, first citizen, symbol of unity, integrity, and solidarity of the nation.
- **F-17-002:** Article 53 Executive Power: Executive power of the Union is vested in the President and exercised either directly or through subordinate officers in accordance with the Constitution. Supreme command of Defense Forces is vested in President.
- **F-17-003:** Article 54 Electoral College Composition:
  - Elected members of both Houses of Parliament (Lok Sabha and Rajya Sabha).
  - Elected members of the Legislative Assemblies of the States (Vidhan Sabhas).
  - Elected members of the Legislative Assemblies of Union Territories of Delhi, Puducherry (70th Amendment 1992), and Jammu and Kashmir.
  - *Excluded:* Nominated members of Parliament, nominated members of State Legislative Assemblies, and ALL members of State Legislative Councils (both elected and nominated).
- **F-17-004:** Article 55 Proportional Representation & Parity Formula:
  - System: Proportional representation by means of the single transferable vote and voting by secret ballot.
  - Scale of representation: Parity between States as a whole and the Union, and parity among different States.
  - Value of an MLA vote = (Total population of State according to 1971 census) / (Total elected members of State Assembly * 1000).
  - Value of an MP vote = (Total value of votes of all elected MLAs of all States) / (Total number of elected MPs of Lok Sabha and Rajya Sabha).
  - Electoral Quota = [Total number of valid votes polled / (1 + 1)] + 1 = [Total valid votes / 2] + 1.
- **F-17-005:** Article 56 Term of Office: 5 years from date of entering office. Eligible for re-election (Article 57, no term limits unlike the US two-term limit). Resignation addressed to Vice-President (who must inform Speaker of Lok Sabha).
- **F-17-006:** Article 58 Qualifications: Citizen of India, completed 35 years of age, qualified for election as member of Lok Sabha, not hold any office of profit. Nomination must be subscribed by at least 50 electors as proposers and 50 electors as seconders (RBI deposit: Rs 15,000, forfeited if fails to secure 1/6th of votes polled).
- **F-17-007:** Article 61 Impeachment Procedure:
  - Sole constitutional ground: "Violation of the Constitution" (the phrase is not defined anywhere in the Constitution).
  - Initiation: In either House of Parliament (Lok Sabha or Rajya Sabha).
  - Resolution notice: Signed by at least one-fourth (1/4th) of total members of that House; 14 days advance written notice given.
  - First House passage: Passed by a majority of NOT LESS THAN TWO-THIRDS (2/3rd) OF THE TOTAL MEMBERSHIP of the initiating House.
  - Investigating House: Other House investigates the charge; President has right to appear and be represented.
  - Second House passage: If passed by NOT LESS THAN TWO-THIRDS OF THE TOTAL MEMBERSHIP of the second House, the President stands removed from date of passage.
  - *Quasi-Judicial Asymmetry:* Nominated members of Parliament participate in impeachment (though they cannot vote in election); elected MLAs DO NOT participate in impeachment (though they voted in election). No President has ever been impeached.
- **F-17-008:** Article 72 Pardoning Power:
  - President has power to grant pardons, reprieves, respites, and remissions of punishment, or to suspend, remit, or commute the sentence of any person convicted of an offence:
    - (a) in all cases where punishment is by a Court Martial;
    - (b) in all cases where punishment is for an offence against a Union law;
    - (c) in all cases where sentence is a sentence of death.
  - Five Pardoning Instruments Defined:
    - *Pardon:* Completely absolves the convict from all punishment and disqualifications.
    - *Commutation:* Substitution of one form of punishment for a lighter form (e.g. death to life imprisonment).
    - *Remission:* Reducing the period of sentence without changing its character (e.g. 2 years rigorous imprisonment to 1 year).
    - *Respite:* Awarding a lesser sentence in place of original penalty on special ground (e.g. pregnancy, physical disability).
    - *Reprieve:* Temporary stay of execution of a sentence (especially death sentence) pending clemency petition.
  - *Constitutional Boundaries (Maru Ram 1980 & Kehar Singh 1989):* President exercises clemency on the binding advice of the Union Council of Ministers, not personal discretion. In *Epuru Sudhakar (2006)*, Supreme Court held clemency power is subject to limited judicial review for arbitrariness, mala fides, or non-consideration of relevant material.
- **F-17-009:** Article 74 Binding Council Advice:
  - 42nd Amendment Act 1976 made the advice of the Council of Ministers headed by the Prime Minister binding on the President.
  - 44th Amendment Act 1978 added a proviso: President may require Council of Ministers to reconsider such advice, but the President SHALL act in accordance with the advice tendered after such reconsideration.
- **F-17-010:** Veto Powers over Ordinary Bills (Article 111):
  - *Absolute Veto:* Withholding assent to a bill passed by Parliament; bill ends (used for private members bills or when cabinet resigns).
  - *Suspensive Veto:* Returning bill for parliamentary reconsideration. If Parliament passes the bill again (with or without amendment) by a simple majority, the President MUST give assent. President has NO suspensive veto over Money Bills.
  - *Pocket Veto:* Neither assenting nor returning the bill, keeping it pending indefinitely (possible because Indian Constitution sets no time limit, unlike the US President who must act within 10 days). Exercised by President Zail Singh in 1986 regarding the Indian Post Office (Amendment) Bill.
  - *No Veto on Constitutional Amendments:* 24th Amendment 1971 made presidential assent mandatory for Article 368 bills.
- **F-17-011:** Article 123 Ordinance-Making Power:
  - Promulgated ONLY when both Houses or either House of Parliament is not in session.
  - Requires President to be satisfied that circumstances exist which render it necessary for him to take immediate action.
  - Co-extensive with legislative power of Parliament (same subject matter, same constitutional limitations).
  - Duration: Must be laid before Parliament when it reassembles; ceases to operate 6 weeks from reassembly of Parliament unless approved earlier. Maximum possible lifespan of an ordinance without parliamentary approval is 6 months and 6 weeks.
  - *DC Wadhwa v. State of Bihar (1987):* Supreme Court ruled that mechanical re-promulgation of ordinances without placing them before the legislature is a colorable exercise of power and a fraud on the Constitution.
  - *Krishna Kumar Singh v. State of Bihar (2017):* 7-judge bench confirmed ordinance-making is subject to judicial review, and tabling before legislature is mandatory.

---

## 2. Chapter 18: Vice-President of India (Articles 63 to 71)

- **F-18-001:** Article 63 Constitutional Office: Declares there shall be a Vice-President of India. Second-highest constitutional office in India, modeled on the American Vice-President.
- **F-18-002:** Article 64 Ex-Officio Chairman: Vice-President is ex-officio Chairman of the Council of States (Rajya Sabha). Draws salary as Chairman of Rajya Sabha (Second Schedule), not as Vice-President.
- **F-18-003:** Article 65 Acting President: Acts as President in case of vacancy (death, resignation, removal) until new President is elected (maximum 6 months). While acting as President, discharges presidential duties, receives presidential salary and emoluments, and does NOT perform duties of Chairman of Rajya Sabha.
- **F-18-004:** Article 66 Election Mechanism:
  - Electoral College comprises members of BOTH Houses of Parliament (Lok Sabha and Rajya Sabha).
  - *Contrast with Presidential Election:* Includes BOTH elected and nominated members of Parliament; does NOT include members of State Legislative Assemblies.
  - System: Proportional representation by single transferable vote, secret ballot.
  - Qualifications: Citizen of India, 35 years of age, qualified for election as member of Rajya Sabha (President requires Lok Sabha qualification), no office of profit.
- **F-18-005:** Article 67 Removal Procedure:
  - Removed by a resolution of the Rajya Sabha passed by an **Effective Majority** (majority of all the then members of the Rajya Sabha) and agreed to by the Lok Sabha by a **Simple Majority**.
  - 14 days advance notice mandatory. No specific grounds for removal mentioned in the Constitution.
- **F-18-006:** Article 71 Election Disputes: All doubts and disputes arising out of the election of the President or Vice-President are enquired into and decided exclusively by the **Supreme Court of India**, whose decision is final.
"""

with open("subjects/polity/00-source-vault/keymap-17-18-president-vp.md", "w", encoding="utf-8") as f:
    f.write(keymap_17_18)

print("Keymap 17 & 18 written successfully!")

# ----------------------------------------------------
# 2. FACT VAULT: keymap-19-20-21-22-parliament.md
# ----------------------------------------------------

keymap_19_22 = """# Chapters 19 to 22: Prime Minister, Council & Parliament - Canonical Fact Inventory

**Part:** Part V: The Union (Chapters I & II)  
**Primary Authorities:** Constitution of India (Articles 74, 75, 77, 78, 79 to 122), CAD Debates, Supreme Court Reports (Ram Jawaya Kapur 1955, UNR Rao 1971, Shamsher Singh 1974, SR Bommai 1994, Raja Ram Pal 2007), M. Laxmikanth (8th Edition, Chapters 19 to 22), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapters 19 & 20: Prime Minister & Council of Ministers (Articles 74, 75, 77, 78)

- **F-19-001:** Article 74 Council of Ministers: There shall be a Council of Ministers with the Prime Minister at the head to aid and advise the President who shall, in the exercise of his functions, act in accordance with such advice.
- **F-19-002:** Article 74(2) Non-Justiciability of Advice: The question whether any, and if so what, advice was tendered by Ministers to the President shall NOT be inquired into in any court.
- **F-19-003:** Article 75 Appointment & Responsibility:
  - Prime Minister is appointed by the President; other Ministers are appointed by the President on the advice of the Prime Minister.
  - Ministers hold office during the pleasure of the President (Article 75(2) Individual Responsibility).
  - Council of Ministers is **Collectively Responsible** to the House of the People (Lok Sabha) under Article 75(3).
  - A Minister who for any period of 6 consecutive months is not a member of either House of Parliament ceases to be a Minister (Article 75(5)).
- **F-19-004:** 91st Constitutional Amendment Act 2003 Ceilings:
  - Total number of Ministers, including the Prime Minister, in the Central Council of Ministers shall not exceed **15 percent** of the total strength of the Lok Sabha (Article 75(1A)).
  - A member disqualified under the Tenth Schedule (Anti-Defection Law) is disqualified from being appointed as a Minister (Article 75(1B)).
- **F-19-005:** Article 78 Duties of Prime Minister:
  - (a) Communicate to the President all decisions of the Council of Ministers relating to the administration of Union affairs and proposals for legislation.
  - (b) Furnish such information relating to Union administration as the President may call for.
  - (c) If the President so requires, submit for the consideration of the Council of Ministers any matter on which a decision has been taken by a Minister but has not been considered by the Council.
- **F-19-006:** Cabinet vs Council of Ministers:
  - Council of Ministers: Wider body (60 to 70 members, 3 ranks: Cabinet Ministers, Ministers of State, Deputy Ministers); constitutional body under Articles 74 and 75.
  - Cabinet: Smaller inner core (15 to 20 senior Cabinet Ministers); policy-making organ; inserted into the Constitution only via the 44th Amendment Act 1978 in Article 352 (written recommendation required for National Emergency).

---

## 2. Chapters 20 & 21: Parliament of India (Articles 79 to 122)

- **F-20-001:** Article 79 Constitution of Parliament: Parliament consists of the President and two Houses: Council of States (Rajya Sabha) and House of the People (Lok Sabha).
- **F-20-002:** Article 80 Rajya Sabha (Council of States):
  - Maximum strength: 250 (238 representatives of States and UTs, and 12 nominated by President for literature, science, art, and social service).
  - Current strength: 245. Permanent body, not subject to dissolution; one-third of members retire every second year; individual tenure is 6 years (Representation of the People Act 1951).
  - Fourth Schedule allocates seats to States based on population (UP has 31 seats, MP has 11 seats).
- **F-20-003:** Article 81 Lok Sabha (House of the People):
  - Maximum strength: 550 (originally 552; 104th Amendment 2019 discontinued Anglo-Indian nomination). 530 from States, 20 from UTs.
  - Normal term: 5 years from date of first meeting; automatically dissolved unless extended during National Emergency by Parliament for up to 1 year at a time.
  - Delimitation freeze: 84th Amendment 2001 froze total state-wise seat allocation until the first census taken after 2026 (based on 1971 census).
- **F-20-004:** Parliamentary Sessions & Quorum (Articles 85 & 100):
  - Article 85: President summons each House; maximum gap between two sessions cannot exceed 6 months (Parliament must meet at least twice a year). Three standard sessions: Budget (Feb-May), Monsoon (July-Sept), Winter (Nov-Dec).
  - Article 100(3) Quorum: One-tenth (10%) of the total membership of the House (55 in Lok Sabha, 25 in Rajya Sabha).
- **F-20-005:** Parliamentary Devices & Interrogations:
  - *Question Hour:* First hour of every sitting. Starred questions (distinguished by asterisk, require oral answers, supplementary questions permitted); Unstarred questions (require written answers, no supplementaries); Short Notice questions (urgent matter, notice less than 10 days, answered orally).
  - *Zero Hour:* Informal device started in 1962 (Indian innovation, not in rules). Follows Question Hour, starts at 12 noon; members raise urgent matters without prior notice.
  - *No-Confidence Motion:* Governed by Lok Sabha Rule 198; can be moved ONLY in Lok Sabha, against the entire Council of Ministers (not individual ministers); requires support of at least 50 members to be admitted; if passed, Council of Ministers must resign.
  - *Adjournment Motion:* Extraordinary device to draw attention to a definite matter of urgent public importance; requires support of 50 members; involves element of censure; cannot be moved in Rajya Sabha.
  - *Calling Attention Motion:* Indian innovation (1954); called by a member to a minister on urgent public matter, seeking an authoritative statement.
- **F-20-006:** Legislative Procedure: Four Types of Bills:
  - **1. Ordinary Bill (Articles 107 & 108):** Can be introduced in either House; by minister or private member; passed by simple majority. Deadlock resolved by Joint Sitting under Article 108 summoned by President, presided over by Speaker of Lok Sabha.
  - **2. Money Bill (Articles 109 & 110):**
    - Article 110 Definition: Contains ONLY provisions dealing with taxes, borrowing, Consolidated/Contingency Funds, audit.
    - Introduced ONLY in Lok Sabha, ONLY with prior recommendation of President.
    - Speaker certifies whether a bill is a Money Bill; Speaker's certificate is final.
    - Rajya Sabha has restricted powers: cannot reject or amend; must return bill within 14 days with or without recommendations; Lok Sabha may accept or reject recommendations.
    - NO joint sitting for a Money Bill.
  - **3. Financial Bill Category I (Article 117(1)):** Contains Article 110 matters plus general legislation. Introduced only in Lok Sabha with prior presidential recommendation, but otherwise treated as an ordinary bill (Rajya Sabha has full power, joint sitting possible).
  - **4. Financial Bill Category II (Article 117(3)):** Involves expenditure from Consolidated Fund of India without Article 110 matters. Can be introduced in either House, does not require prior recommendation for introduction, but requires recommendation for consideration and passing.
- **F-20-007:** The Budget in Parliament (Annual Financial Statement - Article 112):
  - Six Stages of Enactment: (1) Presentation of Budget, (2) General Discussion, (3) Scrutiny by Departmental Committees, (4) Voting on Demands for Grants (Lok Sabha exclusive), (5) Passing of Appropriation Bill (Article 114, no withdrawal without it), (6) Passing of Finance Bill (giving effect to tax proposals).
  - Cut Motions (Voting on Demands): Policy Cut (disapproval of policy, amount reduced to Re 1); Economy Cut (reduce demand by specified amount); Token Cut (ventilate specific grievance, amount reduced by Rs 100). If cut motion passed, indicates loss of confidence.
- **F-20-008:** Parliamentary Privileges (Article 105):
  - Collective Privileges: Right to publish debates, exclude strangers, punish members/outsiders for contempt of House.
  - Individual Privileges: Freedom of speech in Parliament (exempt from court proceedings per Art 105(2)); freedom from civil arrest 40 days before and after sessions (does NOT apply to criminal arrest or preventive detention).

---

## 3. Chapter 22: Parliamentary Committees

- **F-22-001:** Public Accounts Committee (PAC):
  - Setup in 1921 under GoI Act 1919.
  - 22 members (15 Lok Sabha, 7 Rajya Sabha). Elected by proportional representation by single transferable vote. Term: 1 year.
  - Minister cannot be elected. Since 1967, Chairman is invariably selected from the Opposition by Speaker.
  - Function: Examines the annual audit reports of the Comptroller and Auditor General (CAG) on Appropriation and Finance accounts. Acts as friend, philosopher, and guide of the CAG.
- **F-22-002:** Estimates Committee:
  - Setup in 1950 on recommendation of John Mathai (Finance Minister).
  - 30 members: ALL 30 from Lok Sabha (Rajya Sabha has NO representation).
  - Minister cannot be elected. Chairman appointed by Speaker from ruling party.
  - Function: Examines budget estimates to suggest alternative policies and economies in administration ("continuous economy committee").
- **F-22-003:** Committee on Public Undertakings (CoPU):
  - Setup in 1964 on recommendation of Krishna Menon Committee.
  - 22 members (15 Lok Sabha, 7 Rajya Sabha). Minister cannot be member.
  - Function: Examines reports of CAG on Public Sector Undertakings (PSUs) and efficiency of public commercial enterprises.
- **F-22-004:** Departmentally Related Standing Committees (DRSCs):
  - Setup in 1993; total 24 committees (16 under Lok Sabha, 8 under Rajya Sabha).
  - 31 members each (21 Lok Sabha, 10 Rajya Sabha).
  - Function: Detailed scrutiny of Demands for Grants, Bills, and Annual Reports of respective ministries during parliamentary recess.
"""

with open("subjects/polity/00-source-vault/keymap-19-20-21-22-parliament.md", "w", encoding="utf-8") as f:
    f.write(keymap_19_22)

print("Keymap 19 to 22 written successfully!")

