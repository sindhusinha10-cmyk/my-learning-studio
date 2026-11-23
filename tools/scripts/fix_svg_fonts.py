import re, os, glob

# Find all HTML files in economy/book/src/
html_files = []
for root, dirs, files in os.walk('economy/book/src'):
    for f in files:
        if f.endswith('.html'):
            html_files.append(os.path.join(root, f))

print(f'Found {len(html_files)} HTML files')

total_fixes = 0
for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Find all font-size="NN" values and scale them by 1200/739 = 1.624
    # SVG uses font-size="NN" (unitless, user units), not font-size: NNpx (CSS)
    def scale_font_size(match):
        value = float(match.group(1))
        new_value = round(value * 1.624, 1)
        return f'font-size="{new_value}"'
    
    # Replace font-size="NNpx" with scaled value (unitless SVG attribute)
    new_content = re.sub(r'font-size="([\d.]+)"', scale_font_size, content)
    
    if new_content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        old_count = len(re.findall(r'font-size="[\d.]+"', original))
        new_count = len(re.findall(r'font-size="[\d.]+"', new_content))
        total_fixes += abs(old_count - new_count)
        print(f'Fixed {filepath}: {old_count} -> {new_count} font-size declarations')

print(f'\nTotal font-size fixes: {total_fixes}')
