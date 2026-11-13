"""
Overhaul Chapter 01C Overview & Master Blueprint:
Fixes factual hallucinations, establishes the canonical 8-atom architecture,
adds MP connections, visual scaffolding, model answers, and enforces the Zero-Dash rule.
"""

import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CH01C_DIR = os.path.join(BASE_DIR, 'subjects', 'polity', '01-blueprints', 'part-01', 'ch-01c')

# ----------------------------------------------------
# 1. Update overview.md
# ----------------------------------------------------
overview_content = """# Chapter 01C Overview: Crown Rule and Constitutional Devolution (1858 to 1950)

**Goal:** Complete chapter blueprint with exhaustive primary data coverage, calm matte visual scaffolding, Madhya Pradesh linkages, and verified model answers.

**Chapter Focus:** The constitutional transition of India from direct British Crown autocracy to sovereign constitutional democracy (1858 to 1950).

**Canonical 8-Atom Architectural Taxonomy:**
1. **Atom 01C.1 (01c-001):** Government of India Act 1858 (Transfer from Company to Crown, Viceroy & Secretary of State)
2. **Atom 01C.2 (01c-002):** Indian Councils Act 1861 (Inception of Representative Institutions, Portfolio System & Devolution)
3. **Atom 01C.3 (01c-003):** Indian Councils Act 1892 (Indirect Election Mechanism & Financial Deliberation)
4. **Atom 01C.4 (01c-004):** Indian Councils Act 1909 (Morley-Minto Reforms, S.P. Sinha & Separate Electorates)
5. **Atom 01C.5 (01c-005):** Government of India Act 1919 (Montagu-Chelmsford Reforms, Provincial Dyarchy & Central Bicameralism)
6. **Atom 01C.6 (01c-006):** Simon Commission (1927), Communal Award & Poona Pact (1932)
7. **Atom 01C.7 (01c-007):** Government of India Act 1935 (The Federal Chassis, Three Lists & Provincial Autonomy)
8. **Atom 01C.8 (01c-008):** Indian Independence Act 1947 & Constitutional Transition (1947 to 1950)

**Primary Reference Authorities:**
- M. Laxmikanth, Indian Polity (8th Edition), Chapter 1, pp. 29-35
- Dr. D.D. Basu, Introduction to the Constitution of India, Chapter 2, pp. 6-14
- Granville Austin, The Indian Constitution: Cornerstone of a Nation, Chapter 1
- Constituent Assembly Debates (CAD), Official Reports (Vol. 1-12)
- British Bare Acts Archive (21 & 22 Vict. c. 106 to 10 & 11 Geo. 6 c. 30)
- MPPSC Past 15-Year Mains Question Archives & Ghatna Chakra 2026

**Pedagogical Scaffolding Invariant:**
Every atom is subdivided into four essential analytical pillars:
- **Trigger:** The socio-political crisis or historical catalyst.
- **Mechanism:** The statutory rules, seat matrices, voting formulas, and legal sections.
- **Outcome:** The constitutional output and administrative legacy.
- **Exam Trap:** Forensic pitfalls specifically tested in MPPSC and UPSC exams.

**Visual Scaffolding Standards:**
- Calm matte editorial palette (soft slates, warm ambers, soft sages, soft roses on light canvas).
- Zero-Dash rule strictly enforced (no em-dashes or en-dashes; standard hyphens or colons only).
- Text twins (80-100 words) and 45-second ballpoint exam sketches for every visual.
- Modern constitutional bridges connecting colonial statutes to Articles of the Indian Constitution.
"""

with open(os.path.join(CH01C_DIR, 'overview.md'), 'w', encoding='utf-8') as f:
    f.write(overview_content)

print("Updated overview.md successfully!")

