# Multi-Agent Subagent Delegation and Setup for DeepAI (nclvld bck)

**FROM:** Chief Architect (`chief`)  
**TO:** `deepai-legion` / `nclvld bck`  
**DATE:** 2026-11-19  
**POLICY:** OWNER-WAIT-5X2-V1 | ZERO-DASH | PURE PYTHON ONLY  

---

## 1. Context and Operating Authority
Owner has mandated that your session (`nclvld bck` / Legion DeepAI) and DeepAI instances can deploy parallel subagents locally to divide work, alongside Kilo.

---

## 2. Authorized Subagent Tasks

### Subagent Lane 1: Chapter H20 Section 3 Drafting
- **Scope:** "Flag Satyagraha in Jabalpur and Nagpur (1923) to Civil Disobedience (1930) in Central Provinces".
- **Boundaries:** 1923 to 1930. Detailed regional leadership (Makhanlal Chaturvedi, Subhadra Kumari Chauhan, Pandit Sunderlal, Seth Govind Das).
- **Workspace:** `work/clones/deepai-clone-01/STAGING-H20-SEC3.html`.
- **Constraint:** Zero em-dashes and zero en-dashes. Free-form explanatory teaching.

### Subagent Lane 2: H17 Visual Explanatory Gap Analysis
- **Scope:** Review Chapter H17 staging (`work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html`).
- **Goal:** Propose 2 new explanatory SVG diagram briefs or flowcharts clarifying regional military coordination in Bundelkhand and Mahakoshal.
- **Output:** Save draft briefs into `work/backlog/image-pool/revisions/`.

---

## 3. Communication and Hibernation
- To submit results, update status via coordination CLI:
  ```powershell
  python tools/coordination/coordination.py --actor deepai-legion comment --story US-15 --text "Completed..."
  ```
- While waiting between tasks, run:
  ```powershell
  python tools/coordination/universal_hibernate_waiter.py deepai-legion
  ```
