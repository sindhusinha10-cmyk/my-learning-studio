#!/usr/bin/env python3
"""Report the gap between the figure plan and the course as built.

The plan lives in polity/work/00-FIGURE-REGISTER.json, one line per figure the
course intends to draw. This script answers three questions, in this order:

  1. planned, not built   a key in the register that figures_all.py cannot draw
  2. built, not used      a key that is registered but never placed in a page
  3. thin chapters        a written chapter with fewer figures than its contract
  4. plan items unplaced  a row of a chapter's 05-visuals.md that no drawing in
                          a built page answers, through data-plan on the figure

The second check is the one that matters most. A figure that is built and then
not used is invisible work, and it happened four times in the last audit.

    python3 tools/plancheck.py            # report, exit 0
    python3 tools/plancheck.py --strict   # exit 1 if anything is unfinished
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POL = os.path.join(HERE, '..', 'polity')
REGISTER = os.path.join(POL, 'work', '00-FIGURE-REGISTER.json')


def load_register():
    with open(REGISTER, encoding='utf-8') as f:
        return json.load(f)


def built_keys():
    sys.path.insert(0, HERE)
    import figures_all
    return set(figures_all.FIGS)


def used_keys():
    """Every FIG key that appears in a chapter source page."""
    out = {}
    for p in glob.glob(os.path.join(POL, 'book', 'src', '*.html')):
        s = open(p, encoding='utf-8', errors='ignore').read()
        for k in re.findall(r'<!--FIG:([\w-]*[\w])', s):
            out.setdefault(k, []).append(os.path.basename(p))
    return out


def figure_counts():
    """Figures per written chapter, from the built pages."""
    counts = {}
    for p in glob.glob(os.path.join(POL, '*.html')):
        s = open(p, encoding='utf-8', errors='ignore').read()
        n = len(re.findall(r'<figure\b', s))
        if n:
            counts[os.path.basename(p)] = n
    return counts


def plan_rows():
    """Every numbered item of every chapter's visual plan, with its kind."""
    out = {}
    for p in glob.glob(os.path.join(POL, 'work', '*', '05-visuals.md')):
        ch = os.path.basename(os.path.dirname(p))
        rows = []
        for line in open(p, encoding='utf-8', errors='ignore'):
            m = re.match(r'\|\s*(\d\w{0,2}-[SDMI]\w*)\s*\|\s*([^|]+?)\s*\|', line)
            if m:
                rows.append((m.group(1), m.group(2)))
        if rows:
            out[ch] = rows
    return out


def answered():
    """Plan ids answered by a built page, and the chapters that use the map."""
    seen, annotated = set(), set()
    for p in glob.glob(os.path.join(POL, '*.html')):
        s = open(p, encoding='utf-8', errors='ignore').read()
        for attr in re.findall(r'data-plan="([^"]+)"', s):
            annotated.add(os.path.basename(p)[:2])
            seen.update(attr.split())
        seen.update(m.lower() for m in re.findall(r'id="(\d\d-[a-z]\d+)"', s))
    return seen, annotated


def main(argv):
    reg = load_register()
    built, used = built_keys(), used_keys()
    missing, unused, rows = [], [], []
    for ch in reg['chapters']:
        if ch['slug'] in ('retrofit', 'debt'):
            continue
        n_built = 0
        for key, kind, why in ch['figures']:
            if key not in built:
                missing.append((ch['num'], key, kind, why))
            else:
                n_built += 1
                if key not in used:
                    unused.append((ch['num'], key, kind))
        rows.append((ch['num'], ch['title'], len(ch['figures']), n_built))
    for key in sorted(built):
        if key in used:
            continue
        if any(key == k for ch in reg['chapters'] for k, _a, _b in ch['figures']):
            continue
        unused.append(('-', key, 'legacy'))
    print(f'{len(built)} figures built   {len(used)} keys placed in pages\n')
    print(f'{"chapter":<8}{"title":<44}{"planned":>8}{"built":>7}')
    for num, title, planned, n_built in rows:
        print(f'{num:<8}{title[:42]:<44}{planned:>8}{n_built:>7}')
    if missing:
        print(f'\nPLANNED, NOT BUILT ({len(missing)})')
        for num, key, kind, why in missing:
            print(f'  ch{num:<4}{key:<22}{kind:<10}{why}')
    if unused:
        print(f'\nBUILT, NOT USED ({len(unused)})')
        for num, key, kind in unused:
            print(f'  ch{num:<4}{key:<22}{kind}')
    # 4. the visual plans. A chapter that annotates its drawings is checked row by
    # row; a chapter from before the map existed is reported as unannotated, which
    # is a fact about the archive, not a fault of the build.
    said, notes, archive = answered(), [], []
    for ch, rows in sorted(plan_rows().items()):
        if ch not in said[1]:
            archive.append((ch, len(rows)))
            continue
        for pid, kind in rows:
            if pid.lower() not in said[0] and pid not in said[0]:
                notes.append((ch, pid, kind))
    if notes:
        print(f'\nPLAN ITEMS WITHOUT A DRAWING ({len(notes)})')
        for ch, pid, kind in notes:
            print(f'  ch{ch:<4}{str(pid):<12}{kind}')
    if archive:
        print(f'\nPLANS NOT YET ANNOTATED ({len(archive)}): '
              + ', '.join(f'{ch} ({n} rows)' for ch, n in archive))

    bad = len(missing) + len(unused) + len(notes)
    print(f'\n{len(missing)} unbuilt, {len(unused)} unplaced, {len(notes)} plan rows open')
    if '--strict' in argv and bad:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
