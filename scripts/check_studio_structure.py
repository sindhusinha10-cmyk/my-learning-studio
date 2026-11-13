with open("polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html", "r", encoding="utf-8") as f:
    text = f.read()

import re
# check some tags
matches = re.findall(r'data-subid=["\'](.*?)["\']', text)
print("data-subid count:", len(matches))
if matches:
    print("Sample:", matches[:5])

# Find class names
classes = re.findall(r'class=["\'](.*?)["\']', text)
from collections import Counter
c = Counter(classes)
print("Top classes:", c.most_common(15))

