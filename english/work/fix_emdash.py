import sys

for filepath in [
    "f:/Code by Akshat/mppsc/english/blueprints/BLUEPRINT-ST02-SVA.md",
    "f:/Code by Akshat/mppsc/english/book/src/02-subject-verb-agreement.html",
]:
    with open(filepath, encoding="utf-8") as f:
        content = f.read()
    original = content
    content = content.replace("\u2014", "-").replace("\u2013", "-")
    if content != original:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Fixed: {filepath}")
    else:
        print(f"No em-dashes found in: {filepath}")