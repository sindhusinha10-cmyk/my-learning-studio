with open('subjects/polity/app.py', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'@app\.get\(["\'](/api/free-models[^"\']*)["\']', text)
print('Routes in app.py matching free-models:', matches)
