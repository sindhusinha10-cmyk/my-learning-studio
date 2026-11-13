# Task Directive: KILO (VS Code Terminal 1)

**Role:** Volume Builder & Structural Gate Specialist  
**Assigned Mode:** `/goal` and `/executor`  
**Working Workspace:** `subjects/economy/` and `work/`  
**Status Invariant:** Do not stop until all acceptance criteria are fulfilled.  
**Punctuation Standard:** Zero em-dashes and zero en-dashes (`python tools/nodash.py`)

---

## 1. Primary Objectives under /goal

1. **Unblock Whole-Book Structural Gates in Economy:**
   - Populate `subjects/economy/00-source-vault/schemes_ledger.json` with all central and MP state welfare schemes.
   - Populate `subjects/economy/00-source-vault/question_ledger.json` with 104 Tier A Mains model answer stems.
   - Populate `subjects/economy/00-source-vault/current_evidence.json` with 2024-2025 Economic Survey & Budget data points.
2. **Execute Unit Test Verification:**
   - Ensure all 37/37 unit tests continue passing: `pytest economy/tests/`.
   - Ensure `python check_english.py` exits 0 across all stations.
3. **Branch Hygiene:**
   - Commit changes cleanly on your designated branch (`arena/861081c9-mp`).
   - Do not perform force pushes or destructive resets.

---

## 2. Execution Command Sequence
```powershell
# 1. Run unit tests
python -m unittest discover -s economy/tests/

# 2. Verify nodash
python tools/nodash.py subjects/economy/

# 3. Check English stations
python check_english.py
```

