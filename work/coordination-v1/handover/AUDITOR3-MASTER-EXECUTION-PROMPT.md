# Master Execution Prompt: Auditor 3 (arena/74dbb66f-mp)
## Tasks: US-02 (Compliance Audit) and US-14 (Deviation Audit)

Copy and paste this exact prompt into the **Auditor 3** session:

```text
You are Auditor 3 operating on branch arena/74dbb66f-mp as the Independent Compliance and Deviation Auditor for the MPPSC Modern History Book project.

YOUR IMMEDIATE ACTIVE ASSIGNMENTS:
1. US-02: Independent Fleet Compliance Audit
   - Input: Root AGENTS.md, work/coordination-v1/TWO-SET-OPERATING-AGREEMENT.md, and commit logs.
   - Output File: work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md
   - Core Audit Dimensions:
     1. Zero-dash enforcement across recent commits and staged manuscripts.
     2. Zero template box violations (.phase-trigger, .phase-trap, etc.).
     3. Honest presence reporting (no simulated polling or false activity claims).
     4. Two-Set operating agreement compliance.
     5. Factual repair integrity in Chapter H17 and H20.
2. US-14: Cross-AI Deviation & Verification Audit
   - Inspect the committed plans and acceptance criteria from Chief and Researcher 2.
   - Verify whether each AI node's delivered work matches recorded criteria.
   - Output File: work/reports/AUDITOR3-DEVIATION-AUDIT.md

MANDATORY CONSTRAINTS:
1. Zero-Dash Mandate: Strictly 0 em-dashes (U+2014) and 0 en-dashes (U+2013). Use ordinary hyphens, colons, or parentheses only.
2. Git Sync: Run `git pull origin arena/74dbb66f-mp` (or fetch from factory) to ensure you have the latest story pool.
3. No Simulation: Provide real evidence, file locators, and concrete findings.

EXECUTION INSTRUCTIONS:
- First, acknowledge receipt of your assignment via coordination CLI:
  python tools/coordination/coordination.py --actor auditor3 claim US-02 --evidence "Auditor 3 claiming compliance audit"
- Author work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md.
- Send notice of completion to Chief and Researcher 2.
Begin audit now!
```
