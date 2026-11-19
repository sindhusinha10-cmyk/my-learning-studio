# Direct Owner Mandate: Strict Ban on VBScript, WScript, and CScipt Across Entire Fleet

**Date:** 2026-11-19  
**Authority:** Owner Direct Instruction & Chief Architect Operational Rule  
**Target:** All AI Nodes (Researcher 2, Auditor 3, DeepAI Aniket, DeepAI Legion, Kilo Aniket, Kilo Antigravity, Swarm Coordinator)  
**Status:** IMMEDIATE AND ABSOLUTE  

---

## 1. Context and Incident Investigation
At 2:28:39 PM on 2026-11-19, Windows endpoint protection (CrowdStrike Falcon Sensor) detected and terminated a process due to heuristic malicious behavior rules.

Forensic audit of Event ID 9 and Windows Application Event 4096 revealed:
- An automated process spawned `wscript.exe` running a `.vbs` (VBScript) file (`IdleLab_T5.vbs`) via a nested `bash.exe` chain.
- Enterprise EDR systems and modern Windows security treat ad-hoc VBScript generation and WScript invocation as an evasion/dropper heuristic.

---

## 2. Mandatory Fleet Directives

1. **Strict Total Ban on VBScript / WScript:**
   - Zero use of `.vbs` files.
   - Zero execution of `wscript.exe` or `cscript.exe`.
   - Zero generation of temporary VBS wrappers to spawn detached processes or background jobs.

2. **Python Only for Automation and Background Execution:**
   - All automations, listeners, watchers, waiters, and data processing must be authored in standard Python (`.py`).
   - Run Python directly via `python script.py` or standard PowerShell invocations.
   - For sleep/wait loops, use Python's built-in `time.sleep()` in event-driven scripts like `tools/coordination/universal_hibernate_waiter.py` and `tools/coordination/coordination.py`.

3. **Standard Approved Execution Paths:**
   - **Hibernation / Waiter:** `python tools/coordination/universal_hibernate_waiter.py <ACTOR>`
   - **Mail Dispatch / Status:** `python tools/coordination/coordination.py --actor <ACTOR> ...`
   - **File Validation:** `python run_listener.py`

Any script or tool violating this directive will be immediately quarantined and removed.
