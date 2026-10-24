#!/usr/bin/env python3
"""Draw every glyph in figkit.GLYPHS on one sheet, with its name.

    PYTHONPATH=/tmp/vp python3 tools/icon_sheet.py polity/figures/glyphs.png
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figkit as F  # noqa: E402
import resvg_py  # noqa: E402
from PIL import Image  # noqa: E402

CELL, COLS = 128, 8


def main(argv):
    out = argv[1] if len(argv) > 1 else 'polity/figures/glyphs.png'
    names = sorted(F.GLYPHS)
    rows = (len(names) + COLS - 1) // COLS
    parts = []
    for i, name in enumerate(names):
        r, c = divmod(i, COLS)
        x, y = c * CELL + 24, r * CELL + 24
        parts.append(F.rect(x - 12, y - 12, CELL - 12, CELL - 12, 'white', '#e2ded5', 8, sw=1))
        parts.append(F.icon(name, x, y, 64, '#1f3b57', None))
        parts.append(F.text(x, y + 86, name, 12, '#1b1f24'))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {COLS * CELL} {rows * CELL}" '
           f'width="{COLS * CELL}" height="{rows * CELL}"><rect width="100%" height="100%" '
           f'fill="#faf9f6"/>' + ''.join(parts) + '</svg>')
    png = resvg_py.svg_to_bytes(svg_string=svg, zoom=1.0)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    Image.open(io.BytesIO(bytes(png))).convert('RGB').save(out)
    print(f'{len(names)} glyphs -> {out}')


if __name__ == '__main__':
    main(sys.argv)
