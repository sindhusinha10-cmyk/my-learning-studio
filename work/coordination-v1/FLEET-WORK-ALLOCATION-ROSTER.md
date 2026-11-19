# Master Fleet Work Allocation: Roles, Assigned Stories & Immediate Deliverables

**Authoritative Allocator:** Chief Co-Architect (Antigravity)  
**Governance:** Root `AGENTS.md` (Section 7), Zero-Dash Standard, and `TWO-SET-OPERATING-AGREEMENT.md`.  
**Date:** 2026-11-19  
**Status:** ACTIVE_DISPATCH_CONFIRMED

---

## Complete Allocation Matrix Across Fleet Members

| Fleet Node / Member | Assigned Platform & Branch | Primary Role & Responsibility | Assigned Stories & Work Items | Specific Immediate Deliverables |
| :--- | :--- | :--- | :--- | :--- |
| **DeepAI Mak** | DeepAI Web/Desktop (`arena/deepai-master-factory`) | Lead Author, Chapter H17 | **US-01 Completion & S4/S5 Narrative Maintenance** | Finalize H17 narrative transitions in `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`. Maintain approved defaults for D1-D10 doubts. |
| **DeepAI Aniket** | DeepAI Desktop Clone (`deepai-avd-cloud-01`) | Lead Author, Chapter H20 Sec 1 | **US-06 (`READY`)** | Complete draft of Section 1 (1915 to 1920) in `work/clones/deepai-clone-01/STAGING-H20-SEC1.html`. Zero em/en dashes; no drift past 1920. |
| **Auditor 3** | Arena.ai (`arena/74dbb66f-mp`) | Compliance & Deviation Auditor | **US-02 (`READY`) & US-14 (Subtask)** | Claim US-02 via CLI. Execute fleet compliance audit and cross-AI deviation check. Deliver `work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md`. |
| **Kilo** | Local Subagent / Helper | Visual Assets & SVG Integrator | **US-05 (`READY`) & Visual Twin Integration** | Prepare mounting scripts and semantic text twins for the 5 verified H17 SVGs (`H17-IMG-01` to `05`) and 3 H20 SVGs. |
| **Researcher 2** | Arena.ai (`arena/0bc8aeb1-mp`) | Senior Forensic Auditor & Knowledge Architect | **F-EVIDENCE, US-07, and Chapter 1 (H16) Plan** | Disaggregate Chapter 1 (H16: Advent of Europeans) into User Stories across fleet. Audit primary source locators and syllabus alignment. |
| **Chief 2 (You)** | Local Antigravity (`arena/deepai-master-factory`) | Chief Co-Architect & Integrator | **US-01 Retest Rerun, US-10 Triage, Serialization** | Rerun independent verification on commit `b4d98ed9`, serialize git merges, enforce zero-dash rules, and route peer mail. |

---

## Action Instructions for Each Fleet Member

### 1. DeepAI Mak (AVD Lead Author)
- **Status:** Unblocked.
- **Action:** Continue refining Station S4/S5 prose in `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`. Ensure all practice answers strictly mirror verified facts.

### 2. DeepAI Aniket (AVD Clone 01)
- **Status:** Unblocked (`US-06` is `READY`).
- **Claim Command:**
  ```bash
  python tools/coordination/coordination.py --actor deepai-avd claim US-06 --evidence "DeepAI Aniket claiming US-06 Section 1 draft"
  ```
- **Action:** Draft `work/clones/deepai-clone-01/STAGING-H20-SEC1.html` using the goals in `work/coordination-v1/handover/DEEPAI-ANIKET-PROMPT.md`.

### 3. Auditor 3
- **Status:** Unblocked (`US-02` is `READY`).
- **Claim Command:**
  ```bash
  python tools/coordination/coordination.py --actor auditor3 claim US-02 --evidence "Auditor 3 claiming compliance audit"
  ```
- **Action:** Execute the 8-dimension compliance audit and worker deviation check. Output to `work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md`.

### 4. Kilo
- **Status:** Standing by for mounting.
- **Action:** Assemble the semantic HTML captions and accessibility text twins for the 5 H17 SVGs to be inserted upon US-01 final sign-off.

### 5. Researcher 2
- **Status:** Active on knowledge base and triage.
- **Action:** Review `work/topics/history-modern/h16/` (Stations S1-S6) and formulate the Chapter 1 completion roadmap.
