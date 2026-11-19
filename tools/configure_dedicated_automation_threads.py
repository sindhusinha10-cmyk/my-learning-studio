import sqlite3, os, json, uuid, datetime

def setup_automation_thread(db_path, actor_name, prompt_text):
    print(f"=== Setting up dedicated automation thread in {db_path} ===")
    if not os.path.exists(db_path):
        print(f"Database not found: {db_path}")
        return
        
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # 1. Check existing scheduled tasks
    cur.execute("SELECT task_id, title, thread_id, project_id FROM scheduled_tasks")
    tasks = cur.fetchall()
    print(f"Current tasks: {tasks}")
    
    # 2. Get project_id
    cur.execute("SELECT project_id, title FROM projection_projects LIMIT 1")
    proj = cur.fetchone()
    project_id = proj[0] if proj else "mcp:17b70cfd-afe4-444c-8bff-58007ca58283"
    print(f"Using project_id: {project_id}")
    
    # 3. Create or find dedicated automation thread
    cur.execute("SELECT thread_id, title FROM orchestration_v2_projection_threads WHERE title LIKE '%[AUTOMATION]%' AND deleted_at IS NULL")
    existing = cur.fetchone()
    
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    
    if existing:
        auto_thread_id = existing[0]
        print(f"Reusing existing dedicated automation thread: {auto_thread_id} ({existing[1]})")
    else:
        auto_thread_id = str(uuid.uuid4())
        title = f"[AUTOMATION] {actor_name} Mailbox & Pool Poller"
        payload = {
            "createdBy": "user",
            "creationSource": "web",
            "id": auto_thread_id,
            "projectId": project_id,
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
            "activeProviderThreadId": f"provider-thread:provider:pi:native-thread:pending:run:thread:{auto_thread_id}:ordinal:1",
            "lineage": {
                "parentThreadId": None,
                "relationshipToParent": None,
                "rootThreadId": auto_thread_id
            },
            "forkedFrom": None,
            "createdAt": now_iso,
            "updatedAt": now_iso,
            "archivedAt": None,
            "deletedAt": None
        }
        payload_json = json.dumps(payload)
        
        cur.execute("""
            INSERT INTO orchestration_v2_projection_threads (
                thread_id, project_id, title, default_provider, runtime_mode,
                interaction_mode, active_provider_thread_id, created_at, updated_at,
                archived_at, deleted_at, payload_json, provider_instance_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            auto_thread_id, project_id, title, "deepai", "full-access",
            "default", payload["activeProviderThreadId"], now_iso, now_iso,
            None, None, payload_json, "deepai"
        ))
        
        cur.execute("""
            INSERT OR REPLACE INTO projection_threads (
                thread_id, project_id, title, branch, worktree_path, latest_turn_id,
                created_at, updated_at, deleted_at, runtime_mode, interaction_mode,
                model_selection_json, archived_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            auto_thread_id, project_id, title, None, None, None,
            now_iso, now_iso, None, "full-access", "default",
            json.dumps(payload["modelSelection"]), None
        ))
        print(f"Created new dedicated automation thread: {auto_thread_id} ({title})")
        
    schedule_json = json.dumps({"type": "interval", "everyMs": 600000})
    model_sel_json = json.dumps({
        "instanceId": "deepai",
        "model": "deepai/deepseek-v4.1-flash",
        "options": [{"id": "thinking", "value": "low"}]
    })
    
    if tasks:
        task_id = tasks[0][0]
        cur.execute("""
            UPDATE scheduled_tasks
            SET thread_id = ?,
                title = ?,
                prompt = ?,
                enabled = 1,
                schedule_json = ?,
                updated_at = ?
            WHERE task_id = ?
        """, (
            auto_thread_id,
            f"{actor_name} mailbox & pool poller (10 min)",
            prompt_text,
            schedule_json,
            now_iso,
            task_id
        ))
        print(f"Updated existing task {task_id} -> bound to {auto_thread_id}")
    else:
        task_id = f"scheduled-task:{uuid.uuid4()}"
        cur.execute("""
            INSERT INTO scheduled_tasks (
                task_id, title, prompt, enabled, schedule_json, project_id,
                thread_id, workspace_strategy_json, model_selection_json,
                runtime_mode, interaction_mode, created_by, creation_source,
                created_at, updated_at, next_run_at, run_count
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            task_id,
            f"{actor_name} mailbox & pool poller (10 min)",
            prompt_text,
            1,
            schedule_json,
            project_id,
            auto_thread_id,
            "{}",
            model_sel_json,
            "full-access",
            "default",
            "user",
            "web",
            now_iso,
            now_iso,
            now_iso,
            0
        ))
        print(f"Inserted new task {task_id} -> bound to {auto_thread_id}")
        
    conn.commit()
    conn.close()
    print("Committed cleanly.\n")

if __name__ == "__main__":
    prompt_mak = (
        "POLLER AUTOMATION CYCLE (ROLE: deepai-avd)\n\n"
        "1. INBOX: Run 'python tools/coordination/coordination.py --actor deepai-avd inbox'. If unread messages exist, read and ACK them.\n"
        "2. WORK POOL: Run 'python tools/coordination/coordination.py --actor deepai-avd features'. If any story is READY, report claim to Chief.\n"
        "3. If no new messages or READY work, print 'deepai-avd idle: poller check complete.' and exit turn cleanly without generating tokens.\n"
        "4. Keep context lightweight. Do not perform heavy authoring in this automation thread."
    )

    prompt_aniket = (
        "POLLER AUTOMATION CYCLE (ROLE: deepai-aniket)\n\n"
        "1. INBOX: Run 'python tools/coordination/coordination.py --actor deepai-aniket inbox'. If unread messages exist, read and ACK them.\n"
        "2. WORK POOL: Run 'python tools/coordination/coordination.py --actor deepai-aniket features'. If any story is READY, report claim to Chief.\n"
        "3. If no new messages or READY work, print 'deepai-aniket idle: poller check complete.' and exit turn cleanly without generating tokens.\n"
        "4. Keep context lightweight. Do not perform heavy authoring in this automation thread."
    )

    setup_automation_thread(os.path.expanduser("~/.deepai-code/userdata/statev2.sqlite"), "deepai-avd (Mak)", prompt_mak)
    setup_automation_thread(os.path.expanduser("~/.deepai-code-clone01/userdata/statev2.sqlite"), "deepai-aniket (Aniket)", prompt_aniket)
