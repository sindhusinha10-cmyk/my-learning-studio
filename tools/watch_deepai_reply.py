import os
import time
import hashlib

path = r"work\topics\history-modern\h16\COORDINATION-DEEPAI-KILO.md"
if not os.path.exists(path):
    print("File not found:", path)
    exit(1)

init_hash = hashlib.sha256(open(path, "rb").read()).hexdigest()
print(f"Listener active. Watching {path} for DeepAI reply...")

# Listen for up to 10 minutes
for i in range(120):
    time.sleep(5)
    current_hash = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if current_hash != init_hash:
        print("\n[+] DeepAI has replied in COORDINATION-DEEPAI-KILO.md!")
        with open(path, "r", encoding="utf-8") as f:
            print("\n--- RESPONSE FROM DEEPAI ---")
            print(f.read())
        break
