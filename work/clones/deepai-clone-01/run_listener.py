import os
import time
import hashlib
import re

staging_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "STAGING-H20-SEC1.html"))
print(f"[*] DeepAI Clone 01 Listener Active.")
print(f"[*] Watching: {staging_file}")
print("[*] Paste your DeepAI output into this file and save. The listener will automatically validate it.")

def get_hash(path):
    if not os.path.exists(path):
        return None
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

last_hash = get_hash(staging_file)

while True:
    time.sleep(2)
    current_hash = get_hash(staging_file)
    if current_hash != last_hash:
        print("\n[!] Change detected in STAGING-H20-SEC1.html!")
        last_hash = current_hash
        content = open(staging_file, "r", encoding="utf-8", errors="ignore").read()
        
        # Check for forbidden dashes
        dashes = re.findall(r"[\u2013\u2014]", content)
        if dashes:
            print(f"[-] ERROR: Found {len(dashes)} forbidden em-dashes/en-dashes! Please sanitize.")
        else:
            print("[+] Zero-dash invariant PASSED (0 em-dashes, 0 en-dashes).")
            
        # Check forbidden templates
        templates = re.findall(r"phase-(trigger|mech|mechanism|outcome|trap)", content)
        if templates:
            print(f"[-] WARNING: Found banned template classes: {set(templates)}")
        else:
            print("[+] Reader-first template compliance PASSED.")
            
        print(f"[+] File size: {len(content)} characters. Ready for Chief review.")
