lines = open('subjects/polity/hierarchical_catalog.py', encoding='utf-8').readlines()
for i, l in enumerate(lines):
    s = l.strip()
    if s.startswith('"01A":') or s.startswith('"01B":') or s.startswith('"01C":') or s.startswith('"02":'):
        print(f"Line {i+1}: {s}")
