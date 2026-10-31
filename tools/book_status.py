#!/usr/bin/env python3
"""The status file: one command, one table, and the commit it measured.

`polity/audit/GENERATED-STATUS-01.md` is generated and committed, and never hand
edited. From the commit that carries it, no report may quote a status number that
is not in this file.

    python3 tools/book_status.py > polity/audit/GENERATED-STATUS-01.md
    python3 tools/book_status.py --print          the same text, write nothing
    python3 tools/book_status.py --out X.md       another path

It re-implements no counter. Stations and words come from `station_words.py`,
the floor from `check_render.py`, declarations from `check_plate_context.py`,
abbreviations from `check_selfcontained.py`, and scene tokens from the source
pages, because `image_register.py` writes a picture register and counts no
token. If a number here disagrees with one of those tools, the tool wins and
this file is corrected.
"""
import argparse
import datetime
import glob
import os
import re
import statistics
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import check_plate_context as plc      # noqa: E402
import check_render as crn             # noqa: E402
import check_selfcontained as csc      # noqa: E402
import station_words as sw             # noqa: E402
import build_book as bb                # noqa: E402

BOOK = os.path.join(ROOT, 'polity', 'book')
SRC = os.path.join(BOOK, 'src')
OUT = os.path.join(ROOT, 'polity', 'audit', 'GENERATED-STATUS-01.md')


def commit():
    try:
        return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT,
                              capture_output=True, text=True).stdout.strip() or 'unknown'
    except Exception:
        return 'unknown'


def floor_by_page():
    """{page: (figures printed, drawn figures with a line under the floor)}."""
    out = {}
    for path in sorted(glob.glob(os.path.join(BOOK, '*.html'))):
        name = os.path.basename(path)[:-5]
        if name in ('index', 'read'):
            continue
        text = open(path, encoding='utf-8').read()
        # the display is resolved per figure by check_render, because the column
        # is set in rem and a byhand drawing is capped inside its own block
        figs, _lay = crn.page_figures(text)
        # every figure the page prints, drawing or raster, is a figure a reader
        # counts; the floor applies to the drawn ones, which are the svg figures
        blocks = len(re.findall(r'<figure\b', text))
        below = 0
        for _slug, svg, display, _bh in figs:
            runs, _un = crn.text_runs(svg, display)
            if any(size * display / vb < crn.FLOOR - 0.005 for _l, size, vb, _d in runs):
                below += 1
        out[name] = (blocks, below)
    return out


def plates_by_page():
    """{page: (plates, declared)} from check_plate_context."""
    out = {}
    rows, _fails, _undecl = plc.scan(BOOK)
    for page, _kind, state, _entries, _slots, _nodes, _why in rows:
        plates, declared = out.get(page, (0, 0))
        out[page] = (plates + 1, declared + (1 if state == 'declared' else 0))
    return out


def abbreviations_by_page():
    """{page: (used, expanded)} from check_selfcontained."""
    out = {}
    for path in sorted(glob.glob(os.path.join(BOOK, '*.html'))):
        name = os.path.basename(path)[:-5]
        if name in ('index', 'read'):
            continue
        row = csc.scan_page(path)
        out[name] = (row['used'], row['expanded'])
    return out


def display_numbers():
    """{page: the display number the book prints}, from the contents table."""
    return {slug: num for slug, num, _title, _state, _blurb in bb.BOOK}


def rows():
    floor = floor_by_page()
    plates = plates_by_page()
    abbr = abbreviations_by_page()
    nums = display_numbers()
    out = []
    for path in sorted(glob.glob(os.path.join(SRC, '*.html'))):
        name = os.path.basename(path)[:-5]
        opening, stations = sw.stations(path)
        words = [w for _sid, w, _t in stations]
        src_path = path
        src = open(src_path, encoding='utf-8').read()
        figs, below = floor.get(name, (0, 0))
        nplates, declared = plates.get(name, (0, 0))
        used, expanded = abbr.get(name, (0, 0))
        out.append({
            'page': name,
            'display': nums.get(name, ''),
            'stations': len(stations),
            'words': sum(words),
            'median': int(statistics.median(words)) if words else 0,
            'figures': figs,
            'below': below,
            'plates': nplates,
            'declared': declared,
            'scenes': len(re.findall(r'<!--SCENE:', src)),
            'toverify': len(re.findall(r'to verify', src, re.I)),
            'abbr_used': used,
            'abbr_expanded': expanded,
        })
    return out


def build_text():
    data = rows()
    head = ('| display | page | stations | words | median | figures | below floor | plates | '
            'declare | scene tokens | to verify | abbreviations | expanded |')
    sep = '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'
    body = '\n'.join(
        '| %s | %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |'
        % (r['display'], r['page'], r['stations'], r['words'], r['median'], r['figures'],
           r['below'], r['plates'], r['declared'], r['scenes'], r['toverify'], r['abbr_used'],
           r['abbr_expanded']) for r in data)
    totals = ('| | **%d page(s)** | **%d** | **%d** | | **%d** | **%d** | **%d** | **%d** | '
              '**%d** | **%d** | **%d** | **%d** |'
              % (len(data), sum(r['stations'] for r in data), sum(r['words'] for r in data),
                 sum(r['figures'] for r in data), sum(r['below'] for r in data),
                 sum(r['plates'] for r in data), sum(r['declared'] for r in data),
                 sum(r['scenes'] for r in data), sum(r['toverify'] for r in data),
                 sum(r['abbr_used'] for r in data), sum(r['abbr_expanded'] for r in data)))
    used = sum(r['abbr_used'] for r in data)
    exp = sum(r['abbr_expanded'] for r in data)
    return ('# Generated status, measured at `%s` on %s\n\n'
            '**Generated by `python3 tools/book_status.py`. Never hand edited.** From this\n'
            'commit, no report may quote a status number that is not in this file.\n\n'
            'One row per built page, and the display number is the one the book prints on it,\n'
            'so a chapter in parts (1.1, 1.2, 1.3; 3A, 3B, 3C; 7A, 7B, 7C) is one row per part,\n'
            'which is how the contents rail numbers it.\n\n'
            'Counters, and none of them re-implemented here: stations and words from\n'
            '`tools/station_words.py`, the floor from `tools/check_render.py`, declarations\n'
            'from `tools/check_plate_context.py`, abbreviations from\n'
            '`tools/check_selfcontained.py`. Scene tokens are counted from the source pages,\n'
            'because `tools/image_register.py` writes a picture register and counts no token.\n\n'
            % (commit(), datetime.date.today().isoformat())
            + head + '\n' + sep + '\n' + body + '\n' + totals + '\n\n'
            + 'ABBREVIATIONS: %d used across %d pages, %d expanded, %.0f per cent.\n'
            % (used, len(data), exp, (100.0 * exp / used) if used else 100.0))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=OUT)
    ap.add_argument('--print', dest='show', action='store_true')
    a = ap.parse_args(argv)
    text = build_text()
    if a.show:
        sys.stdout.write(text)
        return 0
    open(a.out, 'w', encoding='utf-8').write(text)
    print('STATUS: %s, measured at %s' % (os.path.relpath(a.out, ROOT), commit()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
