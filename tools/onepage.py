#!/usr/bin/env python3
"""Make one chapter into a single file that can be read anywhere.

The site normally serves a page with `assets/notes.css` beside it. Open the page
on its own, without that stylesheet, and the drawings lose their full width and
the captions lose their type: the page is legible but the figures are not, which
is exactly the state a reviewer complained about.

This script inlines the stylesheet, drops the site chrome that cannot work
without its neighbours (the top bar links, the contents rail script), and writes
one file that renders the same wherever it is opened.

    python3 tools/onepage.py 19-centre-state-relations /tmp/ch19.html
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'polity')


def build(slug, out):
    page = os.path.join(SITE, slug + '.html')
    css_path = os.path.join(SITE, 'assets', 'notes.css')
    html = open(page, encoding='utf-8').read()
    css = open(css_path, encoding='utf-8').read()

    # Inline the stylesheet in place of the link.
    html = html.replace('<link rel="stylesheet" href="assets/notes.css">',
                        '<style>\n' + css + '\n</style>')

    # Scripts belong to the site's navigation; a single page does not need them
    # and they would only fail on missing neighbours.
    html = re.sub(r'<script\b[^>]*>.*?</script>\s*', '', html, flags=re.S)

    # The reader shell collapses to one column without the rail.
    html = html.replace('<div class="readbar"></div>', '')
    html = re.sub(r'<button class="iconbtn"[^>]*>.*?</button>', '', html, flags=re.S)

    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(html)
    return out, len(html)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    path, size = build(sys.argv[1], sys.argv[2])
    print(f'wrote {path} ({size} bytes)')


def _unused():  # pragma: no cover
    pass
