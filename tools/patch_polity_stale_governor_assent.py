import os
import re

def patch_chapter_16():
    path = "polity/book/src/16-supreme-court.html"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = r'<p>The chapter gives the reference of May 2025 and the matters of 2026 as they were\s+reported in October 2026, and a reader who uses it after the Article 143 reference is answered must read\s+the answer before 15\.2\.</p>'
    replacement = '<p>The chapter incorporates the historic five-judge advisory opinion in Special Reference No. 1 of 2025 (2025 INSC 1333, 20 November 2025) on presidential and gubernatorial assent under Article 200, confirming that courts cannot create deemed assent or impose rigid clocks under Article 142, while retaining limited judicial scrutiny over unexplained executive delay.</p>'

    if re.search(pattern, content):
        content = re.sub(pattern, replacement, content)
        print("Patched closing note in 16-supreme-court.html with regex")
    else:
        print("Regex match failed in 16-supreme-court.html")

    assert content.count('\u2014') == 0 and content.count('\u2013') == 0
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    patch_chapter_16()
