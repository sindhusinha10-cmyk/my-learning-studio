import json
import os

with open('polity/work/polity_master_blueprint_inventory.json', 'r', encoding='utf-8') as f:
    inv = json.load(f)

# Collect all markdown files in 01-blueprints
all_mds = []
for root, dirs, files in os.walk('subjects/polity/01-blueprints'):
    for file in files:
        if file.endswith('.md'):
            all_mds.append(os.path.join(root, file).replace('\\', '/'))

print(f'Total markdown files in 01-blueprints: {len(all_mds)}')

missing_parts = []
missing_chapters = []
missing_subtopics = []

for p in inv:
    pid = p['part_id'] # e.g. PART-1
    ptitle = p['part_title']
    chs = p['chapters']
    
    part_found = any(f'part-{pid.split("-")[-1].lower()}' in f.lower() and 'master' in f.lower() for f in all_mds)
    if not part_found:
        missing_parts.append((pid, ptitle))
        
    for ch in chs:
        cid = ch['chapter_id']
        ctitle = ch['chapter_title']
        subs = ch['subtopics']
        
        ch_slug = f"ch-{cid.lower()}"
        ch_found = any(ch_slug in f.lower() for f in all_mds)
        if not ch_found:
            missing_chapters.append((cid, ctitle))
            
        for s in subs:
            sid = s['sub_id']
            stitle = s['title']
            sub_slug = sid.lower().replace('.', '-')
            sub_slug_alt = sid.lower().replace('.', '_')
            sub_found = any(sub_slug in f.lower() or sub_slug_alt in f.lower() for f in all_mds)
            if not sub_found:
                missing_subtopics.append((sid, stitle, cid))

print(f'\nMissing Part Blueprints ({len(missing_parts)}):')
for mp in missing_parts:
    print('  -', mp)

print(f'\nMissing Chapter Blueprints ({len(missing_chapters)}):')
for mc in missing_chapters:
    print('  -', mc)

print(f'\nMissing Subtopic Blueprints ({len(missing_subtopics)} of 64):')
for ms in missing_subtopics:
    print('  -', ms)

