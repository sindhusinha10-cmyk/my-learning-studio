import sqlite3

db_path = r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()

# Set enabled = 0 to stop burning tokens
cur.execute("UPDATE scheduled_tasks SET enabled = 0 WHERE task_id = 'scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8'")
con.commit()
print("Disabled scheduled task f3740c38 successfully. Rows affected:", cur.rowcount)

cur.execute("SELECT task_id, title, enabled FROM scheduled_tasks")
print("Current scheduled tasks state:", cur.fetchall())
con.close()
