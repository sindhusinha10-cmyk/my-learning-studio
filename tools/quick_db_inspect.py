import sqlite3

db_path = r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in cur.fetchall()]
print("Tables:", tables)

# Search specifically in ItemTable or similar key-value tables
for t in tables:
    cur.execute(f"PRAGMA table_info('{t}')")
    cols = [r[1] for r in cur.fetchall()]
    print(f"Table {t} columns: {cols}")
    # Search for scheduled-task or Mail check cycle
    try:
        cur.execute(f"SELECT * FROM '{t}' WHERE rowid IN (SELECT rowid FROM '{t}' LIMIT 500)")
        for r in cur.fetchall():
            s = str(r)
            if 'scheduled-task' in s:
                print(f"MATCH IN {t}!")
                print(s[:400])
    except Exception as e:
        print(f"Query {t} err: {e}")

con.close()
