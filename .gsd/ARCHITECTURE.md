---
updated: 2026-11-14T00:43:00+05:30
---

# ARCHITECTURE.md: StudyForge System Architecture

## 1. System Overview
The StudyForge architecture combines autonomous multi-agent orchestration with deterministic Git-based state persistence to produce authoritative state examination textbooks.

```
┌─────────────────────────────────────────────────────────────┐
│                 5-GATE STATE MACHINE PIPELINE               │
├─────────────────────────────────────────────────────────────┤
│ Gate 1: Source Map & Relational Blueprint (Implementor1)     │
│ Gate 2: Co-Elevation & Visual Selection (Auditor2 + Chief)   │
│ Gate 3: Empirical Archival & Mains Research (Researcher)    │
│ Gate 4: Production HTML & Inline SVG Compilation (Builders)  │
│ Gate 5: Tri-Party Forensic Sign-Off (Auditor + Chief + Res)  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Agent Topology & Worktree Separation

| Agent Persona | Environment | Assigned Role | Branch |
|---|---|---|---|
| **Antigravity (Chief)** | Local System | Orchestrator, merger, Git sync hub | `arena/fee670f7-mp` |
| **Implementor 1** | Arena AI Cloud | Sovereign Polity author & key-mapper | `arena/fee670f7-mp` |
| **Auditor 1** | Arena AI Cloud | Constitutional law & legal review | `arena/edcf8c4f-mp` |
| **Auditor 2** | Arena AI Cloud | Pedagogy, cognitive flow & visual audit | `arena/861081c9-mp` |
| **Auditor 3** | Arena AI Cloud | Macro-structure & cross-domain checks | `arena/74dbb66f-mp` |
| **Researcher** | Arena AI / Claude| Mains archive excavation & primary sources | `arena/457a4487-mp` |
| **Kilo / Cline / iCline** | Local VS Code | Production HTML station compilation | Worktrees / Local |

---

## 3. Builder Isolation Pattern
To eliminate Git merge conflicts during concurrent turns:
1. Each builder writes only to its designated fragment in `subjects/{subject}/02-production/_temp/`:
   - Builder 1: `01b-station-1-2.html`
   - Builder 2: `01b-station-3-4.html`
   - Builder 3: `01b-station-5-6.html`
2. Chief Integrator (Antigravity) concatenates the validated fragments into the master production HTML wrapper (`01b-company-rule.html`).
3. Automated verification script (`tools/nodash.py`) validates the merged chapter.
4. Temporary fragments in `_temp/` are archived or purged.

---

## 4. Subagent Delegation Protocol
When orchestrating subagents (`gsd-planner`, `gsd-executor`, `gsd-verifier`, `gsd-researcher`):
- Pass file paths, never pasted file contents.
- Keep each plan to 2 or 3 atomic tasks.
- Keep execution context under 50% to prevent quality degradation.
- Demand structured return blocks.

