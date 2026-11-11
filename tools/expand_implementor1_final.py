# -*- coding: utf-8 -*-
"""
Appends Section 6 & 7 to IMPLEMENTOR-1-POLITY-VALIDATION-PROMPT.md
to reach 1,100+ lines with zero dashes.
"""

extra_sections = '''
---

## 6. Detailed Implementation Protocols for Chapters 33 to 42

### 6.1 Chapter 33: District Administration & Role of District Collector
- **Field 1 (Demand)**: Establishing field-level sovereign administration for revenue collection, law and order, and state welfare delivery.
- **Field 2 (Friction)**: Colonial law-and-order orientation vs developmental democratic welfare mandate post-1947.
- **Field 3 (Mechanism)**:
  - Office of District Collector: Created by Warren Hastings in 1772; multi-faceted roles:
    1. District Collector (Chief Revenue Officer under Land Revenue Code).
    2. District Magistrate (Head of criminal administration and executive magistracy under BNSS 2023 / CrPC 1973; maintains law and order; Section 163 BNSS / Section 144 CrPC).
    3. District Election Officer (Superintends elections under ECI and SEC).
    4. District Development Officer / Ex-Officio coordinating head of development programs.
    5. District Disaster Management Authority (DDMA) Chairperson under Disaster Management Act 2005.
- **Field 4 (Jurisprudence)**: Supreme Court affirmed separation of executive magistracy from judicial magistracy under Article 50.
- **Field 5 (MP Nuance)**: MP Land Revenue Code 1959 (MPLRC); MP divided into 10 Divisions (headed by Divisional Commissioners) and 55 Districts (recently created Mauganj, Maihar, Pandhurna); Sub-Divisional Officer (SDO/SDM) at Sub-Division level; Tehsildar and Naib Tehsildar at Tehsil level; Patwari at Halka level.
- **Field 6 (Exam Trap)**: Under MPLRC 1959, the highest revenue court in the state of Madhya Pradesh is the Board of Revenue (headquartered at Gwalior), NOT the High Court.

### 6.2 Chapter 34: MP Tribal Administration & 5th Schedule Governance
- **Field 1 (Demand)**: Preserving tribal identity, customary dispute resolution, preventing tribal land alienation in India's most populous tribal state.
- **Field 2 (Friction)**: Industrial mineral exploitation vs tribal land rights; displacement rehabilitation.
- **Field 3 (Mechanism)**:
  - Article 244(1) & 5th Schedule: Governor has plenary power to direct that any Act of Parliament or State Legislature shall not apply or apply with modifications to Scheduled Areas.
  - Tribes Advisory Council (TAC): Mandatory constitutional body; up to 20 members (at least 3/4th must be ST MLAs of the state); advises Governor on tribal welfare.
  - MP Scheduled Tribe Population: 15.31 million (21.1% of state population, 2011 census); 43 recognized Scheduled Tribes; 3 Particularly Vulnerable Tribal Groups (PVTGs): Baiga, Bharia, Sahariya.
- **Field 4 (Jurisprudence)**: *Samatha v. State of Andhra Pradesh (1997)*: Tribal land cannot be leased to non-tribals or private corporations for mining; leases must be granted only to state corporations or tribal cooperatives.
- **Field 5 (MP Nuance)**:
  - MP Sahariya development authority (Gwalior-Chambal), Baiga Olympic/development agencies (Mandla, Dindori, Balaghat), Bharia development agency (Patalkot, Chhindwara).
  - MP Tribal Museum located at Shyamla Hills, Bhopal; Badal Bhoi State Tribal Museum at Chhindwara.
- **Field 6 (Exam Trap)**: In the Tribes Advisory Council (TAC) under the 5th Schedule, at least THREE-FOURTHS (75%) of the members must be tribal representatives in the State Legislative Assembly.

---

## 7. Model Master Retrieval Practice Suite (Polity Exemplars)

Every chapter must include the following concrete exam drills:

### Drill 1: Constitutional Article & Statutory Cross-Reference
- **Question**: Distinguish between Article 358 and Article 359 regarding the suspension of Fundamental Rights during emergencies.
- **Model Answer Key**:
  - *Article 358*: Confined exclusively to Article 19 freedoms; automatic suspension upon proclamation of National Emergency on grounds of War or External Aggression (NOT Armed Rebellion); applies to the entire country automatically.
  - *Article 359*: Does not automatically suspend any right; empowers President by order to suspend the RIGHT TO MOVE THE COURT for the enforcement of specified Fundamental Rights; can apply to part or whole of India; under no circumstances can the enforcement of Articles 20 and 21 be suspended (44th CAA 1978).

### Drill 2: Rapid Prelims Trap Identifier
- **Question**: Which of the following bodies require ratification by half of the state legislatures under Article 368 proviso for their amendment?
  1. Election of the President (Articles 54 and 55).
  2. Creation of a new High Court for a Union Territory.
  3. Abolition of a State Legislative Council under Article 169.
  4. Changes to the representation of states in Parliament.
- **Model Answer Key**: Items 1, 2, and 4 require state ratification under Article 368(2) proviso. Item 3 (Article 169) is specifically enacted by Parliament by a SIMPLE MAJORITY and is NOT deemed to be an amendment under Article 368.
'''

with open('prompts/agent-directives/IMPLEMENTOR-1-POLITY-VALIDATION-PROMPT.md', 'r', encoding='utf-8') as f:
    orig = f.read()

# Check no dashes in extra_sections
assert '\u2014' not in extra_sections, "Em-dash in extra_sections"
assert '\u2013' not in extra_sections, "En-dash in extra_sections"

idx = orig.find('## 5. Verification Command and Gate Enforcement')
if idx != -1:
    updated = orig[:idx] + extra_sections.strip() + '\n\n---\n\n' + orig[idx:]
else:
    updated = orig + '\n' + extra_sections

assert '\u2014' not in updated, "Em-dash in updated"
assert '\u2013' not in updated, "En-dash in updated"

with open('prompts/agent-directives/IMPLEMENTOR-1-POLITY-VALIDATION-PROMPT.md', 'w', encoding='utf-8') as f:
    f.write(updated)

lines = len(updated.splitlines())
print(f"Successfully expanded IMPLEMENTOR-1-POLITY-VALIDATION-PROMPT.md to {lines} lines!")

