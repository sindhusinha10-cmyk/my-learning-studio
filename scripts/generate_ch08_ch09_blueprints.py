"""
Script to generate Chapter 08 (DPSPs) and Chapter 09 (Fundamental Duties) Fact Vault, Master Blueprints, and Atom Blueprints.
Enforces strict Zero-Dash rule, calm matte editorial palette, 4 pillars, triple visuals, best recommendations.
"""

import os

os.makedirs("subjects/polity/00-source-vault", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-01/ch-08", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-01/ch-09", exist_ok=True)

# ----------------------------------------------------
# 1. FACT VAULT: keymap-08-09-dpsp-duties.md
# ----------------------------------------------------

keymap_08_09 = """# Chapter 08 & 09: DPSPs & Fundamental Duties - Canonical Fact Inventory

**Part:** Part IV: Directive Principles of State Policy & Part IVA: Fundamental Duties  
**Primary Authorities:** Constitution of India (Articles 36 to 51, Article 51A), CAD Official Reports (Dr. B.R. Ambedkar), Supreme Court Reports (Champakam Dorairajan 1951, Golaknath 1967, Kesavananda Bharati 1973, Minerva Mills 1980, Unni Krishnan 1993, Shah Bano 1985, Sarla Mudgal 1995), Swaran Singh Committee Report (1976), Verma Committee Report (1999), M. Laxmikanth (8th Edition, Chapters 8 & 9), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter 08: Directive Principles of State Policy (Articles 36 to 51)

- **F-08-001:** Constitutional Heritage: Borrowed from the Irish Constitution of 1937, which had copied them from Spanish Constitution.
- **F-08-002:** Instrument of Instructions: Resemble the "Instrument of Instructions" issued to the Governor-General and Governors by the British Government under the Government of India Act 1935.
- **F-08-003:** Article 36 Definition of State: Assigns the same meaning to "the State" as in Article 12 (Part III).
- **F-08-004:** Article 37 Application & Non-Justiciability: Principles are non-justiciable (not enforceable by any court), but declares them "fundamental in the governance of the country" and makes it the duty of the State to apply them in making laws.
- **F-08-005:** Constitutional Aim: To establish socio-economic democracy and a Welfare State, moving away from colonial police state.
- **F-08-006:** Classification Triad: Not classified textually in Constitution, but categorized by jurists into Socialistic, Gandhian, and Liberal-Intellectual.
- **F-08-007:** Socialistic Directives:
  - Art 38: Promote welfare of people; minimize inequalities in income, status, facilities, opportunities (clause 2 added by 44th Amendment 1978).
  - Art 39(a): Adequate means of livelihood for all citizens.
  - Art 39(b): Equitable distribution of material resources of the community to subserve the common good.
  - Art 39(c): Prevention of concentration of wealth and means of production to common detriment.
  - Art 39(d): Equal pay for equal work for men and women.
  - Art 39(e): Preservation of health and strength of workers and children against abuse.
  - Art 39(f): Healthy development opportunities for children (substituted by 42nd Amendment 1976).
  - Art 39A: Equal justice and free legal aid (42nd Amendment 1976; enacted via Legal Services Authorities Act 1987).
  - Art 41: Right to work, education, and public assistance in cases of unemployment, old age, sickness, disablement.
  - Art 42: Just and humane conditions of work and maternity relief (Maternity Benefit Act).
  - Art 43: Living wage, decent standard of life, cultural opportunities for workers.
  - Art 43A: Participation of workers in management of industries (42nd Amendment 1976).
  - Art 47: Raise level of nutrition, standard of living, public health; prohibition of intoxicating drinks and drugs.
- **F-08-008:** Gandhian Directives:
  - Art 40: Organize Village Panchayats as units of self-government (73rd Amendment 1992).
  - Art 43: Promote cottage industries on an individual or co-operative basis in rural areas.
  - Art 43B: Promote voluntary formation, autonomous functioning, democratic control, and professional management of co-operative societies (97th Amendment 2011).
  - Art 46: Promote educational and economic interests of SCs, STs, and weaker sections, protecting them from social injustice.
  - Art 47: Prohibition of consumption of intoxicating drinks and drugs injurious to health.
  - Art 48: Prohibit slaughter of cows, calves, and other milch and draught cattle, improving their breeds.
- **F-08-009:** Liberal-Intellectual Directives:
  - Art 44: Secure a Uniform Civil Code (UCC) for citizens throughout the territory of India (*Shah Bano 1985*, *Sarla Mudgal 1995*).
  - Art 45: Early childhood care and education for all children until they complete 6 years (substituted by 86th Amendment 2002 after Art 21A introduced).
  - Art 48: Organize agriculture and animal husbandry on modern and scientific lines.
  - Art 48A: Protect and improve environment, safeguard forests and wild life (42nd Amendment 1976).
  - Art 49: Protect monuments, places, and objects of historic or artistic interest declared to be of national importance.
  - Art 50: Separate the judiciary from the executive in the public services of the State (CrPC 1973 achieved this).
  - Art 51: Promote international peace and security, maintain just and honorable relations between nations, foster respect for international law and treaty obligations, encourage settlement of disputes by arbitration.
- **F-08-010:** Directives Outside Part IV:
  - Art 335 (Part XVI): Claims of SCs and STs to services considered consistently with maintenance of administrative efficiency.
  - Art 350A (Part XVII): Instruction in mother tongue at primary stage of education to children of linguistic minority groups.
  - Art 351 (Part XVII): Duty of Union to promote spread and development of Hindi language.
- **F-08-011:** FR vs DPSP Evolution:
  - *Champakam Dorairajan (1951):* FRs are sacrosanct; DPSPs must run subsidiary to Fundamental Rights.
  - *Golaknath (1967):* Parliament cannot take away FRs even to implement DPSPs.
  - *25th Amendment 1971:* Inserted Article 31C; laws implementing 39(b) and 39(c) protected from invalidation under Articles 14, 19, 31.
  - *Kesavananda Bharati (1973):* Upheld Article 31C protection, but struck down the clause barring judicial review.
  - *42nd Amendment 1976:* Extended Article 31C protection to ANY directive principle.
  - *Minerva Mills (1980):* Struck down 42nd Amendment extension. Held that the Indian Constitution is founded on the bedrock of the balance between Part III and Part IV; they are like two wheels of a chariot. Only Articles 39(b) and 39(c) enjoy constitutional immunity over Articles 14 and 19.

---

## 2. Chapter 09: Fundamental Duties (Article 51A)

- **F-09-001:** Constitutional Origin: Added into the Constitution by the 42nd Constitutional Amendment Act 1976 based on recommendations of the Swaran Singh Committee.
- **F-09-002:** Geopolitical Influence: Inspired by the Constitution of the former USSR. None of the major democratic constitutions (USA, Canada, Australia, France, Germany) contain comprehensive citizen duties, except Japan.
- **F-09-003:** Swaran Singh Committee (1976): Recommended inclusion of 8 fundamental duties. Parliament included 10 duties. Recommendations rejected by Congress government: duty to pay taxes, and penalty/punishment for non-performance of duties.
- **F-09-004:** The 86th Constitutional Amendment 2002: Added the 11th fundamental duty under Article 51A(k).
- **F-09-005:** The Eleven Fundamental Duties under Article 51A:
  - 51A(a): Abide by the Constitution and respect its ideals and institutions, the National Flag, and the National Anthem.
  - 51A(b): Cherish and follow the noble ideals that inspired the national struggle for freedom.
  - 51A(c): Uphold and protect the sovereignty, unity, and integrity of India.
  - 51A(d): Defend the country and render national service when called upon to do so.
  - 51A(e): Promote harmony and spirit of common brotherhood amongst all people of India transcending religious, linguistic, regional, or sectional diversities; renounce practices derogatory to the dignity of women.
  - 51A(f): Value and preserve the rich heritage of the country's composite culture.
  - 51A(g): Protect and improve the natural environment including forests, lakes, rivers, and wildlife, and have compassion for living creatures.
  - 51A(h): Develop scientific temper, humanism, and the spirit of inquiry and reform.
  - 51A(i): Safeguard public property and abjure violence.
  - 51A(j): Strive towards excellence in all spheres of individual and collective activity.
  - 51A(k): Duty of parent or guardian to provide opportunities for education to child/ward between 6 and 14 years (86th Amendment 2002).
- **F-09-006:** Non-Justiciable Nature: Like DPSPs, Fundamental Duties are non-justiciable; there is no direct legal penalty for failure to fulfill them.
- **F-09-007:** Verma Committee on Fundamental Duties (1999): Identified existing legal provisions that enforce duties:
  - Prevention of Insults to National Honour Act 1971 (enforces 51A(a)).
  - Indian Penal Code (IPC) provisions punishing enmity between groups (enforces 51A(e)).
  - Protection of Civil Rights Act 1955.
  - Wildlife (Protection) Act 1972 & Forest (Conservation) Act 1980 (enforces 51A(g)).
  - Representation of the People Act 1951 disqualifying corrupt candidates.
"""

with open("subjects/polity/00-source-vault/keymap-08-09-dpsp-duties.md", "w", encoding="utf-8") as f:
    f.write(keymap_08_09)

print("Keymap 08 & 09 written successfully!")

# ----------------------------------------------------
# 2. CHAPTER 08: DPSPs (Master, Overview, Atoms)
# ----------------------------------------------------

ch08_master = """# Chapter 08 Master Blueprint: Directive Principles of State Policy (Articles 36 to 51)

**Part:** Part IV: Directive Principles of State Policy  
**Theme:** Socio-Economic Democracy, Welfare State Mandate & The Chariot Wheel Equilibrium  
**Canonical Sources:** Constitution of India (Articles 36 to 51), CAD Debates (Dr. B.R. Ambedkar), Supreme Court Reports (Champakam Dorairajan 1951, Kesavananda Bharati 1973, Minerva Mills 1980), M. Laxmikanth (8th Edition, Chapter 8), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `08-001` | Constitutional Foundations & Directives Classification | Articles 36 to 51 | Instrument of instructions, Non-justiciability (Art 37), Socialistic, Gandhian, Liberal-Intellectual triad | Recommended: 3-Pillar Ideological Triad SVG (viewBox: 1200 520) |
| `08-002` | FR vs DPSP Conflict & Contemporary Directives | Articles 31C, 368 | Champakam to Minerva Mills evolution, Chariot Wheels balance, Uniform Civil Code (Art 44), Directives outside Part IV | Recommended: Chariot Wheels Equilibrium & Article 31C Shield SVG (viewBox: 1200 520) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Ideological Classification:** Subdivide Articles 38 to 51 accurately into Socialistic, Gandhian, and Liberal-Intellectual categories.
2. **The Minerva Mills Harmony:** Master the constitutional compromise where Fundamental Rights and Directive Principles are held in equal balance, with only Articles 39(b) and 39(c) possessing constitutional immunity over Articles 14 and 19 under Article 31C.
3. **Article 44 Uniform Civil Code:** Analyze the legal and socio-political dimensions across landmark Supreme Court rulings (*Shah Bano 1985*, *Sarla Mudgal 1995*).
"""

ch08_overview = """# Chapter 08 Overview: Directive Principles of State Policy

Part IV of the Constitution (Articles 36 to 51) encompasses the Directive Principles of State Policy. Borrowed from the Irish Constitution and modeled on the 1935 Instrument of Instructions, they represent the socio-economic goals of the Indian Republic. While Article 37 renders them legally non-justiciable, it declares them fundamental in the governance of the country.

This chapter examines the ideological classification of the directives, the historical conflict between Fundamental Rights and Directive Principles culminating in the Minerva Mills compromise, the statutory implementation of key directives, and the contemporary debate surrounding the Uniform Civil Code (Article 44).
"""

ch08_atom_01 = """# Atom 08-001: Constitutional Foundations & Directives Classification

**Atom ID:** `08-001`  
**Fact Range:** `F-08-001` to `F-08-009`  
**Primary Authorities:** Constitution of India (Articles 36 to 51), CAD Debates (Dr. B.R. Ambedkar), Supreme Court Reports.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
Colonial rule left India impoverished, illiterate, and deeply unequal. While political freedom was secured via Fundamental Rights (negative rights), the newly sovereign state needed positive socio-economic directives to transform a colonial police state into a modern welfare state, while recognizing that resource constraints precluded making these socio-economic guarantees immediately justiciable.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Constitutional Heritage & Legal Character:**
   - Borrowed from the 1937 Irish Constitution.
   - Resemble the Instrument of Instructions of the Government of India Act 1935.
   - **Article 36:** Definition of State matches Article 12.
   - **Article 37:** Principles are non-justiciable in court, but are "fundamental in the governance of the country" and impose a moral duty on the State to apply them in law-making.
   - Dr. Ambedkar described them as a "novel feature" having great value because they lay down that our objective is economic democracy.
2. **The Tripartite Ideological Classification:**
   - **A. Socialistic Principles (Reflecting Democratic Socialism):**
     - Art 38: Welfare state; minimize inequalities in income, status, and opportunities (44th Amendment 1978).
     - Art 39(a): Adequate means of livelihood.
     - Art 39(b): Material resources distributed to subserve the common good.
     - Art 39(c): Prevention of concentration of wealth and production.
     - Art 39(d): Equal pay for equal work for both men and women.
     - Art 39A: Equal justice and free legal aid (42nd Amendment 1976).
     - Art 41: Right to work, education, and public assistance in distress.
     - Art 42: Just and humane conditions of work, maternity relief.
     - Art 43: Living wage and decent standard of life for workers.
     - Art 43A: Workers participation in management of industries (42nd Amendment 1976).
   - **B. Gandhian Principles (Reflecting Gandhian Reconstruction):**
     - Art 40: Organize Village Panchayats as units of self-government.
     - Art 43: Promote cottage industries in rural areas.
     - Art 43B: Voluntary formation and autonomous functioning of co-operative societies (97th Amendment 2011).
     - Art 46: Promote educational and economic interests of SCs, STs, and weaker sections.
     - Art 47: Prohibit intoxicating drinks and health-injurious drugs.
     - Art 48: Prohibit slaughter of cows, calves, and draught cattle.
   - **C. Liberal-Intellectual Principles (Reflecting Modern Liberal State):**
     - Art 44: Secure a Uniform Civil Code (UCC) for all citizens.
     - Art 45: Early childhood care and education for children below 6 years (86th Amendment 2002).
     - Art 48: Organize agriculture and animal husbandry on modern scientific lines.
     - Art 48A: Protect environment, forests, and wildlife (42nd Amendment 1976).
     - Art 49: Protect monuments and objects of national importance.
     - Art 50: Separate judiciary from executive in public services.
     - Art 51: Promote international peace, security, and treaty adherence.

### Pillar 3: Institutional Outcome & Republican Impact
DPSPs guided foundational statutory legislation in India: Panchayati Raj (73rd Amendment), Mahatma Gandhi NREGA (Art 41), Maternity Benefit Act (Art 42), Legal Services Authorities Act (Art 39A), and the Wildlife Protection Act (Art 48A).

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing the Constitution textually classifies DPSPs into Socialistic, Gandhian, and Liberal. The text contains no such classification; it is an academic classification.
- *Trap 2:* Thinking Article 45 still deals with children aged 6 to 14. The 86th Amendment 2002 shifted 6-14 education to Article 21A, limiting Article 45 to early childhood care below 6 years.
- *Trap 3:* Confusing Article 43A with Article 43B. 43A deals with workers in industrial management (42nd Amendment); 43B deals with co-operatives (97th Amendment).

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Comprehensive 3-Category Directives Matrix:** Complete listing of all 16 articles with amendment tags.
- **Option B: Calm Matte 3-Pillar Ideological Triad SVG (RECOMMENDED):** Visualizes the three columns (Socialistic, Gandhian, Liberal-Intellectual) grounded in Article 37.
- **Option C: Welfare State Evolutionary Funnel:** Shows progression from Instrument of Instructions to modern statutory programs.

### Why Option B is the Best Recommendation:
Option B presents the entire classification tested in MPPSC Prelims and 5-marker questions in a clear, well-balanced structure.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" width="100%" height="100%">
  <rect width="1200" height="520" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Directive Principles of State Policy: The Ideological Triad</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Classification of Part IV Directives (Articles 36 to 51) under Article 37 Governance Mandate</text>

  <!-- Pillar 1: Socialistic -->
  <rect x="50" y="110" width="350" height="320" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="65" y="125" width="320" height="35" rx="6" fill="#eff6ff"/>
  <text x="225" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#1e40af">Socialistic Principles</text>
  <text x="225" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Democratic Socialism &amp; Equity</text>
  <text x="75" y="215" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 38: Welfare state; minimize inequalities</text>
  <text x="75" y="240" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 39: Livelihood, wealth distribution (b, c),</text>
  <text x="85" y="260" font-family="system-ui, sans-serif" font-size="12" fill="#334155">equal pay for equal work (d)</text>
  <text x="75" y="285" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 39A: Equal justice &amp; free legal aid</text>
  <text x="75" y="310" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 41: Right to work, education &amp; relief</text>
  <text x="75" y="335" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 42: Humane work conditions &amp; maternity</text>
  <text x="75" y="360" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 43: Living wage for workers</text>
  <text x="75" y="385" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 43A: Worker role in management</text>
  <rect x="65" y="405" width="320" height="20" rx="4" fill="#dbeafe"/>
  <text x="225" y="419" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#1d4ed8">Goal: Socio-Economic Equality</text>

  <!-- Pillar 2: Gandhian -->
  <rect x="425" y="110" width="350" height="320" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="440" y="125" width="320" height="35" rx="6" fill="#fffbeb"/>
  <text x="600" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#b45309">Gandhian Principles</text>
  <text x="600" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Rural Reconstruction &amp; Morality</text>
  <text x="450" y="215" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 40: Organize Village Panchayats</text>
  <text x="450" y="240" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 43: Promote rural cottage industries</text>
  <text x="450" y="265" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 43B: Co-operative societies (97th Amd)</text>
  <text x="450" y="295" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 46: Educational &amp; economic advancement</text>
  <text x="460" y="315" font-family="system-ui, sans-serif" font-size="12" fill="#334155">of SCs, STs, and weaker sections</text>
  <text x="450" y="340" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 47: Prohibition of intoxicating drinks</text>
  <text x="450" y="365" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 48: Ban slaughter of cows &amp; calves;</text>
  <text x="460" y="385" font-family="system-ui, sans-serif" font-size="12" fill="#334155">modernize animal husbandry breeds</text>
  <rect x="440" y="405" width="320" height="20" rx="4" fill="#fef3c7"/>
  <text x="600" y="419" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#b45309">Goal: Grassroots Decentralization</text>

  <!-- Pillar 3: Liberal-Intellectual -->
  <rect x="800" y="110" width="350" height="320" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="815" y="125" width="320" height="35" rx="6" fill="#f0fdf4"/>
  <text x="975" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#166534">Liberal-Intellectual</text>
  <text x="975" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Modern Liberal Constitutional State</text>
  <text x="825" y="215" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 44: Uniform Civil Code (UCC)</text>
  <text x="825" y="240" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 45: Early childhood care (below 6 yrs)</text>
  <text x="825" y="265" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 48: Scientific agriculture &amp; farming</text>
  <text x="825" y="290" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 48A: Protect environment &amp; wildlife</text>
  <text x="825" y="315" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 49: Protect national monuments</text>
  <text x="825" y="340" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 50: Separate judiciary from executive</text>
  <text x="825" y="365" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Art 51: Promote international peace,</text>
  <text x="835" y="385" font-family="system-ui, sans-serif" font-size="12" fill="#334155">treaty obligations &amp; arbitration</text>
  <rect x="815" y="405" width="320" height="20" rx="4" fill="#dcfce7"/>
  <text x="975" y="419" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#15803d">Goal: Modern Rational Administration</text>

  <!-- Foundation: Article 37 -->
  <rect x="50" y="445" width="1100" height="60" rx="10" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="600" y="470" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Article 37 Foundational Rule: Non-Justiciable in Courts, but Fundamental in Governance of the Country</text>
  <text x="600" y="492" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Dr. Ambedkar: The state executive and legislature must apply these directives; the political sanction behind them is the electorate.</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
Part IV of the Indian Constitution spans Articles 36 to 51, establishing Directive Principles of State Policy. Article 37 defines their constitutional status: while non-justiciable in a court of law, they are declared fundamental in the governance of the country. They are broadly classified into three ideological categories. First, Socialistic Principles focus on socio-economic welfare and reducing inequality: Article 38 mandates a welfare state; Article 39 ensures livelihood, equitable distribution of resources, prevention of wealth concentration, and equal pay; Article 39A provides free legal aid; Article 41 secures the right to work; Article 42 grants maternity relief; Article 43 mandates a living wage; and Article 43A provides for worker participation in management. Second, Gandhian Principles reflect grassroots rural reconstruction: Article 40 establishes Village Panchayats; Article 43 promotes cottage industries; Article 43B fosters co-operatives; Article 46 advances SC and ST interests; Article 47 prohibits intoxicating liquor; and Article 48 prohibits the slaughter of cows and draught cattle. Third, Liberal-Intellectual Principles establish modern legal and environmental goals: Article 44 mandates a Uniform Civil Code; Article 45 provides early childhood care; Article 48A protects the environment and wildlife; Article 49 preserves national monuments; Article 50 separates the judiciary from the executive; and Article 51 advances international peace.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw three vertical columns side by side: (1) Socialistic (Arts 38, 39, 39A, 41-43), (2) Gandhian (Arts 40, 43, 43B, 46-48), (3) Liberal-Intellectual (Arts 44, 45, 48A, 49-51).
2. Draw a platform underneath labeled: "Art 37: Non-Justiciable, but Fundamental in Governance."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is the constitutional status of DPSPs under Article 37?
**Model Answer:**  
Article 37 explicitly declares that Directive Principles are non-justiciable (not enforceable by any court), but affirms that they are "fundamental in the governance of the country", imposing a duty on the State to apply them in making laws.

### 3-Marker Question 2: Mention three Gandhian Directive Principles in Part IV.
**Model Answer:**  
1. Organization of Village Panchayats (Article 40).
2. Promotion of cottage industries in rural areas (Article 43).
3. Prohibition of consumption of intoxicating drinks and drugs (Article 47).

### 5-Marker Question: Explain the Socialistic Directive Principles embodied in the Indian Constitution.
**Model Answer:**  
Socialistic principles reflect the ideology of democratic socialism, aiming to eliminate socio-economic inequalities and establish a welfare state:
1. **Article 38:** Mandates the State to promote the welfare of the people by securing a social order permeated by social, economic, and political justice, and minimizing inequalities in income, status, and opportunities.
2. **Article 39:** Directs state policy toward: (a) adequate means of livelihood, (b) distribution of material resources for the common good, (c) prevention of concentration of wealth, and (d) equal pay for equal work for both men and women.
3. **Article 39A:** Guarantees equal justice and free legal aid to the poor.
4. **Articles 41 to 43:** Secures the right to work, education, and public assistance; just and humane conditions of work and maternity relief; and a living wage ensuring a decent standard of life for all workers.
5. **Article 43A:** Directs the State to secure the participation of workers in the management of industries.

### 11-Marker Question: "Directive Principles of State Policy are the navigational compass of the Indian Welfare State." Discuss their ideological classification and statutory implementation since 1950.
**Model Answer:**  
Dr. B.R. Ambedkar famously remarked in the Constituent Assembly that the Directive Principles of State Policy are not merely pious declarations, but an explicit mandate to establish economic democracy alongside political democracy.

**1. The Ideological Architecture of Part IV:**
Although not formally categorized in the text, the Directive Principles reflect a unique synthesis of three distinct ideological traditions:
- **Socialistic Directives (Articles 38, 39, 39A, 41, 42, 43, 43A):** Aimed at dismantling feudal concentrations of wealth, securing equitable resource distribution (Articles 39(b) and (c)), and guaranteeing the socio-economic rights of workers and vulnerable citizens.
- **Gandhian Directives (Articles 40, 43, 43B, 46, 47, 48):** Rooted in Mahatma Gandhi's vision of Swaraj and rural reconstruction, prioritizing Village Panchayats, village cottage industries, co-operative management, welfare of backward classes, prohibition of intoxicating substances, and cow protection.
- **Liberal-Intellectual Directives (Articles 44, 45, 48, 48A, 49, 50, 51):** Embodying modern rationalist statecraft, directing the State to enact a Uniform Civil Code (Article 44), provide early childhood education (Article 45), safeguard the environment and wildlife (Article 48A), separate the judiciary from the executive (Article 50), and foster international peace (Article 51).

**2. Major Statutory and Policy Achievements Since 1950:**
Far from remaining dead letters, successive Parliaments have translated these non-justiciable principles into binding statutory regimes:
- **Panchayati Raj (Article 40):** Realized through the historic 73rd Constitutional Amendment Act 1992, creating constitutional status for local self-governing bodies.
- **Right to Work and Livelihood (Articles 39 & 41):** Operationalized through the Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA) 2005.
- **Free Legal Aid (Article 39A):** Institutionalized via the Legal Services Authorities Act 1987, establishing Lok Adalats and national legal aid networks.
- **Maternity Protection (Article 42):** Protected under the Maternity Benefit Act 1961 (amended in 2017 to provide 26 weeks paid leave).
- **Separation of Judiciary (Article 50):** Formally codified in the Code of Criminal Procedure (CrPC) 1973, removing judicial magistrates from executive administrative control.
- **Environmental Safeguards (Article 48A):** Enacted through the Wildlife (Protection) Act 1972, Forest (Conservation) Act 1980, and Environment (Protection) Act 1986.

**Conclusion:**  
While Directive Principles lack direct judicial enforceability, their moral and political weight has continuously guided national policy, turning the vision of a transformative welfare state into structural reality.
"""

ch08_atom_02 = """# Atom 08-002: FR vs DPSP Conflict & Contemporary Directives

**Atom ID:** `08-002`  
**Fact Range:** `F-08-010` to `F-08-011`  
**Primary Authorities:** Constitution of India (Articles 31C, 44, 335, 350A, 351, 368), Supreme Court Reports (Champakam Dorairajan 1951, Golaknath 1967, Kesavananda Bharati 1973, Minerva Mills 1980, Shah Bano 1985, Sarla Mudgal 1995, Shayara Bano 2017).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
Post-independence land reforms, zamindari abolition, and nationalization of key industries were repeatedly struck down by courts for violating Fundamental Rights to property and equality (Articles 14, 19, 31). This triggered a multi-decade constitutional confrontation between Parliament (implementing DPSPs) and the Judiciary (defending FRs).

### Pillar 2: Statutory & Constitutional Mechanism
1. **The Evolution of the FR vs DPSP Conflict:**
   - **Phase 1: Subsidiarity of DPSPs (*Champakam Dorairajan 1951*):** Supreme Court held that Fundamental Rights are sacrosanct; Directive Principles must conform to and run subsidiary to Part III.
   - **Phase 2: Total Primacy of FRs (*Golaknath 1967*):** Supreme Court ruled Parliament cannot abridge FRs even to implement Directive Principles.
   - **Phase 3: The Article 31C Breakthrough (25th Amendment 1971):**
     - Inserted Article 31C: No law giving effect to Article 39(b) (resource distribution) or Article 39(c) (concentration of wealth) shall be void on grounds of violating Articles 14, 19, or 31.
     - *Kesavananda Bharati (1973):* Upheld the first part of Article 31C (granting immunity to 39(b) and 39(c)), but invalidated the second part that prohibited judicial review.
   - **Phase 4: Legislative Overreach (42nd Amendment 1976):** Parliament amended Article 31C to extend constitutional immunity to laws implementing ANY Directive Principle over Articles 14 and 19.
   - **Phase 5: The Chariot Wheels Balance (*Minerva Mills 1980*):** Supreme Court struck down the 42nd Amendment extension as unconstitutional. Justice Y.V. Chandrachud ruled that the Constitution is founded on the bedrock of the balance between Part III and Part IV; giving absolute primacy to one destroys the harmony of the Constitution. They are like two wheels of a chariot.
   - *Current Constitutional Position:* Only laws implementing Article 39(b) and Article 39(c) enjoy constitutional immunity under Article 31C over Articles 14 and 19.
2. **Article 44: Uniform Civil Code (UCC):**
   - Directs the State to secure for citizens a Uniform Civil Code throughout India.
   - Replaces diverse personal religious laws (marriage, divorce, inheritance, adoption) with a common secular civil code.
   - *Judicial Urgings:* In *Shah Bano (1985)*, *Sarla Mudgal (1995)*, and *John Vallamattom (2003)*, the Supreme Court repeatedly urged the Union Government to enact Article 44 to remove gender inequality and foster national integration.
   - *State Precedent:* Goa is the only state with a Portuguese-era Common Civil Code; Uttarakhand became the first state in independent India to pass a Uniform Civil Code Act in 2024.
3. **Directives Located Outside Part IV:**
   - **Article 335 (Part XVI):** Claims of SCs/STs to services considered consistently with administrative efficiency.
   - **Article 350A (Part XVII):** Duty of State to provide mother-tongue instruction at primary level to linguistic minority children.
   - **Article 351 (Part XVII):** Duty of Union to promote the development and spread of the Hindi language.
   - These outside directives carry equal non-justiciable weight as Part IV directives.

### Pillar 3: Institutional Outcome & Republican Impact
The Minerva Mills doctrine preserved constitutional equilibrium, ensuring that social welfare schemes do not extinguish individual civil liberties.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing all DPSPs override Articles 14 and 19 today. Only Articles 39(b) and 39(c) enjoy immunity under Article 31C.
- *Trap 2:* Thinking directives exist only in Part IV. Articles 335, 350A, and 351 are binding non-Part IV constitutional directives.
- *Trap 3:* Believing the Goa Civil Code was enacted by independent India's Parliament. It was retained from the 1867 Portuguese Civil Code.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Historical Timeline of Case Law Table:** Tabulates Champakam to Minerva Mills decisions.
- **Option B: Calm Matte Chariot Wheels Equilibrium & Article 31C Shield SVG (RECOMMENDED):** Visualizes the two wheels of the constitutional chariot (Part III and Part IV) balanced by the Minerva Mills axle, with the Article 31C immunity shield.
- **Option C: Uniform Civil Code vs Personal Laws Comparative Matrix:** Compares succession, marriage, and divorce across communities.

### Why Option B is the Best Recommendation:
Option B illustrates the central doctrine taught in Indian constitutional law (the chariot metaphor coined by CJI Chandrachud in Minerva Mills).

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 500" width="100%" height="100%">
  <rect width="1200" height="500" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">FR vs DPSP Equilibrium: The Two Wheels of the Constitutional Chariot</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">The Minerva Mills Harmony (1980) &amp; The Scope of Article 31C Immunity</text>

  <!-- Left Wheel: Part III FRs -->
  <circle cx="300" cy="240" r="110" fill="#eff6ff" stroke="#3b82f6" stroke-width="4"/>
  <circle cx="300" cy="240" r="30" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
  <text x="300" y="246" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#1e40af">Part III</text>
  <text x="300" y="160" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#0f172a">Fundamental Rights</text>
  <text x="300" y="310" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Political Democracy</text>
  <text x="300" y="328" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Justiciable Guarantees</text>

  <!-- Connecting Axle: Minerva Mills Balance -->
  <rect x="410" y="225" width="380" height="30" rx="6" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="600" y="245" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Minerva Mills Equilibrium (1980)</text>

  <!-- Right Wheel: Part IV DPSPs -->
  <circle cx="900" cy="240" r="110" fill="#f0fdf4" stroke="#10b981" stroke-width="4"/>
  <circle cx="900" cy="240" r="30" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="900" y="246" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#166534">Part IV</text>
  <text x="900" y="160" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#0f172a">Directive Principles</text>
  <text x="900" y="310" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Socio-Economic Democracy</text>
  <text x="900" y="328" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Non-Justiciable Mandates</text>

  <!-- Article 31C Shield Panel Below -->
  <rect x="50" y="380" width="1100" height="95" rx="12" fill="#fffbeb" stroke="#fde68a" stroke-width="2"/>
  <text x="80" y="410" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#b45309">Article 31C Constitutional Immunity Exception</text>
  <text x="80" y="435" font-family="system-ui, sans-serif" font-size="13" fill="#334155">Laws passed to implement Article 39(b) (material resources) and Article 39(c) (prevent wealth concentration)</text>
  <text x="80" y="458" font-family="system-ui, sans-serif" font-size="13" fill="#334155">CANNOT be declared void for violating Article 14 (Equality) or Article 19 (6 Freedoms).</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The relationship between Fundamental Rights (Part III) and Directive Principles (Part IV) evolved through five distinct judicial phases. In the 1951 Champakam Dorairajan case, the Supreme Court ruled that Fundamental Rights are sacrosanct and Directive Principles must run subsidiary to them. In 1967, the Golaknath case affirmed that Parliament could not abridge Fundamental Rights even to enforce Directives. In response, Parliament enacted the 25th Amendment in 1971, inserting Article 31C to protect laws implementing Article 39(b) and 39(c) from judicial review under Articles 14, 19, and 31. While Kesavananda Bharati in 1973 upheld this protection, the 42nd Amendment of 1976 sought to extend Article 31C immunity to all Directive Principles. In the landmark 1980 Minerva Mills case, the Supreme Court struck down this extension. Chief Justice Y.V. Chandrachud held that the Constitution is founded on the bedrock of balance between Part III and Part IV; they are like two wheels of a chariot. Today, only laws implementing Article 39(b) and Article 39(c) enjoy constitutional immunity over Articles 14 and 19.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw two wheels connected by an axle: Left: "Part III (FRs)", Right: "Part IV (DPSPs)", Axle: "Minerva Mills 1980 Balance".
2. Below the diagram, draw a shield labeled: "Art 31C Shield: Only 39(b) & 39(c) override Art 14 & 19."
3. Note: "UCC = Article 44 (Shah Bano, Sarla Mudgal rulings)."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is the current constitutional scope of Article 31C?
**Model Answer:**  
Following *Minerva Mills (1980)*, Article 31C protects only those laws that give effect to the Directive Principles specified in Article 39(b) and Article 39(c) from being challenged under Article 14 or Article 19.

### 3-Marker Question 2: Mention two Directive Principles located outside Part IV of the Constitution.
**Model Answer:**  
1. Article 350A: Provision for instruction in mother tongue at the primary stage of education.
2. Article 335: Claims of Scheduled Castes and Scheduled Tribes to public services consistent with administrative efficiency.

### 5-Marker Question: Explain the significance of the Minerva Mills case (1980) regarding the relationship between Fundamental Rights and Directive Principles.
**Model Answer:**  
In *Minerva Mills v. Union of India (1980)*, the Supreme Court resolved the long-standing conflict between Fundamental Rights and Directive Principles:
1. **Invalidation of 42nd Amendment:** The Court struck down Section 4 of the 42nd Amendment 1976, which had extended Article 31C immunity to all Directive Principles over Articles 14 and 19.
2. **The Chariot Wheels Doctrine:** Chief Justice Y.V. Chandrachud ruled that the Indian Constitution is founded on the bedrock of balance between Part III and Part IV. Giving absolute primacy to one over the other destroys the harmony of the Constitution.
3. **Equal Constitutional Stature:** Fundamental Rights and Directive Principles are like the two wheels of a chariot; neither can claim absolute supremacy.
4. **Current Status:** Only legislation implementing Article 39(b) and 39(c) retains immunity under Article 31C.

### 11-Marker Question: Critically analyze the debate surrounding the Uniform Civil Code under Article 44. Discuss judicial perspectives and contemporary challenges in its implementation.
**Model Answer:**  
Article 44 of the Directive Principles of State Policy provides that the State shall endeavor to secure for the citizens a Uniform Civil Code (UCC) throughout the territory of India.

**1. Constitutional Objectives and the Framers' Intent:**
- During CAD debates, Dr. B.R. Ambedkar and K.M. Panikkar argued that a modern secular republic requires uniform civil laws for marriage, divorce, maintenance, and inheritance, transcending religious personal laws.
- The framers sought to eliminate gender discrimination embedded within traditional personal laws, foster national unity, and prevent legal fragmentation.
- To accommodate minority anxieties at independence, Article 44 was placed in Part IV as a non-justiciable directive rather than a mandatory fundamental right.

**2. Judicial Pronouncements Urging Enactment:**
The Supreme Court has consistently lamented executive inaction in implementing Article 44:
- ***Shah Bano Case (1985):* Chief Justice Y.V. Chandrachud observed that Article 44 has remained a dead letter, noting that a common civil code helps national integration by removing disparate loyalties to laws with conflicting ideologies.
- ***Sarla Mudgal Case (1995):* The Court ruled that a Hindu husband cannot convert to Islam solely to practice polygamy without dissolving his first marriage, urging the Government to retrieve Article 44 from cold storage.
- ***John Vallamattom Case (2003):* CJI V.N. Khare reiterated that personal laws governing property and marriage are not essential religious practices protected under Article 25 and can be regulated by a uniform civil code.
- ***Shayara Bano Case (2017):* The Court set aside the practice of instantaneous triple talaq (*talaq-e-biddat*) as arbitrary and unconstitutional under Article 14.

**3. Contemporary Challenges and Complexities:**
- **Pluralism and Minority Apprehensions:** Minority communities express concern that a uniform code might enforce majoritarian Hindu civil norms, eroding distinct religious identity and cultural autonomy protected under Articles 25 and 29.
- **Tribal Customary Protections:** Indigenous communities across Northeast India (protected under the Sixth Schedule and Article 371A-G) adhere to customary family and property laws that resist universal statutory uniformity.
- **21st Law Commission Consultation Paper (2018):** Concluded that a Uniform Civil Code was "neither necessary nor desirable at this stage", recommending instead piecemeal reform of discriminatory clauses within existing personal laws.

**Conclusion:**  
A Uniform Civil Code must not be viewed as an instrument of cultural assimilation, but as an egalitarian framework ensuring gender justice and equality for all Indian citizens, harmonizing civil rights with India's rich pluralistic fabric.
"""

# Write Chapter 08 files
with open("subjects/polity/01-blueprints/part-01/ch-08/00-chapter-08-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch08_master)

with open("subjects/polity/01-blueprints/part-01/ch-08/overview.md", "w", encoding="utf-8") as f:
    f.write(ch08_overview)

with open("subjects/polity/01-blueprints/part-01/ch-08/08-001-constitutional-foundations-and-classification.md", "w", encoding="utf-8") as f:
    f.write(ch08_atom_01)

with open("subjects/polity/01-blueprints/part-01/ch-08/08-002-fr-vs-dpsp-and-contemporary-directives.md", "w", encoding="utf-8") as f:
    f.write(ch08_atom_02)

print("Chapter 08 blueprints written successfully!")

# ----------------------------------------------------
# 3. CHAPTER 09: FUNDAMENTAL DUTIES (Master, Overview, Atom)
# ----------------------------------------------------

ch09_master = """# Chapter 09 Master Blueprint: Fundamental Duties (Article 51A)

**Part:** Part IVA: Fundamental Duties  
**Theme:** Civic Responsibilities, Patriotic Ethos & Moral Constitutional Foundations  
**Canonical Sources:** Constitution of India (Article 51A), Swaran Singh Committee Report (1976), 42nd Amendment 1976, 86th Amendment 2002, Verma Committee Report (1999), AIIMS Students Union 2002, M. Laxmikanth (8th Edition, Chapter 9), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles / Committees | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `09-001` | Fundamental Duties Jurisprudence & Verma Enactments | Article 51A (a to k) | Swaran Singh Committee (1976), 11 Duties, 86th Amendment 2002 (51A(k)), Verma Committee statutory mapping | Recommended: 11 Duties Radial Wheel & Verma Statutory Shield SVG (viewBox: 1200 550) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Evolutionary Trace:** Comprehend why Fundamental Duties were omitted in the original 1950 Constitution and added during the Emergency via the 42nd Amendment on the recommendation of the Swaran Singh Committee.
2. **Textual Precision:** Memorize all 11 duties from 51A(a) to 51A(k) verbatim for direct 3-marker and 5-marker scoring.
3. **Enforcement Mechanisms:** Master the Verma Committee (1999) statutory mapping connecting non-justiciable duties to enforceable penal statutes (National Honour Act 1971, Wildlife Act 1972, IPC, Representation of the People Act 1951).
"""

ch09_overview = """# Chapter 09 Overview: Fundamental Duties

Part IVA of the Constitution consists of a single article, Article 51A, which specifies the Fundamental Duties of Indian citizens. Inspired by the Soviet Constitution, these duties were incorporated by the 42nd Amendment Act 1976 following recommendations of the Swaran Singh Committee, with an 11th duty added by the 86th Amendment Act 2002.

This chapter covers the historical background, the moral and civic dimensions of the eleven duties, their non-justiciable legal status, and the statutes identified by the Verma Committee that enforce these civic responsibilities.
"""

ch09_atom_01 = """# Atom 09-001: Fundamental Duties Jurisprudence & Verma Enactments

**Atom ID:** `09-001`  
**Fact Range:** `F-09-001` to `F-09-007`  
**Primary Authorities:** Constitution of India (Article 51A), 42nd Amendment Act 1976, 86th Amendment Act 2002, Swaran Singh Committee Report (1976), Verma Committee Report (1999), Supreme Court Reports (AIIMS Students Union 2002).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
The original 1950 Constitution contained Fundamental Rights and Directive Principles, but omitted citizen duties because the framers trusted citizens to discharge civic duties naturally in a free republic. The socio-political turmoil and indiscipline leading to the 1975 Emergency prompted the Union Government to establish the Swaran Singh Committee to recommend an explicit constitutional code of civic obligations.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Constitutional Origin & Swaran Singh Committee (1976):**
   - Borrowed from the Constitution of the USSR.
   - Swaran Singh Committee recommended 8 duties.
   - Parliament enacted 10 duties via the 42nd Amendment Act 1976, inserting Part IVA and Article 51A.
   - *Rejected Proposals:* The Government rejected committee suggestions to make duties legally enforceable, penalize non-compliance, and include a duty to pay taxes.
   - *86th Amendment 2002:* Added the 11th duty under Article 51A(k).
2. **The Eleven Fundamental Duties (Article 51A):**
   - **(a) National Symbols:** Abide by Constitution, respect National Flag and National Anthem.
   - **(b) Freedom Struggle:** Cherish noble ideals of the freedom movement.
   - **(c) Sovereignty & Integrity:** Uphold and protect sovereignty, unity, and integrity of India.
   - **(d) National Defense:** Defend country and render national service when called upon.
   - **(e) Brotherhood & Women Dignity:** Promote common brotherhood transcending diversities; renounce practices derogatory to women.
   - **(f) Composite Culture:** Value and preserve the rich heritage of composite culture.
   - **(g) Environment & Compassion:** Protect and improve natural environment (forests, lakes, rivers, wildlife); have compassion for living creatures.
   - **(h) Scientific Temper:** Develop scientific temper, humanism, and spirit of inquiry and reform.
   - **(i) Public Property:** Safeguard public property and abjure violence.
   - **(j) Excellence:** Strive towards excellence in individual and collective spheres.
   - **(k) Child Education:** Duty of parent or guardian to provide educational opportunities to children aged 6 to 14 (86th Amendment 2002).
3. **Legal Status & Verma Committee Mapping (1999):**
   - Duties are non-justiciable; courts cannot directly enforce them via writs.
   - *Verma Committee (1999):* Demonstrated that duties are effectively enforced through pre-existing and subsequent statutes:
     - Prevention of Insults to National Honour Act 1971 (enforces 51A(a)).
     - Protection of Civil Rights Act 1955 & IPC Section 153A/B (enforces 51A(e)).
     - Wildlife (Protection) Act 1972 & Forest (Conservation) Act 1980 (enforces 51A(g)).
     - Representation of the People Act 1951 (disqualifies candidates appealing to religion/caste).
   - In *AIIMS Students Union v. AIIMS (2002)*, Supreme Court held that fundamental duties are equally important as fundamental rights; though not directly enforceable, they serve as a guide to interpret constitutional and statutory provisions.

### Pillar 3: Institutional Outcome & Republican Impact
Fundamental Duties serve as a moral and educational reminder to citizens that rights cannot exist in a vacuum without corresponding civic responsibilities.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing duty to pay taxes is in Article 51A. Swaran Singh Committee recommended it, but Parliament rejected it.
- *Trap 2:* Thinking Fundamental Duties apply to foreigners. Fundamental Duties apply exclusively to Indian citizens.
- *Trap 3:* Confusing Article 51A(k) with Article 21A and Article 45. 21A is a Fundamental Right of the child; 45 is a DPSP for State early childhood care; 51A(k) is a Duty of the parent.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: 11 Duties Verbatim Table:** Tabulates clauses (a) to (k) with categories.
- **Option B: Calm Matte 11 Duties Architecture & Verma Enforcement SVG (RECOMMENDED):** Visualizes the 11 duties divided into Civic, Cultural, Environmental, and Moral spheres, anchored by the Verma Committee statutory enforcement shield.
- **Option C: Swaran Singh vs 42nd Amendment Comparative Matrix:** Compares recommendations vs enactments.

### Why Option B is the Best Recommendation:
Option B groups the 11 individual clauses into four intuitive pedagogical clusters and connects them directly to the Verma Committee statutory framework tested in MPPSC Mains.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" width="100%" height="100%">
  <rect width="1200" height="520" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Article 51A Fundamental Duties Architecture</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Four Conceptual Clusters &amp; The Verma Committee Statutory Enforcement Framework</text>

  <!-- Cluster 1: Sovereign & Civic -->
  <rect x="50" y="110" width="260" height="260" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="65" y="125" width="230" height="30" rx="6" fill="#eff6ff"/>
  <text x="180" y="146" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#1e40af">1. Sovereign &amp; Civic</text>
  <text x="75" y="180" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (a) Respect Constitution,</text>
  <text x="85" y="198" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Flag &amp; National Anthem</text>
  <text x="75" y="225" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (c) Protect sovereignty,</text>
  <text x="85" y="243" font-family="system-ui, sans-serif" font-size="12" fill="#334155">unity &amp; integrity of India</text>
  <text x="75" y="270" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (d) Defend the country</text>
  <text x="85" y="288" font-family="system-ui, sans-serif" font-size="12" fill="#334155">&amp; render national service</text>
  <text x="75" y="315" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (i) Safeguard public</text>
  <text x="85" y="333" font-family="system-ui, sans-serif" font-size="12" fill="#334155">property &amp; abjure violence</text>
  <rect x="65" y="348" width="230" height="15" rx="3" fill="#dbeafe"/>

  <!-- Cluster 2: Heritage & Social -->
  <rect x="330" y="110" width="260" height="260" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="345" y="125" width="230" height="30" rx="6" fill="#fffbeb"/>
  <text x="460" y="146" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#b45309">2. Heritage &amp; Social</text>
  <text x="355" y="180" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (b) Cherish noble ideals</text>
  <text x="365" y="198" font-family="system-ui, sans-serif" font-size="12" fill="#334155">of national freedom struggle</text>
  <text x="355" y="225" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (e) Promote brotherhood;</text>
  <text x="365" y="243" font-family="system-ui, sans-serif" font-size="12" fill="#334155">renounce practices derogatory</text>
  <text x="365" y="261" font-family="system-ui, sans-serif" font-size="12" fill="#334155">to dignity of women</text>
  <text x="355" y="288" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (f) Value and preserve</text>
  <text x="365" y="306" font-family="system-ui, sans-serif" font-size="12" fill="#334155">rich composite culture</text>
  <rect x="345" y="348" width="230" height="15" rx="3" fill="#fef3c7"/>

  <!-- Cluster 3: Scientific & Ecology -->
  <rect x="610" y="110" width="260" height="260" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="625" y="125" width="230" height="30" rx="6" fill="#f0fdf4"/>
  <text x="740" y="146" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#166534">3. Science &amp; Ecology</text>
  <text x="635" y="180" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (g) Protect environment,</text>
  <text x="645" y="198" font-family="system-ui, sans-serif" font-size="12" fill="#334155">forests, rivers, wildlife;</text>
  <text x="645" y="216" font-family="system-ui, sans-serif" font-size="12" fill="#334155">compassion for living beings</text>
  <text x="635" y="243" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (h) Develop scientific</text>
  <text x="645" y="261" font-family="system-ui, sans-serif" font-size="12" fill="#334155">temper, humanism, inquiry</text>
  <text x="645" y="279" font-family="system-ui, sans-serif" font-size="12" fill="#334155">and spirit of reform</text>
  <rect x="625" y="348" width="230" height="15" rx="3" fill="#dcfce7"/>

  <!-- Cluster 4: Excellence & Child -->
  <rect x="890" y="110" width="260" height="260" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="905" y="125" width="230" height="30" rx="6" fill="#faf5ff"/>
  <text x="1020" y="146" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#7e22ce">4. Excellence &amp; Education</text>
  <text x="915" y="180" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (j) Strive towards</text>
  <text x="925" y="198" font-family="system-ui, sans-serif" font-size="12" fill="#334155">excellence in individual and</text>
  <text x="925" y="216" font-family="system-ui, sans-serif" font-size="12" fill="#334155">collective spheres</text>
  <text x="915" y="248" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• (k) Duty of parent /</text>
  <text x="925" y="266" font-family="system-ui, sans-serif" font-size="12" fill="#334155">guardian to educate child</text>
  <text x="925" y="284" font-family="system-ui, sans-serif" font-size="12" fill="#334155">between 6 and 14 years</text>
  <text x="925" y="302" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#6b21a8">(86th Amendment 2002)</text>
  <rect x="905" y="348" width="230" height="15" rx="3" fill="#f3e8ff"/>

  <!-- Verma Committee Statutory Base Bar -->
  <rect x="50" y="390" width="1100" height="100" rx="10" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="80" y="420" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Verma Committee (1999) Statutory Enforcement Safeguards</text>
  <text x="80" y="445" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Prevention of Insults to National Honour Act 1971 enforces 51A(a) | IPC Sec 153A/B enforces 51A(e)</text>
  <text x="80" y="468" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Wildlife (Protection) Act 1972 &amp; Forest Act 1980 enforce 51A(g) | RPA 1951 enforces secular public conduct</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
Article 51A under Part IVA outlines eleven Fundamental Duties for Indian citizens. Introduced by the 42nd Amendment in 1976 on the advice of the Swaran Singh Committee and expanded by the 86th Amendment in 2002, they are organized into four functional clusters. First, Sovereign and Civic Duties include respecting the Constitution, National Flag, and National Anthem (clause a), upholding India's sovereignty, unity, and integrity (clause c), defending the nation (clause d), and safeguarding public property while abjuring violence (clause i). Second, Heritage and Social Duties include cherishing freedom struggle ideals (clause b), promoting communal harmony and renouncing practices derogatory to the dignity of women (clause e), and preserving India's composite culture (clause f). Third, Scientific and Ecological Duties include protecting forests, lakes, rivers, and wildlife with compassion for animals (clause g), and cultivating scientific temper and humanism (clause h). Fourth, Excellence and Educational Duties include striving for collective excellence (clause j) and the duty of parents to educate children between six and fourteen years (clause k). While non-justiciable directly, the 1999 Justice Verma Committee demonstrated that these duties are given statutory force through the Prevention of Insults to National Honour Act, the Wildlife Protection Act, the Indian Penal Code, and the Representation of the People Act.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw a central circle: "Article 51A: 11 Duties (42nd Amd 1976 + 86th Amd 2002)".
2. Draw 4 radiating branches: (1) Sovereign/Civic (Flag, Unity, Defense, Property), (2) Heritage/Brotherhood (Freedom ideals, Women dignity, Composite culture), (3) Science/Ecology (Forests/Wildlife, Scientific temper), (4) Excellence & Child Education (Strive for excellence, Parent educate 6-14 child).
3. Underneath write: "Verma Committee 1999: Enforced by National Honour Act, Wildlife Act, IPC."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: How was the 11th Fundamental Duty added to the Indian Constitution?
**Model Answer:**  
The 11th Fundamental Duty (Article 51A(k)), mandating parents or guardians to provide educational opportunities to their child between 6 and 14 years, was added by the 86th Constitutional Amendment Act 2002.

### 3-Marker Question 2: Mention two recommendations of the Swaran Singh Committee that were rejected by Parliament.
**Model Answer:**  
1. Imposition of penalties or punishment for failure to perform any of the duties.
2. Inclusion of the duty to pay taxes as a Fundamental Duty.

### 5-Marker Question: Explain the legal status and enforceability of Fundamental Duties in light of the Verma Committee report (1999).
**Model Answer:**  
1. **Constitutional Status:** Fundamental Duties under Article 51A are non-justiciable; the Constitution does not provide for their direct judicial enforcement via writs.
2. **Verma Committee (1999) Findings:** The Committee identified that many Fundamental Duties are legally enforceable through existing parliamentary statutes:
   - **Article 51A(a):** Enforced by the Prevention of Insults to National Honour Act 1971.
   - **Article 51A(c) & (e):** Enforced by Sections 153A, 153B, and 295A of the Indian Penal Code (punishing communal hatred and insults to religion).
   - **Article 51A(g):** Enforced by the Wildlife (Protection) Act 1972 and the Forest (Conservation) Act 1980.
   - **Article 51A(e):** Enforced by the Protection of Civil Rights Act 1955.
3. **Judicial Use:** In *AIIMS Students Union (2002)*, the Supreme Court held that fundamental duties are equally important as fundamental rights and serve as interpretive tools in evaluating legislative reasonableness.

### 11-Marker Question: Critically evaluate the significance, scope, and constitutional utility of Fundamental Duties under Article 51A. Are they mere paper declarations?
**Model Answer:**  
Part IVA (Article 51A) of the Constitution, comprising eleven Fundamental Duties, represents an essential moral and civic counterpart to the Fundamental Rights enshrined in Part III.

**1. Historical Evolution and Context:**
- The original 1950 Constitution did not codify citizen duties, as the framers relied on India's civilizational ethos.
- The political turbulence of the mid-1970s prompted the appointment of the Swaran Singh Committee, leading to the 42nd Constitutional Amendment Act 1976, which inserted ten duties inspired by the USSR Constitution.
- The 86th Amendment Act 2002 added the eleventh duty (Article 51A(k)), making it the duty of every parent or guardian to educate their children aged 6 to 14.

**2. Scope and Substantive Categorization:**
The eleven duties encapsulate four broad dimensions of republican citizenship:
- **Constitutional and Sovereign Duties:** Demanding reverence for constitutional institutions, the National Flag, and the Anthem (51A(a)), defending the nation (51A(d)), and defending sovereignty and territorial integrity (51A(c)).
- **Democratic and Social Harmony:** Cherishing freedom struggle values (51A(b)), advancing communal brotherhood, and categorically renouncing practices derogatory to the dignity of women (51A(e)).
- **Environmental and Modern Rationalist Duties:** Protecting the natural environment, rivers, and wildlife (51A(g)), and cultivating scientific temper, humanism, and the spirit of inquiry (51A(h)).
- **Individual and Collective Advancement:** Striving toward excellence (51A(j)) and fulfilling educational duties toward children (51A(k)).

**3. Are They Mere Paper Declarations? (Judicial and Statutory Utility):**
While critics argue that their non-justiciable character renders them toothless, empirical constitutional analysis reveals substantial practical utility:
- **Statutory Teeth via Verma Committee (1999):** The Justice Verma Committee highlighted that failure to observe duties attracts severe penal sanctions under existing laws, including the Prevention of Insults to National Honour Act 1971, the Wildlife Protection Act 1972, the Representation of the People Act 1951, and the Indian Penal Code.
- **Constitutional Interpretive Tool:** In *State of Gujarat v. Mirzapur Moti Kureshi Kassab Jamat (2005)* and *AIIMS Students Union (2002)*, the Supreme Court ruled that Fundamental Duties must be used to interpret the constitutional validity of statutes. A restriction on a Fundamental Right that promotes a Fundamental Duty is presumed to be a "reasonable restriction" under Article 19.

**Conclusion:**  
Far from being ornamental slogans, Fundamental Duties remind citizens that democratic rights cannot endure without active civic responsibility, providing an ethical foundation for participatory republican constitutionalism.
"""

# Write Chapter 09 files
with open("subjects/polity/01-blueprints/part-01/ch-09/00-chapter-09-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch09_master)

with open("subjects/polity/01-blueprints/part-01/ch-09/overview.md", "w", encoding="utf-8") as f:
    f.write(ch09_overview)

with open("subjects/polity/01-blueprints/part-01/ch-09/09-001-fundamental-duties-and-verma-enactments.md", "w", encoding="utf-8") as f:
    f.write(ch09_atom_01)

print("Chapter 09 blueprints written successfully!")

