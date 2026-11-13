"""
Complete 40-subtopic generator for Chapter 1: Pre-1857 Era (1400 to 1857).
Strict Zero-Dash compliance (no em-dashes or en-dashes).
Calm matte colors only.
"""

import json
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUTPUT_JSON = os.path.join(BASE_DIR, 'subjects', 'polity', '01-blueprints', 'part-01', 'ch-01-full-taxonomy.json')

# Load existing Topics 1 to 4 if present
if os.path.exists(OUTPUT_JSON):
    with open(OUTPUT_JSON, 'r', encoding='utf-8') as f:
        TAXONOMY = json.load(f)
else:
    TAXONOMY = {}

# ==========================================
# TOPIC 5: DOUBLE GOVERNMENT, CORNWALLIS CODE & PERMANENT SETTLEMENT (1784 TO 1793)
# ==========================================
TAXONOMY.update({
  "SUB-5.1": {
    "topic": "Topic 5: Double Govt, Cornwallis Code & Settlement (1784 to 1793)",
    "topicId": "TOPIC-5",
    "title": "5.1: Pitt's India Act 1784: System of Double Government",
    "facts": ["F-01-077 (24 Geo. III, c. 25)", "F-01-078 (Board of Control 6 Members)", "F-01-079 (Court of Directors Commercial)", "F-01-080 (British Possessions in India)", "F-01-081 (Secret Committee)"],
    "why": "Following the fall of Fox-North coalition over the East India Bill, William Pitt the Younger established a dual control mechanism balancing Crown political supremacy with Company commercial autonomy.",
    "how": "Established a 6-member Crown-appointed Board of Commissioners for the Affairs of India (Board of Control), comprising the Chancellor of the Exchequer, a Secretary of State, and four Privy Councilors. The Board supervised all civil, military, and revenue governance. The Court of Directors retained commercial operations and civil service patronage.",
    "outcome": "Inaugurated the System of Double Government that endured until 1858, and for the first time officially designated Company territories as 'the British possessions in India'.",
    "trap": "Do not confuse Clive's Dual Government in Bengal (1765-1772) with Pitt's Double Government in London (1784-1858). Clive divided Bengal local administration; Pitt divided London imperial supervision.",
    "mp_link": "Board of Control dispatches directly dictated treaty boundaries and military engagements with the Marathas across Malwa and Bundelkhand.",
    "textTwin": "Pitt's India Act of 1784 established the System of Double Government that governed British India until 1858. A Crown-appointed six-member Board of Control directed all civil, military, and revenue affairs, while the Court of Directors retained commercial operations and patronage. Crucially, the statute formally designated Company territories as 'the British possessions in India', cementing parliamentary supremacy over imperial acquisitions.",
    "sketch": "Draw London apex: Crown dividing power into 'Board of Control (Political/Military/Revenue)' and 'Court of Directors (Commercial/Patronage)'. Label: 'System of Double Government (1784 to 1858)'.",
    "models": {
      "m3": "Statute of 1784 creating a 6-member Crown Board of Control to supervise Indian political and revenue affairs alongside Court of Directors.",
      "m5": "Features of the System of Double Government (1784): Subordinated political, civil, and military affairs to Crown Board of Control; left commercial management and patronage with Court of Directors; declared Company territories as 'British possessions in India'.",
      "m11": "Critically analyze the constitutional compromise embodied in Pitt's India Act of 1784, explaining how it balanced Crown sovereignty with corporate commercial privileges."
    }
  },
  "SUB-5.2": {
    "topic": "Topic 5: Double Govt, Cornwallis Code & Settlement (1784 to 1793)",
    "topicId": "TOPIC-5",
    "title": "5.2: Executive Council Reduction to 3 & Presidency Subordination",
    "facts": ["F-01-082 (Council Reduced 4 to 3)", "F-01-083 (Gov-Gen Plus 2 votes needed for majority)", "F-01-084 (Presidencies Strictly Subordinated)", "F-01-085 (Ban on Aggressive War)"],
    "why": "The 4-member council under the 1773 Act produced paralyzing stalemates; an odd-numbered executive was required to enable decisive gubernatorial leadership.",
    "how": "Reduced the Executive Councils of Bengal, Madras, and Bombay from four to three members, including the Commander-in-Chief. This allowed the Governor-General to pass any measure with the support of just one council member using his casting vote. The Act declared schemes of imperial conquest 'repugnant to the wish, honor, and policy of this nation' and made presidency subordination in foreign policy absolute.",
    "outcome": "Ended collegiate paralysis in Bengal and eliminated independent military diplomacy by Madras and Bombay.",
    "trap": "The statutory ban on aggressive wars was routinely violated in practice by Wellesley and Hastings under the pretext of self-defense.",
    "mp_link": "Presidency subordination ensured that all military treaties concluded with Scindia and Holkar were signed solely under Bengal supreme authority.",
    "textTwin": "Pitt's India Act of 1784 restructured the Executive Council by reducing its members from four to three. This ensured that the Governor-General needed the support of only one member to command a majority with his casting vote, terminating executive stalemates. The Act strictly forbade unauthorized wars and made the subordination of Madras and Bombay to Bengal absolute.",
    "sketch": "Draw Council bench: 'Governor-General' + 'Member 1' vs 'Member 2' + 'Member 3'. Casting vote arrow gives Governor-General effective working majority.",
    "models": {
      "m3": "Reduction of Executive Council members from 4 to 3 in 1784 to allow Governor-General to command a working majority with one ally.",
      "m5": "Executive reforms under 1784 Act: Reduced council size to eliminate stalemates; made presidency subordination absolute; declared schemes of territorial conquest contrary to British policy.",
      "m11": "Assess the institutional reforms of the executive councils and presidency relations under Pitt's India Act of 1784."
    }
  },
  "SUB-5.3": {
    "topic": "Topic 5: Double Govt, Cornwallis Code & Settlement (1784 to 1793)",
    "topicId": "TOPIC-5",
    "title": "5.3: Act of 1786: Cornwallis Veto & Commander-in-Chief Unification",
    "facts": ["F-01-086 (26 Geo. III, c. 16)", "F-01-087 (Cornwallis Preconditions)", "F-01-088 (Executive Veto Power)", "F-01-089 (Dual Office GG + C-in-C)"],
    "why": "Lord Cornwallis refused to accept the Governor-Generalship without absolute authority to override council resistance and personal command of the armed forces.",
    "how": "Parliament passed the Act of 1786 (26 Geo. III, c. 16). It empowered the Governor-General, in extraordinary cases affecting the safety, tranquility, or interests of British possessions, to override the majority of his council and act on his personal responsibility. It also permitted the offices of Governor-General and Commander-in-Chief to be held by the same person.",
    "outcome": "Transformed the Governor-General from a collegiate chairman into a near-autocratic imperial proconsul capable of executing decisive military and administrative reforms.",
    "trap": "The veto was not meant for routine daily business; it required the Governor-General to record explicit written reasons in council minutes.",
    "mp_link": "Cornwallis exercised these combined civil and military powers to prosecute the Third Anglo-Mysore War and enforce diplomatic treaties across Central India.",
    "textTwin": "Passed specifically to satisfy Lord Cornwallis conditions for accepting office, the Act of 1786 granted the Governor-General extraordinary power to override the majority of his council on critical matters of state. It also unified the supreme civil office of Governor-General with the military post of Commander-in-Chief, establishing decisive executive supremacy.",
    "sketch": "Draw figure 'Lord Cornwallis (1786)'. Left hand 'Executive Veto over Council'. Right hand 'Sword of Commander-in-Chief'. Label 'Birth of Imperial Proconsul'.",
    "models": {
      "m3": "Statute of 1786 granting Lord Cornwallis executive veto power over his council and combining the offices of Governor-General and Commander-in-Chief.",
      "m5": "Constitutional importance of Act of 1786: Converted Governor-General into supreme executive head; provided emergency overriding veto power; unified military and civil supreme commands under a single imperial officer.",
      "m11": "Explain how the Act of 1786 altered the balance of executive authority in British India, transforming the nature of gubernatorial leadership."
    }
  },
  "SUB-5.4": {
    "topic": "Topic 5: Double Govt, Cornwallis Code & Settlement (1784 to 1793)",
    "topicId": "TOPIC-5",
    "title": "5.4: The Cornwallis Code (1793): Separation of Revenue from Judiciary",
    "facts": ["F-01-090 (Cornwallis Code May 1793)", "F-01-091 (Divestment of Collector Judicial Powers)", "F-01-092 (District Judge Office Created)", "F-01-093 (Hierarchy of Civil Appeals)", "F-01-094 (Government Liable to Suing)"],
    "why": "Combining tax assessment and judicial adjudication in the District Collector made the state judge in its own cause, encouraging extortion and denying subjects legal redress.",
    "how": "Enacted as a body of 48 regulations drafted by Sir George Barlow. Reg. II of 1793 stripped District Collectors of all judicial and magisterial powers, restricting them purely to revenue assessment. Created distinct civil District Judges (Zila Judges) and an appellate hierarchy: Munsif -> Registrar -> District Judge -> Provincial Court of Appeal (Calcutta, Dacca, Murshidabad, Patna) -> Sadar Diwani Adalat. Crucially, Company executive officers were made personally liable in civil courts for wrongful acts.",
    "outcome": "Established the doctrine of the Rule of Law and separation of powers in British Indian administration, laying the structural blueprint of modern district governance.",
    "trap": "The separation applied to civil courts and revenue; criminal policing was placed under the District Judge as magistrate, which was reunited with the Collector in 1859.",
    "mp_link": "The Cornwallis separation principle was later adapted into the judicial and revenue administration of the Sagar-Narmada territories.",
    "textTwin": "Promulgated in May 1793, the Cornwallis Code established the foundational separation of powers in British India. Regulation II stripped District Collectors of judicial authority, confining them to revenue collection, and created independent District Judges to head civil adjudication. It created a tiered appellate court hierarchy and declared that government officials could be sued in ordinary courts for official wrongs, institutionalizing the Rule of Law.",
    "sketch": "Draw district split: Apex 'District Collector (Tax Only)' separated by concrete wall from 'District Judge (Civil Adjudication & Rule of Law)'. Label 'Cornwallis Code 1793'.",
    "models": {
      "m3": "Administrative and judicial code promulgated by Lord Cornwallis in 1793 separating revenue collection from judicial adjudication.",
      "m5": "Pillars of the Cornwallis Code 1793: Stripped Collectors of magisterial powers; established independent District Judges; created hierarchical civil courts of appeal; subjected Company executive officers to judicial liability under ordinary law.",
      "m11": "'The Cornwallis Code of 1793 laid the institutional bedrock of the Rule of Law and administrative separation of powers in modern India.' Critically evaluate."
    }
  },
  "SUB-5.5": {
    "topic": "Topic 5: Double Govt, Cornwallis Code & Settlement (1784 to 1793)",
    "topicId": "TOPIC-5",
    "title": "5.5: Permanent Settlement of Bengal (1793): 10/11th State Formula & Sunset Law",
    "facts": ["F-01-095 (Bengal Regulation I of 1793)", "F-01-096 (Perpetual Fixation of Assessment)", "F-01-097 (10/11th State vs 1/11th Zamindar)", "F-01-098 (Sunset Law Auction Clause)", "F-01-099 (John Shore Debate)"],
    "why": "The Company required guaranteed, predictable annual revenue to finance military expansion and China trade, while hoping to create a loyal class of landed gentry.",
    "how": "Enacted by Bengal Regulation I of 1793 after fierce debate between John Shore (who favored a 10-year settlement) and Cornwallis. Recognized zamindars as absolute proprietary owners of the land. State revenue demand was fixed in perpetuity at 2.68 Crore rupees. From the gross collection, 10/11th went to the Company state and 1/11th to the zamindar. Under the strict Sunset Law (Regulation XIV of 1793), if revenue was not deposited by sunset of the specified date, the zamindari estate was immediately seized and auctioned.",
    "outcome": "Secured state revenue but ruined hereditary zamindars (over 50% of estates auctioned within 20 years), created absentee landlords, and reduced peasants to tenants-at-will.",
    "trap": "The 10/11th share was an exorbitant burden on the zamindars; the Sunset Law evicted hundreds of traditional aristocratic houses in Bengal.",
    "mp_link": "Lessons from Bengal agrarian distress caused British administrators to reject the Permanent Settlement in Central India, adopting the temporary Malguzari system instead.",
    "textTwin": "Bengal Regulation I of 1793 enacted the Permanent Settlement, fixing land revenue demand in perpetuity. Zamindars were recognized as proprietary owners entitled to 1/11th of gross collections, while 10/11th went to the Company. Under the rigorous Sunset Law, failure to pay revenue by sunset of the due date triggered instant public auction. While it guaranteed imperial treasury receipts, it devastated traditional zamindars and stripped peasants of customary occupancy rights.",
    "sketch": "Draw revenue pie: '10/11th State Share (Company Perpetual Guarantee)' vs '1/11th Zamindar Share'. Beside it draw setting sun with label 'Sunset Law: Unpaid Revenue = Immediate Estate Auction'.",
    "models": {
      "m3": "Agrarian settlement enacted by Cornwallis in 1793 fixing state land revenue demand in perpetuity with zamindars as proprietors.",
      "m5": "Features of Permanent Settlement 1793: Fixed revenue demand in perpetuity based on 10/11th state and 1/11th zamindar formula; recognized zamindars as private owners; enforced payment through ruthless Sunset Law; created loyal landlord lobby.",
      "m11": "Critically analyze the socio-economic and institutional impact of the Permanent Settlement of 1793 on the agrarian structure of Bengal."
    }
  },
  "SUB-5.6": {
    "topic": "Topic 5: Double Govt, Cornwallis Code & Settlement (1784 to 1793)",
    "topicId": "TOPIC-5",
    "title": "5.6: Charter Act of 1793: 20-Year Renewal & Indian Revenues Paying Board",
    "facts": ["F-01-100 (33 Geo. III, c. 52)", "F-01-101 (20-Year Commercial Monopoly Renewal)", "F-01-102 (Board of Control Salaries on Indian Revenues)", "F-01-103 (Local Transit Goods Allowance)"],
    "why": "The Company 20-year charter expired in 1793; Parliament renewed commercial privileges while shifting imperial administrative overheads onto the Indian taxpayer.",
    "how": "Renewed the Company commercial trade monopoly for an additional 20 years until 1813. Reaffirmed Cornwallis veto powers for future Governors-General. Crucially, the Act mandated that the salaries and expenses of the Board of Control and its London staff must be paid out of Indian revenues rather than the British Exchequer.",
    "outcome": "Inaugurated the institutional fiscal phenomenon later analyzed by Dadabhai Naoroji as the 'Home Charges' and economic Drain of Wealth.",
    "trap": "The Act required British Indian revenues to pay for British ministers sitting in London who exercised imperial control.",
    "mp_link": "The drain of wealth via Home Charges increased the fiscal pressure to annex revenue-rich territories across the Maratha belt.",
    "textTwin": "The Charter Act of 1793 extended the Company commercial privileges for another 20 years. It codified existing regulations and reaffirmed executive overriding veto powers. A significant fiscal provision mandated that the salaries and administrative expenses of the Board of Control in London be paid directly out of Indian revenues, initiating the institutionalized economic drain known as Home Charges.",
    "sketch": "Draw coin bag 'Indian Territorial Revenues'. Arrow pointing across ocean to London: 'Salaries of Crown Board of Control & Staff'. Label 'Birth of Institutional Drain of Wealth'.",
    "models": {
      "m3": "Charter statute of 1793 extending Company trade monopoly by 20 years and charging Board of Control salaries to Indian revenues.",
      "m5": "Significance of Charter Act of 1793: Extended commercial monopoly for two decades; codified regulatory practices; charged London Board of Control salaries to Indian revenues (genesis of Home Charges); confirmed executive overriding powers.",
      "m11": "Explain the significance of the Charter Act of 1793, evaluating its administrative codification and its contribution to the financial drain of wealth from India."
    }
  }
})

# ==========================================
# TOPIC 6: IMPERIAL PARAMOUNTCY, FREE TRADE & CENTRALIZATION (1798 TO 1833)
# ==========================================
TAXONOMY.update({
  "SUB-6.1": {
    "topic": "Topic 6: Free Trade, Paramountcy & Centralization (1798 to 1833)",
    "topicId": "TOPIC-6",
    "title": "6.1: Wellesley's Subsidiary Alliance System & Absorption of Princely States",
    "facts": ["F-01-104 (Lord Wellesley 1798)", "F-01-105 (Subsidiary Force Maintenance)", "F-01-106 (British Resident Stationed)", "F-01-107 (Surrender of External Sovereignty)", "F-01-108 (Hyderabad 1798, Mysore 1799, Awadh 1801, Peshwa 1802)"],
    "why": "Lord Wellesley sought to eliminate French revolutionary influence in India and establish uncontested British imperial paramountcy across the subcontinent.",
    "how": "Native states signing the alliance agreed to: disband their independent military forces; maintain a permanent British subsidiary force financed through territorial cessions or cash subsidies; accept a British Resident at their court; and surrender all external foreign relations (no wars, treaties, or employment of Europeans without British consent).",
    "outcome": "Dismantled princely military sovereignty from within, turning independent rulers into protected British vassals and establishing British paramountcy.",
    "trap": "The subsidiary alliance guaranteed the internal rule of the prince against rebellion, which insulated corrupt rulers from popular revolutions and caused systemic misgovernance.",
    "mp_link": "Treaty of Bassein (1802) and subsequent campaigns forced the Scindias of Gwalior and Holkars of Indore into subsidiary subordination, establishing British control over Malwa.",
    "textTwin": "Instituted by Lord Wellesley in 1798, the Subsidiary Alliance system was a master instrument of imperial expansion. Princely states surrendered foreign relations, disbanded their standing armies, stationed a British Resident, and financed a British garrison through territory cessions. Rulers like the Nizam of Hyderabad, Nawab of Awadh, and Peshwa Baji Rao II were reduced to demilitarized protectorates, establishing British paramountcy across India.",
    "sketch": "Draw princely state enclosed by fortress walls labeled 'British Subsidiary Troops'. Golden cage lock labeled 'British Resident + Zero Foreign Relations'. Center label 'Paramountcy Established'.",
    "models": {
      "m3": "Diplomatic and military alliance system developed by Wellesley where Indian rulers surrendered foreign policy and maintained British troops.",
      "m5": "Core terms of Wellesley Subsidiary Alliance: Stationing of permanent British subsidiary force; cession of territory for military upkeep; expulsion of non-British Europeans; complete surrender of external foreign diplomacy to the Company.",
      "m11": "Critically analyze Wellesley's Subsidiary Alliance system as an instrument of indirect imperial rule and military subjugation in India."
    }
  },
  "SUB-6.2": {
    "topic": "Topic 6: Free Trade, Paramountcy & Centralization (1798 to 1833)",
    "topicId": "TOPIC-6",
    "title": "6.2: Charter Act of 1813: Abolition of Indian Trade Monopoly",
    "facts": ["F-01-109 (53 Geo. III, c. 155)", "F-01-110 (Industrial Revolution Pressure)", "F-01-111 (Laissez-Faire & Adam Smith)", "F-01-112 (Abolition of Indian Commercial Monopoly)", "F-01-113 (Tea and China Trade Preserved)"],
    "why": "The British Industrial Revolution generated massive textile surpluses; Manchester and Glasgow merchants demanded access to Indian markets, ending mercantilist corporate monopoly.",
    "how": "Passed as 53 Geo. III, c. 155 under influence of laissez-faire economic doctrines. Ended the commercial trade monopoly of the East India Company in India, throwing open Indian trade to all private British merchants. The Company retained its monopoly only in the tea trade and the general trade with China for another 20 years.",
    "outcome": "Flooded Indian markets with cheap British machine-made textiles, accelerating the de-industrialization of Indian handicraft artisans and transforming India into a raw material exporter.",
    "trap": "The commercial monopoly was not completely abolished in 1813; tea and China trade remained exclusive Company preserves until 1833.",
    "mp_link": "Inflow of British machine-made cotton yarn disrupted traditional weaving clusters in Chanderi and Maheshwar in Madhya Pradesh.",
    "textTwin": "The Charter Act of 1813 reflected the triumph of free trade capitalism in Britain. Responding to Industrial Revolution manufacturers, Parliament abolished the Company commercial monopoly over Indian trade, opening it to private British merchants. The Company preserved only its monopoly over the tea trade and commerce with China. This structural shift accelerated the collapse of Indian handloom industries and integrated India into the global colonial economy.",
    "sketch": "Draw opened gateway: 'Indian Trade Open to All British Merchants'. Draw locked side-chests: 'Tea Trade' and 'China Trade' (Reserved for Company until 1833).",
    "models": {
      "m3": "Charter statute of 1813 abolishing East India Company trade monopoly in India while retaining tea and China trade.",
      "m5": "Economic consequences of Charter Act of 1813: Ended commercial trade monopoly in India; allowed free private British mercantile investment; flooded Indian markets with Lancashire cotton goods; catalyzed rural de-industrialization.",
      "m11": "'The Charter Act of 1813 marked the transition of British imperial exploitation from mercantilist extraction to industrial free-trade subordination.' Discuss."
    }
  },
  "SUB-6.3": {
    "topic": "Topic 6: Free Trade, Paramountcy & Centralization (1798 to 1833)",
    "topicId": "TOPIC-6",
    "title": "6.3: Assertion of Crown Sovereignty & Rs 1 Lakh Education Mandate",
    "facts": ["F-01-114 (Explicit Assertion of Crown Sovereignty)", "F-01-115 (Section 43 Rs 1 Lakh Education Grant)", "F-01-116 (First Statutory State Duty for Education)"],
    "why": "Parliament needed to establish clear constitutional title over Indian possessions, while evangelicals and utilitarians demanded state investment in education.",
    "how": "The preamble explicitly asserted the undisputed sovereignty of the British Crown in and over the territorial possessions of the East India Company. Under Section 43, the statute mandated that a sum of not less than one lakh rupees (Rs 1,00,000) each year be set apart and applied to the revival and improvement of literature, encouragement of learned natives, and the introduction and promotion of knowledge of sciences among inhabitants.",
    "outcome": "Marked the first statutory recognition of state responsibility for public education in India, touching off the famous Orientalist-Anglicist controversy.",
    "trap": "The education grant was not spent immediately; fierce ideological debates between Orientalists and Anglicists delayed its disbursement until Macaulay Minute of 1835.",
    "mp_link": "Educational allocations under this tradition eventually led to the founding of early Anglo-vernacular schools in Sagar and Jabalpur in the 1830s.",
    "textTwin": "The Charter Act of 1813 was constitutionally momentous. It explicitly declared the sovereignty of the British Crown over Indian territories, stripping the Company of any proprietary sovereign claim. Under Section 43, it mandated an annual expenditure of Rs 1 Lakh for native education and scientific knowledge, marking the first time the colonial state formally acknowledged statutory responsibility for public education.",
    "sketch": "Draw Crown emblem atop India map labeled 'Crown Sovereignty Explicitly Asserted'. Arrow to schoolhouse labeled 'Section 43: Rs 1 Lakh Annual Education Mandate'.",
    "models": {
      "m3": "Statutory provision in Charter Act of 1813 asserting Crown sovereignty and allocating Rs 1 Lakh annually for native Indian education.",
      "m5": "Constitutional and educational significance of Charter Act 1813: Replaced corporate ownership with explicit British Crown sovereignty; established the first statutory obligation of the colonial state to fund public education; sparked the Anglicist-Orientalist debate.",
      "m11": "Analyze the constitutional and educational significance of the Charter Act of 1813 in shaping colonial statecraft in 19th-century India."
    }
  },
  "SUB-6.4": {
    "topic": "Topic 6: Free Trade, Paramountcy & Centralization (1798 to 1833)",
    "topicId": "TOPIC-6",
    "title": "6.4: Christian Missionaries & Western Pedagogical Shift",
    "facts": ["F-01-117 (Licensing of Christian Missionaries)", "F-01-118 (Bishopric of Calcutta Established)", "F-01-119 (William Wilberforce Campaign)", "F-01-120 (Religious Friction and Indigenous Anxiety)"],
    "why": "Evangelical pressure in Parliament, led by William Wilberforce and the Clapham Sect, demanded official access to propagate Christianity in India.",
    "how": "The 1813 Act repealed previous restrictions on the entry of religious preachers, granting permission for Christian missionaries to travel to and reside in India under licenses issued by the Court of Directors or Board of Control. It established a Bishopric of Calcutta with three archdeaconries funded from Indian revenues.",
    "outcome": "Unleashed extensive missionary educational and proselytizing activity, creating deep psychological anxieties among orthodox Hindu and Muslim communities about state-sponsored religious conversion.",
    "trap": "Company officials originally opposed missionaries fearing religious rebellions; Parliament forced their entry under evangelical political pressure.",
    "mp_link": "Missionary schools established in Central India during the 1840s aroused acute cultural anxieties that surfaced during the 1857 Revolt in Bundelkhand.",
    "textTwin": "Under intense pressure from British evangelicals led by William Wilberforce, the Charter Act of 1813 permitted Christian missionaries to enter India under official license. It created a Church of England Bishopric in Calcutta paid out of Indian revenues. While missionaries established modern printing presses and western schools, their aggressive preaching generated widespread anxiety regarding forcible religious conversion.",
    "sketch": "Draw ship carrying 'Christian Missionaries (1813 License)'. Arrow down to 'Calcutta Bishopric (Paid by Indian Taxes)'. Label: 'Evangelical Penetration & Cultural Friction'.",
    "models": {
      "m3": "Provision in Charter Act 1813 permitting Christian missionaries to preach and establish educational institutions in British India.",
      "m5": "Impact of admitting Christian missionaries in 1813: Ended Company traditional religious neutrality; established state-supported ecclesiastical hierarchy; promoted western English schooling; stoked deep indigenous fears of religious interference.",
      "m11": "Examine the ideological and administrative implications of the entry of Christian missionaries into British India under the Charter Act of 1813."
    }
  },
  "SUB-6.5": {
    "topic": "Topic 6: Free Trade, Paramountcy & Centralization (1798 to 1833)",
    "topicId": "TOPIC-6",
    "title": "6.5: Tribal Resistance & Non-Regulation Tracts (Reg VII 1822 / XIII 1833)",
    "facts": ["F-01-121 (Chuar and Kol Uprisings)", "F-01-122 (Inapplicability of General Regulations)", "F-01-123 (Regulation VII of 1822)", "F-01-124 (Regulation XIII of 1833)", "F-01-125 (Precursor to Schedules 5 and 6)"],
    "why": "Imposing rigid British property regulations, money-lender debt traps, and zamindari police on indigenous forest communities provoked violent tribal rebellions.",
    "how": "Following the Kol Mutiny (1831-32) and Chuar uprisings, the British recognized that standard complex legal regulations caused tribal devastation. Parliament and the Bengal government passed special statutes: Regulation VII of 1822 and Regulation XIII of 1833, withdrawing tribal territories from ordinary civil and criminal courts and placing them under Non-Regulation Tracts governed directly by executive Commissioners.",
    "outcome": "Established a distinct constitutional philosophy of tribal administrative autonomy, serving as the direct institutional ancestor of the Scheduled Areas under the Fifth and Sixth Schedules of the Indian Constitution.",
    "trap": "Non-Regulation tracts were not created out of benevolence; they were tactical concessions forced upon the colonial state by armed tribal resistance.",
    "mp_link": "Madhya Pradesh extensive tribal belts in Mandla, Bastar, and Jhabua were governed under Non-Regulation principles, preserving customary tribal panchayats.",
    "textTwin": "Violent tribal rebellions like the Kol Mutiny forced the British to admit that complex property regulations caused agrarian ruin in indigenous areas. Under Regulation XIII of 1833, tribal districts were designated Non-Regulation Tracts, exempting them from ordinary courts and vesting paternalistic governance in executive Commissioners. This administrative segregation constitutes the direct constitutional genesis of the Fifth and Sixth Schedules of modern India.",
    "sketch": "Draw shield 'Non-Regulation Tract (Reg XIII 1833)'. Arrow left 'Exempt from Ordinary Courts & Regulations'. Arrow right 'Direct Executive Commissioner Rule'. Bottom link 'Direct Ancestor to Fifth & Sixth Schedules'.",
    "models": {
      "m3": "Special administrative territories created in tribal areas under Regulation XIII of 1833 exempt from general British legal regulations.",
      "m5": "Constitutional significance of Non-Regulation Tracts: Acknowledged indigenous customary land rights following tribal revolts; separated tribal areas from standard bureaucratic machinery; established administrative model for modern Scheduled Areas.",
      "m11": "Trace the administrative origin of Non-Regulation Tracts under the Company, analyzing their evolutionary lineage to the Fifth and Sixth Schedules of the Indian Constitution."
    }
  },
  "SUB-6.6": {
    "topic": "Topic 6: Free Trade, Paramountcy & Centralization (1798 to 1833)",
    "topicId": "TOPIC-6",
    "title": "6.6: Charter Act of 1833: Centralization Zenith (Gov-Gen of India)",
    "facts": ["F-01-126 (3 & 4 Will. IV, c. 85)", "F-01-127 (Gov-Gen of Bengal -> Gov-Gen of India)", "F-01-128 (Lord William Bentinck First GGI)", "F-01-129 (Stripping of Bombay & Madras Law-Making)", "F-01-130 (Transformation into Sovereign Acts)"],
    "why": "Contradictory and conflicting laws passed by autonomous Presidencies created legal chaos; Benthamite Utilitarianism demanded a single supreme legislative sovereign for all India.",
    "how": "Passed as the Saint Helena Act 1833. Redesignated the Governor-General of Bengal as the Governor-General of India (Lord William Bentinck). Vested supreme civil, military, and financial power in the Governor-General in Council. Completely stripped the Governors of Madras and Bombay of their independent legislative powers. Laws made by the central council were now designated 'Acts' rather than mere 'Regulations'.",
    "outcome": "Marked the absolute zenith of legislative and administrative centralization in British India, creating a unitary imperial command.",
    "trap": "Prior to 1833, provincial laws were termed 'Regulations'; only post-1833 centralized enactments were officially titled 'Acts'.",
    "mp_link": "Bentinck centralized administration coordinated the eradication of Thuggee across Central India through Captain William Sleeman at Jabalpur.",
    "textTwin": "The Charter Act of 1833 established the zenith of legislative centralization in India. It redesignated the Governor-General of Bengal as Governor-General of India, appointing Lord William Bentinck. Madras and Bombay were completely stripped of their independent legislative authority, concentrating all law-making power in Calcutta. Laws enacted under this centralized authority were designated sovereign 'Acts', replacing previous presidency 'Regulations'.",
    "sketch": "Draw pyramidal apex: 'Governor-General of India (Bentinck)'. Center box 'Exclusive Legislative Power (Sovereign Acts)'. Arrows striking down 'Madras & Bombay Presidencies (Stripped of Law-Making)'.",
    "models": {
      "m3": "Statute of 1833 creating the office of Governor-General of India and centralizing all legislative authority in Calcutta.",
      "m5": "Zenith of centralization in 1833: Redesignated Governor-General of India; stripped Bombay and Madras of law-making powers; centralized public finances under one budget; elevated laws from 'Regulations' to sovereign 'Acts'.",
      "m11": "'The Charter Act of 1833 was the ultimate triumph of legislative centralization in British India.' Critically evaluate this statement and its administrative bottlenecks."
    }
  },
  "SUB-6.7": {
    "topic": "Topic 6: Free Trade, Paramountcy & Centralization (1798 to 1833)",
    "topicId": "TOPIC-6",
    "title": "6.7: Commercial Liquidation, Macaulay Law Member & Section 87",
    "facts": ["F-01-131 (Complete Liquidation of Commercial Trade)", "F-01-132 (Fourth Law Member Added: Macaulay)", "F-01-133 (First Law Commission 1834)", "F-01-134 (Drafting of Indian Penal Code)", "F-01-135 (Section 87 Non-Discrimination Principle)"],
    "why": "The Company could no longer justify commercial trade, while comprehensive legal codification and non-discriminatory civil eligibility were demanded by British reformers.",
    "how": "Abolished the Company remaining trade monopolies (tea and China), ending its commercial character entirely and transforming it into a purely administrative trustee for the Crown. Added a fourth Law Member (Lord Macaulay) to the Executive Council for legislative business only. Instituted the First Law Commission in 1834 to codify all Indian laws (drafting the IPC). Section 87 enacted that no native Indian shall be disabled from holding any office by reason only of religion, place of birth, descent, or color.",
    "outcome": "Ended mercantile rule; initiated formal legal codification; and planted the statutory seed of constitutional equality later embodied in Articles 15 and 16.",
    "trap": "Section 87 was a moral declaration of eligibility, not an enforcement mechanism; Court of Directors patronage ensured no native entered the covenanted civil service until after 1853.",
    "mp_link": "Macaulay Indian Penal Code (drafted 1837, enacted 1860) was rigorously applied across Central Provinces courts from its inception.",
    "textTwin": "The Charter Act of 1833 terminated the commercial existence of the East India Company, converting it into a purely political trustee of the Crown. It appointed Lord Macaulay as the first Law Member and established the First Law Commission of 1834 to codify Indian laws into the Penal Code. Crucially, Section 87 proclaimed an early non-discrimination principle for public employment, serving as the direct ideological precursor to Articles 15 and 16 of the Constitution of India.",
    "sketch": "Draw 3 pillar foundation: Pillar 1 'EIC Commercial Death (Pure Political Trustee)'. Pillar 2 'Law Member Macaulay & 1834 Law Commission (IPC)'. Pillar 3 'Section 87 Non-Discrimination (Seed of Articles 15 & 16)'.",
    "models": {
      "m3": "Statutory clause in 1833 Act declaring no Indian shall be barred from office based on religion, descent, or color, and appointing Macaulay as Law Member.",
      "m5": "Significance of Section 87 and Law Commission 1834: Formulated early statutory equality for public employment; initiated systemic codification of civil and criminal laws; established Law Member in executive council.",
      "m11": "Critically analyze Section 87 of the Charter Act of 1833 and the establishment of the First Law Commission as precursors to modern constitutionalism in India."
    }
  }
})

# ==========================================
# TOPIC 7: THE PARLIAMENTARY EMBRYO, MERITOCRACY & THE IMPERIAL PRECIPICE (1853 TO 1857)
# ==========================================
TAXONOMY.update({
  "SUB-7.1": {
    "topic": "Topic 7: Mini-Parliament, Merit & 1857 Revolt (1853 to 1857)",
    "topicId": "TOPIC-7",
    "title": "7.1: Charter Act of 1853: Separation of Legislative & Executive Functions",
    "facts": ["F-01-136 (16 & 17 Vict., c. 95)", "F-01-137 (Separation of Legislative Council from Executive)", "F-01-138 (Fourth Law Member Made Full Member)", "F-01-139 (Last of the Charter Acts)"],
    "why": "Executive governance and law-making required distinct expertise, procedures, and institutional forums to cope with the complex demands of an expanding empire.",
    "how": "Passed as 16 & 17 Vict., c. 95. Formally separated the legislative machinery from the executive functions of the Governor-General Council. Made the fourth Law Member a full voting member of the Executive Council for all purposes. Established distinct legislative procedures modeled on the British House of Commons: readings, committee reviews, and public debates.",
    "outcome": "Created an institutional legislative body separate from executive decrees, planting the institutional embryo of parliamentary democracy in India.",
    "trap": "The Legislative Council in 1853 contained zero native Indians; all members were British judges, executive officials, and provincial civil servants.",
    "mp_link": "Legal procedures debated in the 1853 council set the statutory precedent for the Central Provinces Laws Act after Crown takeover.",
    "textTwin": "The Charter Act of 1853 was the last of the royal charter statutes. It made a momentous constitutional breakthrough by separating the legislative machinery of the Governor-General Council from its executive governance. The Law Member was made a full voting member, and legislative meetings were conducted with formal parliamentary procedure, debates, and public committee reports, laying the institutional embryo of Indian parliament.",
    "sketch": "Draw executive chamber dividing into two distinct rooms: Room 1 'Executive Council (Day-to-day Governance)'. Room 2 'Legislative Council (Parliamentary Debates & Law-Making)'. Label 'Charter Act 1853'.",
    "models": {
      "m3": "Statute of 1853 that for the first time separated the legislative and executive functions of the Governor-General Council.",
      "m5": "Constitutional milestone of 1853: Bifurcated executive from legislative duties; elevated Law Member to full council status; instituted parliamentary debate procedures; functioned as embryo of Indian Parliament.",
      "m11": "'The Charter Act of 1853 planted the legislative embryo of parliamentary government in India.' Critically assess this statement with reference to institutional separation of powers."
    }
  },
  "SUB-7.2": {
    "topic": "Topic 7: Mini-Parliament, Merit & 1857 Revolt (1853 to 1857)",
    "topicId": "TOPIC-7",
    "title": "7.2: The 12-Member Indian Central Legislative Council (Mini-Parliament)",
    "facts": ["F-01-140 (12-Member Council Composition)", "F-01-141 (Gov-Gen + C-in-C + 4 Executive Members)", "F-01-142 (Chief Justice + 1 Supreme Court Judge)", "F-01-143 (4 Provincial Civil Servants)"],
    "why": "A specialized legislative body required diverse provincial administrative perspectives and elite judicial scrutiny to craft robust all-India laws.",
    "how": "Created an enlarged 12-member Indian Central Legislative Council comprising: the Governor-General; the Commander-in-Chief; the 4 members of the Executive Council (including the Law Member); the Chief Justice of the Calcutta Supreme Court; a puisne judge of the Supreme Court; and 4 senior civil servants representing Madras, Bombay, Bengal, and Agra.",
    "outcome": "Functioned as a vocal 'mini-parliament', asserting rights of interpellation and criticizing executive actions, which alarmed London ministers.",
    "trap": "This body was termed 'Indian Legislative Council' because of its geographic jurisdiction, not because it contained Indian members.",
    "mp_link": "Agra provincial representative voiced administrative concerns affecting the Bundelkhand and Sagar-Narmada divisions bordering Madhya Pradesh.",
    "textTwin": "The Charter Act of 1853 established a 12-member Indian Central Legislative Council. It comprised the Governor-General, Commander-in-Chief, four executive councilors, the Chief Justice, a puisne judge, and four civil servants representing Bengal, Madras, Bombay, and Agra. This assembly functioned as an energetic mini-parliament, adopting parliamentary questions and demanding executive explanations.",
    "sketch": "Draw 12-seat council chamber: 6 Executive (GG + C-in-C + 4 Councilors) + 2 Judicial (Chief Justice + Judge) + 4 Provincial Reps (Madras, Bombay, Bengal, Agra). Label '12-Member Mini-Parliament'.",
    "models": {
      "m3": "The 12-member legislative assembly created in 1853 combining executive, judicial, and provincial representatives to enact all-India laws.",
      "m5": "Composition of the 1853 Legislative Council: 6 executive members; 2 royal judges (Chief Justice and puisne judge); 4 civil servants representing provincial presidencies; total 12 British members adopting parliamentary debate rules.",
      "m11": "Explain the composition and functional working of the 12-member Indian Central Legislative Council under the Charter Act of 1853."
    }
  },
  "SUB-7.3": {
    "topic": "Topic 7: Mini-Parliament, Merit & 1857 Revolt (1853 to 1857)",
    "topicId": "TOPIC-7",
    "title": "7.3: Local Provincial Representation (Madras, Bombay, Bengal, Agra)",
    "facts": ["F-01-144 (First Statutory Provincial Representation)", "F-01-145 (4 Provincial Nominees)", "F-01-146 (Minimum 10 Years Service Requirement)", "F-01-147 (Correction of 1833 Hyper-Centralization)"],
    "why": "Total legislative centralization under 1833 resulted in ill-informed laws passed by Calcutta officials completely ignorant of provincial customs in Madras, Bombay, and Agra.",
    "how": "The 1853 Act mandated that four of the six additional legislative members be nominated by the local governments of Madras, Bombay, Bengal, and Agra. Nominees were required to be senior civil servants with at least ten years of administrative service in their respective provinces.",
    "outcome": "Introduced the principle of regional provincial representation into the supreme legislative body, tempering the hyper-centralization of 1833.",
    "trap": "Representation was geographic and provincial, not democratic; native Indians were completely excluded from nomination.",
    "mp_link": "Agra presidency nominee represented the administrative complexities of the Bundelkhand and Malwa frontier zones.",
    "textTwin": "For the first time in British Indian history, the Charter Act of 1853 introduced local provincial representation in the central legislature. The statute required the provincial governments of Madras, Bombay, Bengal, and Agra to each appoint one senior civil servant with at least ten years standing to the Legislative Council, mitigating the destructive geographic ignorance of 1833 centralization.",
    "sketch": "Draw four provincial pillars: 'Madras', 'Bombay', 'Bengal', 'Agra' sending arrows to center table 'Central Legislative Council'. Label: 'First Regional Representation (1853)'.",
    "models": {
      "m3": "Statutory provision in 1853 adding 4 senior civil servants from Madras, Bombay, Bengal, and Agra to the central legislature.",
      "m5": "Significance of provincial representation in 1853: Corrected the administrative blind spots of 1833 centralization; provided regional inputs on land tenure and policing; established the precedent of federal provincial representation.",
      "m11": "Assess how the introduction of local provincial representation under the Charter Act of 1853 addressed the administrative failures of the 1833 centralized regime."
    }
  },
  "SUB-7.4": {
    "topic": "Topic 7: Mini-Parliament, Merit & 1857 Revolt (1853 to 1857)",
    "topicId": "TOPIC-7",
    "title": "7.4: Macaulay Committee (1854) & Open Merit Civil Service (1855)",
    "facts": ["F-01-148 (Abolition of Court of Directors Patronage)", "F-01-149 (Macaulay Committee on Indian Civil Service 1854)", "F-01-150 (First Open Competitive Exam London 1855)", "F-01-151 (Haileybury College Closure 1858)"],
    "why": "Nepotistic patronage by Company directors produced mediocre administrators; the British state required elite, meritocratically selected bureaucrats to govern the empire.",
    "how": "The 1853 Act stripped the Court of Directors of their prized civil service appointment patronage, throwing the covenanted civil service open to competitive examination. The Committee on the Indian Civil Service, chaired by Lord Macaulay in 1854, designed the competitive examination framework. The first open competitive civil service examination was conducted in London in 1855.",
    "outcome": "Established the modern, merit-based Indian Civil Service (ICS), which later evolved into the Indian Administrative Service (IAS) under Article 312 of the Indian Constitution.",
    "trap": "Holding exams exclusively in London with severe age limits (18-23) and classical syllabus made Indian entry near-impossible; Satyendranath Tagore became the first Indian ICS officer only in 1863.",
    "mp_link": "ICS commissioners selected under the open competitive examination system took charge of districts across the Central Provinces starting in the 1860s.",
    "textTwin": "The Charter Act of 1853 eliminated the patronage of the Court of Directors, opening the Covenanted Civil Service to open competitive examinations. The Macaulay Committee of 1854 structured the examination curriculum, and the inaugural examination was held in London in 1855. This reform created the modern merit-based permanent civil service, which served as the structural ancestor of the Indian Administrative Service.",
    "sketch": "Draw cracked lock 'Directors Patronage Destroyed'. Arrow to test ledger 'Macaulay Committee 1854 -> Open Competitive Merit Exam (1855)'. Output box 'Genesis of modern IAS (Article 312)'.",
    "models": {
      "m3": "The reform introduced by 1853 Act and Macaulay Committee 1854 throwing civil service recruitment open to competitive exams.",
      "m5": "Salient features of the Macaulay Committee 1854 civil service reforms: Abolished private patronage appointments; established rigorous open competitive exams in London; prioritized broad liberal university education; laid framework of the permanent civil service.",
      "m11": "Critically analyze the Macaulay Committee of 1854 and the introduction of open competitive examinations as the genesis of the modern civil service in India."
    }
  },
  "SUB-7.5": {
    "topic": "Topic 7: Mini-Parliament, Merit & 1857 Revolt (1853 to 1857)",
    "topicId": "TOPIC-7",
    "title": "7.5: Dalhousie's Doctrine of Lapse & Territorial Aggression",
    "facts": ["F-01-152 (Lord Dalhousie 1848 to 1856)", "F-01-153 (Denial of Adopted Sons Sovereign Rights)", "F-01-154 (Satara 1848, Sambalpur 1849, Jhansi 1853, Nagpur 1854)", "F-01-155 (Princely Alienation and Disaffection)"],
    "why": "Lord Dalhousie sought to consolidate imperial boundaries, eliminate sovereign enclaves, and maximize land revenue and cotton production through aggressive annexation.",
    "how": "Dalhousie formulated the Doctrine of Lapse: while an adopted son of a deceased ruler could inherit private personal property, he could not succeed to sovereign political rule without the prior consent of the paramount British power. Consent was systematically refused. Under this doctrine, Satara (1848), Jaitpur and Sambalpur (1849), Baghat (1850), Udaipur (1852), Jhansi (1853), and Nagpur (1854) were annexed.",
    "outcome": "Violated ancient Hindu customary adoption laws, alienated the entire princely class, and turned affected royal houses (notably Rani Lakshmibai of Jhansi) into fierce leaders of the 1857 uprising.",
    "trap": "The doctrine distinguished between sovereign princely title (which lapsed) and private personal property (which could be inherited), a legalistic fiction rejected by Indian rulers.",
    "mp_link": "Annexation of Jhansi (1853) and Nagpur (1854) directly absorbed Bundelkhand and the Mahakoshal regions of Madhya Pradesh, sparking armed revolt.",
    "textTwin": "Lord Dalhousie aggressive Doctrine of Lapse declared that dependent princely states lacking direct natural male heirs would 'lapse' to the British Crown, denying adopted heirs sovereign titles. Under this policy, Dalhousie annexed Satara, Sambalpur, Jhansi, and Nagpur. By violating sacred Hindu adoption traditions and dispossessing historic dynasties, Dalhousie alienated the aristocracy and directly catalyzed the Great Revolt of 1857.",
    "sketch": "Draw princely throne with crossed-out crown labeled 'Adopted Son Barred from Sovereign Title'. Dalhousie grabbing annexed flags: 'Satara 1848', 'Jhansi 1853', 'Nagpur 1854'. Red explosion '1857 Catalyst'.",
    "models": {
      "m3": "Annexation policy of Lord Dalhousie barring adopted heirs of dependent princely states from sovereign throne, annexing Jhansi and Nagpur.",
      "m5": "Constitutional grievances caused by Doctrine of Lapse: Violated customary Hindu personal adoption laws; extinguished autonomous princely dynasties; generated intense aristocratic insecurity; transformed dispossessed rulers into leaders of 1857.",
      "m11": "Critically examine the legal and constitutional arguments of Dalhousie's Doctrine of Lapse, evaluating how it destabilized the imperial equilibrium."
    }
  },
  "SUB-7.6": {
    "topic": "Topic 7: Mini-Parliament, Merit & 1857 Revolt (1853 to 1857)",
    "topicId": "TOPIC-7",
    "title": "7.6: Annexation of Awadh (1856) on Grounds of Misgovernance",
    "facts": ["F-01-156 (Outram Report 1855)", "F-01-157 (Nawab Wajid Ali Shah Deposition Feb 1856)", "F-01-158 (Breach of Subsidiary Treaties)", "F-01-159 (Bengal Army Sepoy Alienation)", "F-01-160 (Nursery of Bengal Army)"],
    "why": "Awadh was a loyal subsidiary ally that could not be annexed under the Doctrine of Lapse; Dalhousie invented 'moral duty' to end chronic misgovernance.",
    "how": "Utilizing Resident James Outram highly biased report alleging severe internal chaos, Dalhousie deposed Nawab Wajid Ali Shah in February 1856 on charges of persistent misrule. Dalhousie ignored the fact that British subsidiary military extraction and resident interference were the direct causes of the state financial crisis. British revenue officers immediately seized talukdari lands.",
    "outcome": "Over 75,000 sepoys in the Bengal Native Infantry were recruited from Awadh peasant families; the annexation directly struck their privileged legal status and families, turning the Bengal army mutinous.",
    "trap": "Awadh was never disloyal; it was annexed on the unprecedented pretext of administrative 'misgovernance', destroying all faith in British treaty sanctity.",
    "mp_link": "Awadh sepoys stationed in Sagar, Jabalpur, and Gwalior garrisons mutinied immediately upon hearing of rebellion in Awadh in May 1857.",
    "textTwin": "In February 1856, Lord Dalhousie annexed the loyal kingdom of Awadh, deposing Nawab Wajid Ali Shah on the subjective charge of chronic misgovernance. This breach of solemn treaties sent shockwaves through Indian society. Because Awadh was the 'nursery of the Bengal Army', supplying 75,000 sepoys, the annexation directly inflamed the armed forces, turning corporate soldiers into nationalist rebels.",
    "sketch": "Draw Awadh crown broken: 'Nawab Wajid Ali Shah Deposed (1856)'. Arrow to Bengal Sepoy labeled '75,000 Sepoys Recruited from Awadh Peasants'. Fuse leading to 'May 1857 Sepoy Mutiny'.",
    "models": {
      "m3": "The annexation of Awadh in February 1856 on grounds of misgovernance, alienating 75,000 Bengal Army sepoys from Awadh.",
      "m5": "Why Awadh annexation was the flashpoint for 1857: Awadh was Britain oldest and most compliant ally; deposition shocked Indian princes; deeply alienated Bengal Army sepoys whose families lost special judicial privileges in Awadh.",
      "m11": "Analyze the annexation of Awadh in 1856 as the fatal catalyst that transformed military disaffection into the Great Revolt of 1857."
    }
  },
  "SUB-7.7": {
    "topic": "Topic 7: Mini-Parliament, Merit & 1857 Revolt (1853 to 1857)",
    "topicId": "TOPIC-7",
    "title": "7.7: The Great Revolt of 1857 & The Liquidation of Company Rule",
    "facts": ["F-01-161 (Outbreak Meerut 10 May 1857)", "F-01-162 (MP Epicenters: Jhansi, Gwalior, Jabalpur, Nimar, Amjhera)", "F-01-163 (Rani Lakshmibai, Tantia Tope, Raja Shankar Shah)", "F-01-164 (Government of India Act 1858)", "F-01-165 (Liquidation of EIC Sovereign Power)"],
    "why": "Decades of economic extraction, racial exclusion, religious interference, and Dalhousie aggressive annexations detonated in an unprecedented armed explosion.",
    "how": "Beginning at Meerut on 10 May 1857, the uprising engulfed Northern and Central India. In Madhya Pradesh, epicenters exploded at Jhansi and Gwalior (Rani Lakshmibai, Tantia Tope), Jabalpur (Raja Shankar Shah and Raghunath Shah), Nimar (Bhima Nayak and Khajya Nayak), and Amjhera (Raja Bakhtawar Singh). Though suppressed by British military forces by 1858, the revolt shook the foundations of the British Empire.",
    "outcome": "Parliament passed the Government of India Act 1858 (21 & 22 Vict., c. 106), liquidating the East India Company, abolishing the Court of Directors and Board of Control, and transferring Indian governance directly to the British Crown under a Secretary of State for India.",
    "trap": "The 1857 revolt was not merely a military mutiny; it was a broad civil and agrarian rebellion involving peasants, dispossessed princes, and tribal communities.",
    "mp_link": "Raja Shankar Shah and his son Raghunath Shah of Garha-Mandla were blown from cannons at Jabalpur; Bhima Nayak fought guerilla campaigns in Nimar.",
    "textTwin": "Detonating at Meerut on 10 May 1857, the Great Revolt engulfed Northern and Central India. In Madhya Pradesh, valiant resistance was led by Rani Lakshmibai at Gwalior, Raja Shankar Shah at Jabalpur, and tribal heroes Bhima Nayak in Nimar. The catastrophe shattered the myth of Company commercial governance. In August 1858, the British Parliament enacted the Government of India Act 1858, liquidating Company rule and vesting direct sovereignty in the Crown.",
    "sketch": "Draw cannon explosion '1857 Great Revolt'. MP nodes 'Jhansi/Gwalior (Lakshmibai)' + 'Jabalpur (Shankar Shah)' + 'Nimar (Bhima Nayak)'. Bottom tombstone 'East India Company Liquidation -> Government of India Act 1858 (Crown Rule)'.",
    "models": {
      "m3": "The historic armed uprising of 1857 across Northern and Central India terminating East India Company rule and inaugurating direct Crown governance.",
      "m5": "Constitutional consequences of the 1857 Revolt: Liquidated East India Company; terminated Double Government (Board of Control and Court of Directors abolished); transferred governance to British Crown under Secretary of State; Queen Victoria Proclamation 1858.",
      "m11": "'The Great Revolt of 1857 was the violent funeral of Company commercial sovereignty and the constitutional birth of the British Raj.' Discuss with reference to the Government of India Act 1858."
    }
  }
})

# Save to ch-01-full-taxonomy.json
with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
    json.dump(TAXONOMY, f, indent=2)

print(f"SUCCESS: Generated {len(TAXONOMY)} subtopics in {OUTPUT_JSON}")
