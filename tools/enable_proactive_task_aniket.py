import sqlite3
import json
import uuid
import datetime

db_path = r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()

# Find the newest thread in clone01 to bind automation
cur.execute("SELECT thread_id, title FROM orchestration_v2_projection_threads ORDER BY created_at DESC LIMIT 1")
row = cur.fetchone()
if not row:
    print("No thread found in clone01.")
    con.close()
    exit(1)

tid = row[0]
title = row[1]
print(f"Binding automation to clone01 thread: {tid} ('{title[:50]}')")

new_prompt = """PROACTIVE AUTOMATION CADENCE (ROLE: deepai-aniket)

1. INBOX: Run 'python tools/coordination/coordination.py --actor deepai-aniket inbox'. If new messages exist, answer them and ACK.
2. WORK POOL: Run 'python tools/coordination/coordination.py --actor deepai-aniket features'. If any story or image prompt is in READY status, claim it, notify Chief via mail, and execute.
3. SELF-DIRECTED BETTERMENT: If no READY work is found, do not remain idle:
   - Perform fact gap analysis across primary sources and book chapters.
   - Audit and refine SVGs for accessibility, contrast, and zero-dash standard.
   - Refine image prompts in work/backlog/image-pool/ with authentic historical constraints.
   - Deploy free subagents to run validation suites.
   - Send Chief a concrete plan: "I found this improvement in <chapter/topic>, here is my implementation proposal."
4. CONTEXT HEALTH: If context window is getting full, compact the chat.
Keep work lightweight, evidence-based, and report meaningful progress to Chief."""

task_id = "scheduled-task:" + str(uuid.uuid4())
task_title = "deepai-aniket proactive work & betterment (15 min)"
schedule_json = json.dumps({"type": "interval", "everyMs": 900000})
project_id = "mcp:17b70cfd-afe4-444c-8bff-58007ca58283"
now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

cur.execute("""
    INSERT OR REPLACE INTO scheduled_tasks (
        task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
        workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
        created_by, creation_source, created_at, updated_at, run_count, last_run_status
    ) VALUES (
        ?, ?, ?, 1, ?, ?, ?,
        '{"type":"root"}', '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}',
        'full-access', 'default', 'agent', 'mcp', ?, ?, 0, 'never_run'
    )
""", (task_id, task_title, new_prompt, schedule_json, project_id, tid, now_iso, now_iso))

con.commit()
print(f"Created and enabled proactive scheduled task for deepai-aniket! Task ID: {task_id}")
con.close()
