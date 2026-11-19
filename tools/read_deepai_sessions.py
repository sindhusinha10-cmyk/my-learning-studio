import sqlite3
import json

db_paths = [
    (r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite", "DeepAI Mak (Primary)"),
    (r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite", "DeepAI Aniket / Clone 01")
]

for db, label in db_paths:
    print(f"\n==========================================")
    print(f" PROFILE: {label}")
    print(f" PATH: {db}")
    print(f"==========================================")
    try:
        conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [r[0] for r in cur.fetchall()]
        print("Tables:", tables)
        
        # Check sessions / projects
        for t in tables:
            try:
                cur.execute(f"PRAGMA table_info({t})")
                cols = [c[1] for c in cur.fetchall()]
                cur.execute(f"SELECT * FROM {t} LIMIT 5")
                rows = cur.fetchall()
                print(f"--- Table: {t} (cols: {cols}) --- Count: {len(rows)}")
                for r in rows:
                    print("  ", str(r)[:200])
            except Exception as ex:
                pass
        conn.close()
    except Exception as e:
        print("Error reading db:", e)
