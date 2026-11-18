# Chief Failover, Watchdog Trigger & Multi-AI Guidance Architecture

**Document Authority:** Antigravity (Chief / Master System Orchestrator)  
**Governing Directives:** `AGENTS.md`, `book/BOOK-ONLY-REALIGNMENT-01.md`, `work/CURRICULUM-RECONCILIATION-AND-DIVISION-OF-WORK.md`  
**Target Supervised Systems:** DeepAI AVD, DeepAI Legion, Kilo CTO, and Cline  
**Zero-Dash Invariant:** Certified clean (0 em-dashes, 0 en-dashes)  
**Cost Invariant:** 100% Zero-Token Waste (Event-driven reactive failover)  

---

## 1. Executive Mission & Feasibility Confirmation

### Can Chief (Antigravity) Guide DeepAI AVD, DeepAI Legion, Kilo, and Cline?
**YES. Absolutely.** 

Antigravity operates as the supreme central intelligence and authoritative repository compiler. Antigravity holds:
1. Complete read/write access across all workspace files, git history, and branch state.
2. Native local Python tooling, shell execution, subagent dispatching, and build verification.
3. Zero-token overhead when idle (runs strictly on reactive events).
4. Direct oversight over all four worker nodes:
   - **DeepAI AVD:** Stream A Narrative & Chapter Architect (H16 to H19).
   - **DeepAI Legion:** Stream B Narrative & Subaltern Architect (H20 to H24).
   - **Kilo CTO:** Technical Director, Standalone Vector Cartography & Print Scaffolding.
   - **Cline:** Autonomous Local IDE Worker & Direct Code Editor.

---

## 2. Zero-Token Reactive Trigger Mechanism (No Polling Loops)

To ensure Chief's token allowance is 100% protected, Chief **never sits in an idle LLM loop polling workers**. 

Instead, the system uses an **Event-Driven Dead-Letter & Incident Handshake**:

```
[Worker Enters Failure / Degradation / Block]
                  |
                  | (2 local retry attempts fail)
                  v
[Worker Appends Incident Record to Ledger]
  Path: work/topics/history-modern/incidents/FAILOVER-INCIDENT-LEDGER.md
                  |
                  +---> Git Commit Hook / User Wakeup / Event Notification
                                    |
                                    v
            [Chief (Antigravity) Wakes Up with Zero Wasted Tokens]
                                    |
            [1. Reads Exact Incident & Diagnostic Diff]
            [2. Computes Root Cause: Model, Syntax, Invariant, Quota]
            [3. Issues Binding Directive or Directly Patches Code]
            [4. Reroutes Worker to Alternate Free Route from Catalog]
            [5. Records Resolution & Marks Incident RESOLVED]
```

### The Standard Incident Schema
When any agent encounters an unrecoverable error, it appends this structured block to `work/topics/history-modern/incidents/FAILOVER-INCIDENT-LEDGER.md`:

```markdown
### Incident [INC-{YYYYMMDD}-{AGENT}-{TASKID}]
- **Timestamp:** YYYY-MM-DD HH:MM:SS UTC
- **Failing Node:** [DeepAI_AVD | DeepAI_Legion | Kilo_CTO | Cline]
- **Target Deliverable:** Chapter H{XX}, Station S{Y}, File: {path}
- **Failure Classification:** [API_QUOTA_EXHAUSTED | INVARIANT_VIOLATION | XML_SYNTAX_ERROR | NARRATIVE_PARALYSIS | BUILD_EXIT_NONZERO]
- **Observed Error Trace:**
  ```text
  {Exact error message, lint failure, or broken diff}
  ```
- **Local Retries Attempted:** 2 (both failed)
- **Status:** PENDING_CHIEF_INTERVENTION
```

---

## 3. Dedicated Guidance Protocols by Agent

### A. Guiding DeepAI AVD (Stream A Lead Author - H16 to H19)
- **Primary Failure Modes:** Context window exhaustion during station drafting; inadvertent em/en-dash insertion; academic citation bloat (`(PDF page 146)` in student prose); monolithic paragraphs exceeding 120 words.
- **Chief Intervention Protocol:**
  1. *Sanitization:* Chief runs automated Python regex to scrub parenthetical citations and move them to `H{N}-CLAIM-EVIDENCE-TABLE.md`.
  2. *Punctuation Normalization:* Chief executes `python tools/nodash.py --fix` to replace em/en-dashes with standard hyphens, colons, or parentheses.
  3. *Structural Restructuring:* If DeepAI produces an unstructured text wall, Chief applies the SpecKit 4-Phase Scaffolding (Trigger, Mechanism, Outcome, Exam Trap) and synthesizes the Causal Spine Table.
  4. *Context Reset:* Chief checkpoints completed stations, generates a clean prompt handoff, and restarts DeepAI AVD fresh on the next station.

---

### B. Guiding DeepAI Legion (Stream B Lead Author - H20 to H24)
- **Primary Failure Modes:** Free model rate-limiting (e.g. DeepSeek Flash 429 errors); confusion regarding Central India / MP regional history; circular waiting for external approvals; deviation from isolated staging.
- **Chief Intervention Protocol:**
  1. *Dynamic Route Failover:* If DeepAI Legion hits quota on DeepSeek Flash, Chief reroutes the task to an alternate 100% free model from the 18-Nov Catalog (e.g. `nvidia/nemotron-3.5-super-vl:free` with 1M context, or `tencent/hy4-preview-free` on OrcaRouter).
  2. *MP Fact Injection:* Chief extracts precise historical facts, dates, and leader names directly from canonical repository resources (e.g. Spectrum 2020 p. 146, MP Hindi Granth Academy) and injects them as an explicit fact-card into `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md`.
  3. *Staging Guard:* Chief ensures all Legion drafts remain bounded inside `work/topics/history-modern/legion/staging-h{XX}/` until verified, preventing race conditions with Stream A.

---

### C. Guiding Kilo CTO (Technical & Vector SVG Lead)
- **Primary Failure Modes:** Malformed XML in complex SVGs (unclosed paths, nested `<figcaption>` inside `<svg>`); WCAG contrast failure in monochrome print; missing semantic HTML text twin `<table>`.
- **Chief Intervention Protocol:**
  1. *XML Lint & Repair:* Chief runs local XML parsing (`xml.etree.ElementTree`). If an unclosed tag or invalid coordinate exists, Chief identifies the exact line number and applies an atomic regex repair.
  2. *Text Twin Generation:* If Kilo CTO delivers an SVG without the paired accessibility twin, Chief extracts the SVG labels, builds the corresponding `<div class="sr-only visual-twin">` HTML table, and embeds it immediately below the figure.
  3. *Print Isolation:* Chief ensures `@media print` rules apply `page-break-inside: avoid` to prevent diagrams from splitting across A4 page boundaries.

---

### D. Guiding Cline (Autonomous Local IDE Worker)
- **Primary Failure Modes:** Cline modifies files with broken TypeScript/HTML syntax; introduces build errors in Next.js; creates unauthorized file moves or branch switches.
- **Chief Intervention Protocol:**
  1. *Git Safety Net:* Because Chief maintains clean git commits at every phase, any catastrophic edit by Cline can be selectively reverted (`git checkout -- <file>`) without losing project progress.
  2. *Bounded Task Prompts (`CLINE-TASK-SPEC.md`):* When Cline requires guidance, Chief generates an exact, bounded micro-task specifying the target file, lines to replace, exact drop-in replacement, and validation command.
  3. *Build Gate Enforcement:* Chief verifies that every Cline contribution passes `npm run build` with exit code 0 before admitting it into the branch.

---

## 4. The Chief Watchdog Script (`tools/chief_watchdog.py`)

To automate the detection of incidents without consuming LLM tokens, a lightweight Python watchdog script is established:

```python
# tools/chief_watchdog.py
# Scans FAILOVER-INCIDENT-LEDGER.md for PENDING_CHIEF_INTERVENTION entries.
# Exits 0 if all incidents are resolved; exits 2 if an unresolved incident requires Chief attention.
```

- **Trigger Points:**
  1. **Pre-Commit Hook:** Runs automatically before any git commit.
  2. **After Subagent Task Execution:** Runs at the end of each wave.
  3. **On User Request:** Runs on demand.
- **Token Cost:** Exactly $0.00 (Zero LLM inference used for monitoring).

---

## 5. Failover Invariant Guarantees

1. **No Circular Waiting:** No worker ever waits indefinitely for another agent. If an unacknowledged handoff exceeds 10 minutes, the worker files an incident and continues ready independent work.
2. **Zero Hallucinated Approvals:** Neither Legion nor Kilo may simulate an approval from Chief. All approvals are bound to verifiable git commit hashes.
3. **Continuous Production:** A failure in Stream B never blocks Stream A. If Stream B is stalled, Chief intervenes to unblock Legion while Stream A continues authoring H17.
