import sqlite3

db_path = r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()

tid = '3391fcfd-035a-424a-a353-06df5b7efc3d'
print("Searching for thread_id:", tid)

for tbl in ['orchestration_v2_projection_threads', 'orchestration_v2_projection_messages']:
    try:
        cur.execute(f"SELECT * FROM {tbl} WHERE thread_id = ? LIMIT 3", (tid,))
        rows = cur.fetchall()
        print(f"Table {tbl}: {len(rows)} rows found")
        for r in rows:
            print("  ->", str(r)[:200])
    except Exception as e:
        print(f"Err in {tbl}: {e}")

# Check thread title in orchestration_v2_projection_threads
try:
    cur.execute("SELECT thread_id, project_id, title FROM orchestration_v2_projection_threads WHERE thread_id = ?", (tid,))
    row = cur.fetchone()
    print("Exact thread row:", row)
except Exception as e:
    print("Err querying orchestration_v2_projection_threads:", e)

con.close()
