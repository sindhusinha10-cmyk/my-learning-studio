import sqlite3
con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
cur = con.cursor()
m = cur.execute("SELECT thread_id, role, created_at, payload_json FROM orchestration_v2_projection_messages WHERE thread_id = '3aaa4a93-2f8e-4347-aa19-5514cafc02c3' ORDER BY created_at DESC LIMIT 3").fetchall()
for r in m:
    print(r[0], r[1], r[2], r[3][:120])
con.close()
