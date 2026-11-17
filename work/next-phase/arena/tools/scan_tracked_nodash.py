#!/usr/bin/env python3
"""Inventory literal dash codepoints in tracked UTF-8 files, without reading ignored files."""
import os
from pathlib import Path
import subprocess

paths = subprocess.check_output(['git', 'ls-files', '-z']).split(b'\0')
tracked = text = skipped = unavailable = em = en = 0
hits = []
for name in filter(None, paths):
    tracked += 1
    path = Path(os.fsdecode(name))
    if not path.is_file() or path.is_symlink():
        unavailable += 1
        continue
    try:
        with path.open('rb') as stream:
            sample = stream.read(8192)
            if b'\0' in sample:
                skipped += 1
                continue
            stream.seek(0)
            data = stream.read()
        try:
            content = data.decode('utf-8')
        except UnicodeDecodeError:
            skipped += 1
            continue
    except OSError:
        unavailable += 1
        continue
    text += 1
    a, b = content.count('\u2014'), content.count('\u2013')
    em += a
    en += b
    if a or b:
        hits.append((str(path).encode('unicode_escape').decode('ascii'), a, b))
print('Scope: git-tracked regular UTF-8 files, literal codepoints; no ignored or untracked files.')
print('NUL-containing or non-UTF-8 files excluded; symlinks, missing and unreadable files separate.')
print(f'tracked={tracked} utf8={text} excluded_binary={skipped} unavailable={unavailable}')
print(f'files_with_dashes={len(hits)} em={em} en={en}')
print('--- path, em count, en count ---')
for path, a, b in hits:
    print(f'{path}\t{a}\t{b}')
raise SystemExit(1 if hits or unavailable else 0)
