import re, os

# Find all HTML files in economy/book/src/ and history/book/src/
html_files = []
for root_dir in ['economy/book/src', 'history/book/src']:
    for root, dirs, files in os.walk(root_dir):
        for f in files:
            if f.endswith('.html'):
                html_files.append(os.path.join(root, f))

print(f'Found {len(html_files)} HTML files')

total_fixes = 0
for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Scale font-size values in SVG style attributes by 1200/739 = 1.624
    def scale_font_size(match):
        value = float(match.group(1))
        new_value = round(value * 1.624, 1)
        return f'font-size: {new_value}px'
    
    # Replace font-size: Xpx with scaled value
    new_content = re.sub(r'font-size:\s*([\d.]+)px', scale_font_size, content)
    
    if new_content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        # Count actual changes by comparing
        old_count = len(re.findall(r'font-size:\s*[\d.]+px', original))
        new_count = len(re.findall(r'font-size:\s*[\d.]+px', new_content))
        changes = sum(1 for a, b in zip(original.split('\n'), new_content.split('\n')) if a != b)
        total_fixes += changes
        print(f'Fixed {filepath}: {changes} lines changed, {old_count} -> {new_count} font-size decls')

print(f'\nTotal font-size declarations fixed: {total_fixes}')
