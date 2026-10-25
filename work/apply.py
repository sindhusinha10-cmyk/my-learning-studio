#!/usr/bin/env python3
"""Apply literal text replacements to a page, whatever its line wrapping.

    python3 work/apply.py PAGE PAIRS.py

PAIRS.py defines REPL, a list of (old, new). Each old string is matched with any
run of whitespace where it contains a space, and with either form of apostrophe,
because the sources are hard wrapped and use typographic apostrophes. A pair
that matches nothing is reported and the file is not written, so a partial edit
cannot be left behind.
"""
import importlib.util
import re
import sys


def load(path):
    spec = importlib.util.spec_from_file_location('pairs', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.REPL


def pattern(old):
    parts = re.split(r"(\s+|['\u2019])", old)
    out = []
    for part in parts:
        if not part:
            continue
        if part.isspace():
            out.append(r'\s+')
        elif part in ("'", '\u2019'):
            out.append(r"['\u2019]")
        else:
            out.append(re.escape(part))
    return re.compile(''.join(out))


def main(page, pairs_file):
    src = open(page, encoding='utf-8').read()
    ok, miss = [], []
    for old, new in load(pairs_file):
        m = pattern(old).search(src)
        (ok if m else miss).append((old, new))
    if miss:
        print(f'{len(miss)} not found in {page}:')
        for old, _ in miss:
            print('   ', old[:90])
        sys.exit(1)
    for old, new in ok:
        src = pattern(old).sub(lambda m: new, src, count=1)
    # A later pair may have consumed the text an earlier pair was to replace,
    # so each replacement is verified before the file is written.
    lost = [new[:60] for _, new in ok if pattern(new).search(src) is None]
    if lost:
        print('applied out of order, did not land:')
        for item in lost:
            print('   ', item)
        sys.exit(1)
    open(page, 'w', encoding='utf-8').write(src)
    print(f'applied {len(ok)} replacement(s) to {page}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
