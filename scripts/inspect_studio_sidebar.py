with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
nav_items = re.findall(r'<div class="nav-item".*?>(.*?)</div>', text, re.DOTALL)
print(f"Total nav items in subjects/polity/blueprint-studio.html: {len(nav_items)}")
for n in nav_items[:15]:
    # clean tags
    clean = re.sub(r'<.*?>', ' ', n).strip()
    print("  -", ' '.join(clean.split()))

live_links = re.findall(r'<a href="(/polity/book/.*?)"', text)
print(f"Total live book links in sidebar: {len(live_links)}")
for l in live_links:
    print("  -", l)

