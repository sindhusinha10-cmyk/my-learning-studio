import sqlite3
import json

db_path = r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()

cur.execute("SELECT * FROM scheduled_tasks WHERE task_id = 'scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8'")
row = cur.fetchone()
cur.execute("PRAGMA table_info('scheduled_tasks')")
cols = [r[1] for r in cur.fetchall()]

task_dict = dict(zip(cols, row))
for k, v in task_dict.items():
    print(f"{k}: {v}")

# Now check projection_threads to see thread_id details
tid = task_dict.get('thread_id')
print("\n--- Thread Details for thread_id:", tid)
cur.execute("SELECT thread_id, project_id, title, branch, model_selection_json FROM projection_threads WHERE thread_id = ?", (tid,))
t_row = cur.fetchone()
if t_row:
    print("Found thread:", t_row)
else:
    print("Thread not found directly in projection_threads")

# Check projection_projects
pid = task_dict.get('project_id')
print("\n--- Project Details for project_id:", pid)
cur.execute("SELECT project_id, title, workspace_root FROM projection_projects WHERE project_id = ?", (pid,))
p_row = cur.fetchone()
if p_row:
    print("Found project:", p_row)

con.close()
