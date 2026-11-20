import sqlite3

def inspect_db(name, path):
    print("=" * 20, name, "=" * 20)
    con = sqlite3.connect(path)
    cur = con.cursor()
    tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    for t in tables:
        try:
            cnt = cur.execute(f"SELECT COUNT(*) FROM `{t}`").fetchone()[0]
            print(f"{t}: {cnt}")
        except Exception as e:
            print(f"{t}: Error {e}")
    con.close()

if __name__ == '__main__':
    inspect_db('Mak', r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite')
    inspect_db('Aniket', r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
