# Full Session Notes, Architecture, and Understanding
## Date: 2026-11-19 | Branch: arena/deepai-master-factory

---

## 1. What We Are Building

**Project:** MPPSC AVD - Multi-Agent Book Production Factory
**Goal:** Produce a complete, source-verified MPPSC/UPSC history curriculum as static HTML chapters with print-safe CSS.

**Fleet of agents:**
- Mak (DeepAI primary, deepai-avd) - Lead Author H17 + Governing Lead
- Aniket (DeepAI clone01, deepai-aniket / deepai-legion) - Orchestrator + Governing Lead
- Researcher 2 (R2) - Source research, chapter register, coordination design
- Chief (Antigravity) - Integration, orchestration, dispatch, coordination
- Kilo CLI - Free headless worker (no GUI, shell-only)

---

## 2. The Core Problem We Solved Today

### Original Problem
- Automation chats were consuming tokens by polling mail every 2 minutes in the ACTIVE AUTHORING chats.
- This caused "This chat won't fit" modal dialogs (290k+ token overflow).
- External GUI automation (SW_RESTORE, clipboard paste) caused focus stealing and accidental input.

### How We Solved It
1. **Reverse-engineered DeepAI's internal SQLite scheduler** (`statev2.sqlite`, table `scheduled_tasks`).
2. **Separated automation chats from authoring chats** - two distinct threads per instance.
3. **Configured headless scheduled_tasks** - DeepAI's Electron runtime fires prompts silently with no window restore.
4. **Adaptive cadence** - 2m->3m->5m->15m backoff when idle instead of constant 2-minute hammering.

---

## 3. DeepAI SQLite Automation Architecture (Critical Reference)

### Database Locations
| Instance | Profile | SQLite Path |
|---|---|---|
| Mak (primary) | `.deepai-code` | `C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite` |
| Aniket (clone01) | `.deepai-code-clone01` | `C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite` |

### scheduled_tasks Table Schema
```sql
task_id              TEXT PRIMARY KEY
title                TEXT NOT NULL
prompt               TEXT NOT NULL
enabled              INTEGER NOT NULL   -- 1=active, 0=paused
schedule_json        TEXT NOT NULL      -- {"type":"interval","everyMs":120000}
project_id           TEXT NOT NULL      -- workspace binding
thread_id            TEXT               -- target conversation thread
workspace_strategy_json TEXT NOT NULL   -- {"type":"root"}
model_selection_json TEXT NOT NULL      -- {"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash",...}
runtime_mode         TEXT NOT NULL      -- "full-access"
interaction_mode     TEXT NOT NULL      -- "default"
created_by           TEXT NOT NULL      -- "agent"
creation_source      TEXT NOT NULL      -- "mcp"
created_at           TEXT NOT NULL
updated_at           TEXT NOT NULL
next_run_at          TEXT               -- set to past to trigger immediately
last_run_at          TEXT
last_run_status      TEXT NOT NULL      -- "pending"/"success"/"error"
run_count            INTEGER NOT NULL   -- starts at 0
```

### Critical Thread Reservations (NEVER TOUCH)
| Instance | Thread ID | Role |
|---|---|---|
| Mak | `3391fcfd-035a-424a-a353-06df5b7efc3d` | Active authoring chat (Governing Lead prompt) |
| Mak | `64ad300b-c4af-4ca0-9e53-3d4ae9823ac4` | Dedicated automation sentinel |
| Aniket | `e5c82501-ffc3-4466-a50b-280b379cc7a4` | Active authoring chat (Governing Lead prompt) |
| Aniket | `e4e9be9d-b97f-4517-b77e-d46f55d61515` | Dedicated automation sentinel |

### Triggering Automation Immediately
```python
# Set next_run_at to past so scheduler fires on next tick
python tools/set_cadence.py --actor deepai-avd --now
python tools/set_cadence.py --actor deepai-aniket --now
```

---

## 4. Governing Lead Role (What Mak/Aniket Must Do)

**KEY RULE: They are LEADS, not raw workers. They NEVER analyze manuscripts directly.**

Their job is:
1. **LEAD** - set direction and priorities
2. **MONITOR** - watch subagent outputs
3. **REVIEW** - check quality gates (factual support, zero dashes)
4. **ASSIGN** - delegate to subagents via delegate-task MCP
5. **REASSIGN** - redirect if subagent output fails quality gate
6. **DISTRIBUTE** - report findings to Chief, forward artifacts

### Free Models for Subagents
```
deepai/deepseek-v4.1-flash     - best for research (DeepAI native)
deepai/deepseek-r1-lite        - reasoning tasks (DeepAI native)
coarena/gemini-3-8-flash       - large context, book scanning (Kilo CLI)
coarena/deepseek-v4-1-flash-1017 - architectural reasoning (Kilo CLI)
cometapi/gpt-oss-20b           - open source free worker (Kilo CLI)
coarena/gpt-6-luna             - rapid factual checks (Kilo CLI)
```

**ZERO PAID TOKENS** - Only admitted-free routes. Never pay for inference.

---

## 5. 5-Slot Idle R2 Work Request Protocol

### Why It Exists
When both Mak and Aniket have no active assignment, they need to request work from Researcher 2.
Instead of one governing lead asking repeatedly (polluting its context), we created dedicated idle chat
slots that do this independently.

### How It Works
Each idle slot:
1. Checks own inbox first (skip if assignment already in progress)
2. Mails Researcher 2: "I am idle slot N, please assign me a chapter baseline story"
3. Waits adaptively: 2min -> 3min -> 5min -> 15min
4. If R2 has not replied after 15min cycle (3+ unanswered checks):
   - Fetches `origin/arena/0bc8aeb1-mp` (R2 branch) to look for PROPOSED stories
   - Checks `work/coordination-v1/data/stories/` for unassigned stories
   - Writes analysis mail to Chief: "I found [X], I recommend [Y] because [reason]"
   - **WAITS for Chief approval before claiming any work**
5. When Chief or R2 assigns work: spawns specialist subagent, records run_id

### Slot Count
- Mak: 5 slots (Antigravity batch threads)
- Aniket: 3 slots (c1fee1e2, ff716fd1, 3aaa4a93)

### Adaptive Cadence Controller
```bash
python tools/set_cadence.py --actor deepai-avd --state idle      # advances ladder
python tools/set_cadence.py --actor deepai-avd --state working   # resets to 15min
python tools/set_cadence.py --actor deepai-avd --now             # trigger immediately
```

---

## 6. Mail Coordination System

### Mail System Path
```
work/coordination-v1/data/mail/<actor>/<msg_id>.json
```

### Registered Actors
`chief`, `researcher2`, `coordinator`, `auditor3`, `deepai-avd`, `deepai-aniket`,
`deepai-legion`, `kilo-aniket`, `kilo-antigravity`

### Key Commands
```bash
# Send mail
python tools/coordination/coordination.py --actor chief send \
  --to researcher2 --subject "Subject" --body-file path/to/body.txt

# Check inbox
python tools/coordination/coordination.py --actor chief inbox

# ACK a message
python tools/coordination/coordination.py --actor chief ack <msg_id> \
  --evidence "actual read and next action"

# Check work pool
python tools/coordination/coordination.py --actor chief features

# Claim a story
python tools/coordination/coordination.py --actor deepai-avd claim US-07 \
  --evidence "Starting per Chief directive"
```

### Chief Listener Daemon
```bash
python tools/coordination/chief_listener.py
# Runs in background, checks every 20s, exits when mail arrives
```

---

## 7. Researcher 2 Deliveries Summary

| Package | Commit | Key Content | Status |
|---|---|---|---|
| R2-034/035 | - | 33-chapter baseline package, all story cards | Merged |
| R2-037 | - | Remote mail visibility clarification | Adopted |
| R2-038 | `e9baf452` | Worker escalation addendum | Merged |
| R2-039 | - | 2,925-line handbook, 190 headings, 28 chapters | HOLD (stale hashes) |
| **R2-040** | `0fcccdba` | Corrected handbook 3360 lines, 105 tests, corrected paths | Merged (`e0888464`) |

### R2-040 Key Facts
- Handbook: 3,360 lines, 28 chapters, 252 actual headings
- H25-H28 renamed paths corrected; H17 canonical 33 headings
- 105 coordination tests pass, 24 new (15 frozen-input, 6 clock-wait, 3 route)
- Hash mismatches: 23 (not 28) + 4 missing paths + 1 matching H08
- **Code review finding:** `coordination.py` Exception:continue silently hides parse failures
- US-07: still PROPOSED/null assignee (no one claimed it yet)
- H17 staging critic: hash `0175b7dd`, 136,589 bytes, 27 source rows remaining

---

## 8. Coordination.py Bug - Ordered Fix

**Bug:** `tools/coordination/coordination.py` has `except Exception: continue` around JSON loading of mail and story files. This silently skips malformed files and returns false empty results.

**Risk:** Could hide active story ownership, blockers, or double-assignment.

**Required fix:**
- Log the malformed file path and raw content to stderr
- Increment a diagnostic counter
- Raise or block affected assignment if data is incomplete
- Never turn parse failure into "no mail" / "no stories"

**This fix has NOT been applied yet - assign to Kilo or Aniket subagent.**

---

## 9. Kilo CLI Reference

### Binary
```
C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe
```

### Free Routes (verified working)
```
coarena/gemini-3-8-flash       - 200 OK confirmed
coarena/deepseek-v4-1-flash-1017
cometapi/gpt-oss-20b
coarena/gpt-6-luna
```

### Config location
```
C:\Users\AkshatSinha\.config\kilo\kilo.jsonc
```

### Usage (from PowerShell/shell ONLY - not from DeepAI subprocess)
```powershell
& "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" `
  run -m "coarena/gemini-3-8-flash" "your prompt here"
```

**NOTE:** Kilo CLI is NOT available from inside a DeepAI delegate-task subprocess context.
Mak correctly reports CHILD_UNAVAILABLE for Kilo in that context.

---

## 10. Zero-Dash Invariant (CRITICAL - ZERO EXCEPTIONS)

**Rule:** ALL authored/modified text must contain ZERO:
- U+2014 em-dashes (`-`)
- U+2013 en-dashes (`-`)

Use instead: hyphens (`-`), colons (`:`), or parentheses `()`.

This applies to:
- All HTML chapter files
- All markdown files authored by agents
- All subagent outputs staged for review
- All coordination mail bodies

This is a hard gate. Any file failing this check is rejected.

---

## 11. Source Ledger Rule

Every subagent assignment must specify:
- **Source identity:** book title, edition, version/hash
- **Actual page locators:** real page numbers (not calculated from offset)
- **Relevant sections or document sections**
- **OCR limits:** flag if source is OCR-scanned
- **Source/claim map:** what claim is supported by what page

No unverified channel authority. No calculated page offsets from another edition.
Printed labels and PDF indices are different fields - never conflate them.

---

## 12. What We Did Today (Chronological)

1. Diagnosed modal overflow ("chat won't fit") - root cause: polling in authoring chats
2. Reverse-engineered `statev2.sqlite` scheduled_tasks schema
3. Created `tools/inspect_scheduled_tasks.py`, `tools/check_all_profiles_tasks.py`
4. Separated automation threads from authoring threads per instance
5. Created `tools/set_cadence.py` - adaptive 2m->3m->5m->15m controller
6. Wrote `Governing Lead` prompt - lead/monitor/assign/review/distribute mandate
7. Applied prompt to both Mak and Aniket via `tools/update_pinned_automations.py`
8. Fixed `KeyError: 'to'` concurrency bug in `tools/coordination/coordination.py`
9. Created `tools/Send-ChatMessage.ps1` with automation routing guards
10. Sent directives to R2 about proposed prompt amendments (R2-040 consultation)
11. Wrote `work/mailboxes/chief/DIRECTIVE-GOVERNING-LEAD-AND-SUBAGENT-MANDATE.md`
12. Wrote `work/mailboxes/chief/PROPOSAL-TO-R2-AUTOMATION-PROMPT-AMENDMENTS.md`
13. R2-040 arrived (22:05 UTC) with corrected package, 105 tests
14. ACKed R2-040 (`a9aa255c`), confirmed already merged
15. Created `tools/create_idle_chat_tasks.py` - 5-slot idle R2 work request system
16. Created `tools/get_idle_thread_ids.py`, `tools/inspect_idle_threads.py`
17. Applied idle slots: 5 for Mak, 3 for Aniket
18. Updated governing prompt with 5-slot coordination, event-driven Chief reporting
19. Triggered all slots NOW + mailed immediate dispatch directive to Mak and Aniket
20. Updated this master MD and pushed all to `origin/arena/deepai-master-factory`

---

## 13. Active Work Items Right Now (22:20 UTC)

| Item | Assigned To | State | Notes |
|---|---|---|---|
| US-07 baseline research | Mak (via subagent) | Dispatch ordered | PROPOSED, null assignee |
| R2-040 independent retest | Aniket (via subagent) | Dispatch ordered | 105 tests, verify pass count |
| H17 staging critic | Mak or Kilo (via subagent) | Dispatch ordered | hash `0175b7dd`, 27 rows |
| coordination.py diagnostic fix | Kilo or Aniket idle slot | Pending | Exception:continue bug |
| R2-SAFE-PROACTIVE-PROMPT.md deploy | Chief review | Pending | After merge verify |

---

## 14. Tools Quick Reference

| Tool | Path | Purpose |
|---|---|---|
| `create_idle_chat_tasks.py` | `tools/` | Create idle-R2 scheduled tasks |
| `set_cadence.py` | `tools/` | Adaptive cadence controller |
| `update_pinned_automations.py` | `tools/` | Update governing lead prompt in SQLite |
| `inspect_idle_threads.py` | `tools/` | List idle vs active vs forbidden threads |
| `get_idle_thread_ids.py` | `tools/` | Export full thread IDs to JSON |
| `list_all_deepai_chats.py` | `tools/` | Annotated chat inventory with automation status |
| `Send-ChatMessage.ps1` | `tools/` | Interactive dispatcher with routing guards |
| `chat_message.py` | `tools/` | Win32 desktop chat injection (HWNDs) |
| `coordination.py` | `tools/coordination/` | Mail system (send/inbox/ack/claim/features) |
| `chief_listener.py` | `tools/coordination/` | Background mail watcher for Chief |

---

## 15. Git Quick Reference

```bash
# Branch
git branch --show-current
# Should be: arena/deepai-master-factory

# Push coordination changes
git add work/coordination-v1/ mppsc\ important/ tools/
git commit -m "chore(coord): session update"
git push origin arena/deepai-master-factory

# Fetch R2 branch (for review/merge)
git fetch origin arena/0bc8aeb1-mp
git show --stat <commit>
git merge --no-ff <commit>  # merge only after review

# Check recent commits
git log --oneline -10
```

---

*Last updated: 2026-11-19 22:20 UTC by Chief (Antigravity)*
*All work on branch: `arena/deepai-master-factory`*
*Push target: `origin/arena/deepai-master-factory`*
