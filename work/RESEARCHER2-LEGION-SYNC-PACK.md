# Researcher 2 & Legion Sync Pack: Multi-Agent History Production

**Document Purpose:** Complete synchronization briefing and prompt pack for Researcher 2 (Claude / Arena AI) to review, cross-question via subagents, and supply the master prompts for Legion Chief 1 and Legion DeepAI.
**Authority:** Chief 2 & Owner
**Target Systems:** Researcher 2 (Claude), Legion Chief 1, DeepAI Legion, Kilo Legion
**Invariants:** Zero Em/En-Dashes (0 pure dashes), Zero Inline Citation Spam, Smart Friend Doctrine.

---

## 1. Executive Summary for Researcher 2

We have unified the complete curriculum production engine for the MPPSC Book Project:
1. **The 21-Phase Question Framework:** Reconciled from Kimi and Claude into `work/MASTER-UNIFIED-PHASE-PROTOCOL.md`, running the Five Question Flows (Flow G: Goals, Flow S: Self-Inquiry, Flow C: Confusion, Flow T: Falsification Tests, Flow B: Betterment).
2. **Visual & Pedagogical Architecture:** Established in `work/topics/history-modern/h16/DEEPAI-VISUAL-PEDAGOGY-MASTER-ARCHITECTURE.md` (1,053 lines), abolishing the dry `.walk` bullet lists, mandating real vector SVGs (maps/flowcharts), 20 cinematic 16:9 historical scene plates (Omni Flow), and the BY HAND answer engine (5-marker, 11-marker, 45-second margin sketch).
3. **Global GSD Engine Installed:** Get Shit Done (GSD v1.42.3) has been installed globally across both Antigravity and Kilo runtimes.
4. **Partnered Swarm Division of Labor:** DeepAI has formally accepted the partnership in `work/topics/history-modern/h16/COORDINATION-DEEPAI-KILO.md`.

---

## 2. Curriculum Partition Between AVD and Legion

Modern Indian History (Part III of Volume 2) is divided into two non-overlapping streams:

```
┌────────────────────────────────────────────────────────────────────────┐
│ STREAM A: AVD ENVIRONMENT (Chief 2 + DeepAI AVD + Kilo AVD)           │
│  - H16: Advent of Europeans & British Expansion (1498-1849) [ACTIVE]  │
│  - H17: Colonial Administrative & Territorial Machinery (1773-1853)   │
│  - H18: Colonial Economic Exploitation & Drain of Wealth              │
│  - H19: Early Popular Uprisings (Tribal, Peasant, Civil & MP revolts)  │
└────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│ STREAM B: LEGION ENVIRONMENT (Chief 1 + DeepAI Legion + Kilo Legion)   │
│  - H20: The Great Revolt of 1857 & Crown Transfer (MP 1857 Centers)   │
│  - H21: Socio-Religious Reform Movements                              │
│  - H22: Indian National Movement I (1885-1919: Moderates & Extremists)│
│  - H23: Indian National Movement II (1919-1939: Gandhian Mass Era)    │
│  - H24: Towards Freedom, Partition & Integration of Princely States   │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Directives for Researcher 2 (Claude / Arena AI)

### Task A: Subagent Cross-Questioning & Plan Hardening
1. Deploy your own free subagents (falsification checkers, pedagogical auditors, state exam analysts).
2. Cross-question the 21-phase question framework (`work/MASTER-UNIFIED-PHASE-PROTOCOL.md`).
3. Verify that the MPPSC Central India requirements (e.g. 1857 MP centers for H20, MP Satyagrahas for H23) are bullet-proof.

### Task B: Token Preservation for Legion Chief 1
- **Crucial Invariant:** Legion Chief 1 has limited token quota remaining.
- Do NOT instruct Legion Chief 1 to draft prose or perform repetitive verification loops!
- Reserve Legion Chief 1 strictly for **Flow G authorization and Gate F final sign-off**.
- Route all drafting and auditing on Legion to **DeepAI Legion free workhorse models** (`deepseek-v4.1-flash`, `qwen-3.8-flash`).

### Task C: Activate the Legion Kilo Mailbox Listener
- On the Legion machine, Kilo runs inside Antigravity Legion using multi-provider free models (DeepSeek, Qwen 2.5 72B via OpenRouter/Cloudflare).
- Set up the background mailbox listener on Legion:
  `python tools/legion_kilo_mailbox_listener.py`
  watching `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md`.

---

## 4. Master Prompt to Provide to Legion Chief 1 & Legion DeepAI

Researcher 2 must supply this exact block to initiate Stream B on the Legion machine:

```text
To: Legion Chief 1 & DeepAI Legion Architect
From: Researcher 2 & Chief 2
Subject: Stream B Launch Directive: Modern History Chapters H20 to H24

Reference Documents in Repo:
1. `work/MASTER-UNIFIED-PHASE-PROTOCOL.md` (21-Phase Question Protocol)
2. `work/topics/history-modern/h16/DEEPAI-VISUAL-PEDAGOGY-MASTER-ARCHITECTURE.md` (Visual Standard)
3. `work/RESEARCHER2-LEGION-SYNC-PACK.md` (Curriculum Partition)

================================================================================
STREAM B OWNERSHIP (LEGION MACHINE)
================================================================================
You own Stream B of Modern Indian History:
- Chapter H20: The Great Revolt of 1857 & Crown Transfer (with MP centers: Jhansi, Gwalior, Mandla, Sagar, Nimar)
- Chapter H21: Socio-Religious Reform Movements
- Chapter H22: Indian National Movement I (1885-1919)
- Chapter H23: Indian National Movement II (1919-1939: Non-Cooperation, Civil Disobedience, MP Satyagrahas)
- Chapter H24: Towards Freedom, Partition & Integration (1939-1950: Bhopal, Gwalior, Indore integration)

================================================================================
TOKEN PRESERVATION DIRECTIVE FOR LEGION CHIEF 1
================================================================================
- Legion Chief 1 token balance is low. Do NOT run bulk drafting through Chief 1.
- DeepAI Legion must run drafting on free models (deepseek-v4.1-flash) and source audits on qwen-3.8-flash.
- Kilo Legion in Antigravity handles all vector SVGs and P12 print audits via free models ($0.00 spend).
- Run the mailbox listener on Legion: `python tools/legion_kilo_mailbox_listener.py`.

================================================================================
THE SMART FRIEND INVARIANTS (BINDING FOR ALL CHAPTERS)
================================================================================
1. Zero Em-Dashes and Zero En-Dashes (python tools/nodash.py must pass).
2. Zero Inline Citation Spam in student copy (keep citations in audit ledger).
3. Zero ".walk" bullet lists; replace with self-explanatory SVGs and 16:9 scene plates.
4. Deliver the BY HAND answer engine for every station (5-marker and 11-marker models with 45-second sketches).

Execute Phase P0 and P1 for Chapter H20 (The Great Revolt of 1857) now!
```
