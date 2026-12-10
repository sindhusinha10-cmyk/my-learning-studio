import json
import os
from collections import defaultdict

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

# Read skeleton.json
with open(os.path.join(base, "skeleton.json"), 'r', encoding='utf-8') as f:
    skel = json.load(f)

print("=== SKELETON.JSON ANALYSIS ===")
print("Type:", type(skel).__name__)

nodes = skel.get('nodes', [])
print(f"Total nodes: {len(nodes)}")

# Group by title to find duplicates
title_groups = defaultdict(list)
for node in nodes:
    title = node.get('title', '')
    title_groups[title].append(node)

print(f"\nTotal unique titles: {len(title_groups)}")
print(f"\n=== DUPLICATE TITLES (appearing in multiple books) ===")
dupes = {t: nodes_list for t, nodes_list in title_groups.items() if len(nodes_list) > 1}
print(f"Number of duplicate titles: {len(dupes)}")

# Sort by number of occurrences
sorted_dupes = sorted(dupes.items(), key=lambda x: len(x[1]), reverse=True)
for title, node_list in sorted_dupes[:20]:
    books = set()
    for n in node_list:
        books.add(n.get('book_id', 'unknown'))
    print(f"\n'{title[:60]}' appears {len(node_list)} times in books: {list(books)[:5]}")
    for n in node_list[:3]:
        print(f"   - book_id={n.get('book_id')}, sheet={n.get('sheet_start')}-{n.get('sheet_end')}, printed_label={n.get('printed_label')}, source={n.get('source')}")

print("\n" + "="*80 + "\n")

# Check TOC nodes specifically
toc_nodes = [n for n in nodes if n.get('kind') != 'gap']
print(f"Total non-gap nodes: {len(toc_nodes)}")
toc_title_groups = defaultdict(list)
for node in toc_nodes:
    title = node.get('title', '')
    toc_title_groups[title].append(node)

toc_dupes = {t: nodes_list for t, nodes_list in toc_title_groups.items() if len(nodes_list) > 1}
print(f"Duplicate TOC titles: {len(toc_dupes)}")
sorted_toc_dupes = sorted(toc_dupes.items(), key=lambda x: len(x[1]), reverse=True)
for title, node_list in sorted_toc_dupes[:15]:
    books = set()
    for n in node_list:
        books.add(n.get('book_id', 'unknown'))
    print(f"\n'{title[:60]}' appears {len(node_list)} times in books: {list(books)[:5]}")