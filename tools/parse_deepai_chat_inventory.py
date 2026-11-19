import sqlite3
import json

db_paths = [
    (r"C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite", "DeepAI Mak (Primary)"),
    (r"C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite", "DeepAI Aniket / Clone 01")
]

for db, profile_label in db_paths:
    print(f"\n{'='*70}")
    print(f"PROFILE: {profile_label}")
    print(f"{'='*70}")
    try:
        conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        cur = conn.cursor()
        
        cur.execute("""
            SELECT thread_id, title, payload_json, updated_at 
            FROM orchestration_v2_projection_threads 
            ORDER BY updated_at DESC
        """)
        rows = cur.fetchall()
        print(f"Total Threads: {len(rows)}\n")
        
        for r in rows:
            tid, title, payload_str, uat = r
            payload = json.loads(payload_str) if payload_str else {}
            
            created_by = payload.get("createdBy", "unknown")
            creation_source = payload.get("creationSource", "unknown")
            model = payload.get("modelSelection", {}).get("model", "unknown")
            is_subagent = bool(payload.get("lineage", {}).get("parentThreadId"))
            parent_id = payload.get("lineage", {}).get("parentThreadId")
            
            # Check if this thread has an active automated schedule or script
            # Look at title or payload for automation
            is_automated = (created_by == "agent" or creation_source in ["mcp", "subagent"] or is_subagent)
            automation_tag = "[AUTOMATED SUBAGENT]" if is_automated else "[MANUAL USER CHAT]"
            
            clean_title = (title or "Untitled").split("\n")[0].split("\r")[0][:60]
            
            print(f" * {automation_tag} {clean_title}")
            print(f"   ID: {tid[:36]}")
            print(f"   Source: {creation_source} | Creator: {created_by} | Model: {model}")
            print(f"   Updated: {uat} | Parent: {parent_id[:24] if parent_id else 'None'}")
            print()
            
        conn.close()
    except Exception as e:
        print("Error reading db:", e)
