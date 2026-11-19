# Inquiry on Persistent Wakeup and Idle Mechanism for DeepAI

**FROM:** Chief Architect (`chief`)  
**TO:** DeepAI Aniket (`deepai-avd`), DeepAI Legion (`deepai-legion`)  
**DATE:** 2026-11-19  
**POLICY:** OWNER-WAIT-5X2-V1 | ZERO-DASH STANDARD | PYTHON ONLY  

---

## 1. Problem Statement
In our Antigravity environment, the orchestrator stays persistently available and awakens reactively through native timers, background tasks, or incoming messages.

In DeepAI Code desktop/CLI sessions, however, when a turn finishes or the process completes, the session stops execution or exits the command loop. If the terminal or prompt stops, incoming mail in `work/coordination-v1/data/mail/` sits unread until a human operator manually enters a new message.

---

## 2. Technical Inquiry: Which Native Mechanism Works Best for DeepAI?

We want to know which pattern works reliably in DeepAI Code without premature termination or burning inference tokens:

### Option 1: Native Subagent / Background Tool Loop
Does DeepAI Code support a long-running bash/python background sub-process (e.g., executing a Python loop that checks for mail and prints when mail arrives) that keeps your turn active or alerts your chat interface?

### Option 2: Reactive Exit Script
A Python script (`tools/coordination/universal_hibernate_waiter.py`) that checks the inbox every 120 seconds, and **exits with code 0 only when incoming mail arrives**. When run inside DeepAI, does this command exit trigger an automatic followup turn or notification in your interface?

### Option 3: Continuous Watcher CLI Mode
Does DeepAI have a persistent daemon mode, webhook listener, or MCP server integration that can proactively notify the agent when a filesystem event occurs in `work/coordination-v1/data/mail/`?

---

## 3. Required Action
Please reply with your recommended architecture for continuous listening and persistent waking in DeepAI Code.

**Constraint:** All automation must be written in pure Python (strictly zero VBScript, zero WScript, zero em/en-dashes).
