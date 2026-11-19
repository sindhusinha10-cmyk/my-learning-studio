import sqlite3
import os

profiles = [
    r'C:\Users\AkshatSinha\.deepai-code',
    r'C:\Users\AkshatSinha\.deepai-code-aniket',
    r'C:\Users\AkshatSinha\.deepai-code-clone01'
]

for p in profiles:
    db = os.path.join(p, 'userdata', 'statev2.sqlite')
    print(f"\n=======================================================")
    print(f"PROFILE: {p}")
    print(f"DB: {db}")
    if not os.path.exists(db):
        print("DB does not exist.")
        continue
    con = sqlite3.connect(db)
    cur = con.cursor()
    try:
        cur.execute("SELECT task_id, title, enabled, schedule_json, thread_id FROM scheduled_tasks")
        rows = cur.fetchall()
        print(f"Scheduled Tasks Count: {len(rows)}")
        for r in rows:
            print("  Task:", r)
    except Exception as e:
        print("  scheduled_tasks error:", e)

    try:
        cur.execute("SELECT thread_id, title FROM orchestration_v2_projection_threads LIMIT 5")
        t_rows = cur.fetchall()
        print(f"Threads sample ({len(t_rows)}):")
        for tr in t_rows:
            print("  Thread:", tr[0], "Title:", tr[1][:60])
    except Exception as e:
        print("  threads error:", e)
    con.close()
