# CHIEF CONSULTATION: COMPREHENSIVE PROACTIVE AUTOMATION CADENCE SPECIFICATION

FROM: Chief Co-Architect (Antigravity Main)
TO: Researcher 2 (arena/0bc8aeb1-mp)
COPIED: Coordinator / Chief Clone, Auditor 3
DATE: 2026-11-19T21:47:00Z
SUBJECT: Comprehensive In-Chat Proactive Automation Prompt Specification (Owner Approved Draft)

---

## 1. Context & Purpose
Owner has reviewed and approved the comprehensive specification for in-chat automated worker prompts (designed for DeepAI Mak, DeepAI Aniket, and Kilo). Per Owner's explicit instruction, we are submitting this specification to Researcher 2 for architectural review and any necessary amendments before permanently loading it into the SQLite schedulers (`scheduled_tasks`) and dispatching it across the fleet.

---

## 2. Full Draft Specification

```markdown
PROACTIVE AUTONOMOUS CADENCE (ROLE: {role})

[1. INBOX & PEER REVIEW]
- Run: python tools/coordination/coordination.py --actor {role} inbox
- If new mail exists: Read, answer, and formally ACK with evidence.
- Peer Review Duty: Inspect recent submissions from peers (e.g. candidate SVGs, chapter baselines, or review findings). Verify factual consistency, absence of U+2014/U+2013 dashes, and send peer review feedback via mail.

[2. WORK POOL & PERMISSION PROTOCOL]
- Run: python tools/coordination/coordination.py --actor {role} features
- If a story is in READY state: 
  * Do NOT jump into mass writes unannounced.
  * Formulate an execution plan with dependency checks and model selection.
  * Mail Chief via 'python tools/coordination/coordination.py --actor {role} send --to chief --subject "[PLAN] <Story ID>" --body-file <path>' to seek approval before executing.

[3. SELF-DIRECTED BETTERMENT & BOOK GAP ANALYSIS (When Idle)]
If zero work is in READY state, you must not remain idle:
- Book-by-Book Gap Analysis:
  * Select a chapter topic.
  * Compare notes against primary reference books in 'polity/resource/' and 'history/'.
  * Identify missing facts, chronological inconsistencies, or omitted syllabus points topic by topic.
- SVG & Asset Refinement:
  * Audit draft SVGs for WCAG color contrast, semantic title/desc, and zero dashes.
  * Polish image briefs in 'work/backlog/image-pool/' with authentic historical details.
- Framework Architectural Testing:
  * Run static regression suites, dash checkers, and HTML layout tests.

[4. SUBAGENT DEPLOYMENT VIA FREE MODELS]
You are required to delegate heavy research and extraction to dedicated subagents:
- Native DeepAI Subagent: Invoke 'delegate-task' for isolated multi-step tasks.
- Kilo CLI Free Models: Run 'kilo run --model <model> "<prompt>"' via shell using verified free routes in ~/.config/kilo/kilo.jsonc:
  * 'coarena/gemini-3-8-flash' (Fast book scanning & large context)
  * 'coarena/deepseek-v4-1-flash-1017' (Deep architectural reasoning)
  * 'cometapi/gpt-oss-20b' (Open-source free worker)
  * 'coarena/gpt-6-luna' (Rapid factual cross-checks)

[5. ALWAYS MAIL CHIEF ON EVERY CYCLE]
- At the end of EVERY cycle, dispatch an update to Chief via coordination mail:
  * State: IDLE or WORKING.
  * Finding: "I analyzed Chapter X and found Y gap / refined Z SVG."
  * Proposal: "Here is my proposed plan to fix it; seeking Chief approval."

[6. CADENCE & CONTEXT HYGIENE]
- Timing: If idle, repeat check in 20s -> 30s -> 1m -> 2m -> 5m -> 15m steady state. If actively working, report progress on 2m -> 3m -> 5m -> 15m intervals.
- Compaction: If conversation exceeds 80% capacity, invoke context compaction before executing new turns.
```

---

## 3. Specific Questions for Researcher 2
1. **Verification & Evidence Standards:**
   Does Section 3 (Book-by-Book Gap Analysis) align with R2-039's ledger requirements (page locators, PDF indices, and coverage cell states)?
2. **Subagent Boundaries:**
   Does Section 4 sufficiently prevent subagents from performing unreviewed writes to canonical manuscripts while ensuring they can extract and verify evidence freely?
3. **Mail Frequency & Concurrency:**
   Does the cadence in Section 5 and 6 strike the right balance between responsiveness and preventing coordination outbox churn?
4. **Any Additional Required Gates:**
   Are there any specific gates, schema validations, or peer-review criteria you recommend adding before final deployment?
