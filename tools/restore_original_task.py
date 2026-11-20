import sqlite3

def restore_mak():
    con = sqlite3.connect(r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite")
    cur = con.cursor()
    cur.execute("DELETE FROM scheduled_tasks")
    
    task_id = "scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8"
    title = "deepai-avd (Mak) mailbox & pool poller (10 min)"
    prompt = "Check work pool and mail inbox every 2 minutes."
    schedule_json = '{"type":"interval","everyMs":120000}'
    project_id = "mcp:17b70cfd-afe4-444c-8bff-58007ca58283"
    thread_id = "3391fcfd-035a-424a-a353-06df5b7efc3d"
    workspace_strategy = '{"type":"root"}'
    model_sel = '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}'
    
    cur.execute("""
        INSERT INTO scheduled_tasks (
            task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
            workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
            created_by, creation_source, created_at, updated_at, next_run_at, last_run_at,
            last_run_status, last_run_error, run_count
        ) VALUES (
            ?, ?, ?, 1, ?, ?, ?,
            ?, ?, 'full-access', 'default',
            'agent', 'mcp', '2026-11-19T21:00:00.000Z', '2026-11-20T06:40:00.000Z',
            '2026-11-20T06:40:00.000Z', '2026-11-19T21:59:23.293Z',
            'pending', NULL, 106
        )
    """, (
        task_id, title, prompt, schedule_json, project_id, thread_id,
        workspace_strategy, model_sel
    ))
    con.commit()
    print("Mak original task restored. Row count:", cur.rowcount)
    con.close()

if __name__ == "__main__":
    restore_mak()
