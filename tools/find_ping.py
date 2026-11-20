import sqlite3

for p in [r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite', r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite']:
    con = sqlite3.connect(p)
    cur = con.cursor()
    m = cur.execute("SELECT payload_json FROM orchestration_v2_projection_messages WHERE payload_json LIKE '%AUTOMATION_PING%'").fetchall()
    print(p, 'found:', len(m))
    con.close()
