with open('polity/work/ORDER-IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-01.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
sections = re.findall(r'##\s+[0-9]+\.\s+.*', text)
for s in sections:
    print(s)

