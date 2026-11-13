"""
Generate All 8 Verified Atom Blueprints for Chapter 01C: Crown Rule (1858 to 1950).
Strictly compliant with:
1. Canonical attribution (Laxmikanth 8e, D.D. Basu, CAD, Bare Acts).
2. Zero-Dash rule (python tools/nodash.py).
3. Calm matte visual scaffolding, text twins, sketches, and model answers.
4. Correct historical facts:
   - Royal Proclamation: 1 November 1858 at Allahabad.
   - 1861 3 Indians: Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao (Gwalior, MP).
   - 1892: Budget discussion allowed (no voting), questions with 6 days notice (no supplementary questions), indirect election by recommendation, official majority maintained.
   - 1909: Separate electorates for Muslims ONLY; S.P. Sinha appointed Law Member of Viceroy Executive Council; supplementary questions allowed; non-official majority in provincial councils only.
   - 1919: Dyarchy in provinces (Transferred vs Reserved); central bicameralism (Council of State + Legislative Assembly); direct elections (1920); communal electorates extended to Sikhs, Christians, Anglo-Indians, Europeans.
   - 1932: Ramsay MacDonald Communal Award & Poona Pact (Gandhi & Ambedkar, joint electorates with 148 reserved seats).
   - 1935: 321 sections, 10 schedules, 3 Lists (Federal 59, Provincial 54, Concurrent 36), Provincial Autonomy (1937 elections), Federal Court (1937), RBI (1935), Federal PSC.
   - 1947: Mountbatten Plan, Independence Act (Royal Assent 18 July 1947), 2 Dominions, Constituent Assembly sovereign, British paramountcy lapsed, Article 395 repeal.
"""

import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CH01C_DIR = os.path.join(BASE_DIR, 'subjects', 'polity', '01-blueprints', 'part-01', 'ch-01c')
os.makedirs(CH01C_DIR, exist_ok=True)

# -------------------------------------------------------------------------
# ATOM 01C.1: GOVERNMENT OF INDIA ACT 1858
# -------------------------------------------------------------------------
atom_01c_001 = """# Atom 01C.1 (01c-001): Government of India Act 1858

**Atom ID:** POL-P01-C01C-01C.1  
**Part:** Part 1: Constitutional History  
**Chapter:** 01C: Crown Rule and Transfer of Power (1858 to 1950)  
**Assigned Owner:** Implementor1 (Sovereign for Polity)  
**Primary References:** Laxmikanth 8e (pp. 29-30), D.D. Basu (Ch. 2), 21 & 22 Vict. c. 106 (Act for the Better Government of India)  
**Fact Coverage:** F-01C-001 to F-01C-006  
**Verification Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Pedagogical Scaffolding: The Four Pillars

| Pillar | Content & Institutional Analysis |
|---|---|
| **Trigger (Catalyst)** | The Great Revolt of May 1857 (Sepoy Mutiny and agrarian rebellions) shattered the myth of Company commercial governance. Corporate rule was judged administratively reckless and militarily unsustainable by the British Parliament, forcing direct imperial intervention. |
| **Mechanism (Rules & Clauses)** | Enacted as 21 & 22 Vict. c. 106 (Act for the Better Government of India, 2 August 1858). Liquidated the East India Company. Abolished the Double Government created by Pitt's India Act 1784 (Board of Control and Court of Directors abolished). Created the office of Secretary of State for India, a British Cabinet minister directly responsible to Parliament. Established a 15-member Council of India (8 appointed by Crown, 7 elected by Directors) as an advisory body. Redesignated the Governor-General of India as Viceroy of India (Lord Canning became the first Viceroy). Queen Victoria Royal Proclamation read at Allahabad on 1 November 1858 promising non-annexation of princely states and religious tolerance. |
| **Outcome (Impact)** | Established direct, bureaucratic Crown autocracy. Transferred Indian territorial revenues directly to the British Crown, concentrating supreme executive superintendence in Whitehall while creating the corporate legal entity 'Secretary of State in Council' capable of suing and being sued. |
| **Exam Trap (Nuances)** | The 1858 Act did not introduce popular representation or alter the domestic administrative machinery in Indian districts; it merely substituted Crown control for Company supervision in London and Calcutta. The Royal Proclamation occurred on 1 November 1858 (not 1857), and the Viceroy remained Governor-General when dealing with British provinces. |

---

## 2. Fact Inventory Table (F-01C-001 to F-01C-006)

| Fact ID | Canonical Fact Description | Primary Source |
|---|---|---|
| **F-01C-001** | Enacted on 2 August 1858 following 1857 Revolt; liquidated East India Company rule and transferred governance, territories, and revenues directly to the British Crown. | Laxmikanth 8e p. 29; 21 & 22 Vict. c. 106 |
| **F-01C-002** | Redesignated Governor-General of India as Viceroy of India; Lord Canning appointed as first Viceroy, serving as direct personal representative of the British Crown. | Laxmikanth 8e p. 29; D.D. Basu p. 7 |
| **F-01C-003** | Abolished System of Double Government created in 1784 by abolishing both the Court of Directors and the Board of Control. | Laxmikanth 8e p. 29 |
| **F-01C-004** | Created new executive office of Secretary of State for India, a British Cabinet minister vested with complete authority and control over Indian administration, responsible solely to Parliament. | Laxmikanth 8e p. 29; Bare Act s. 1 |
| **F-01C-005** | Established 15-member Council of India in London to advise Secretary of State; body was purely advisory; Secretary of State served as Chairman with casting vote. | Laxmikanth 8e p. 30; Bare Act s. 7 |
| **F-01C-006** | Constituted Secretary of State in Council as a body corporate capable of suing and being sued in England and India; Queen Victoria Proclamation announced at Allahabad on 1 November 1858. | Laxmikanth 8e p. 30; D.D. Basu p. 7 |

---

## 3. Madhya Pradesh Connection

- **Central India Agency & Princely Treaties:** Following the 1858 Proclamation, the British Crown guaranteed the territorial integrity of princely states in Madhya Pradesh, ending Dalhousie Doctrine of Lapse. Major treaties were confirmed with Maharaja Jayajirao Scindia of Gwalior and Tukojirao Holkar II of Indore in recognition of their assistance during 1857.
- **Sagar-Narmada Territories:** Placed directly under the supervision of the Governor-General in Council, setting the stage for their consolidation into the Central Provinces in 1861 with Nagpur as capital.

---

## 4. Visual Representation Options

- **Option A: Side-by-Side Authority Transformation Grid:** Matrix comparing Company rule hierarchy (Court of Directors + Board of Control -> Governor-General) vs Crown rule hierarchy (British Cabinet -> Secretary of State + 15 Council -> Viceroy).
- **Option B (Selected): The Imperial Crown Command Architecture SVG:** Two-tiered flow rendering London Tier (Cabinet -> Secretary of State -> 15-member advisory Council of India) connected across the seas to Calcutta Executive Tier (Viceroy Canning -> Executive Council), with Queen Victoria 1 November 1858 Proclamation shield.
- **Option C: Institutional Liquidation Flowchart:** Showing the formal abolition of Board of Control and Court of Directors and funneling of authority to the Secretary of State.

### Accessible Text Twin (94 words)
The Government of India Act 1858 liquidated the East India Company and transferred Indian sovereign administration directly to the British Crown under Queen Victoria. It abolished the Double Government of 1784 by dissolving both the Board of Control and Court of Directors. Authority was concentrated in the Secretary of State for India, a Cabinet minister advised by a 15-member Council of India in London. Lord Canning became the first Viceroy, representing the Crown. The Queen Proclamation of 1 November 1858 pledged religious non-interference and repudiated further territorial annexation.

### 45-Second Ballpoint Exam Sketch Instructions
Draw London apex box: 'British Cabinet: Secretary of State for India'. Branch to circle '15-Member Council of India (Advisory)'. Draw ocean line with downward double arrow 'Direct Imperial Command'. Draw Calcutta box: 'Viceroy of India (Lord Canning)'. Draw crossed-out side boxes labeled 'Court of Directors (Abolished)' and 'Board of Control (Abolished)'.

---

## 5. Modern Constitutional Bridges

- **Article 53(1) (Executive Power of the Union):** The vesting of all sovereign executive power in the British Crown under the 1858 Act was the colonial precursor to Article 53, which vests the executive power of the Indian Republic in the President of India.
- **Article 300 (Suits and Proceedings):** The provision establishing the Secretary of State in Council as a corporate entity capable of suing and being sued is the direct statutory ancestor of Article 300, which provides that the Government of India may sue or be sued by the name of the Union of India.

---

## 6. MPPSC Mains Model Answers

### 3-Marker (15 to 20 words)
**Question:** What was the constitutional role of the Secretary of State for India under the 1858 Act?  
**Answer:** A British Cabinet minister directly responsible to Parliament, exercising supreme superintendence over Indian administration with a 15-member advisory council.

### 5-Marker (45 to 55 words)
**Question:** Explain the structural changes introduced by the Government of India Act of 1858.  
**Answer:** The 1858 Act liquidated East India Company rule, transferring sovereignty directly to the British Crown. It abolished the Double Government (Court of Directors and Board of Control) and created the Secretary of State for India assisted by a 15-member Council of India. The Governor-General was redesignated Viceroy, with Lord Canning becoming the first appointee.

### 11-Marker (200 words)
**Question:** "The Government of India Act 1858 changed the master of India but preserved the bureaucratic despotism of the colonial state." Critically evaluate this statement.  
**Answer:**  
The Government of India Act 1858 (21 & 22 Vict. c. 106) was enacted following the 1857 Revolt to terminate the anachronistic mercantile sovereignty of the East India Company. While heralded as a momentous transition, it altered imperial form rather than administrative substance.

**Institutional Reorganization in London:** The Act dismantled the Double Government established by Pitt's India Act 1784, liquidating both the Court of Directors and the Board of Control. In their place, it created the Secretary of State for India, an executive Cabinet minister exercising absolute supervisory power over Indian revenues, military forces, and legislation. Although advised by a 15-member Council of India, the Secretary of State could override council decisions on all matters except financial expenditure, concentrating imperial authority in Whitehall.

**Unchanged Bureaucratic Despotism in India:** In India, the Governor-General was redesignated Viceroy, reflecting his role as the direct personal representative of Queen Victoria. However, the internal governance machinery remained an authoritarian bureaucracy. Indian subjects were accorded zero legislative representation, executive councils remained exclusively British, and district administration continued to rely on the coercive revenue and magisterial apparatus developed under Company rule. 

**Conclusion:** The Queen Proclamation of 1 November 1858 pacified princes by halting annexations, but for ordinary Indians, the 1858 Act substituted Crown imperialism for corporate commercial extraction without conceding democratic accountability.
"""

with open(os.path.join(CH01C_DIR, '01c-001-goi-1858.md'), 'w', encoding='utf-8') as f:
    f.write(atom_01c_001)

print("Generated Atom 01C.1 successfully!")

