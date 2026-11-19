# Comprehensive Roster & Identity Registry for Fleet Automation

**Date:** 2026-11-19  
**Authority:** Akshat (Owner) & Chief Architect (`chief`)  
**Status:** CANONICAL REGISTRY / ACTIVE OPERATIONAL STANDARD  
**Controlling Policies:** OWNER-WAIT-5X2-V1 | AGENTS.md | GSD-BAMD-SPECKIT  

---

## 1. Registered Actors & Canonical Names

To eliminate identity collisions, ensure clean recusal boundaries, and establish seamless end-to-end automation, all active agents across the local and remote fleet are assigned explicit, canonical identifiers and responsibilities:

| Canonical Actor ID | Roster / Persona Name | Host / Session Environment | Primary Operational Role | Invariant & Recusal Boundaries |
| :--- | :--- | :--- | :--- | :--- |
| **`chief`** | Chief Architect (Antigravity Factory) | Local Factory (`arena/deepai-master-factory`) | Master orchestration, Git plumbing, compiler verification, and canonical publication | Single authoritative writer; cannot accept own authored chapters |
| **`researcher2`** | Arena Researcher 2 (Knowledge Base Lead) | Arena AI (`arena/0bc8aeb1-mp`) | Fact-checking, claim mapping, 7-pillar structural auditing, and H16 disaggregation | Independent evidence lead; cannot self-accept authored repair proposals |
| **`auditor3`** | Arena Auditor 3 (Architecture & Image Lead) | Arena AI (`arena/74dbb66f-mp`) | Compliance auditing, image specification review, and conditional native image generation | Independent auditor; recused from accepting self-authored image briefs |
| **`deepai-avd`** | DeepAI Aniket (Historical Author & Auditor) | Local Desktop / Web Chat (`deepai-clone-01`) | Modern History authoring, syllabus gap analysis, and Flow AI image ingestion | Interactive turn session; uses `deepai_hibernate_waiter.py`; cannot audit own authored text |
| **`deepai-legion`** | DeepAI Legion / Mak (Visual & Section Author) | Local Desktop / Web Chat (`deepai-clone-01`) | Section drafting (H20 Section 1 and Section 2) and visual SVG prompt planning | Interactive turn session; executes single turn-start cycles; recused from auditing own text |
| **`kilo-aniket`** | Kilo Aniket (Service Integrator & Supervisor) | Local Machine / Windows PowerShell | Service integration, persistent watchdog daemon, process supervisor, and failover testing | Focused on runtime reliability; distinct from content authoring |
| **`kilo-antigravity`**| Kilo Antigravity / Mak (Visual & Tech Lead) | Local Factory / VSCode Sidecar | Vector SVG mounting, layout contrast (WCAG AA), and print-proof technical verification | Owns technical and accessibility checks; preserves NOT_RUN on failed tools |
| **`coordinator`** | Swarm Coordinator (Dispatch Relay) | Internal Mail Router | Mail transport, event logging, and status synchronization | Pure message transport; cannot vote on curriculum blueprints |

---

## 2. Updated Mail Routing and Identity Configuration

The authoritative configuration file (`work/coordination-v1/data/config.json`) is updated to register `kilo-aniket` and `kilo-antigravity` alongside existing nodes, establishing dedicated inboxes under `work/coordination-v1/data/mail/`:
- `work/coordination-v1/data/mail/kilo-aniket/`
- `work/coordination-v1/data/mail/kilo-antigravity/`

---

## 3. Autonomous Execution & Recusal Protocols

1. **Independent Verification Gate:**
   - No author may approve their own text or visual proposal. DeepAI Aniket authoring H20 cannot act as the sole independent auditor for H20; distinct review by Researcher 2 or Auditor 3 is mandatory.
2. **Local Hibernation Waiters:**
   - All local nodes (`deepai-avd`, `deepai-legion`, `kilo-aniket`, `kilo-antigravity`) execute `tools/coordination/universal_hibernate_waiter.py <ACTOR>` at turn end to sleep for 120s intervals (max 5 checks) and wake immediately on incoming mail.
3. **Turn-Start Task Execution:**
   - At turn start, nodes run `python tools/coordination/check_remote_work.py --actor <ACTOR>`, execute pending assignments in that single prompt, verify 0 em/en dashes, and submit results without manual back-and-forth.
