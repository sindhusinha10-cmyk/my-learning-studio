import sqlite3

con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite')
cur = con.cursor()
m = cur.execute("SELECT payload_json FROM orchestration_v2_projection_messages WHERE message_id = 'message:thread:3391fcfd-035a-424a-a353-06df5b7efc3d:ordinal:384:7874a82e-59ae-42fa-ac14-f46f5fe0c39e'").fetchone()
if m:
    import json
    data = json.loads(m[0])
    print("Content:", data.get('text'))
con.close()
