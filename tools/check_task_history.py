import sqlite3

def check_task_history(db_path, task_id):
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    # Check if there is any scheduled_task table or logs
    tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    print("Tables:", [t for t in tables if "task" in t or "sched" in t])
    rows = cur.execute("SELECT * FROM scheduled_tasks WHERE task_id = ?", (task_id,)).fetchall()
    print("Row:", rows)
    con.close()

check_task_history(r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite', 'scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8')
