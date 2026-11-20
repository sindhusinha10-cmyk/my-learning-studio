import sqlite3

def check_messages():
    con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite')
    cur = con.cursor()
    rows = cur.execute("SELECT message_id, thread_id, role, created_at, payload_json FROM orchestration_v2_projection_messages ORDER BY created_at DESC LIMIT 5").fetchall()
    for r in rows:
        print("Msg:", r[0], "| Thread:", r[1], "| Role:", r[2], "| Created:", r[3])
        print("  Payload snippet:", repr(r[4][:120]) if r[4] else "None")
    con.close()

if __name__ == '__main__':
    check_messages()
