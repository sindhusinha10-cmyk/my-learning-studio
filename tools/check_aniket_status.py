import sqlite3

def check_task_in_aniket():
    con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
    cur = con.cursor()
    print("--- ANIKET SCHEDULED TASKS ---")
    rows = cur.execute("SELECT * FROM scheduled_tasks").fetchall()
    for r in rows:
        print(r)
    
    print("\n--- ANIKET RECENT MESSAGES ---")
    rows = cur.execute("SELECT message_id, thread_id, role, created_at, payload_json FROM orchestration_v2_projection_messages ORDER BY created_at DESC LIMIT 5").fetchall()
    for r in rows:
        print("Msg:", r[0], "| Thread:", r[1], "| Role:", r[2], "| Created:", r[3])
        print("  Payload snippet:", repr(r[4][:120]) if r[4] else "None")
    con.close()

if __name__ == '__main__':
    check_task_in_aniket()
