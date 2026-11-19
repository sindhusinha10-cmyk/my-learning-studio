import sqlite3
import json

db_path = r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()

new_prompt = """PROACTIVE AUTOMATION CADENCE (ROLE: deepai-avd)

1. INBOX: Run 'python tools/coordination/coordination.py --actor deepai-avd inbox'. If new messages exist, answer them and ACK.
2. WORK POOL: Run 'python tools/coordination/coordination.py --actor deepai-avd features'. If any story or image prompt is in READY status, claim it, notify Chief via mail, and execute.
3. SELF-DIRECTED BETTERMENT: If no READY work is found, do not remain idle:
   - Perform fact gap analysis across primary sources and book chapters.
   - Audit and refine SVGs for accessibility, contrast, and zero-dash standard.
   - Refine image prompts in work/backlog/image-pool/ with authentic historical constraints.
   - Deploy free subagents to run validation suites.
   - Send Chief a concrete plan: "I found this improvement in <chapter/topic>, here is my implementation proposal."
4. CONTEXT HEALTH: If context window is getting full, compact the chat.
Keep work lightweight, evidence-based, and report meaningful progress to Chief."""

# Set schedule to 15 minutes (900000 ms) and update prompt
schedule_json = json.dumps({"type": "interval", "everyMs": 900000})

cur.execute("""
    UPDATE scheduled_tasks 
    SET title = 'deepai-avd proactive work & betterment (15 min)',
        prompt = ?,
        schedule_json = ?,
        enabled = 1
    WHERE task_id = 'scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8'
""", (new_prompt, schedule_json))

con.commit()
print("Updated and enabled proactive scheduled task for deepai-avd! Rows affected:", cur.rowcount)
con.close()
