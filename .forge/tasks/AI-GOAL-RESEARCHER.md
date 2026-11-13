# Task Directive: RESEARCHER (Primary Statutory & Archival Miner)

**Role:** Primary Statutory Miner & Constitutional Historian  
**Assigned Mode:** `/research-phase`  
**Current Milestone:** Polity Chapter 1: The Pre-1857 Era (1400 to 1857)  
**Assigned Branch:** `origin/arena/457a4487-mp`  
**Punctuation Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Master Goal Directive: Archival Sourcing for Pre-1857 Era

Conduct deep primary archival extraction across:
1. **British Imperial Statutes at Large:**
   - 13 Geo. III, c. 63 (Regulating Act 1773)
   - 21 Geo. III, c. 70 (Act of Settlement 1781)
   - 24 Geo. III, sess. 2, c. 25 (Pitt's India Act 1784)
   - 26 Geo. III, c. 16 (Act of 1786)
   - 33 Geo. III, c. 52 (Charter Act 1793)
   - Bengal Regulation I of 1793 (Permanent Settlement)
   - 53 Geo. III, c. 155 (Charter Act 1813)
   - 3 & 4 Will. IV, c. 85 (Charter Act 1833)
   - 16 & 17 Vict., c. 95 (Charter Act 1853)
2. **Constituent Assembly Debates (CAD):**
   - Trace debates referencing pre-1857 acts (Dr. B.R. Ambedkar, K.M. Munshi, Alladi Krishnaswami Iyer).
3. **Official Past 15-Year Exam Archives:**
   - Transcribe verified MPPSC and UPSC Mains examination questions tagged with year and marks.
   - Assign confidence ratings: Tier A (Statutory text) / Tier B (Documentary archives) / Tier C (Academic commentary).

---

## 2. Deliverables
- Author `subjects/polity/04-research/PRIMARY-STATUTE-LOCATOR-TABLE.md`.
- Maintain `subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md`.

---

## 3. Verification Sequence
```powershell
python tools/nodash.py subjects/polity/04-research/
```
