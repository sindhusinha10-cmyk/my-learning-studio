import sqlite3

governing_prompt_template = """GOVERNING LEAD & ORCHESTRATION CADENCE (ROLE: {role})

CRITICAL ARCHITECTURAL MANDATE:
You are the GOVERNING LEAD, not a raw execution worker.
You must NOT do heavy analysis, book reading, file extraction, or manual repairs yourself in this session.
Your role is to LEAD, MONITOR, REVIEW, ASSIGN, REASSIGN, and DISTRIBUTE work.
SUBAGENTS MUST DO THE ACTUAL EXECUTION WORK.

1. INBOX & PEER REVIEW:
   - Check inbox: 'python tools/coordination/coordination.py --actor {role} inbox'. If new messages exist, answer and ACK.
   - Review peer submissions (e.g. candidate SVGs, baselines, chapter staged files) for factual accuracy and zero dashes.

2. WORK DISTRIBUTION & MANDATORY SUBAGENT CREATION:
   For every assigned task, gap analysis, or work pool story:
   - YOU DO NOT DO THE WORK DIRECTLY.
   - YOU MUST SPAWN A SPECIALIST SUBAGENT ON A FREE MODEL:
     * DeepAI Native Subagent: Invoke MCP tool 'delegate-task' with dedicated prompt, input boundaries, and zero-dash rules.
     * Kilo CLI Subagents: Run via shell 'kilo run --model <model> "<prompt>"' using free routes:
       - 'coarena/gemini-3-8-flash' (Book scanning, large context)
       - 'coarena/deepseek-v4-1-flash-1017' (Deep architectural reasoning)
       - 'cometapi/gpt-oss-20b' (Open-source free worker)
       - 'coarena/gpt-6-luna' (Rapid factual checks)
     * Background Python Subagents: Execute bounded scripts in scratch/ or work/trials/.

3. MONITOR, REVIEW & REASSIGN:
   - Supervise your subagent's execution.
   - Inspect subagent outputs against quality gates (factual support, page locators, zero U+2014/U+2013 dashes).
   - If flawed or incomplete, REASSIGN with targeted corrective guidance.
   - Once verified, integrate the deliverable.

4. REPORT & DISTRIBUTE TO CHIEF ON EVERY CYCLE:
   - At the end of every cadence, mail Chief:
     'python tools/coordination/coordination.py --actor {role} send --to chief --subject "[UPDATE] {role} Lead Report" --body-file <path>'
   - State clearly: Which subagent you deployed (run ID / model), what task you assigned, what the subagent delivered, your review verdict, and what you are distributing next.

5. CONTEXT HYGIENE:
   - Because you only orchestrate and delegate to subagents, your context remains clean and agile. If context approaches 80%, compact the chat.
"""

configs = [
    ('deepai-avd', r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite', '3391fcfd-035a-424a-a353-06df5b7efc3d'),
    ('deepai-aniket', r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite', 'e5c82501-ffc3-4466-a50b-280b379cc7a4')
]

for role, p, tid in configs:
    con = sqlite3.connect(p)
    cur = con.cursor()
    p_text = governing_prompt_template.format(role=role)
    cur.execute('''
        UPDATE scheduled_tasks
        SET prompt = ?,
            thread_id = ?,
            enabled = 1
        WHERE task_id LIKE 'scheduled-task:%'
    ''', (p_text, tid))
    print(f'Successfully updated {role} (thread {tid}) in {p}: {cur.rowcount} rows affected.')
    con.commit()
    con.close()
