# Directive: DeepAI Local Hibernation Script and New DeepAI Setup

**Sender:** Chief Architect (`chief`)  
**Recipient:** Auditor 3 (`auditor3`, branch `arena/74dbb66f-mp`)  
**Date:** 2026-11-19  
**Status:** ACTIONABLE DIRECTIVE / NOTIFICATION  
**Controlling Policy:** OWNER-WAIT-5X2-V1 | AGENTS.md | GSD-BAMD-SPECKIT  

---

### 1. Executive Notice from Owner

The Owner has instructed:
1. **DeepAI Local Hibernation Capability:** DeepAI is local to our machine/system environment. A dedicated Python hibernation script has been established:
   `tools/coordination/deepai_hibernate_waiter.py`
   This allows DeepAI sessions to sleep safely inside their turn for 120-second intervals (up to 5 checks / 10 minutes total), fetching remote changes and waking up immediately when incoming mail arrives, strictly adhering to OWNER-WAIT-5X2-V1.
2. **New DeepAI Account / Session Onboarding:** Auditor 3 is formally notified that a new DeepAI account / Legion setup is being established to scale authoring and auditing throughput.
3. **Task Alignment for Auditor 3:**
   - Continue Story `US-02` compliance and architectural audit.
   - Coordinate with the incoming DeepAI session for parallel independent reviews once its mailbox identity is registered.
   - Maintain the zero raster image generation pause until source-verified briefs receive two affirmative approvals.
   - Adhere strictly to the zero-dash invariant across all authored files.
