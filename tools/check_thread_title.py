import sqlite3

con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
cur = con.cursor()
row = cur.execute("SELECT thread_id, title FROM orchestration_v2_projection_threads WHERE thread_id = '3aaa4a93-2f8e-4347-aa19-5514cafc02c3'").fetchone()
print("Thread:", row)
con.close()
