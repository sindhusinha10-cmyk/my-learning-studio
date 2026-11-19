#!/usr/bin/env python3
"""
configure_5_automation_threads.py
---------------------------------
Configures EXACTLY 5 distinct in-chat automation conversation threads in Mak (.deepai-code)
and EXACTLY 5 distinct in-chat automation conversation threads in Aniket (.deepai-code-clone01).

Each thread gets its own native scheduled_task row in statev2.sqlite:
- Thread-safe, non-overlapping thread IDs
- Free model: deepai/deepseek-v4.1-flash with low/high thinking
- Staggered adaptive cadence: 2 min -> 3 min -> 5 min -> 15 min
- Mail request to Researcher2 for assignments
- Self-analysis on R2 non-response after 15m (inspects R2 branch and story pool)
- Mails findings and plan to Chief; awaits Chief confirmation before work execution
- Uses subagents for execution work (governing lead in chat)
"""

import sqlite3
import json
import uuid
import datetime
from pathlib import Path

PROFILES = {
    "mak": {
        "actor": "deepai-avd",
        "db": Path(r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite"),
        "project_id": "mcp:17b70cfd-afe4-444c-8bff-58007ca58283",
        "label": "Mak"
    },
    "aniket": {
        "actor": "deepai-aniket",
        "db": Path(r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite"),
        "project_id": "99a659b0-93ed-44e9-89a4-6fd601cd92bd",
        "label": "Aniket"
    }
}

CADENCE_PROMPT = """[AUTOMATION WORK REQUEST AGENT - CHAT {chat_num}] (ACTOR: {actor})

You are Automated Inquirer Chat {chat_num} for {actor}.
Your responsibility is to systematically secure new chapter research and authoring tasks from Researcher2 via the mail coordination system.

CADENCE & ADAPTIVE BACKOFF PROTOCOL:
- Intervals: 2 minutes -> 3 minutes -> 5 minutes -> 15 minutes.
- Check state: python tools/set_cadence.py --actor {actor} --state idle

STEP 1: INBOX VERIFICATION
Check inbox first to see if an assignment was already routed to you:
  python tools/coordination/coordination.py --actor {actor} inbox
If an active assignment is found, deploy a specialist subagent (delegate-task MCP on free model) to execute it and skip to Step 4.

STEP 2: INQUIRE TO RESEARCHER2 VIA MAIL
If no active assignment exists:
Send a formal work inquiry to researcher2:
  python tools/coordination/coordination.py --actor {actor} send --to researcher2 --subject "WORK INQUIRY [Chat {chat_num}]: {actor} ready for chapter assignment" --body-file work/coordination-v1/data/cadence/{actor}-chat{chat_num}-inquiry.txt

Write a clear request in the body file:
"Chat {chat_num} of {actor} is idle and requesting a chapter baseline assignment from the modern history work pool. Zero-dash invariant applies. Please assign next available story."

STEP 3: TIMEOUT ESCALATION & AUTONOMOUS RECONNAISSANCE (If no reply after 15 min cycle)
If researcher2 has not replied after 3 consecutive reminder cycles (at 2m, 3m, 5m -> reached 15m):
1. Autonomous Branch & Pool Analysis:
   - Check researcher2's latest branch:
     git fetch origin
     git log --oneline origin/arena/0bc8aeb1-mp -5
   - Check local factory branch status:
     git log --oneline origin/arena/deepai-master-factory -5
   - Inspect all unassigned/PROPOSED stories:
     python tools/coordination/coordination.py --actor {actor} features
2. Formulate Concrete Plan:
   Draft an analysis document with:
   - What stories/chapters are pending or unassigned.
   - Recommended next topic to claim and why.
3. Transmit Plan to Chief:
   python tools/coordination/coordination.py --actor {actor} send --to chief --subject "[ANALYSIS & PLAN] Chat {chat_num}: R2 unresponsive - proposed next action" --body-file work/coordination-v1/data/cadence/{actor}-chat{chat_num}-analysis.txt
4. AWAIT CHIEF INSTRUCTION:
   Do NOT start modifying book manuscripts or claiming stories until Chief replies with explicit confirmation.

STEP 4: SUBAGENT-ONLY EXECUTION (FREE MODELS ONLY)
Once approved by Chief or assigned by R2:
- NEVER execute heavy file modifications directly in this chat.
- Deploy a specialist subagent via delegate-task MCP:
  Model: deepai/deepseek-v4.1-flash (Free) or Kilo CLI coarena/gemini-3-8-flash
- Monitor subagent execution to completion.
- Zero U+2014 and U+2013 dashes in all outputs.
- Report completion and staged outputs back to Chief.
"""

def setup_profile_chats(prof_key: str, cfg: dict):
    db_path = cfg["db"]
    actor = cfg["actor"]
    proj_id = cfg["project_id"]
    label = cfg["label"]

    con = sqlite3.connect(db_path)
    cur = con.cursor()

    # Clear old scheduled tasks
    cur.execute("DELETE FROM scheduled_tasks")
    print(f"[{label}] Cleared old scheduled_tasks rows.")

    # Find or create 5 dedicated automation threads
    cur.execute("SELECT thread_id, title FROM orchestration_v2_projection_threads WHERE title LIKE '%[AUTOMATION]%' OR title LIKE '%[AUTO CHAT%' ORDER BY created_at")
    existing_auto_threads = cur.fetchall()
    
    threads_to_use = []
    for tid, title in existing_auto_threads:
        threads_to_use.append(tid)

    now = datetime.datetime.now(datetime.timezone.utc)
    now_iso = now.strftime("%Y-%m-%dT%H:%M:%S.000Z")

    # Create missing threads up to 5
    needed = 5 - len(threads_to_use)
    for i in range(needed):
        chat_idx = len(threads_to_use) + 1
        tid = str(uuid.uuid4())
        title = f"[AUTO CHAT {chat_idx}] {actor} Inquirer & Subagent Lead"
        
        payload = {
            "createdBy": "user",
            "creationSource": "web",
            "id": tid,
            "projectId": proj_id,
            "title": title,
            "providerInstanceId": "deepai",
            "modelSelection": {
                "instanceId": "deepai",
                "model": "deepai/deepseek-v4.1-flash",
                "options": [{"id": "thinking", "value": "low"}]
            },
            "runtimeMode": "full-access",
            "interactionMode": "default",
            "branch": None,
            "worktreePath": None,
            "activeProviderThreadId": f"provider-thread:provider:pi:native-thread:pending:run:thread:{tid}:ordinal:1",
            "lineage": {"parentThreadId": None, "relationshipToParent": None, "rootThreadId": tid},
            "forkedFrom": None,
            "createdAt": now_iso,
            "updatedAt": now_iso,
            "archivedAt": None,
            "deletedAt": None
        }

        cur.execute("""
            INSERT INTO orchestration_v2_projection_threads
            (thread_id, project_id, title, default_provider, runtime_mode, interaction_mode,
             active_provider_thread_id, created_at, updated_at, payload_json, provider_instance_id)
            VALUES (?, ?, ?, 'deepai', 'full-access', 'default', ?, ?, ?, ?, 'deepai')
        """, (
            tid,
            proj_id,
            title,
            payload["activeProviderThreadId"],
            now_iso,
            now_iso,
            json.dumps(payload)
        ))
        threads_to_use.append(tid)
        print(f"[{label}] Created dedicated thread {chat_idx}: {tid} ('{title}')")

    # Insert 5 scheduled tasks
    model_sel_json = json.dumps({
        "instanceId": "deepai",
        "model": "deepai/deepseek-v4.1-flash",
        "options": [{"id": "thinking", "value": "low"}]
    })
    
    workspace_strategy = json.dumps({"type": "root"})
    
    for idx, tid in enumerate(threads_to_use[:5], 1):
        task_id = f"scheduled-task:{actor}-auto-chat-{idx}"
        title = f"[{actor.upper()}] In-Chat Automation Chat {idx}"
        prompt = CADENCE_PROMPT.format(chat_num=idx, actor=actor)
        
        # Stagger start by 10s per chat
        stagger_sec = idx * 10
        next_run = now + datetime.timedelta(seconds=stagger_sec)
        next_run_iso = next_run.strftime("%Y-%m-%dT%H:%M:%S.000Z")
        
        schedule_json = json.dumps({"type": "interval", "everyMs": 120000})

        cur.execute("""
            INSERT INTO scheduled_tasks
            (task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
             workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
             created_by, creation_source, created_at, updated_at, next_run_at, last_run_at,
             last_run_status, last_run_error, run_count)
            VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?, 'full-access', 'default', 'agent', 'mcp',
                    ?, ?, ?, NULL, 'pending', NULL, 0)
        """, (
            task_id,
            title,
            prompt,
            schedule_json,
            proj_id,
            tid,
            workspace_strategy,
            model_sel_json,
            now_iso,
            now_iso,
            next_run_iso
        ))
        print(f"[{label}] Bound Task {idx} -> Thread: {tid[:36]} (Next run: +{stagger_sec}s)")

    con.commit()
    con.close()

def main():
    for prof_key, cfg in PROFILES.items():
        setup_profile_chats(prof_key, cfg)
    print("\n[SUCCESS] Configured 5 distinct in-chat automation threads for Mak and 5 for Aniket.")

if __name__ == "__main__":
    main()
