import sqlite3

for name, p in [('Mak', r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'), ('Aniket', r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')]:
    con = sqlite3.connect(p)
    cur = con.cursor()
    print("=" * 15, name, "=" * 15)
    threads = cur.execute("SELECT thread_id, title FROM orchestration_v2_projection_threads WHERE title LIKE '%AUTO%'").fetchall()
    for t in threads:
        print("Thread ID:", t[0], "| Title:", t[1])
    con.close()
