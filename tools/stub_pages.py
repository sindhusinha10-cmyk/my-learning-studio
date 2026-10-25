#!/usr/bin/env python3
"""Redirect stubs at the two addresses the recut retired.

Chapter 01 used to live at two URLs. It now lives at three, and every link written
between October 2025 and October 2026 points at the old pair. A stub is cheaper than a
broken link and more honest than a copy: it says where the page went, sends the browser on
without a click, and leaves one canonical address per part so a search engine does not index
the same text twice.

The site stubs keep the full shell, because tools/check_polity.py requires the doctype, the
viewport, the stylesheet, the script, a main element and the top navigation strip on every
page under polity/. A stub that failed the house checks would be a defect of the same kind
as the one it is fixing.

    python3 tools/stub_pages.py           # write the four stubs
    python3 tools/stub_pages.py --check   # report only
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
POLITY = os.path.join(ROOT, 'polity')

# old address, new address, what the old page now is
STUBS = [
    ('01-historical-background.html', '01a-trading-company.html',
     'Chapter 01 was recut into three parts in October 2026.',
     [('01a-trading-company.html', 'Part 1, 1600 to 1757'),
      ('01b-company-rule.html', 'Part 2, 1757 to 1857'),
      ('01c-crown-and-transfer.html', 'Part 3, 1857 to 1947')]),
    ('01b-crown-rule.html', '01c-crown-and-transfer.html',
     'The second half of Chapter 01 is now part 3 of three.',
     [('01a-trading-company.html', 'Part 1, 1600 to 1757'),
      ('01b-company-rule.html', 'Part 2, 1757 to 1857'),
      ('01c-crown-and-transfer.html', 'Part 3, 1857 to 1947')]),
]

PAGE = """<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>This page has moved | Polity Notes</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
<link rel="stylesheet" href="assets/notes.css">
</head>
<body>
<div class="readbar"></div>
<header class="topbar">
  <a class="brand" href="index.html"><b>Polity</b><span>Notes</span></a>
  <nav class="crumb" aria-label="Breadcrumb"><span class="sep">/</span>
    <a href="index.html#M1">Foundations</a><span class="sep">/</span><b>Moved</b></nav>
  <div class="spacer"></div>
  <nav class="toplinks"><a href="book/read.html"><b>Read</b></a><a href="book/index.html">Book</a>
    <a href="figures.html">Figures</a><a href="scenes.html">Scenes</a></nav>
</header>
<div class="shell">
<main>
<div class="hero">
  <div class="eyebrow">Moved</div>
  <h1>This page has been recut</h1>
  <p class="dek">{why} Nothing was cut: the text it held is in the parts below, and the
  browser will carry you to the first of them in a moment.</p>
</div>
<section>
<h2 id="newaddress">The three parts</h2>
<ul>
{links}
</ul>
<p>If the redirect does not fire, follow one of the links above. The old address is kept only
so that an older link still lands somewhere true.</p>
</section>
</main>
</div>
<script src="assets/notes.js"></script>
</body>
</html>
"""

BOOK = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Moved: {title}</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
<style>
body{{margin:0;background:#efece4;color:#14161b;font-family:Georgia,serif;line-height:1.62}}
.page{{max-width:34rem;margin:4rem auto;background:#fffdf9;padding:3rem;
      box-shadow:0 1px 24px rgba(0,0,0,.08)}}
h1{{font-size:1.6rem;margin:0 0 .6rem}}
a{{color:#33397f}}
</style>
</head>
<body>
<div class="page">
<h1>This page has moved</h1>
<p>{why} It is now <a href="{target}">{title}</a>, and the browser will carry you there in a
moment.</p>
<p><a href="index.html">All chapters</a></p>
</div>
</body>
</html>
"""


def site_stub(target, why, links):
    items = '\n'.join(f'<li><a href="{href}">{label}</a></li>' for href, label in links)
    return PAGE.format(target=target, why=why, links=items)


def book_stub(target, why, title):
    return BOOK.format(target=target, why=why, title=title)


def main(argv):
    check = '--check' in argv
    done = []
    for old, target, why, links in STUBS:
        path = os.path.join(POLITY, old)
        text = site_stub(target, why, links)
        done.append(('polity/' + old, len(text)))
        if not check:
            open(path, 'w', encoding='utf-8').write(text)
        book_old = os.path.join('book', old.replace('01-', '01a-') if old.startswith('01-')
                                else old)
        book_target = target
        bpath = os.path.join(POLITY, 'book', os.path.basename(book_old))
        title = dict((a, b) for a, b in links)[target]
        btext = book_stub(book_target, why, title)
        done.append(('polity/book/' + os.path.basename(book_old), len(btext)))
        if not check:
            open(bpath, 'w', encoding='utf-8').write(btext)
    for name, n in done:
        print(f'{"would write" if check else "wrote"} {name}  ({n} bytes)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
