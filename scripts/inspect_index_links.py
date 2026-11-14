with open('polity/book/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
links = re.findall(r'<a\s+href=["\'](.*?)["\']>(.*?)</a>', text)
print(f"Total links in polity/book/index.html: {len(links)}")
for href, label in links[:20]:
    clean_label = re.sub(r'<.*?>', '', label).strip()
    print(f"  - {href} : {clean_label}")

