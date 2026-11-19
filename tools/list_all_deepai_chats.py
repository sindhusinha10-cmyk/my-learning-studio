import sqlite3
import os

profiles = [
    ('Main (Mak)', r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'),
    ('Clone01 (Aniket)', r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
]

for name, db in profiles:
    print(f"\n==================== {name} ====================")
    if not os.path.exists(db):
        continue
    con = sqlite3.connect(db)
    cur = con.cursor()
    # List all threads
    cur.execute("SELECT thread_id, title, created_at, updated_at FROM orchestration_v2_projection_threads ORDER BY updated_at DESC LIMIT 15")
    threads = cur.fetchall()
    
    # Get all scheduled tasks
    cur.execute("SELECT task_id, title, enabled, schedule_json, thread_id FROM scheduled_tasks")
    tasks = {r[4]: r for r in cur.fetchall()}
    
    for idx, (tid, title, cat, uat) in enumerate(threads):
        auto_info = "[NO AUTOMATION]"
        if tid in tasks:
            t = tasks[tid]
            st = "ACTIVE AUTOMATION" if t[2] == 1 else "PAUSED AUTOMATION"
            auto_info = f"[{st}: {t[1]}]"
        print(f"[{idx+1:02d}] {auto_info} {title[:60]}")
        print(f"     ID: {tid}")
    con.close()
