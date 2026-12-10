import json
from collections import Counter

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

with open(base + "/skeleton.json", 'r', encoding='utf-8') as f:
    skel = json.load(f)

print("=== SKELETON.JSON ANALYSIS ===")
print("Type:", type(skel).__name__)
nodes = skel.get('nodes', [])
print("Total nodes:", len(nodes))

# Check for duplicate titles
titles = [n.get('title', '') for n in nodes]
title_counts = Counter(titles)
dupes = {t: c for t, c in title_counts.items() if c > 1}
print("Unique titles:", len(title_counts))
print("Duplicate titles:", len(dupes))
if dupes:
    print("Top 15 duplicates:")
    for t, c in sorted(dupes.items(), key=lambda x: x[1], reverse=True)[:15]:
        print(f'  "{t[:60]}" x{c}')
else:
    print("No duplicate titles found - all titles are unique!")

print()
print("Node keys sample:", list(nodes[0].keys()) if nodes else "empty")

# Check coverage stats
status_counts = C2(n.get('status', 'unknown') for n in nodes)
print("Status distribution:")
for s, c in status_counts.most_common():
    print(f"  {s}: {c}")

# Check source distribution
source_counts = C2(n.get('source', 'unknown') for n in nodes)
print("Source distribution:")
for s, c in source_counts.most_common():
    print(f"  {s}: {c}")

print()
print("Source book distribution:")
book_counts = C2(n.get('book_id', 'unknown') for n in nodes)
print(f"Total unique books: {len(book_counts)}")
for b, c in book_counts.most_common(10):
    print(f"  {b}: {c} nodes")