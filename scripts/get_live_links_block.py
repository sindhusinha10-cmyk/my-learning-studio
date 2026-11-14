with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'<div style="font-weight: 700; color: #475569; margin-bottom: 0.25rem;">Live Textbook Files:</div>.*?</div>\s*</div>', text, re.DOTALL)
if m:
    print(m.group(0))

