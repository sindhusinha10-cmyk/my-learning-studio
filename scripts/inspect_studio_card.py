with open('polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
# check first card
m = re.search(r'<article class="blueprint-card".*?</article>', text, re.DOTALL)
if m:
    print("Sample card preview (first 1000 chars):\n", m.group(0)[:1000])

