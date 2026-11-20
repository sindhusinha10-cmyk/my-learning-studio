import sqlite3

con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite')
cur = con.cursor()
rows = cur.execute("SELECT thread_id, role, created_at, payload_json FROM orchestration_v2_projection_messages WHERE payload_json LIKE '%AUTOMATION_PING%'").fetchall()
for r in rows:
    print("Thread:", r[0], "| Role:", r[1], "| Created:", r[2])
    print("  Snippet:", r[3][:120])
con.close()
