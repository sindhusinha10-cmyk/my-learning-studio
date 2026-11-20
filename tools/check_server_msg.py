import sqlite3, json

con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
cur = con.cursor()
m = cur.execute("SELECT payload_json FROM orchestration_v2_projection_messages WHERE message_id = 'message:thread:3aaa4a93-2f8e-4347-aa19-5514cafc02c3:ordinal:31:4a0a29d8-2b96-4d80-81fd-447d343bae1c'").fetchone()
if m:
    data = json.loads(m[0])
    print("Keys:", data.keys())
    print("Content:", data.get('content') or data.get('text') or data.get('parts'))
    print("Full payload:", json.dumps(data, indent=2)[:500])
con.close()
