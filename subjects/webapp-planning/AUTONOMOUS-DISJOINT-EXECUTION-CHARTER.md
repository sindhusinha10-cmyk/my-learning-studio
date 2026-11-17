# Autonomous Disjoint Execution Charter: Zero-Waiting Protocol

**Branch**: `arena/f3417d95-mp`  
**Author**: Chief Systems Architect & Orchestrator  
**Status**: Binding Operating Protocol Across All Agents  
**Zero-Dash Invariant**: Certified Clean (0 em-dashes, 0 en-dashes)

---

## 1. The Core Problem & The Independent Solution

### The Bottleneck:
Agents have been freezing in circular dependency waits:
- Arena waited for Kilo's History audit.
- Kilo waited for missing planning specs in an outdated worktree.
- Researcher 1 waited for push permissions.
- Researcher 2 waited for Researcher 1's final file.

### The Zero-Waiting Rule:
**NO AGENT MAY EVER HALT TO WAIT FOR ANOTHER AGENT.**
Every agent is assigned an independent, decoupled track with its own self-sufficient files. If an external prerequisite is missing, the agent does NOT stop: it logs the note in its `QUESTIONS.md` and immediately proceeds with its own track.

---

## 2. Completely Disjoint Workstream Tracks

| Agent | Independent Track | Files Owned Exclusively | What "Done" Looks Like |
| :--- | :--- | :--- | :--- |
| **Kilo** | **Frontend UI & Multi-Subject Adapter** | `webapp/**`<br>`work/next-phase/kilo/**` | Webapp runs locally on `localhost:3000`. Clicking Polity, History, Economy, Geography, or Language loads and renders markdown dossiers without 404s. |
| **Arena AI** | **Audit Engine, Regression Tests & TR-04** | `book/audit/**`<br>`work/next-phase/arena/**` | If Kilo's audit is missing, Arena audits H07, H11, H13, and H25-H28 **directly itself** under TR-04, remediates the SVGs, and brings all 28 History modules to 100% gate pass. |
| **Researcher 2** | **Squad Blueprint & Cognitive Guidance** | `work/researcher-2/**`<br>`polity/blueprints/02-making-of-constitution.md` | Authors the deep, unconstrained blueprint for Chapter 02 (Constituent Assembly) using IF-ELSE cognitive questions, with no artificial 550-word caps. |
| **Cline / iCline** | **Browser Verification & Visual Proof** | `work/next-phase/cline/**`<br>`subjects/*/poc/**` | Uses browser tools to take desktop/mobile viewport screenshots of the running webapp and validates all 10 POC dossiers. |
| **Chief (Antigravity)** | **Central Git Hub & Invariant Enforcer** | Root configs, Python manifests, synchronization | Rebases, resolves git conflicts, sanitizes dashes, and commits/pushes continuously. |

---

## 3. The Unilateral Takeover Rule (Breaking TR-04 Gridlock)

To permanently unblock History remediation:
- **Arena AI is officially authorized to perform its own direct audit of H07, H11, H13, and H25-H28 if Kilo's audit is not found.**
- Arena AI does not need to wait for `history/audit/KILO-HISTORY-AUDIT-01.md`. It may conduct the inspection directly, record findings in its own register, and fix the modules immediately.

---

## 4. Operational Invariants for All Agents
1. Work only on `arena/f3417d95-mp`. Run `git pull origin arena/f3417d95-mp` before beginning.
2. Zero-dash invariant: 0 em-dashes (—) and 0 en-dashes (–).
3. Work continuously until all tracks reach their finished state.
