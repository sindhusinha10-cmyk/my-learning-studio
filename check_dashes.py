import sys
from pathlib import Path

files = [
    "mppsc new nov/step0/server.py",
    "mppsc new nov/step3/explanation_scorer.py",
    "mppsc new nov/step3/tests/test_explanation_scorer.py",
    "mppsc new nov/prompts/master-ide-step0-to-step5-prompt.md",
    "mppsc new nov/prompts/explanation-quality-scorer-prompt.md",
]

em_dash = "\u2014"
en_dash = "\u2013"
found = False

for f in files:
    path = Path(f)
    if not path.exists():
        print(f"MISSING: {f}")
        continue
    content = path.read_text(encoding="utf-8", errors="replace")
    if em_dash in content:
        print(f"FOUND EM-DASH in {f}")
        # Find line
        for i, line in enumerate(content.splitlines(), 1):
            if em_dash in line:
                print(f"  Line {i}: {line[:100]}")
        found = True
    if en_dash in content:
        print(f"FOUND EN-DASH in {f}")
        for i, line in enumerate(content.splitlines(), 1):
            if en_dash in line:
                print(f"  Line {i}: {line[:100]}")
        found = True
    if em_dash not in content and en_dash not in content:
        print(f"OK: {f}")

if not Path("mppsc new nov/step0/server.py").exists():
    print("Note: Files have spaces in path, using glob")
    
print("Done")