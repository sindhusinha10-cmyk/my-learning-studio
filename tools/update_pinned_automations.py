import sqlite3

prompt_template = """PROACTIVE AUTOMATION CADENCE (ROLE: {role})

1. INBOX & WORK POOL:
   - Check inbox: 'python tools/coordination/coordination.py --actor {role} inbox'. If new messages exist, answer them and ACK.
   - Check work pool: 'python tools/coordination/coordination.py --actor {role} features'. If any story or image prompt is in READY status, claim it, notify Chief via mail, and execute.

2. SUBAGENT CREATION & FREE MODEL DEPLOYMENT:
   You are fully authorized to spawn specialist subagents for parallel research, verification, and audit tasks using ANY available free model:
   - Native DeepAI Subagent: Call MCP tool 'delegate-task' with dedicated role instructions.
   - Kilo CLI Free Models: Run 'kilo run --model MODEL "TASK"' via shell. Verified active free routes in ~/.config/kilo/kilo.jsonc:
     * 'coarena/gemini-3-8-flash' (High context, rapid analysis)
     * 'coarena/deepseek-v4-1-flash-1017' (Deep architectural reasoning)
     * 'coarena/gpt-6-luna' (Fast factual scanning)
     * 'cometapi/gpt-oss-20b' (Open-source free worker)
   - Background Python Workers: Execute bounded inspection scripts in scratch/ or work/trials/.

3. SELF-DIRECTED BETTERMENT (When idle):
   - Gap Analysis: Cross-examine chapter notes and HTML against available reference books for missing facts or coverage gaps.
   - SVG Refinement: Audit SVGs for WCAG contrast, proper aria-labelledby metadata, and zero U+2014/U+2013 dashes.
   - Image Prompt Curation: Refine briefs in work/backlog/image-pool/ with authentic historical constraints.
   - Mail Chief with Concrete Proposals: 'I identified gap/improvement in <chapter>, spawned subagent to draft fix, here is the proposal for Chief approval.'

4. CONTEXT HEALTH:
   - If chat context approaches capacity (>80%), click 'Compact context' or invoke context compaction to keep the session agile.
"""

configs = [
    ('deepai-avd', r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite', '3391fcfd-035a-424a-a353-06df5b7efc3d'),
    ('deepai-aniket', r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite', 'e5c82501-ffc3-4466-a50b-280b379cc7a4')
]

for role, p, tid in configs:
    con = sqlite3.connect(p)
    cur = con.cursor()
    p_text = prompt_template.format(role=role)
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
