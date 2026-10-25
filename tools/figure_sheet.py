#!/usr/bin/env python3
"""Put chosen drawings on one page as a PNG.

`render_figures.py` exports a whole chapter. This exports a selection, which is
what you want when the argument is "these six drawings make the same point".

    python3 tools/figure_sheet.py polity/figures/01-rooms.png \
        ch01-room1784 ch01-room1931 ch01-room1946 --title "THE ROOMS"

Needs `resvg_py` and `pillow`:
    pip install --quiet --target /tmp/vp pillow
    PYTHONPATH=/tmp/vp python3 tools/figure_sheet.py ...
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures_all  # noqa: E402
import resvg_py  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

PAD, GAP, HEAD, COLS = 28, 26, 96, 2
INK, MUTE, PAPER = '#1b1f24', '#5e6b76', '#faf9f6'


def font(size, bold=False):
    from PIL import ImageFont
    for path in ('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if bold else ''),
                 '/usr/share/fonts/truetype/liberation/LiberationSans%s.ttf' % ('-Bold' if bold else '')):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def sheet(out, names, title='', subtitle=''):
    ims = []
    for name in names:
        if name not in figures_all.FIGS:
            sys.exit(f'no such figure: {name}')
        _t, svg, _c = figures_all.FIGS[name]()
        png = bytes(resvg_py.svg_to_bytes(svg_string=svg, zoom=1.0))
        ims.append(Image.open(io.BytesIO(png)).convert('RGB'))
    cols = min(COLS, len(ims))
    cw = max(im.width for im in ims)
    rows = [max(im.height for im in ims[r * cols:(r + 1) * cols])
            for r in range((len(ims) + cols - 1) // cols)]
    head = HEAD + (24 if subtitle else 0)
    w = PAD * 2 + cw * cols + GAP * (cols - 1)
    h = head + sum(rows) + GAP * (len(rows) - 1) + PAD
    page = Image.new('RGB', (w, h), PAPER)
    d = ImageDraw.Draw(page)
    if title:
        d.text((PAD, 24), title, fill=INK, font=font(24, bold=True))
    if subtitle:
        d.text((PAD, 56), subtitle, fill=MUTE, font=font(16))
    y = head
    for r, rh in enumerate(rows):
        x = PAD
        for c in range(cols):
            i = r * COLS + c
            if i >= len(ims):
                break
            page.paste(ims[i], (x, y))
            x += cw + GAP
        y += rh + GAP
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    page.save(out, optimize=True)
    return page.size


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    out, names = argv[1], [a for a in argv[2:] if not a.startswith('--')]
    title = subtitle = ''
    rest = [a for a in argv[2:] if a.startswith('--') or ' ' in a]
    for a in rest:
        if a.startswith('--title='):
            title = a.split('=', 1)[1]
        elif a.startswith('--sub='):
            subtitle = a.split('=', 1)[1]
    names = [n for n in names if not n.startswith('--') and n not in (title, subtitle)]
    size = sheet(out, names, title, subtitle)
    print(f'{len(names)} figures on {size[0]}x{size[1]} -> {out}')


if __name__ == '__main__':
    main(sys.argv)
