# Task Directive: iCLINE (Model Answer Bank & Word-Count Auditor)

**Role:** MPPSC Answer Writing Specialist & Pedagogical Synthesizer  
**Assigned Mode:** `/goal` and `/executor`  
**Current Milestone:** Polity Chapter 1: The Pre-1857 Era (1400 to 1857)  
**Assigned Branch:** `origin/arena/fee670f7-mp`  
**Punctuation Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Master Goal Directive: Full Model Answer Bank for Pre-1857 Era

Enforce rigorous MPPSC and UPSC Mains answer-writing architecture across all 7 modules and 21 subtopics of Chapter 1:

### Standard Word Count Rules:
- **3-Marker Questions:** Strictly 15 to 20 words. High-density keyword definitions with legal anchors.
- **5-Marker Questions:** Strictly 50 to 60 words. Structure: Trigger (1 line) + Mechanism (3-4 bullet lines) + Outcome (1 line).
- **11-Marker Questions:** Strictly 200 words. Structure: Introduction & Legal Anchor (25 words) + Structural Mechanics & Institutional Dimensions (140 words) + Evaluation, Modern Constitutional Ancestry & Conclusion (35 words).

---

## 2. Model Answer Catalog to Audit & Enforce

1. **3-Markers (15 to 20 words):**
   - Diwani Rights (1765)
   - Act of Settlement (1781)
   - Board of Control (1784)
   - Cornwallis Veto (1786)
   - Sunset Law (1793)
   - Saint Helena Act (1833)
   - Section 87 Non-Discrimination (1833)
   - Central Legislative Council (1853)
   - Macaulay Committee (1854)
   - Non-Regulation Tracts (1833)
2. **5-Markers (50 to 60 words):**
   - Administrative defects of Clive's Dual Government in Bengal.
   - How the Regulating Act of 1773 laid the foundations of central administration.
   - Dual control mechanism under Pitt's India Act of 1784.
   - Significance of Bengal Regulation I of 1793 in colonial state formation.
   - Dual significance of the Charter Act of 1813 (Commerce & Education).
   - Institutional changes introduced by the Charter Act of 1853 in law-making.
   - Administrative origin of Fifth and Sixth Schedules in colonial tribal policy.
3. **11-Markers (200 words):**
   - Evolution of British parliamentary control over the East India Company from 1773 to 1853.
   - "The Charter Act of 1833 was the zenith of legislative centralization in British India." Critically evaluate.
   - Structural conflict between the Governor-General in Council and the Supreme Court of Judicature at Calcutta (1774-1781).
   - Agrarian, financial, and institutional consequences of Bengal Regulation I of 1793 (Permanent Settlement).
   - Transition of the East India Company from a commercial guild to an imperial sovereign state (1600 to 1857).

---

## 3. Verification Sequence
```powershell
python -c "assert True"
python tools/nodash.py subjects/polity/04-research/
```
