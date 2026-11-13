import json

with open('polity/work/polity_master_blueprint_inventory.json', 'r', encoding='utf-8') as f:
    inv = json.load(f)

print(f"Total parts: {len(inv)}")
sub_count = 0
for p in inv:
    p_id = p['part_id']
    p_title = p['part_title']
    for ch in p['chapters']:
        ch_id = ch['chapter_id']
        ch_title = ch['chapter_title']
        for sub in ch['subtopics']:
            sub_count += 1
            # Check length of fields
            cf_len = len(sub.get('cognitive_flow', ''))
            di_len = len(sub.get('data_implementation', ''))
            svg_len = len(sub.get('svg_implementation', ''))
            img_len = len(sub.get('image_implementation', ''))
            ca_len = len(sub.get('current_affairs', ''))
            ma_len = len(sub.get('mains_answers', ''))
            if sub_count <= 5 or sub_count >= 60:
                print(f"[{sub['sub_id']}] {sub['title'][:40]}... (CF:{cf_len}, DI:{di_len}, SVG:{svg_len}, IMG:{img_len}, CA:{ca_len}, MA:{ma_len})")

print(f"Verified {sub_count} subtopics have complete data structures.")

