with open('polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
header_match = re.search(r'<header.*?</header>', text, re.DOTALL)
if header_match:
    print(header_match.group(0)[:1000])

# check if there are links to book chapters
book_links = re.findall(r'href=["\'](/polity/book/.*?)["\']', text)
print("Book links in POLITY-MASTER-BLUEPRINT-STUDIO.html:", len(book_links))

