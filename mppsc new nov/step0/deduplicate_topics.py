import json
import os
from collections import defaultdict
from pathlib import Path

def deduplicate_subject_toc(subject_path, subject_name):
    """Deduplicate skeleton.json topics by title, merging multiple books into source_refs."""
    
    skel_path = os.path.join(base_dir, subject_path, "skeleton.json")
    toc_path = os.path.join(base_dir, subject_path, "toc.json")
    
    if not os.path.exists(skel_path):
        print(f"  SKIP: {subject_name} - skeleton.json not found")
        return None
    
    with open(skel_path, 'r', encoding='utf-8') as f:
        skel = json.load(f)
    
    nodes = skel.get('nodes', [])
    total_nodes = len(nodes)
    print(f"\n{'='*60}")
    print(f"Subject: {subject_name}")
    print(f"Total skeleton nodes: {total_nodes}")
    
    # Group by title
    title_groups = defaultdict(list)
    for node in nodes:
        title = node.get('title', '')
        title_groups[title].append(node)
    
    unique_titles = len(title_groups)
    duplicate_titles = {t: nodes_list for t, nodes_list in title_groups.items() if len(nodes_list) > 1}
    
    print(f"Unique titles: {unique_titles}")
    print(f"Duplicate titles: {len(duplicate_titles)}")
    print(f"Total duplicate entries (excess nodes): {total_nodes - unique_titles}")
    
    # Build deduplicated skeleton
    new_nodes = []
    topic_book_map = {}  # topic_title -> list of book info
    
    for title, nodes_list in sorted(title_groups.items(), key=lambda x: x[1][0].get('order', 999)):
        # Use first occurrence as canonical
        canonical = dict(nodes_list[0])
        
        # Collect all source books for this topic
        source_books = []
        for n in nodes_list:
            bid = n.get('book_id')
            if bid and bid not in [b.get('book_id') for b in source_books]:
                source_books.append({
                    'book_id': bid,
                    'sheet_start': n.get('sheet_start'),
                    'sheet_end': n.get('sheet_end'),
                    'printed_label': n.get('printed_label'),
                    'source': n.get('source'),
                })
        
        canonical['source_books'] = source_books
        canonical['book_source_count'] = len(source_books)
        canonical['consolidated_from'] = len(nodes_list)
        
        new_nodes.append(canonical)
    
    # Update skeleton
    skel['nodes'] = new_nodes
    skel['nodes_total'] = len(new_nodes)
    skel['nodes_covered'] = sum(1 for n in new_nodes if n.get('status') == 'COVERED')
    skel['nodes_gap'] = len(new_nodes) - skel['nodes_covered']
    
    # Write updated skeleton
    with open(skel_path, 'w', encoding='utf-8') as f:
        json.dump(skel, f, indent=2, ensure_ascii=False)
    
    print(f"  After dedup: {len(new_nodes)} nodes (removed {total_nodes - len(new_nodes)} duplicates)")
    
    # Show some examples of merged topics
    print(f"\n  Examples of merged topics:")
    shown = 0
    for title, nodes_list in sorted(toc_title_groups.items(), key=lambda x: len(x[1]), reverse=True)[:5]:
        books = set(n.get('book_id', 'unknown') for n in nodes_list)
        print(f"  '{title[:60]}' -> {len(nodes_list)} occurrences in {len(books)} books: {list(books)[:3]}")
        shown += 1
    
    return {
        'subject': subject_name,
        'before_nodes': total_nodes,
        'after_nodes': len(new_nodes),
        'removed': total_nodes - len(new_nodes),
        'unique_topics': unique_titles,
        'duplicate_titles': len(duplicate_titles),
    }

# Main execution
base_dir = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1"

subjects = [
    ("modern-history", "Modern History"),
    ("polity", "Polity"),
    ("economy", "Economy"),
    ("ancient-history", "Ancient History"),
    ("medieval-history", "Medieval History"),
    ("language", "Language"),
    ("exam", "Exam"),
    ("other", "Other"),
]

print("=" * 80)
print("TOPIC DEDUPLICATION ACROSS BOOKS")
print("=" * 80)

results = []
for subject_dir, subject_name in subjects:
    skel_path = os.path.join(base_dir, subject_dir, "skeleton.json")
    if os.path.exists(skel_path):
        result = deduplicate_subject_toc(subject_dir, subject_name)
        if result:
            results.append(result)
    else:
        print(f"\n{subject_name}: skeleton.json not found - skipping")

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
total_before = sum(r['before_nodes'] for r in results)
total_after = sum(r['after_nodes'] for r in results)
total_removed = sum(r['removed'] for r in results)
print(f"Total subjects processed: {len(results)}")
print(f"Total nodes before: {total_before}")
print(f"Total nodes after: {total_after}")
print(f"Total duplicates removed: {total_removed}")
print(f"Unique topics across all subjects: {sum(r['unique_topics'] for r in results)}")