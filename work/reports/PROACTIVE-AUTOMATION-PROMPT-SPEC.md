# Comprehensive Proposal: Intelligent Multi-Agent Idle Work Seeking & Self-Improvement Automation

## Core Concept
Instead of emitting repetitive, token-wasting "mail check" cycles, each DeepAI node (Mak and Aniket) runs an intelligent, self-directed workflow in its dedicated Automation Thread.

---

### 1. The Dynamic Cadence (Backoff & Steady-State)

When a node has no active assigned story, it triggers on an intelligent backoff schedule:
- **First Idle Check:** +2 minutes (120s)
- **Second Check:** +3 minutes (180s)
- **Third Check:** +5 minutes (300s)
- **Steady-State Checks:** Every 15 minutes (900s) thereafter.

If active work is found or assigned, the idle loop pauses immediately while the worker executes the task.

---

### 2. The 5-Step Action Protocol (Executed at Every Cadence Turn)

When the automation prompt triggers in the worker's chat, the agent executes these 5 steps in order:

#### Step 1: Check Inbox & Acknowledge
- Run: `python tools/coordination/coordination.py --actor <ACTOR> inbox`
- If unread mail exists from Chief or Researcher 2:
  * Read and answer immediately.
  * Formally ACK in the coordination data store.

#### Step 2: Query Work Pool & Claim READY Work
- Run: `python tools/coordination/coordination.py --actor <ACTOR> features`
- Check for any story in `READY` status:
  * e.g. `US-07` (Modern History topic & subtopic extraction)
  * e.g. `IMG-H17-01` (Raja Shankar Shah image prompt generation)
  * e.g. `US-10` (Visual brief audit)
  * e.g. `US-12` (H17 assembly and final promotion)
- If a story is `READY`, transition to `IN_PROGRESS`, inform Chief via mail, and begin work.

#### Step 3: Self-Directed Proactive Value Addition (If No Story is Assigned)
If zero stories are in `READY`, do NOT stay idle or output filler. Instead, perform proactive betterment:
1. **Fact & Source Gap Analysis:**
   - Inspect primary book manuscripts (`webapp/history/book/src/`) and PDFs in `economy/resource/` or subject vaults.
   - Cross-check whether any verified facts, dates, or regional MP details (Bundelkhand, Baghelkhand, Mahakoshal, Malwa) are missing or weakly substantiated.
2. **Visual & SVG Betterment:**
   - Inspect existing SVGs in `webapp/history/book/src/` for zero-dash compliance, responsive rendering, high-contrast palette, and accessible `<desc>` text twins.
3. **Image Brief Improvement:**
   - Inspect candidate prompts in `work/backlog/image-pool/` (e.g. `IMG-H17-001.json`). Refine historical attire, composition, negative prompts, and architectural accuracy.
4. **Deploy Free Subagents:**
   - Deploy internal subagents (using verified free routes) to run targeted verification scripts (`tools/test_promote_chapter.py`, `work/tests/h17_static_suite.py`).

#### Step 4: Propose the Improvement Plan to Chief
- Mail Chief with the concrete discovery:
  > *"Chief: I inspected Chapter H17 / Modern History topic pool while idle. I identified [exact gap / improved SVG / refined image prompt]. Here is my proposed plan to implement it. Standing by for your approval or dispatch."*

#### Step 5: Context Health Check (Compaction)
- If context window exceeds 85-90% capacity, invoke the native Summarize / Compact Context feature to ensure clean operational state for future execution.

---

### 3. The Ready-to-Install Prompt Template

```text
PROACTIVE AUTOMATION CADENCE (ROLE: {ACTOR})

1. INBOX: Run 'python tools/coordination/coordination.py --actor {ACTOR} inbox'. If new messages exist, answer them and ACK.
2. WORK POOL: Run 'python tools/coordination/coordination.py --actor {ACTOR} features'. If any story or image prompt is in READY status, claim it, notify Chief via mail, and execute.
3. SELF-DIRECTED BETTERMENT: If no READY work is found, do not remain idle:
   - Perform fact gap analysis across our primary sources and book chapters.
   - Audit and refine SVGs for accessibility, contrast, and zero-dash standard.
   - Refine image prompts in work/backlog/image-pool/ with authentic historical constraints.
   - Deploy free subagents to run validation suites.
   - Send Chief a concrete plan: "I found this improvement in <chapter/topic>, here is my implementation proposal."
4. CONTEXT HEALTH: If context window is getting full, compact the chat.
Keep work lightweight, evidence-based, and report meaningful progress to Chief.
```
