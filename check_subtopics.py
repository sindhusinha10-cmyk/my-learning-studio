import re
import os

base = r'F:\Code by Akshat\mppsc\subjects\polity\01-blueprints\canonical\part-01\ch-01a\subtopics'
files = [f'subtopic-01A.{i}.md' for i in range(1,6)]

for f in files:
    full_path = os.path.join(base, f)
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    em = content.count('\u2014')
    en = content.count('\u2013')
    verify = len(re.findall(r'\[VERIFY:[^\]]*\]', content))
    status = re.findall(r'\[STATUS:[^\]]*\]', content)
    title = re.search(r'# Subtopic Atom Blueprint: \[(.*?)\]', content)
    title_text = title.group(1) if title else 'unknown'
    print(f'{f}: em={em}, en={en}, VERIFY={len(verify)}, STATUS={len(status)} | {t[:70]}')