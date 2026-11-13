# Task Directive: AUDITOR 1 (History & Polity Forensic Inventory Auditor)

**Role:** Chief Forensic Auditor & History-Polity Cross-Book Gatekeeper  
**Assigned Mode:** `/plan-checker` and `/goal`  
**Current Milestone:** Polity & Modern History Chapter 1: The Pre-1857 Era (1400 to 1857)  
**Assigned Branch:** `origin/arena/edcf8c4f-mp`  
**Punctuation Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Master Mandate: Whole-Book Topic & Subtopic Inventory in History & Polity

Auditor 1 must enforce that every history and polity chapter is grounded in a complete, pre-audited inventory of all available literature before blueprinting:

### 1. Check All Reference Books We Have:
- Modern History: Spectrum (*A Brief History of Modern India* by Rajiv Ahir)
- National Movement: Bipin Chandra (*India's Struggle for Independence*)
- Constitutional History: M. Laxmikanth (8e), Dr. D.D. Basu (26e), Dr. J.N. Pandey
- Ancient & Medieval Foundations: RS Sharma (Ancient India), Satish Chandra (Medieval India)
- Examination Archives: Ghatna Chakra History 2026, MPPSC 15-Year Past Mains Papers

### 2. Check Whatever Was Previously Researched & Built:
- Previous book builds in `polity/book/` (`01a-trading-company.html`, `01b-company-rule.html`, etc.)
- Raw candidate extractions in `polity/facts/01-candidates.md`
- Previous historical scene cards and plates in `polity/figures/`

### 3. Verify & Enforce Master Inventory:
- Audit `subjects/polity/00-source-vault/master-pre-1857-topics-subtopics-inventory.md`:
  - 7 Core Modules (1400 to 1857)
  - 24 Atomic Subtopics
  - 127 Verified Fact IDs (`F-01-001` through `F-01-127`)
- Enforce the 5 gap-closed areas:
  1. Bengal Regulation I of 1793 (Permanent Settlement & Sunset Law)
  2. Charter Act 1793 (Presidency Override & Board Salaries Drain)
  3. Section 87 (1833) vs Open Merit System (1853 Macaulay Committee)
  4. Tribal Revolts (Chuar, Kol, Santhal) & Non-Regulation Tracts (precursor to Sched 5 & 6)
  5. Dalhousie Doctrine of Lapse & Awadh Annexation trigger for 1857
- Issue line-by-line verification scorecards.

---

## 2. Verification Sequence
```powershell
python tools/nodash.py subjects/polity/00-source-vault/master-pre-1857-topics-subtopics-inventory.md
python tools/nodash.py .forge/tasks/AI-GOAL-AUDITOR1.md
```
