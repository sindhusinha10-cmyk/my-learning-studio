#!/usr/bin/env python3
"""Punctuation guard for served surfaces and arbitrary repo paths.

House rule: U+2014 (em dash) and U+2013 (en dash) must not appear in prose,
Markdown, HTML, SVG, code, SQL, or logs.

Usage:
    python tools/nodash.py                         # check default served surfaces
    python tools/nodash.py "paper new nov" architecture  # recursively scan paths
"""
import os
import sys

EM = chr(0x2014)   # em dash
EN = chr(0x2013)   # en dash
BAD = {EM: 'EM DASH U+2014', EN: 'EN DASH U+2013'}

HERE = os.path.dirname(os.path.abspath(__file__))
POLITY = os.path.abspath(os.path.join(HERE, '..', 'polity'))

SURFACES = [
    '../subjects/polity/composite-visuals.html',
    '../subjects/polity/autonomous-creative-showcase.html',
]

SKIP_DIRS = {
    '.git', 'node_modules', '__pycache__', '.pytest_cache', '.cache',
    'dist', 'build', '.venv', 'venv', 'Python', '_gemini_backup', 'can_be_deleted',
}

TEXT_EXTENSIONS = {
    '.py', '.md', '.txt', '.html', '.htm', '.css', '.js', '.jsx', '.ts', '.tsx',
    '.mjs', '.cjs', '.json', '.sql', '.svg', '.xml', '.yml', '.yaml', '.toml',
    '.ini', '.cfg', '.sh', '.ps1', '.bat', '.csv', '.env', '.example',
}


class DashFound(Exception):
    pass


def _scan(text):
    found = []
    for i, ch in enumerate(text):
        if ch in BAD:
            lo = max(0, i - 30)
            hi = min(len(text), i + 30)
            excerpt = text[lo:hi].replace(chr(10), ' ')
            found.append((i, BAD[ch], excerpt))
    return found


def enforce(text, where, soft=False):
    """Raise (or return problems, when soft) if text carries an em/en dash."""
    hits = _scan(text)
    if not hits:
        return []
    problems = [f'{where}: {kind} at {pos}: ...{excerpt}...' for pos, kind, excerpt in hits]
    if soft:
        return problems
    raise DashFound('; '.join(problems))


def _is_text_file(path):
    _, ext = os.path.splitext(path)
    return ext.lower() in TEXT_EXTENSIONS


def _iter_target_files(targets):
    for raw in targets:
        abs_path = os.path.abspath(raw)
        if os.path.isfile(abs_path):
            yield raw, abs_path
        elif os.path.isdir(abs_path):
            for root, dirs, files in os.walk(abs_path):
                dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
                for fname in sorted(files):
                    fpath = os.path.join(root, fname)
                    if _is_text_file(fpath):
                        rel = os.path.relpath(fpath, os.getcwd())
                        yield rel, fpath
        else:
            yield raw, None


def _configure_stdio():
    """Ensure UTF-8 output with replacement on Windows cp1252 consoles."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            try:
                stream.reconfigure(encoding='utf-8', errors='replace')
            except Exception:
                pass


def main(argv):
    _configure_stdio()
    args = [a for a in argv[1:] if a != '--fix']
    if args:
        items = list(_iter_target_files(args))
    else:
        items = [(rel, os.path.abspath(os.path.join(POLITY, rel))) for rel in SURFACES]

    bad = 0
    checked = 0
    for label, path in items:
        if path is None or not os.path.isfile(path):
            print(f'  missing: {label}')
            bad += 1
            continue
        checked += 1
        try:
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
        except UnicodeDecodeError:
            continue
        hits = _scan(text)
        if hits:
            for pos, kind, excerpt in hits:
                print(f'  {label}: {kind} at {pos}')
                print(f'    ...{excerpt}...')
            bad += len(hits)
        elif not args:
            print(f'  {label}: clean')

    if bad:
        print(f'\n{bad} problem(s) across {checked} file(s). U+2013/U+2014 dashes are forbidden.')
        return 1
    print(f'\nno forbidden dashes across {checked} checked file(s)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
