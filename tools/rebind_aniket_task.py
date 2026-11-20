import sqlite3
import datetime

def bind_aniket():
    db_aniket = r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite"
    con = sqlite3.connect(db_aniket)
    cur = con.cursor()
    
    # Get current prompt and details
    row = cur.execute("SELECT prompt, schedule_json, project_id, model_selection_json FROM scheduled_tasks WHERE task_id = 'scheduled-task:8624d674-905e-4916-b5ad-d6cb9600713b'").fetchone()
    if not row:
        print("Task not found!")
        return
    prompt, sched, proj, model = row
    
    target_thread = "3aaa4a93-2f8e-4347-aa19-5514cafc02c3"
    now = datetime.datetime.now(datetime.timezone.utc)
    past = (now - datetime.timedelta(seconds=5)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    now_iso = now.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    
    cur.execute("""
        UPDATE scheduled_tasks
        SET thread_id = ?,
            next_run_at = ?,
            updated_at = ?
        WHERE task_id = 'scheduled-task:8624d674-905e-4916-b5ad-d6cb9600713b'
    """, (target_thread, past, now_iso))
    con.commit()
    print(f"Updated Aniket scheduled task to target thread: {target_thread}")
    con.close()

if __name__ == '__main__':
    bind_aniket()
