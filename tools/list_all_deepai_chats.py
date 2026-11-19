import sqlite3
import json

db_paths = [
    (r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite", "DeepAI Mak (Primary)"),
    (r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite", "DeepAI Aniket / Clone 01")
]

for db, label in db_paths:
    print(f"\n=======================================================")
    print(f" PROFILE: {label}")
    print(f"=======================================================")
    try:
        conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        cur = conn.cursor()
        
        # Get all threads
        cur.execute("SELECT thread_id, title, created_at, updated_at FROM projection_threads ORDER BY updated_at DESC")
        threads = cur.fetchall()
        print(f"Total Chat Threads: {len(threads)}")
        for t in threads:
            tid, title, cat, uat = t
            
            # Check message count
            cur.execute("SELECT count(*) FROM projection_thread_messages WHERE thread_id=?", (tid,))
            msg_count = cur.fetchone()[0]
            
            # Check automation / scheduled status
            # Check last message snippet
            cur.execute("SELECT body, sender_kind, created_at FROM projection_thread_messages WHERE thread_id=? ORDER BY created_at DESC LIMIT 1", (tid,))
            last_msg = cur.fetchone()
            last_snippet = ""
            if last_msg:
                body, sender, mt = last_msg
                try:
                    bdata = json.loads(body) if body.startswith("{") else body
                    last_snippet = str(bdata)[:120].replace("\n", " ")
                except:
                    last_snippet = str(body)[:120].replace("\n", " ")
            
            print(f"\n  [*] Thread ID: {tid}")
            print(f"      Title: {title}")
            print(f"      Messages: {msg_count} | Updated: {uat}")
            print(f"      Last Message [{sender if last_msg else 'none'}]: {last_snippet}")
        conn.close()
    except Exception as e:
        print("Error reading db:", e)
