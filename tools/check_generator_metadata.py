import re

with open('economy/assets/source/generate_story_infographics.py', 'r', encoding='utf-8') as f:
    text = f.read()

for num in ['03', '04', '13', '14', '21', '23']:
    var_name = f'E{num}_P01_SVG'
    pos = text.find(var_name)
    if pos != -1:
        block = text[pos:pos+1000]
        t_m = re.search(r'<title[^>]*>(.*?)</title>', block, re.S)
        d_m = re.search(r'<desc[^>]*>(.*?)</desc>', block, re.S)
        t = t_m.group(1) if t_m else 'NONE'
        d = d_m.group(1) if d_m else 'NONE'
        print(f'{var_name}: Title="{t}" | Desc="{d}"')

