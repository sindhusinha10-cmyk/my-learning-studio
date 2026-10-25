#!/usr/bin/env python3
"""Render the drawings in a built page to PNG files.

The site carries its figures as inline SVG, which is right for a web page and
useless for anyone who wants to look at the pictures: an SVG block is text, and
a file browser shows text. This takes a built page, pulls out every drawing,
rasterises it at 1:1, and writes one PNG per figure plus a contact sheet, so the
images exist as images.

    python3 tools/render_figures.py 19-centre-state-relations
    python3 tools/render_figures.py 01b-crown-rule --sheet polity/figures

Needs `resvg_py` and `pillow`. If they are missing it says so and stops, rather
than pretending to have rendered anything.
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'polity')
OUT = os.path.join(ROOT, 'polity', 'work', 'preview')
SVG = re.compile(r'<svg\b.*?</svg>', re.S)
FIG = re.compile(r'<figure\b.*?</figure>', re.S)


def caption(block):
    m = re.search(r'<figcaption>(.*?)</figcaption>', block, re.S)
    if not m:
        return ''
    text = re.sub(r'<[^>]+>', ' ', m.group(1))
    return ' '.join(text.split())


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    slug = sys.argv[1]
    sheet_path = None
    if '--sheet' in sys.argv:
        sheet_path = sys.argv[sys.argv.index('--sheet') + 1]

    try:
        import resvg_py
        from PIL import Image
    except ImportError as exc:
        sys.exit(f'cannot render: {exc}. Install resvg_py and pillow first.')

    page = os.path.join(SITE, slug + '.html')
    if not os.path.exists(page):
        sys.exit(f'no built page at {page}')
    html = open(page, encoding='utf-8').read()

    outdir = os.path.join(OUT, slug)
    os.makedirs(outdir, exist_ok=True)

    blocks = FIG.findall(html)
    images, rows = [], []
    for i, block in enumerate(blocks, 1):
        m = SVG.search(block)
        if not m:
            continue
        png = resvg_py.svg_to_bytes(svg_string=m.group(0), zoom=1.0)
        im = Image.open(io.BytesIO(bytes(png))).convert('RGB')
        name = f'{i:02d}.png'
        im.save(os.path.join(outdir, name))
        images.append(im)
        rows.append((name, im.width, im.height, os.path.getsize(os.path.join(outdir, name)),
                     caption(block)[:70]))
    print(f'{slug}: {len(images)} drawings rendered to {outdir}')
    for name, w, h, size, cap in rows:
        print(f'  {name}  {w}x{h}  {size/1024:6.1f} KB  {cap}')

    if sheet_path and images:
        cols = 2 if len(images) < 8 else 3
        width = 620
        thumbs = [im.resize((width, int(im.height * width / im.width))) for im in images]
        pad = 14
        row_h = []
        for r in range(0, len(thumbs), cols):
            row_h.append(max(t.height for t in thumbs[r:r + cols]))
        sheet = Image.new('RGB', ((width + pad) * cols + pad, sum(row_h) + pad * (len(row_h) + 1)),
                          (233, 229, 219))
        y = pad
        for r in range(0, len(thumbs), cols):
            for c, t in enumerate(thumbs[r:r + cols]):
                sheet.paste(t, (pad + c * (width + pad), y))
            y += row_h[r // cols] + pad
        if sheet_path.endswith('.png'):
            os.makedirs(os.path.dirname(sheet_path), exist_ok=True)
            sheet.save(sheet_path)
        print(f'  contact sheet {sheet.width}x{sheet.height} -> {sheet_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
