import json
import os

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

# Read skeleton.json
with open(os.path.join(base, "skeleton.json"), 'r', encoding='utf-8') as f:
    skel = json.load(f)

print("=== SKELETON.JSON - TOPIC DEDUPLICATION STATUS ===")
nodes = skel.get('nodes', [])
print(f"Total skeleton nodes: {len(nodes)}")

# Group by title to check for duplicates
from collections import Counter
titles = [n.get('title', '') for n in nodes]
title_counts = Counter(titles)
dupes = {t: c for t, c in title_counts.items() if c > 1}
print(f"Unique titles: {len(title_counts)}")
print(f"Duplicate titles: {len(dupes)}")

if dupes:
    print("\nTop 20 duplicates:")
    for t, c in sorted(dupes.items(), key=lambda x: x[1], reverse=True)[:20]:
        print(f'  "{t[:60]}" x{c}')
else:
    print("✅ NO DUPLICATE TOPICS - each topic appears exactly once!")

print("\n--- Sample canonical topics (first 5) ---")
for n in nodes[:5]:
    print(f"  [{n.get('level', '?')}] {n.get('title', 'NO TITLE')[:70]}")
    print(f"    book_id={n.get('book_id')}, sheet={n.get('sheet_start')}-{n.get('sheet_end')}, source={n.get('source')}")
    sb = n.get('source_books', [])
    if sb:
        print(f"    source_books: {len(sb)} books covering this topic")
        for sb_item in sb[:3]:
            print(f"      - {sb_item.get('book_id')} sheets {sb_item.get('sheet_start')}-{sb_item.get('sheet_end')}")

print("\n--- Coverage stats ---")
cov = skel.get('coverage', {})
print(f"nodes_total: {cov.get('nodes_total')}")
print(f"nodes_covered: {cov.get('nodes_covered')}")
print(f"nodes_gap: {cov.get('nodes_gap')}")
print(f"status: {skel.get('acceptance_status')}")
print(f"is_accepted_toc: {skel.get('is_accepted_toc')}")
print(f"step2_status: {skel.get('step2_status')}")
print(f"holds: {skel.get('holds')}")