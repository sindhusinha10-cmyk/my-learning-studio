import glob, re

target = '<div class="q-header">'

for path in glob.glob('economy/book/src/*.html'):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Fix SVG ampersands
    def fix_svg_amp(m):
        svg = m.group(0)
        return re.sub(r'&(?!(amp|lt|gt|quot|#\d+|#x[0-9a-fA-F]+);)', '&amp;', svg)

    text = re.sub(r'<svg\b.*?</svg\s*>', fix_svg_amp, text, flags=re.I|re.S)
    text = text.replace(target, '<h3>')

    # Fix unclosed h2 tags in line
    lines = text.splitlines(keepends=True)
    fixed_lines = []
    for line in lines:
        if '<h2>' in line and '</h2>' not in line:
            line = line.rstrip('\r\n') + '</h2>\n'
        fixed_lines.append(line)
    text = ''.join(fixed_lines)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

print("Batch repair complete.")

