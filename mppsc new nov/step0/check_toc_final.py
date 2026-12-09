import json
import os

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

with open(os.path.join(base, "toc.json"), 'r', encoding='utf-8') as f:
    toc = json.load(f)

print("=== TOC.JSON ANALYSIS ===")
print("Type:", type(toc).__name__)

if isinstance(toc, dict):
    toc_nodes = toc.get('toc', [])
    print(f"Total TOC entries: {len(toc_nodes)}")
    
    from collections import Counter
    titles = [n.get('title', '') for n in toc_nodes]
    title_counts = Counter(titles)
    dupes = {t: c for t, c in title_counts.items() if c > 1}
    
    print(f"Unique titles: {len(title_counts)}")
    print(f"Duplicate titles: {len(dupes)}")
    
    if dupes:
        print("\nTop 20 duplicate TOC titles:")
        for t, c in sorted(dupes.items(), key=lambda x: x[1], reverse=True)[:20]:
            print(f'  "{t[:60]}" x{c}')
    else:
        print("\n✅ NO DUPLICATE TOC TOPICS - each topic appears exactly once!")
    
    # Show first 10 TOC entries
    print("\n--- First 10 TOC entries ---")
    for n in toc_nodes[:10]:
        print(f"  [{n.get('level', '?')}] {n.get('title', 'NO TITLE')[:70]}")
        print(f"    book_id={n.get('book_id')}, sheet={n.get('sheet_start')}-{n.get('sheet_end')}, printed_label={n.get('printed_label')}")