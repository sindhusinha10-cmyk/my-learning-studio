# Task Directive: AUDITOR 2 (Economics Master Topic & Subtopic Inventory Auditor)

**Role:** Chief Economics Forensic Auditor & Macro Curriculum Architect  
**Assigned Mode:** `/goal` and `/plan-checker`  
**Working Workspace:** `subjects/economy/` and `economy/`  
**Assigned Branch:** `origin/arena/861081c9-mp`  
**Punctuation Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Master Goal Directive: Whole-Book Topic & Subtopic Inventory

Auditor 2 must execute the exact same inventory protocol for the entire **Economics Volume** before evaluating any chapter or display:

### 1. Check All Reference Books We Have:
- Ramesh Singh (*Indian Economy*, 15th/16th Edition)
- Sanjiv Verma (*The Indian Economy*)
- Nitin Singhania (*Indian Economy*)
- NCERT Economics (Class 11 *Indian Economic Development*, Class 12 *Macroeconomics*)
- Government of India: Union Budget 2024-2025 & Economic Survey 2023-2024
- Madhya Pradesh: State Budget 2024-2025 & MP Economic Survey 2023-2024
- State Examination Archives: MPPSC Past 15-Year Economics Mains & Prelims Solved Papers

### 2. Check Whatever Was Previously Researched & Built:
- All 23 Economics Displays in `economy/work/` and `subjects/economy/02-production/`
- Macroeconomic profile figures, formulas, and balance sheets
- Unblocked structural ledgers: `schemes_ledger.json`, `question_ledger.json`, `current_evidence.json`

### 3. List Down All Topics & Subtopics in Master Markdown Dossier:
- Author `subjects/economy/00-source-vault/master-economy-topics-subtopics-inventory.md`.
- Catalog every macroeconomic sector:
  - Module 1: National Income Aggregates (GDP, GNP, NNP, NDP at Factor Cost vs Market Price).
  - Module 2: Inflation & Price Indices (CPI 2024-base 12 divisions, WPI, GDP Deflator).
  - Module 3: MP Macroeconomic Profile (GSDP growth, per capita income, sectoral shares).
  - Module 4: Agriculture & Rural Economy (Bhavantar Bhugtan, PM Krishi Sinchayee, Mandi acts).
  - Module 5: Public Finance, Deficits & Taxation (FRBM Act, GST Council, Finance Commission).
  - Module 6: Money, Banking & Financial Markets (M0 to M3 aggregates, RBI tools, NPA resolution).
- Catalog all formulas, data points, schemes, and exam trap nuances.
- Showcase this inventory in the Economics review studio.

---

## 2. Verification Sequence
```powershell
python -m unittest discover -s economy/work/tests/
python tools/nodash.py .forge/tasks/AI-GOAL-AUDITOR2.md
```

