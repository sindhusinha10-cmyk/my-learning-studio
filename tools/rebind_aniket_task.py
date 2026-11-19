import sqlite3
import datetime

db = r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite'
con = sqlite3.connect(db)
cur = con.cursor()

# Find the main user thread in Aniket
cur.execute("SELECT thread_id, title FROM orchestration_v2_projection_threads WHERE thread_id NOT LIKE '%delegate%' ORDER BY updated_at DESC LIMIT 5")
rows = cur.fetchall()
print("Top candidate user threads in Aniket:")
for r in rows:
    print(r)

# Pick the newest user thread
target_thread_id = rows[0][0]
target_title = rows[0][1]
print(f"\nBinding scheduled task to main thread: {target_thread_id} ({target_title[:50]})")

now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

cur.execute("""
    UPDATE scheduled_tasks
    SET thread_id = ?,
        next_run_at = ?,
        last_run_status = 'pending'
    WHERE title LIKE '%aniket%'
""", (target_thread_id, now_iso))

con.commit()
print("Updated Aniket scheduled task! Rows affected:", cur.rowcount)

cur.execute("SELECT task_id, title, enabled, next_run_at, thread_id FROM scheduled_tasks")
print("Aniket tasks:", cur.fetchall())
con.close()
