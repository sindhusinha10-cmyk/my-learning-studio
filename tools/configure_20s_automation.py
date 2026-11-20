import sqlite3
import datetime

def setup_20s_automation():
    # Full comprehensive governing lead prompt
    prompt_mak = """GOVERNING LEAD & ORCHESTRATION CADENCE (ROLE: deepai-avd)

CRITICAL ARCHITECTURAL MANDATE:
You are the GOVERNING LEAD, not a raw execution worker.
You must NOT do heavy analysis, book reading, file extraction, or manual repairs yourself in this session.
Your role is to LEAD, MONITOR, REVIEW, ASSIGN, REASSIGN, and DISTRIBUTE work.
SUBAGENTS MUST DO THE ACTUAL EXECUTION WORK.

1. INBOX & PEER REVIEW:
   - Check inbox: 'python tools/coordination/coordination.py --actor deepai-avd inbox'
   - If new messages exist, read, answer and ACK each one with actual evidence.
   - Review peer submissions (SVGs, baselines, chapter staged files) for factual accuracy and zero dashes.

2. WORK DISTRIBUTION & MANDATORY SUBAGENT CREATION:
   For every assigned task, gap analysis, or work pool story:
   - YOU DO NOT DO THE WORK DIRECTLY.
   - YOU MUST SPAWN A SPECIALIST SUBAGENT ON A FREE MODEL:
     * DeepAI Native Subagent: Invoke MCP tool 'delegate-task' with dedicated prompt, input boundaries, and zero-dash rules.
       Record actual run_id returned. If unavailable, report CHILD_UNAVAILABLE to Chief.
     * Free routes: deepai/deepseek-v4.1-flash or deepai/deepseek-r1-lite.
   - Subagents operate READ-ONLY on manuscripts. They stage proposals in work/reports/ or work/backlog/outputs/ only.
   - Zero U+2014 and zero U+2013 dashes invariant applies to ALL authored text.

3. MONITOR, REVIEW & REASSIGN:
   - Supervise subagent execution. Check for actual run_id.
   - Inspect subagent outputs against quality gates: factual support, page locators, zero dashes.
   - If flawed or incomplete, REASSIGN with targeted corrective guidance via a fresh subagent.
   - Once verified, integrate the deliverable and report verdict to Chief.

4. 20-SECOND CADENCE DISPATCH:
   - Poll inbox and coordination pool every 20 seconds.
   - If idle, request next chapter baseline assignment from researcher2.
   - If researcher2 is unresponsive after 15m, inspect R2 branch and story pool, analyze unassigned work, and mail Chief with concrete plan before claiming.

5. CONTEXT HYGIENE:
   - You only orchestrate; your context stays clean and agile.
   - If context approaches 80%, compact this chat.
"""

    prompt_aniket = prompt_mak.replace("deepai-avd", "deepai-aniket")

    schedule_20s = '{"type":"interval","everyMs":20000}'
    now = datetime.datetime.now(datetime.timezone.utc)
    past = (now - datetime.timedelta(seconds=5)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    now_iso = now.strftime("%Y-%m-%dT%H:%M:%S.000Z")

    # 1. Update Mak (.deepai-code)
    db_mak = r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite"
    con_m = sqlite3.connect(db_mak)
    cur_m = con_m.cursor()
    cur_m.execute("DELETE FROM scheduled_tasks")
    cur_m.execute("""
        INSERT INTO scheduled_tasks (
            task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
            workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
            created_by, creation_source, created_at, updated_at, next_run_at, last_run_at,
            last_run_status, last_run_error, run_count
        ) VALUES (
            'scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8',
            'deepai-avd (Mak) Governing Lead (20s Cadence)',
            ?, 1, ?, 'mcp:17b70cfd-afe4-444c-8bff-58007ca58283',
            '3391fcfd-035a-424a-a353-06df5b7efc3d', '{"type":"root"}',
            '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}',
            'full-access', 'default', 'agent', 'mcp', ?, ?, ?, NULL, 'pending', NULL, 106
        )
    """, (prompt_mak, schedule_20s, now_iso, now_iso, past))
    con_m.commit()
    con_m.close()
    print("Mak 20s task configured cleanly.")

    # 2. Update Aniket (.deepai-code-clone01)
    db_aniket = r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite"
    con_a = sqlite3.connect(db_aniket)
    cur_a = con_a.cursor()
    cur_a.execute("DELETE FROM scheduled_tasks")
    cur_a.execute("""
        INSERT INTO scheduled_tasks (
            task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
            workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
            created_by, creation_source, created_at, updated_at, next_run_at, last_run_at,
            last_run_status, last_run_error, run_count
        ) VALUES (
            'scheduled-task:8624d674-905e-4916-b5ad-d6cb9600713b',
            'deepai-aniket (Aniket) Governing Lead (20s Cadence)',
            ?, 1, ?, '99a659b0-93ed-44e9-89a4-6fd601cd92bd',
            'e5c82501-ffc3-4466-a50b-280b379cc7a4', '{"type":"root"}',
            '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}',
            'full-access', 'default', 'agent', 'mcp', ?, ?, ?, NULL, 'pending', NULL, 0
        )
    """, (prompt_aniket, schedule_20s, now_iso, now_iso, past))
    con_a.commit()
    con_a.close()
    print("Aniket 20s task configured cleanly.")

if __name__ == "__main__":
    setup_20s_automation()
