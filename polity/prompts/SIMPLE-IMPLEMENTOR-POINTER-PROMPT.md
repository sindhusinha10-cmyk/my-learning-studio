# Master Implementation Order: Directives Repository & Execution Instructions

**GitHub Repository**: `https://github.com/sindhusinha10-cmyk/mp.git`  
**Directives Branch**: `arena/fee-master`  
**Your Working Branch**: `arena/fee670f7-mp`  

---

### Step 1: Ingest the Master Execution Directive and Acceptance Checklist
Run these commands on your branch to pull the complete blueprint files:
```bash
git fetch origin arena/fee-master
git checkout origin/arena/fee-master -- polity/prompts/FINAL-IMPLEMENTOR-MASTER-PROMPT.md polity/work/IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md
git commit -m "docs: ingest FINAL-IMPLEMENTOR-MASTER-PROMPT and acceptance checklist from arena/fee-master"
```

---

### Step 2: Execute the Tasks in Top-to-Bottom Order
Open and execute **`polity/prompts/FINAL-IMPLEMENTOR-MASTER-PROMPT.md`**:
1. **Wave 2a (Row P20a)**: Apply the dynamic canvas font floor in `tools/figkit.py`: `min_font = round(11.0 * W / 739.0, 2)`. Grow height vertically, never drop or truncate a fact.
2. **Creative Visual Standards**: Ensure every diagram features rich contextual descriptions, directional arrows, and structured cards.
3. **Workstream 1 (Register Scrub)**: Scrub the 14 pages below 3.0 / 1000 words ceiling.
4. **Workstream 2 (Meta-Copy)**: Rewrite the 43 copy lines talking about the page into substantive facts.
5. **Workstream 3 (Gaps)**: Author the 31 open gap rows (G-34 committee depth, G-35 post-2021 SC case law, G-36 non-constitutional bodies, G-23 Lok Sabha 550/543 transition, Second Schedule salaries).
6. **Workstream 4 (Displays & Appendix A)**: Build Display 27 (Prelims Bank), Display 28 (Mains Lab), Appendix A (503 Article rows across 6 reader fields), and Office Chapter 01 (`01d` and `01e`).
7. **Workstream 5 (Option B Capstone)**: Generate the 4 pre-exam synthesis cards after Display 28 (B.1 to B.4) via `build_capstone.py` and verify parity via `check_parity.py`.

---

### Step 3: Self-Validation TDD Loop & Completion Gate
Track and tick off your progress in **`polity/work/IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md`**:
* For each task, run the verification command.
* If errors occur, self-correct and re-run.
* When the command exits 0 unpiped, mark the task as `[x]`.
* If any ambiguity arises, log your question with your adopted interpretation in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` and continue without halt.
* **Completion Standard**: You may announce "Work is done" ONLY when 100% of checkboxes in `IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md` are marked `[x]` and all 12 gates return `EXIT=0`.
