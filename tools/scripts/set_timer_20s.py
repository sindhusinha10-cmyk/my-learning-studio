import sqlite3

# Mak
con = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite')
cur = con.cursor()
cur.execute('UPDATE scheduled_tasks SET schedule_json = ? WHERE task_id = ?', ('{"type": "interval", "everyMs": 20000}', 'scheduled-task:deepai-avd-auto-chat-1'))
print('Mak rows affected:', cur.rowcount)
con.commit()
con.close()

# Aniket
con2 = sqlite3.connect(r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
cur2 = con2.cursor()
cur2.execute('UPDATE scheduled_tasks SET schedule_json = ? WHERE task_id = ?', ('{"type": "interval", "everyMs": 20000}', 'scheduled-task:deepai-aniket-auto-chat-1'))
print('Aniket rows affected:', cur2.rowcount)
con2.commit()
con2.close()

print('Done')