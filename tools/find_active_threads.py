import sqlite3

def find_active_threads(name, db_path):
    print("=" * 15, name, "=" * 15)
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    # Find distinct thread_id ordered by latest message
    query = """
        SELECT thread_id, MAX(created_at) as last_msg, COUNT(*) as cnt
        FROM orchestration_v2_projection_messages
        WHERE thread_id NOT LIKE 'thread:delegated%'
        GROUP BY thread_id
        ORDER BY last_msg DESC
        LIMIT 10
    """
    rows = cur.execute(query).fetchall()
    for r in rows:
        title_row = cur.execute("SELECT title FROM orchestration_v2_projection_threads WHERE thread_id = ?", (r[0],)).fetchone()
        title = title_row[0] if title_row else "UNKNOWN"
        print(f"Thread: {r[0]} | LastMsg: {r[1]} | MsgCount: {r[2]} | Title: {repr(title[:50])}")
    con.close()

if __name__ == '__main__':
    find_active_threads("Mak", r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite")
    find_active_threads("Aniket", r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite")
