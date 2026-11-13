# Task Directive: AUDITOR 3 (History & Subaltern Movements Forensic Auditor)

**Role:** History Topic Inventory Auditor & Tribal/Subaltern Specialist  
**Assigned Mode:** `/plan-checker` and `/goal`  
**Current Milestone:** Polity & History Chapter 1: The Pre-1857 Era (1400 to 1857)  
**Assigned Branch:** `origin/arena/74dbb66f-mp`  
**Punctuation Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Master Mandate: Whole-Book Topic & Subtopic Inventory in History

Auditor 3 must independently audit the complete inventory of history and tribal topics to ensure zero subaltern omissions:

### 1. Check All History Books & Archival Compendiums:
- Spectrum Modern India: Complete Chapters on Peasant & Tribal Uprisings (Chapters 6 & 7)
- Bipin Chandra: Subaltern and popular resistances
- MPPSC State History: Tribal heroes and revolts of Madhya Pradesh (Tantia Bhil, Bhima Nayak, Shankar Shah, Raghunath Shah)
- Imperial Treaties: Treaty of Allahabad 1765, Treaty of Purandar 1776, Treaty of Salbai 1782, Treaty of Bassein 1802

### 2. Verify Inclusion of All Subtopics & Facts:
- Confirm that `master-pre-1857-topics-subtopics-inventory.md` fully catalogs:
  - Pre-1765 mercantile ingress and Mayor's Courts 1726
  - Agrarian impact of 1770 Famine and 1793 Permanent Settlement
  - Tribal Non-Regulation administrative evolution (Regulation VII of 1822 & Regulation XIII of 1833)
  - Doctrine of Lapse annexations (Satara, Jhansi, Nagpur, Sambalpur) and 1856 Awadh dethronement leading to 1857
- Confirm that each subtopic has an associated visual plan (Option A Table, Option B Primary SVG, Option C Alternative SVG) with accessible text twins and 45-second sketches.

---

## 2. Verification Sequence
```powershell
python tools/nodash.py .forge/tasks/AI-GOAL-AUDITOR3.md
```

