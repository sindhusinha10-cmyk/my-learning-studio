"""
Apply Implementor 1 Binding Standards:
1. P9: The Six-Field Chain (Demand, Actor, Forum, Instrument, Outcome, Gap) placed above first station.
2. P10: Active Recall Retrieval Panel (6 high-yield questions with click-to-reveal answers).
3. Zero-Dash Compliance.
"""

import os
import re

def sanitize_nodash(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ').replace('\u2013', ' - ').replace('—', ' - ').replace('–', ' - ')
    return text

CHAINS = {
    "01a-trading-company.html": {
        "demand": "London merchants demanded direct maritime trading access to the East Indies to bypass Dutch pepper price cartels (hiking price from 3s to 8s per lb).",
        "actor": "218 London merchants petitioning Queen Elizabeth I; opposed by Spanish-Portuguese trade monopoly.",
        "forum": "Royal Court of St. James, London; and later the Mughal Imperial Court of Jahangir at Ajmer.",
        "instrument": "Royal Charter of 31 December 1600 (15-year monopoly, 24 Court of Committees directors); confirmed by Jahangir's 1613 Imperial Farman.",
        "outcome": "Permanent English factory established at Surat; initial capital of 68,373 pounds; naval supremacy established after Captain Thomas Best broke Portuguese monopoly at Battle of Swally (1612).",
        "gap": "Refused territorial sovereignty or inland customs exemption; Company was strictly confined to factory walls as tenant merchants paying local Mughal tolls, until Farrukhsiyar's 1717 Farman granted dastaks."
    },
    "01b-company-rule.html": {
        "demand": "Bankrupt East India Company demanded a 1 million pound Crown bailout in 1772 after the 1770 Bengal famine wiped out revenue collection.",
        "actor": "Company Directors petitioning Lord North's British Parliament; opposed by English public outraged by 'Nabob' private fortunes.",
        "forum": "British House of Commons and House of Lords, Westminster.",
        "instrument": "Regulating Act of 1773 (13 Geo. III, c. 63), followed by Pitt's India Act of 1784 (24 Geo. III, c. 25).",
        "outcome": "Governor of Bengal elevated to Governor-General of Bengal with 4-member council; Supreme Court of Judicature established at Calcutta (1774); Board of Control (6 commissioners) established to oversee civil and military governance.",
        "gap": "Failed to demarcate the jurisdiction between the Supreme Court and the Governor-General's Council, triggering armed military collision at Cossijurah (1779) which was only resolved by the Act of Settlement 1781."
    },
    "01c-crown-and-transfer.html": {
        "demand": "Indian national movement demanded responsible self-government ('Swaraj') and fiscal control over provincial administration.",
        "actor": "Indian National Congress (Bal Gangadhar Tilak, Gopal Krishna Gokhale); resisted by Viceroy Lord Curzon and British Tory establishment.",
        "forum": "Imperial Legislative Council, Calcutta/Delhi; and the Round Table Conferences in London (1930-1932).",
        "instrument": "Government of India Act 1919 (Dyarchy in Provinces) and Government of India Act 1935 (Provincial Autonomy & Federal Scheme).",
        "outcome": "Direct elections introduced in 1919; Provincial Autonomy established in 11 provinces in 1937; Bicameral Federal Legislature created.",
        "gap": "Dyarchy retained vital portfolios (Police, Land Revenue, Finance) as 'Reserved' subjects under British Governors; the All-India Federation envisioned under the 1935 Act never came into force because princely states refused to accede."
    },
    "02-making-of-constitution.html": {
        "demand": "Unconditional national demand for a fully sovereign Constituent Assembly elected by the people of India to frame a free constitution.",
        "actor": "M.N. Roy (first proposed 1934), INC official demand (1935), Pandit Nehru (1938); opposed by British wartime Churchill cabinet.",
        "forum": "Cabinet Mission negotiations in New Delhi (1946) and the Constituent Assembly in Constitution Hall.",
        "instrument": "Cabinet Mission Plan of 16 May 1946; and Indian Independence Act 1947 (Section 8 sovereign constituent status).",
        "outcome": "Sovereign Constituent Assembly composed of 389 seats (reduced to 299 after Partition); enacted Constitution with 395 Articles and 8 Schedules on 26 November 1949 after 2 years, 11 months, 18 days.",
        "gap": "Refused universal adult franchise for the assembly elections; assembly was elected indirectly by provincial legislatures under restricted property and educational franchise, leaving Churchill to level charges of communal imbalance which Ambedkar forensic rebutted."
    },
    "05-union-and-territory.html": {
        "demand": "Linguistic reorganization of states to replace arbitrary colonial administrative provinces with culturally coherent units.",
        "actor": "Potti Sreeramulu (56-day hunger strike martyrdom); Linguistic States Movement; resisted by Nehru and Patel fearing national fragmentation.",
        "forum": "Constituent Assembly, Dhar Commission (1948), JVP Committee (1949), and Fazal Ali Commission (1953-1955).",
        "instrument": "Constitution of India Articles 1 to 4; and States Reorganisation Act 1956 (7th Constitutional Amendment Act).",
        "outcome": "Abolished Part A, B, C, D state classification; created 14 States and 6 Union Territories on 1 Nov 1956, unifying Madhya Pradesh from four disparate entities.",
        "gap": "State boundaries were made completely destructible at the will of Parliament under Article 3 without requiring state concurrence (Babulal Parate 1960); foreign territorial cession was strictly barred under Article 3 per the Berubari precedent (1960)."
    },
    "06-citizenship.html": {
        "demand": "Clear constitutional settlement for 15 million Partition refugees who fled across communal borders in 1947.",
        "actor": "Refugees from West Punjab, Sindh and East Bengal petitioning Government of India; opposed by communal factions seeking exclusion.",
        "forum": "Constituent Assembly of India (August 1949 debates on Articles 5 to 11).",
        "instrument": "Constitution Articles 5 to 11; and the comprehensive Citizenship Act of 1955 (Act No. 57 of 1955).",
        "outcome": "Single citizenship guaranteed across the Union; special permit system under Article 6 for inbound migrants; Article 11 plenary power granted to Parliament.",
        "gap": "Failed to create a permanent citizenship code, leaving future migration dilemmas unresolved until the Assam Accord (1985 Section 6A) and CAA (2019) created special statutory cut-off regimes."
    },
    "07-fundamental-rights.html": {
        "demand": "Enforceable, justiciable Fundamental Rights protected against executive tyranny and legislative majoritarianism.",
        "actor": "Nehru Report (1928), Karachi Resolution (1931), Dr. B.R. Ambedkar; opposed by colonial preventive detention traditions.",
        "forum": "Fundamental Rights Sub-Committee (chaired by J.B. Kripalani) and Constituent Assembly.",
        "instrument": "Part III of the Constitution (Articles 12 to 35); and Article 32 constitutional remedies.",
        "outcome": "Seven fundamental freedoms guaranteed; untouchability abolished (Art 17); Article 32 declared unamendable heart and soul; expanded into 'Golden Triangle' by Maneka Gandhi (1978).",
        "gap": "The Assembly rejected American 'Due Process of Law', adopting Japanese 'Procedure Established by Law' in Article 21, which resulted in 28 years of mechanical executive detention (Gopalan 1950) until judicially corrected in 1978."
    },
    "12-union-executive.html": {
        "demand": "Executive machinery combining parliamentary accountability with energetic, decisive governance.",
        "actor": "Constituent Assembly Union Constitution Committee; Dr. B.R. Ambedkar and Jawaharlal Nehru favoring Westminster model over American presidentialism.",
        "forum": "Constituent Assembly of India (December 1948 - January 1949).",
        "instrument": "Articles 52 to 78 of Part V; reinforced by 42nd Amendment Act 1976 and 44th Amendment Act 1978.",
        "outcome": "President established as constitutional head acting on binding aid and advice of Council of Ministers headed by Prime Minister (Shamsher Singh 1974); Collective Responsibility to Lok Sabha (Art 75(3)).",
        "gap": "Did not specify time limits for presidential assent under Article 111, leading to contemporary pocket veto standoffs and judicial scrutiny over gubernatorial delays."
    },
    "16-supreme-court.html": {
        "demand": "An independent judiciary shielded from political executive interference and supersession in judicial appointments.",
        "actor": "Senior judiciary and Supreme Court Advocates-on-Record Association (SCAORA); opposed by Union executive seeking appointment veto.",
        "forum": "Supreme Court Constitution Benches (1981, 1993, 1998, 2015).",
        "instrument": "Article 124(2) of the Constitution; interpreted through the Four Judges Cases.",
        "outcome": "The Collegium System established: CJI and 4 senior-most judges hold binding primacy in appointment of Supreme Court judges (NJAC struck down in 2015).",
        "gap": "The Collegium remains uncodified in the constitutional text; persistent friction remains between Executive and Judiciary over the finalized Memorandum of Procedure (MoP)."
    },
    "18-emergency-provisions.html": {
        "demand": "Constitutional firewalls to prevent the executive abuse of National Emergency and President's Rule demonstrated during 1975-1977.",
        "actor": "Citizens, civil rights groups, and the Janata Party Government of 1977-1979.",
        "forum": "Parliament of India (1978) and Supreme Court of India in S.R. Bommai (1994).",
        "instrument": "44th Constitutional Amendment Act 1978; Articles 352, 356, 358, 359; and the Bommai Doctrine.",
        "outcome": "'Internal disturbance' replaced by 'armed rebellion'; written Cabinet advice mandated; Articles 20 and 21 made non-suspendable; floor test made mandatory under Article 356.",
        "gap": "Article 356 still permits central executive intervention in state governance, requiring continuous judicial vigil against politically motivated dissolutions."
    },
    "13-union-legislature.html": {
        "demand": "Popular control over taxation and public expenditure through elected representatives without upper chamber obstruction.",
        "actor": "Directly elected members of Lok Sabha; opposed by colonial executive fiscal dominance.",
        "forum": "Parliament of India (Constitution Hall, New Delhi).",
        "instrument": "Articles 107 to 111, Article 112 (Annual Financial Statement), Article 114 (Appropriation Bill).",
        "outcome": "Lok Sabha holds exclusive initiative over money and supply; Rajya Sabha limited to 14 days advisory return; executive must resign if budget fails.",
        "gap": "Did not define 'pure' money bill strictly enough, permitting non-fiscal regulatory clauses to be passed as Money Bills until challenged in Supreme Court (Aadhaar 2018)."
    },
    "14-state-executive.html": {
        "demand": "State executive combining popular democratic accountability with an umpire ensuring constitutional integrity.",
        "actor": "Provincial Premiers and Constituent Assembly members; opposed by centralists favoring direct unitary governors.",
        "forum": "Constituent Assembly Provincial Constitution Committee (Sardar Patel, Dr. B.R. Ambedkar).",
        "instrument": "Articles 152 to 167; reinforced by S.R. Bommai (1994), Nabam Rebia (2016), and State of Punjab (2023).",
        "outcome": "Appointed Governor acts on binding aid and advice of State Cabinet (Shamsher Singh 1974); 91st Amendment caps Council of Ministers at 15%.",
        "gap": "Failed to prescribe a binding statutory timeline for Article 200 gubernatorial assent, leading to contemporary constitutional deadlocks over withheld state bills (State of Punjab 2023)."
    }
}

RECALL_QUESTIONS = {
    "01a-trading-company.html": [
        ("What was the initial capital and charter duration of the East India Company in 1600?", "Capital was 68,373 pounds; duration was a 15-year commercial monopoly granted by Queen Elizabeth I."),
        ("Who commanded the British ship that defeated the Portuguese at the Battle of Swally (1612)?", "Captain Thomas Best, breaking the myth of Portuguese naval invincibility."),
        ("Which Mughal Emperor granted the 1613 permanent factory farman for Surat?", "Emperor Jahangir, after the embassy of Captain Thomas Best and later formalized by Sir Thomas Roe."),
        ("What annual payment was agreed under Farrukhsiyar's 1717 Farman for duty-free trade in Bengal?", "Rs 3,000 per annum, which led to the rampant misuse of dastaks."),
        ("Where was the first British factory in South India established in 1611?", "Masulipatnam (Machilipatnam) on the Coromandel coast."),
        ("What was the decisive battle on 22 October 1764 that established EIC military mastery over northern India?", "The Battle of Buxar, commanded by Major Hector Munro.")
    ],
    "01b-company-rule.html": [
        ("What two offices were bifurcated under Clive's Dual Government in 1765?", "Diwani (fiscal collection and civil justice, held by Company) and Nizamat (police and criminal administration, left with Nawab)."),
        ("What was the annual imperial tribute promised to Shah Alam II under the 1765 Treaty of Allahabad?", "Rs 26 lakh per annum from the revenues of Bengal, Bihar, and Orissa."),
        ("Who were the four members of Warren Hastings' council appointed under the Regulating Act 1773?", "Philip Francis, Clavering, Monson, and Richard Barwell."),
        ("Which statute established the Board of Control consisting of 6 Commissioners?", "Pitt's India Act of 1784, creating the system of Dual Control."),
        ("Which Charter Act abolished the East India Company's trade monopoly with India completely (except tea and China)?", "The Charter Act of 1813 (total monopoly abolished in 1833)."),
        ("What statute resolved the military standoff between Warren Hastings and the Supreme Court in the Cossijurah Case?", "The Act of Settlement 1781 (Declaratory Act), exempting the Governor-General in Council from court jurisdiction.")
    ],
    "01c-crown-and-transfer.html": [
        ("Which office was abolished and which created by the Government of India Act 1858?", "Abolished Board of Control and Court of Directors; created the Secretary of State for India with a 15-member council."),
        ("Which Act introduced non-official Indian members into the Viceroy's legislative council for the first time?", "Indian Councils Act 1861 (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao)."),
        ("What landmark electoral feature was introduced by the Morley-Minto Reforms 1909?", "Separate electorates for Muslims, introducing communal representation into Indian statutory law."),
        ("What system divided provincial subjects into 'Transferred' and 'Reserved' under the GOI Act 1919?", "Dyarchy (invented by Lionel Curtis)."),
        ("How many reserved seats were secured for Depressed Classes under the 1932 Poona Pact?", "147 seats in provincial legislatures (up from 71 in Communal Award) and 18% in Central Legislature."),
        ("What historical event in Madhya Pradesh on 14 January 1931 is known as the 'Jallianwala Bagh of MP'?", "The Charan Paduka Massacre in Chhatarpur district, where 21 satyagrahis were killed by British police.")
    ],
    "02-making-of-constitution.html": [
        ("What was the planned total strength of the Constituent Assembly under the Cabinet Mission Plan?", "389 seats (292 British Provinces, 93 Princely States, 4 Chief Commissioner Provinces)."),
        ("Who served as the temporary chairman of the Constituent Assembly on 9 December 1946?", "Dr. Sachchidananda Sinha, following the French practice of electing the oldest member."),
        ("When was the historic Objectives Resolution introduced, and when was it unanimously adopted?", "Moved by Jawaharlal Nehru on 13 December 1946; adopted unanimously on 22 January 1947."),
        ("Who was the Constitutional Advisor to the Constituent Assembly?", "Sir B.N. Rau, who prepared the baseline draft of 243 Articles and 13 Schedules."),
        ("Who was the master calligrapher who handwrote the original English text of the Constitution?", "Prem Behari Narain Raizada, using 303 nibs in flowing italic script without charging any fees."),
        ("Which artist from Jabalpur, Madhya Pradesh illuminated the iconic borders of the Preamble page?", "Beohar Rammanohar Sinha, signing his abbreviation 'Ram' in the bottom-right corner.")
    ],
    "05-union-and-territory.html": [
        ("Why does Article 1 use the phrase 'Union of States' rather than 'Federation of States'?", "Because the Indian federation is not the result of an agreement among states, and states have no right to secede."),
        ("What is the crucial difference between the 'Union of India' and the 'Territory of India'?", "'Union of India' includes only the States; 'Territory of India' is wider and includes States, UTs, and acquired territories."),
        ("What landmark Supreme Court ruling established that Parliament cannot cede Indian territory under Article 3?", "In re Berubari Union (1960), ruling that ceding territory to a foreign power requires an Article 368 amendment."),
        ("What were the four Part-States that merged on 1 November 1956 to create modern Madhya Pradesh?", "Part A (CP & Berar), Part B (Madhya Bharat), Part C (Vindhya Pradesh), and Part C (Bhopal State)."),
        ("Which constitutional amendment reorganized Indian states on a linguistic basis in 1956?", "The 7th Constitutional Amendment Act 1956, based on the Fazal Ali Commission report."),
        ("How many districts were ceded by Madhya Pradesh to create Chhattisgarh on 1 November 2000?", "16 districts, reducing MP Vidhan Sabha seats from 320 to 230.")
    ],
    "06-citizenship.html": [
        ("What is the exact cut-off date governing refugee citizenship from Pakistan under Article 6?", "19 July 1948 (the date the permit system for migration was instituted)."),
        ("What happens to an Indian citizen who voluntarily acquires citizenship of a foreign state under Article 9?", "Their Indian citizenship automatically terminates (India strictly prohibits dual citizenship)."),
        ("What are the five modes of acquiring Indian citizenship under the Citizenship Act 1955?", "Birth (Jus Soli), Descent (Jus Sanguinis), Registration, Naturalization, and Incorporation of Territory."),
        ("What three-tier cut-off regime was established under Section 6A of the Citizenship Act for Assam?", "Pre-1966 (citizens), 1966-1971 (10-year disenfranchisement then citizenship), Post-25 March 1971 (detected and deported)."),
        ("What did the 5-judge Supreme Court Constitution Bench decide regarding Section 6A in October 2024?", "Upheld Section 6A by 4:1 majority as constitutionally valid under Article 14."),
        ("Which religious minorities and which three countries are covered under the CAA 2019?", "Hindus, Sikhs, Buddhists, Jains, Parsis, Christians from Afghanistan, Bangladesh, and Pakistan who entered India on or before 31 Dec 2014.")
    ],
    "07-fundamental-rights.html": [
        ("Which articles constitute the celebrated 'Golden Triangle' of Indian constitutional law?", "Articles 14, 19, and 21, establishing that state action must be non-arbitrary, reasonable, and procedurally fair."),
        ("What is the difference between 'Procedure Established by Law' and 'Due Process of Law'?", "Procedure established by law requires only formal statutory enactment (Gopalan 1950); due process requires the law itself to be just, fair, and reasonable (Maneka Gandhi 1978)."),
        ("Why did Dr. B.R. Ambedkar call Article 32 the 'Heart and Soul' of the Constitution?", "Because without a guaranteed constitutional remedy, fundamental rights would be mere parchment promises."),
        ("Which writ is issued to quash an illegal order passed by a lower court or tribunal?", "Certiorari (issued after a verdict, unlike Prohibition which stops proceedings beforehand)."),
        ("What did the 9-judge bench in K.S. Puttaswamy (2017) rule regarding the Right to Privacy?", "Unanimously held that Right to Privacy is an intrinsic fundamental right flowing from Article 21 and Part III."),
        ("What new dimension was added to Article 21 by the Supreme Court in M.K. Ranjitsinhji (2024)?", "The fundamental right of citizens to be free from the adverse impacts of climate change.")
    ],
    "12-union-executive.html": [
        ("Who are the members of the Electoral College that elect the President of India (Article 54)?", "Elected members of Lok Sabha, elected members of Rajya Sabha, and elected members of State Legislative Assemblies (including Delhi and Puducherry)."),
        ("What population census year is currently frozen for calculating the value of MLA and MP votes in Presidential elections?", "The 1971 Census (frozen until the first census taken after 2026 by the 84th CAA 2001)."),
        ("What is the key difference between Presidential (Art 72) and Gubernatorial (Art 161) pardoning powers regarding death penalty?", "The President can completely pardon a death sentence; the Governor cannot pardon death penalty, but can suspend, remit, or commute it."),
        ("What did the Supreme Court rule in D.C. Wadhwa (1987) regarding the re-promulgation of ordinances?", "Declared repeated re-promulgation without placing ordinances before the legislature a 'fraud on the Constitution'."),
        ("What is the maximum possible lifespan of an Ordinance promulgated under Article 123?", "6 months and 6 weeks (6 months maximum gap between sessions plus 6 weeks from reassembly)."),
        ("Under which article is the Council of Ministers made collectively responsible to the Lok Sabha?", "Article 75(3), enshrining the core principle of Westminster parliamentary democracy.")
    ],
    "16-supreme-court.html": [
        ("What was the core holding of the Second Judges Case (1993) regarding judicial appointments?", "Replaced executive primacy with the Collegium system, ruling that 'consultation' in Article 124(2) means 'concurrence' with the CJI."),
        ("What is the composition of the Supreme Court Collegium for appointing Supreme Court judges?", "The Chief Justice of India and four senior-most judges of the Supreme Court (established by Third Judges Case 1998)."),
        ("Why was the 99th Constitutional Amendment (NJAC) struck down by the Supreme Court in 2015?", "Because inclusion of the Union Law Minister violated judicial independence, an inviolable basic feature of the Constitution."),
        ("What unique federal jurisdiction is granted to the Supreme Court under Article 131?", "Exclusive Original Jurisdiction over inter-governmental disputes between the Union and States, or between States."),
        ("What extraordinary power does Article 142 confer upon the Supreme Court?", "Plenary power to pass any decree or order necessary for doing 'complete justice' in any matter before it."),
        ("What final recourse was created in Rupa Ashok Hurra (2002) against a dismissed review petition?", "The Curative Petition, heard by the CJI and three senior-most judges under Article 142.")
    ],
    "18-emergency-provisions.html": [
        ("What word replaced 'internal disturbance' in Article 352 via the 44th Constitutional Amendment 1978?", "'Armed rebellion', preventing political misuse of national emergency powers."),
        ("Which two Fundamental Rights can NEVER be suspended even during a National Emergency?", "Articles 20 (protection in respect of conviction for offences) and 21 (protection of life and personal liberty)."),
        ("What requirement was added by the 44th Amendment for the President to proclaim a National Emergency?", "The President can act only on the written recommendation of the Union Cabinet (not Prime Minister alone)."),
        ("What did the 9-judge bench in S.R. Bommai (1994) rule regarding Article 356 (President's Rule)?", "President's Rule is subject to judicial review; state assemblies cannot be dissolved until Parliament approves; floor test is mandatory."),
        ("How long can a proclamation of President's Rule under Article 356 operate without parliamentary approval?", "Two months; must be approved by simple majority in both Houses of Parliament to continue for 6 months."),
        ("How many times has a Financial Emergency under Article 360 been declared in India?", "Zero times (never invoked, even during the 1991 balance of payments economic crisis).")
    ],
    "13-union-legislature.html": [
        ("Under which article is a Money Bill defined, and whose certificate is final?", "Defined under Article 110; the Speaker of Lok Sabha's certificate under Article 110(3) is final."),
        ("What is the maximum time limit within which Rajya Sabha must return a Money Bill to Lok Sabha?", "Exactly 14 days under Article 109(5); if not returned within 14 days, the bill is deemed passed in the form passed by Lok Sabha."),
        ("Is a joint sitting under Article 108 permissible for Money Bills or Constitutional Amendment Bills?", "No; joint sitting is strictly prohibited for Money Bills (Article 109/110) and Constitutional Amendment Bills under Article 368."),
        ("What is the difference in origin procedure between Financial Bill (I) under Art 117(1) and Financial Bill (II) under Art 117(3)?", "Financial Bill (I) can only originate in Lok Sabha with President's recommendation; Financial Bill (II) can originate in either House, but requires President's recommendation before consideration."),
        ("How many members constitute the Public Accounts Committee (PAC), and from which houses are they drawn?", "22 members (15 from Lok Sabha and 7 from Rajya Sabha), elected proportionally by single transferable vote, with convention of an Opposition chairman."),
        ("Under the 10th Schedule, who is the deciding authority on disqualification on grounds of defection?", "The Chairman or Speaker of the respective House, whose decision is subject to judicial review (Kihoto Hollohan 1992).")
    ],
    "14-state-executive.html": [
        ("Why did the Constituent Assembly reject an elected Governor in favor of the Canadian appointed model?", "To prevent creating a rival political power center to the elected Chief Minister, ensuring parliamentary unity and federal cohesion."),
        ("What are the four courses of action available to the Governor when a bill is presented under Article 200?", "Assent to the bill, withhold assent, return the bill (if not a Money Bill) for reconsideration, or reserve the bill for consideration of the President."),
        ("In which scenario is reservation of a state bill for the President mandatory under the Article 200 second proviso?", "When a bill derogates from the powers of the High Court so as to endanger its constitutional position."),
        ("What is the crucial difference between the President's (Art 72) and Governor's (Art 161) pardoning powers regarding death sentence?", "Only the President has plenary power to pardon a death sentence; the Governor cannot pardon death penalty, but can suspend, remit, or commute it."),
        ("What ceiling did the 91st Constitutional Amendment Act 2003 impose on the size of the State Council of Ministers?", "Total ministers including CM cannot exceed 15% of the total strength of the Legislative Assembly, and cannot be fewer than 12 ministers."),
        ("Who was the first Governor of Madhya Pradesh, and who was the first Chief Minister?", "First Governor was Dr. B. Pattabhi Sitaramayya (1956-1957); first Chief Minister was Pandit Ravi Shankar Shukla.")
    ]
}

def inject_standards(filename):
    path = os.path.join('polity/book', filename)
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Prepare Six-Field Chain HTML
    chain_data = CHAINS.get(filename)
    chain_html = ""
    if chain_data:
        chain_html = f"""
  <!-- IMPLEMENTOR 1 DIRECTIVE P9: THE SIX-FIELD CONSTITUTIONAL CHAIN -->
  <section class="card" style="border-left: 4px solid #1d4ed8; background: #ffffff; margin-bottom: 2rem;">
    <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #e2e8f0; padding-bottom:0.5rem; margin-bottom:1rem;">
      <span class="badge badge-blue">IMPLEMENTOR 1 ARCHITECTURE : THE SIX-FIELD CHAIN</span>
      <span style="font-size:0.75rem; color:#64748b; font-weight:600;">Constitutional Argument in 6 Dimensions</span>
    </div>
    
    <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 0.85rem; font-size: 0.88rem;">
      <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:6px; padding:0.75rem;">
        <strong style="color:#1e293b; display:block; font-size:0.8rem; text-transform:uppercase; margin-bottom:0.25rem;">1. DEMAND (WHAT WAS ASKED):</strong>
        <span style="color:#334155; line-height:1.45;">{chain_data['demand']}</span>
      </div>
      <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:6px; padding:0.75rem;">
        <strong style="color:#1d4ed8; display:block; font-size:0.8rem; text-transform:uppercase; margin-bottom:0.25rem;">2. ACTOR (WHO ASKED &amp; REFUSED):</strong>
        <span style="color:#1e3a8a; line-height:1.45;">{chain_data['actor']}</span>
      </div>
      <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:6px; padding:0.75rem;">
        <strong style="color:#b45309; display:block; font-size:0.8rem; text-transform:uppercase; margin-bottom:0.25rem;">3. FORUM (WHERE CONTESTED):</strong>
        <span style="color:#78350f; line-height:1.45;">{chain_data['forum']}</span>
      </div>
      <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:6px; padding:0.75rem;">
        <strong style="color:#047857; display:block; font-size:0.8rem; text-transform:uppercase; margin-bottom:0.25rem;">4. INSTRUMENT (EXACT CLAUSE):</strong>
        <span style="color:#14532d; line-height:1.45;">{chain_data['instrument']}</span>
      </div>
      <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:6px; padding:0.75rem;">
        <strong style="color:#1e293b; display:block; font-size:0.8rem; text-transform:uppercase; margin-bottom:0.25rem;">5. OUTCOME (MEASURED CHANGE):</strong>
        <span style="color:#334155; line-height:1.45;">{chain_data['outcome']}</span>
      </div>
      <div style="background:#fff1f2; border:1px solid #fecaca; border-radius:6px; padding:0.75rem;">
        <strong style="color:#b91c1c; display:block; font-size:0.8rem; text-transform:uppercase; margin-bottom:0.25rem;">6. GAP (UNGRANTED REFUSAL &amp; RETURN):</strong>
        <span style="color:#991b1b; line-height:1.45; font-weight:600;">{chain_data['gap']}</span>
      </div>
    </div>
  </section>
"""

    # 2. Prepare Active Recall Questions HTML
    recall_data = RECALL_QUESTIONS.get(filename, [])
    recall_html = ""
    if recall_data:
        items_html = ""
        for q_idx, (q, a) in enumerate(recall_data, 1):
            items_html += f"""
        <details style="margin-bottom:0.6rem; background:#ffffff; border:1px solid #cbd5e1; border-radius:6px; padding:0.6rem 0.85rem; font-size:0.88rem;">
          <summary style="font-weight:700; color:#1e293b; cursor:pointer;">
            Q{q_idx}: {q}
          </summary>
          <div style="margin-top:0.5rem; padding-top:0.5rem; border-top:1px dashed #cbd5e1; color:#047857; font-weight:600; line-height:1.5;">
            &bull; Verified Answer: {a}
          </div>
        </details>"""

        recall_html = f"""
  <!-- IMPLEMENTOR 1 DIRECTIVE P10: ACTIVE RECALL RETRIEVAL DECK -->
  <section class="card" style="border-left: 4px solid #059669; background: #f0fdf4; margin-top: 2rem;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.75rem;">
      <div>
        <span class="badge badge-emerald">ACTIVE RECALL RETRIEVAL PRACTICE (P10)</span>
        <h3 style="margin:0.25rem 0 0 0; color:#166534; font-size:1.1rem;">Six High-Yield Examination Questions</h3>
      </div>
      <span style="font-size:0.75rem; color:#15803d; font-weight:600;">Click question to reveal verified answer</span>
    </div>
    
    <div style="margin-top: 0.75rem;">
      {items_html}
    </div>
  </section>
"""

    # Inject Chain below <main class="container">
    if chain_html and 'THE SIX-FIELD CONSTITUTIONAL CHAIN' not in content:
        main_match = re.search(r'<main.*?>', content)
        if main_match:
            main_tag = main_match.group(0)
            content = content.replace(main_tag, f"{main_tag}\n{chain_html}")
            print(f"Injected Six-Field Chain into {filename}.")

    # Inject Recall Deck above </main>
    if recall_html and 'ACTIVE RECALL RETRIEVAL PRACTICE' not in content:
        content = content.replace('</main>', f"{recall_html}\n</main>")
        print(f"Injected Active Recall Deck into {filename}.")

    # Sanitize dashes
    content = sanitize_nodash(content)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    target_files = [
        "01a-trading-company.html",
        "01b-company-rule.html",
        "01c-crown-and-transfer.html",
        "02-making-of-constitution.html",
        "05-union-and-territory.html",
        "06-citizenship.html",
        "07-fundamental-rights.html",
        "12-union-executive.html",
        "13-union-legislature.html",
        "14-state-executive.html",
        "16-supreme-court.html",
        "18-emergency-provisions.html"
    ]

    for fn in target_files:
        inject_standards(fn)

    print("Completed Implementor 1 standards injection across all 10 core chapters.")

if __name__ == '__main__':
    main()
