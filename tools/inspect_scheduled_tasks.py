import sqlite3

db_path = r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()

# Inspect schema of scheduled_tasks
cur.execute("PRAGMA table_info('scheduled_tasks')")
cols = [r[1] for r in cur.fetchall()]
print("scheduled_tasks columns:", cols)

cur.execute("SELECT * FROM scheduled_tasks")
rows = cur.fetchall()
print(f"Total scheduled tasks: {len(rows)}")
for r in rows:
    print("TASK ROW:", r[:4])
con.close()
