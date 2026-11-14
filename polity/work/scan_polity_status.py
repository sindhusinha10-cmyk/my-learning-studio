import glob
import os
import re

files = sorted(glob.glob("polity/book/src/*.html"))
print(f"Total files: {len(files)}")
print(f"{'File':<36} | {'Words':<7} | {'SVGs':<4} | {'Figs':<4} | {'Title'}")
print("-" * 95)
total_words = 0
for f in files:
    with open(f, "r", encoding="utf-8", errors="ignore") as fp:
        c = fp.read()
    text = re.sub(r"<[^>]+>", " ", c)
    words = len(text.split())
    total_words += words
    svgs = len(re.findall(r"<svg\b", c, re.I))
    figs = len(re.findall(r"<figure\b", c, re.I))
    m = re.search(r"<title>(.*?)</title>", c, re.I | re.S)
    title = m.group(1).strip() if m else ""
    title = re.sub(r"\s+", " ", title)[:45]
    print(f"{os.path.basename(f):<36} | {words:<7} | {svgs:<4} | {figs:<4} | {title}")

print("-" * 95)
print(f"TOTAL POLITY WORDS: {total_words:,}")

