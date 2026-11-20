import sqlite3, datetime

# Prompt 1: Governing Lead & Inbox / Work-Pool Poller
PROMPT_1 = """GOVERNING LEAD: MAILBOX & WORK-POOL POLLER (20s CADENCE)
Role: {role}
1. Check coordination inbox:
   python tools/coordination/coordination.py --actor {actor} inbox
2. If new messages exist, read and acknowledge each with factual evidence.
3. Check work pool status:
   python tools/coordination/coordination.py --actor {actor} status
4. If READY unassigned work exists in your domain, notify Chief and coordinate claims.
5. Invariant: zero U+2014 and zero U+2013 dashes in all outputs.
"""

# Prompt 2: Subagent Spawner & Specialist Delegator
PROMPT_2 = """GOVERNING LEAD: SPECIALIST SUBAGENT DISPATCHER
Role: {role}
1. DO NOT execute heavy analysis, file extraction, or content authoring directly in this chat.
2. For any assigned task, invoke MCP tool 'delegate-task' on free route (deepseek-v4.1-flash).
3. Record returned run_id and monitor execution.
4. If subagent fails or reports errors, reassign with targeted constraints.
5. Subagents operate READ-ONLY on manuscripts; stage drafts in work/backlog/outputs/ or work/reports/.
"""

# Prompt 3: Quality Gate & Peer Review Auditor
PROMPT_3 = """GOVERNING LEAD: PEER REVIEW & QUALITY AUDITOR
Role: {role}
1. Inspect outputs delivered by peers and subagents.
2. Verify strict zero-dash invariant (0 U+2014, 0 U+2013).
3. Validate source citations, exact page/locator bounds, and absence of generic coaching bands.
4. Report audit findings with evidence to Chief via coordination mail.
"""

# Prompt 4: Chapter H20 & H17 Authoring Lead
PROMPT_4 = """GOVERNING LEAD: CHAPTER PRODUCTION & STAGING SUPERVISOR
Role: {role}
1. Lead the assigned chapter milestone (H17 / H20) per governing blueprint.
2. Delegate section drafting (Sec 1 / Sec 2) to isolated specialist subagents.
3. Verify atomic section assembly and print-safe static HTML compliance.
4. Stage verified artifacts in designated output lanes without touching canonical paths prematurely.
"""

# Prompt 5: Context Compaction & System Health Sentry
PROMPT_5 = """GOVERNING LEAD: CONTEXT HYGIENE & FLEET SENTRY
Role: {role}
1. Monitor context token usage across lead chats.
2. When context approaches 80% capacity, trigger compaction / summarize protocol.
3. Verify background daemon status and report any stalled workers or blockers to Chief.
4. Keep conversations focused purely on governance, orchestration, and review.
"""

CHATS_MAK = [
    ("scheduled-task:mak-chat-1", "64ad300b-c4af-4ca0-9e53-3d4ae9823ac4", "[AUTOMATION] deepai-avd (Mak) Mailbox & Pool Poller", PROMPT_1),
    ("scheduled-task:mak-chat-2", "5272a7b4-3e14-402b-959c-43887e30db09", "[AUTO CHAT 2] deepai-avd Specialist Subagent Dispatcher", PROMPT_2),
    ("scheduled-task:mak-chat-3", "a17d3a1b-c23a-40f2-8b22-d20d73c50ed3", "[AUTO CHAT 3] deepai-avd Peer Review & Quality Auditor", PROMPT_3),
    ("scheduled-task:mak-chat-4", "2969e812-434f-4594-b80d-ee402ce6dca3", "[AUTO CHAT 4] deepai-avd Chapter Staging Supervisor", PROMPT_4),
    ("scheduled-task:mak-chat-5", "713ca0d9-f8ca-4131-8b3c-ef0b6cc984bd", "[AUTO CHAT 5] deepai-avd Context Hygiene & Fleet Sentry", PROMPT_5),
]

CHATS_ANIKET = [
    ("scheduled-task:aniket-chat-1", "e4e9be9d-b97f-4517-b77e-d46f55d61515", "[AUTOMATION] deepai-aniket (Aniket) Mailbox & Pool Poller", PROMPT_1),
    ("scheduled-task:aniket-chat-2", "b8430f0a-0502-4de1-9194-3e5ff5adabea", "[AUTO CHAT 2] deepai-aniket Specialist Subagent Dispatcher", PROMPT_2),
    ("scheduled-task:aniket-chat-3", "d797beb6-2a6c-496e-8f28-0353fe211c63", "[AUTO CHAT 3] deepai-aniket Peer Review & Quality Auditor", PROMPT_3),
    ("scheduled-task:aniket-chat-4", "b4b28bc9-517e-4717-9047-c2ababb94f1d", "[AUTO CHAT 4] deepai-aniket Chapter Staging Supervisor", PROMPT_4),
    ("scheduled-task:aniket-chat-5", "f209df53-41de-4887-90c5-62928e082e42", "[AUTO CHAT 5] deepai-aniket Context Hygiene & Fleet Sentry", PROMPT_5),
]

def configure_5_chats():
    now = datetime.datetime.now(datetime.timezone.utc)
    past = (now - datetime.timedelta(seconds=5)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    now_iso = now.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    sched_json = '{"type":"interval","everyMs":20000}'

    # 1. MAK
    db_mak = r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite"
    con = sqlite3.connect(db_mak)
    cur = con.cursor()
    # Keep the original primary task id for chat 1 or update all 5
    for idx, (tid, thread_id, title, prompt_tmpl) in enumerate(CHATS_MAK):
        task_id = "scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8" if idx == 0 else tid
        prompt = prompt_tmpl.format(role="deepai-avd (Mak)", actor="deepai-avd")
        # Upsert
        cur.execute("DELETE FROM scheduled_tasks WHERE task_id = ? OR thread_id = ?", (task_id, thread_id))
        cur.execute("""
            INSERT INTO scheduled_tasks (
                task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
                workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
                created_by, creation_source, created_at, updated_at, next_run_at, last_run_at,
                last_run_status, last_run_error, run_count
            ) VALUES (
                ?, ?, ?, 1, ?, 'mcp:17b70cfd-afe4-444c-8bff-58007ca58283',
                ?, '{"type":"root"}',
                '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}',
                'full-access', 'default', 'agent', 'mcp', ?, ?, ?, NULL, 'pending', NULL, 0
            )
        """, (task_id, title, prompt, sched_json, thread_id, now_iso, now_iso, past))
    con.commit()
    print("Mak 5 chats configured in SQLite.")
    con.close()

    # 2. ANIKET
    db_aniket = r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite"
    con = sqlite3.connect(db_aniket)
    cur = con.cursor()
    for idx, (tid, thread_id, title, prompt_tmpl) in enumerate(CHATS_ANIKET):
        task_id = "scheduled-task:8624d674-905e-4916-b5ad-d6cb9600713b" if idx == 0 else tid
        prompt = prompt_tmpl.format(role="deepai-aniket (Aniket)", actor="deepai-aniket")
        cur.execute("DELETE FROM scheduled_tasks WHERE task_id = ? OR thread_id = ?", (task_id, thread_id))
        cur.execute("""
            INSERT INTO scheduled_tasks (
                task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
                workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
                created_by, creation_source, created_at, updated_at, next_run_at, last_run_at,
                last_run_status, last_run_error, run_count
            ) VALUES (
                ?, ?, ?, 1, ?, '99a659b0-93ed-44e9-89a4-6fd601cd92bd',
                ?, '{"type":"root"}',
                '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}',
                'full-access', 'default', 'agent', 'mcp', ?, ?, ?, NULL, 'pending', NULL, 0
            )
        """, (task_id, title, prompt, sched_json, thread_id, now_iso, now_iso, past))
    con.commit()
    print("Aniket 5 chats configured in SQLite.")
    con.close()

if __name__ == '__main__':
    configure_5_chats()
