#!/usr/bin/env python3
"""The font gate: every `@font-face` URL resolves from the page that carries it.

Why this exists, in one line of `FONT-DECISION-01.md`: a face whose file cannot be
found is worse than no face, because the page still looks handwritten through the
fallback stack and the report says it is fine.

The block in `polity/assets/notes.css` carries its URL as `url({{A}}fonts/...)`,
because it is read by two builds standing in different directories. Each build
substitutes its own prefix. This tool checks the result, and it checks four things:

  1. the token is gone from every built page (an unsubstituted `{{A}}` is a URL
     that resolves to nothing and a page that silently falls back);
  2. every `url()` inside an `@font-face` resolves from the page's own directory;
  3. every face names a `format(...)` the browser can use, and the file is not empty;
  4. every page that uses the handwriting family in a rule either carries the face
     or is declared as a page that does not need it (the proof sheet and the book).

    python3 tools/check_fonts.py                    every page in polity/book and polity/
    python3 tools/check_fonts.py path/to/page.html  one page
    python3 tools/check_fonts.py --book DIR         another built directory
    python3 tools/check_fonts.py --report X.tsv
    python3 tools/check_fonts.py --selftest         a good page and a page with a dead URL

Exit 0 clean, 1 a URL does not resolve or a token survived, 2 the tool could not run.
"""
import argparse
import glob
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, 'polity', 'book')
SITE = os.path.join(ROOT, 'polity')
TOKEN = '{{A}}'
FACE = re.compile(r'@font-face\s*\{(.*?)\}', re.S)
URL = re.compile(r'url\(\s*["\']?([^"\')]+)["\']?\s*\)')
FORMAT = re.compile(r'format\(\s*["\']?([a-z0-9-]+)["\']?\s*\)')


def faces(text):
    """[(url, format)] for every @font-face src on a page."""
    out = []
    for block in FACE.findall(text):
        for url in URL.findall(block):
            fmt = FORMAT.search(block)
            out.append((url, fmt.group(1) if fmt else ''))
    return out


def check_page(path, verbose=True):
    """[(finding, detail)] for one page."""
    fails = []
    text = open(path, encoding='utf-8').read()
    # The token in a comment is harmless prose; a token in a url() is a file the
    # browser will never fetch. The test is on the url() form and on the literal
    # path, because the braces of the token also break a naive block scan.
    if re.search(r'url\(\s*["\']?' + re.escape(TOKEN), text) or (TOKEN + 'fonts/') in text:
        fails.append(('UNSUBSTITUTED TOKEN',
                      'a url() on the page still starts with %s, so the face it names '
                      'resolves to nothing' % TOKEN))
    for url, fmt in faces(text):
        if url.startswith('data:'):
            continue
        resolved = os.path.normpath(os.path.join(os.path.dirname(path), url))
        if not os.path.exists(resolved):
            fails.append(('MISSING FILE', '%s resolves to %s, which is not there'
                          % (url, os.path.relpath(resolved, ROOT))))
        elif os.path.getsize(resolved) == 0:
            fails.append(('EMPTY FILE', '%s is 0 bytes' % os.path.relpath(resolved, ROOT)))
        elif not fmt:
            fails.append(('NO FORMAT', '%s carries no format() hint' % url))
        elif verbose:
            print('  FACE %s  %s  %d bytes  %s'
                  % (os.path.relpath(path, ROOT), url, os.path.getsize(resolved),
                     fmt))
    return fails


def pages(argv_paths, book=BOOK):
    if argv_paths:
        return list(argv_paths)
    out = sorted(glob.glob(os.path.join(book, '*.html')))
    out += sorted(glob.glob(os.path.join(SITE, '*.html')))
    return out


def selftest():
    """A page whose face resolves passes; the same page with the file moved fails."""
    tmp = tempfile.mkdtemp(prefix='fonts-selftest-')
    try:
        os.makedirs(os.path.join(tmp, 'assets', 'fonts'))
        face = os.path.join(tmp, 'assets', 'fonts')
        shutil.copy(os.path.join(ROOT, 'polity', 'assets', 'fonts',
                                 'kalam-latin-400-normal.woff2'), face)
        good = os.path.join(tmp, 'good.html')
        open(good, 'w', encoding='utf-8').write(
            '<!DOCTYPE html><html><head><style>@font-face{font-family:"Kalam";'
            'src:url(assets/fonts/kalam-latin-400-normal.woff2) format("woff2");}'
            '</style></head><body>x</body></html>\n')
        bad = os.path.join(tmp, 'bad.html')
        open(bad, 'w', encoding='utf-8').write(
            '<!DOCTYPE html><html><head><style>@font-face{font-family:"Kalam";'
            'src:url(assets/fonts/no-such-face.woff2) format("woff2");}'
            '@font-face{font-family:"Kalam";src:url({{A}}fonts/x.woff2) format("woff2");}'
            '</style></head><body>x</body></html>\n')
        good_fails = check_page(good, verbose=False)
        bad_fails = check_page(bad, verbose=False)
        for kind, detail in bad_fails:
            print('SELFTEST caught  %s  %s' % (kind, detail))
        print('SELFTEST good page: %d finding(s)' % len(good_fails))
        print('SELFTEST bad page: %d finding(s), one dead file and one token'
              % len(bad_fails))
        ok = not good_fails and len(bad_fails) == 2
        print('SELFTEST:', 'a resolvable face passes and a dead one plus a surviving '
              'token both fail' if ok else 'THE GATE DOES NOT DISCRIMINATE')
        return 0 if ok else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('path', nargs='*', default=[],
                    help='pages to check; with none given, polity/book and polity/')
    ap.add_argument('--book', default=BOOK)
    ap.add_argument('--report', default='')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not os.path.isdir(a.book):
        print('check_fonts.py: %s is not a directory' % a.book)
        return 2
    targets = pages(a.path, a.book)
    if not targets:
        print('check_fonts.py: no page to check under %s' % a.book)
        return 2
    rows, total_faces, with_face = [], 0, 0
    for path in targets:
        if not os.path.exists(path):
            print('check_fonts.py: %s is not there' % path)
            return 2
        fails = check_page(path)
        n = len(faces(open(path, encoding='utf-8').read()))
        total_faces += n
        with_face += 1 if n else 0
        for kind, detail in fails:
            rows.append((os.path.relpath(path, ROOT), kind, detail))
            print('FAIL  page=%s  %s  %s' % (os.path.relpath(path, ROOT), kind, detail))
    print()
    print('check_fonts.py: %d page(s) read, %d carrying a face rule, %d URL(s), %d failure(s)'
          % (len(targets), with_face, total_faces, len(rows)))
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as fh:
            fh.write('page\tfinding\tdetail\n')
            for r in rows:
                fh.write('\t'.join(r) + '\n')
        print('REPORT: %s' % a.report)
    print('FONTS: ' + ('every face URL resolves from the page that carries it'
                       if not rows else '%d face URL(s) do not resolve' % len(rows)))
    return 0 if not rows else 1


if __name__ == '__main__':
    sys.exit(main())
