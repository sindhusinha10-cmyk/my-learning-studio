import os
import sqlite3

target_id = 'f3740c38-48cc-467c-bf70-d02c8d0b41f8'
base = r'C:\Users\AkshatSinha\.deepai-code'

found = []
for root, dirs, files in os.walk(base):
    for f in files:
        if f.endswith('.vscdb') or f.endswith('.sqlite') or f.endswith('.db'):
            fp = os.path.join(root, f)
            try:
                con = sqlite3.connect(fp)
                cur = con.cursor()
                cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
                tables = [r[0] for r in cur.fetchall()]
                for t in tables:
                    try:
                        cur.execute(f'SELECT * FROM "{t}"')
                        for r in cur.fetchall():
                            if target_id in str(r):
                                print(f'FOUND IN DB: {fp} | Table: {t}')
                                found.append((fp, t))
                    except Exception:
                        pass
                con.close()
            except Exception:
                pass
