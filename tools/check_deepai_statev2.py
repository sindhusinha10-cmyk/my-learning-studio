import sqlite3

db_path = r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'
con = sqlite3.connect(db_path)
cur = con.cursor()
cur.execute('SELECT name FROM sqlite_master WHERE type="table"')
tables = [r[0] for r in cur.fetchall()]
print('Tables in statev2.sqlite:', tables)

for t in tables:
    try:
        cur.execute(f'SELECT count(*) FROM "{t}"')
        cnt = cur.fetchone()[0]
        cur.execute(f'SELECT * FROM "{t}"')
        found = 0
        for r in cur.fetchall():
            s = str(r)
            if 'Mail check cycle' in s or 'f3740c38' in s:
                print(f'MATCH IN TABLE {t} (row length {len(s)})')
                # print snippet
                print(s[:300])
                found += 1
        if found:
            print(f'Total matches in {t}: {found}')
    except Exception as e:
        print(f'Table {t} err: {e}')
con.close()
