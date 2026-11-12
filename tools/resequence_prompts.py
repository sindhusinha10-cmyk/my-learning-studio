import os
import shutil

prompts_dir = r"f:\Code by Akshat\mppsc\polity\prompts"

# 1. Read 03-elite-document.md, update header, and save as 28-elite-document.md
elite_src = os.path.join(prompts_dir, "03-elite-document.md")
elite_dst = os.path.join(prompts_dir, "28-elite-document.md")
if os.path.exists(elite_src):
    with open(elite_src, "r", encoding="utf-8") as f:
        c = f.read()
    c = c.replace("Chapter 03: “An Elite Document”?", "Chapter 28: “An Elite Document”?")
    c = c.replace("03 : “An Elite Document”?", "28 : “An Elite Document”?")
    with open(elite_dst, "w", encoding="utf-8") as f:
        f.write(c)
    os.remove(elite_src)
    print("Moved 03-elite-document.md -> 28-elite-document.md")

# 2. Read 04-mains-answer.md, update header, and save as 29-mains-answer.md
mains_src = os.path.join(prompts_dir, "04-mains-answer.md")
mains_dst = os.path.join(prompts_dir, "29-mains-answer.md")
if os.path.exists(mains_src):
    with open(mains_src, "r", encoding="utf-8") as f:
        c = f.read()
    c = c.replace("Chapter 04: Mains Answer Lab", "Chapter 29: Mains Answer Lab")
    c = c.replace("04 : Mains Answer Lab", "29 : Mains Answer Lab")
    with open(mains_dst, "w", encoding="utf-8") as f:
        f.write(c)
    os.remove(mains_src)
    print("Moved 04-mains-answer.md -> 29-mains-answer.md")

# 3. Remove 05-preamble.md since 03-preamble.md is now our canonical prompt
preamble_old = os.path.join(prompts_dir, "05-preamble.md")
if os.path.exists(preamble_old):
    os.remove(preamble_old)
    print("Removed redundant 05-preamble.md")
