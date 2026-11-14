with open('subjects/polity/app.py', encoding='utf-8') as f:
    text = f.read()

import re
matches = list(re.finditer(r'@app\.get\(["\']/blueprint', text))
print('Count of blueprint decorators:', len(matches))
for m in matches:
    print(text[m.start():m.start()+200])
    print('---')
