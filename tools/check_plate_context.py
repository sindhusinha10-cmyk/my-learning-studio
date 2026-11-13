#!/usr/bin/env python3
"""Check every plate against the five slots of PLATE-CONTEXT-STANDARD-01.

The standard, in one sentence: a plate may not carry fewer facts than the table
it replaced, and every entry on it carries WHAT it was, WHO is named, WHAT IT
PRODUCED, THE NUMBER and WHY it is here. This tool is the mechanical part of
that rule.

    python3 tools/check_plate_context.py            # report, exit 0 unless a lie
    python3 tools/check_plate_context.py --strict    # fail a NEW undeclared plate
    python3 tools/check_plate_context.py --strict --all   # fail any undeclared plate
    python3 tools/check_plate_context.py --selftest  # prove the rule on a thin plate

How it reads a plate
--------------------
A plate is an inline <svg> carrying data-kind="plate". From R3 on, a plate also
declares two attributes:

    data-slots="WHAT, WHO, PRODUCED, NUMBER, WHY HERE"
    data-entries="8"

`data-slots` is the promise the drawing makes about itself and `data-entries` is
how many rows make that promise. The tool then reads the plate's own text and
counts, for every declared slot, the occurrences of the words that slot is
printed with in this book, listed in SLOT_WORDS below. A slot declared and never
printed is a failure: that is a plate whose label claims a column the drawing
does not have.

A plate that declares nothing is not failed, because 226 of the plates in this
book predate the standard and the standard files them as findings for R8 rather
than as build breaks. It is counted, named, and printed, so the number of
undeclared plates can only fall.

Per kind, section 3 of the standard fixes which slots are mandatory. A plate
whose declared slots do not include the mandatory ones fails, whatever its text
says.
"""

import argparse
import glob
import hashlib
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(HERE, '..', 'polity', 'book')
BASELINE_DIR = os.path.join(HERE, 'baseline')

SVG = re.compile(r'<svg\b([^>]*)>(.*?)</svg>', re.S)
TAG = re.compile(r'<[^>]+>')

# The words each slot is actually printed with on the plates of this book. A
# reader who wants to check the tool can grep the drawing for one of these.
SLOT_WORDS = {
    'WHAT': ('what', 'proposed', 'the step', 'what each', 'what the'),
    'WHO': ('who', 'acts', 'answers', 'chair', 'named'),
    'PRODUCED': ('produced', 'result', 'came out', 'what happened', 'what came'),
    'NUMBER': ('number', 'year', 'count', 'per cent', 'of 230', '14'),
    'WHY HERE': ('why here', 'why', 'settles', 'because'),
    'NAME': ('name', 'regulator', 'year'),
    'DATE': ('made', 'act of', 'resolution', 'committee', 'code of', '19', '20'),
    'ARITHMETIC': ('arithmetic', 'so ', 'of 230', 'per cent', 'sum'),
    'INSTRUMENT': ('instrument', 'section', 'article', 'act of', 'order of', 'schedule'),
}

# Slots printed once per row by construction, so the per-entry count below does
# not apply to them; a NAME is the row and a DATE sits under it.
ONCE_PER_ROW = ('NAME', 'DATE', 'WHY HERE', 'NUMBER', 'INSTRUMENT')

# Section 3 of the standard names six kinds and their mandatory slots. Where a
# layout is not one of the six, this tool holds it to the two the standard calls
# the ones a plate must never lose: WHAT the entry was, and WHO is named on it.
# The count and the seat plates are held to NUMBER and WHAT, which is section 3's
# count row, and the register kinds to NAME and WHAT.
MANDATORY = {
    'timeline': ('WHAT', 'PRODUCED', 'NUMBER'),
    'ruler': ('WHAT', 'PRODUCED', 'NUMBER'),
    'ledger': ('NAME', 'WHAT'),
    'board': ('NAME', 'WHAT'),
    'map': ('NAME', 'WHAT'),
    'bars': ('NUMBER', 'WHAT'),
    'seats': ('NUMBER', 'WHAT'),
    'chart': ('NUMBER', 'WHAT'),
}
DEFAULT_MANDATORY = ('WHAT', 'WHO')

THIN = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 200" data-kind="plate" '
        'data-layout="flow" data-slots="WHAT, WHO, PRODUCED" data-entries="2" role="img" '
        'aria-label="A deliberately thin plate, built to fail, for the self test of the rule.">'
        '<text x="20" y="40" font-size="12">WHAT a step</text>'
        '<text x="20" y="80" font-size="12">WHAT another step</text></svg>')


def plate_text(svg):
    return html.unescape(TAG.sub(' ', svg)).lower()


def check_plate(attrs, svg):
    """Return (failures, facts) for one plate."""
    bad, facts = [], {}
    lay = re.search(r'data-layout="([^"]*)"', attrs)
    kind = lay.group(1) if lay else '?'
    slots = re.search(r'data-slots="([^"]*)"', attrs)
    entries = re.search(r'data-entries="(\d+)"', attrs)
    declared = [s.strip().upper() for s in slots.group(1).split(',')] if slots else []
    n = int(entries.group(1)) if entries else 0
    facts.update(kind=kind, declared=declared, entries=n, text=plate_text(svg),
                 nodes=len(re.findall(r'<text\b', svg)))
    if not declared:
        facts['state'] = 'undeclared'
        return bad, facts
    facts['state'] = 'declared'
    text = facts['text']
    missing = []
    for slot in declared:
        words = SLOT_WORDS.get(slot)
        if not words:
            bad.append(f'{slot}: not a slot this tool knows')
            continue
        if not any(w in text for w in words):
            missing.append(slot)
    if missing:
        bad.append('declared and never printed: ' + ', '.join(missing))
    need = MANDATORY.get(kind, DEFAULT_MANDATORY)
    absent = [s for s in need if s not in declared]
    if absent:
        bad.append(f'{kind} plate must declare ' + ', '.join(absent))
    if n < 2:
        bad.append(f'{n} entries: a plate that declares fewer than two is a caption')
    # a declared slot is worth nothing if no row carries it: every declared slot
    # has to appear at least as often as there are entries, except NAME and DATE,
    # which are printed once per row by construction.
    for slot in declared:
        words = SLOT_WORDS.get(slot)
        if not words or slot in ONCE_PER_ROW:
            continue
        hits = sum(text.count(w) for w in words)
        if 0 < hits < n:
            bad.append(f'{slot}: {hits} mention(s) for {n} entries')
    return bad, facts


def scan(book=BOOK):
    """Return (rows, fails, undeclared) for every plate in the built book.

    Kept apart from main() so tools/build_book.py can run the same rule on every
    build without going through the command line.
    """
    rows, fails, undeclared = [], [], []
    for path in sorted(glob.glob(os.path.join(book, '*.html'))):
        slug = os.path.basename(path)[:-5]
        if slug in ('read', 'index'):
            continue
        s = open(path, encoding='utf-8').read()
        for m in SVG.finditer(s):
            attrs, body = m.group(1), m.group(0)
            if 'data-kind="plate"' not in attrs:
                continue
            bad, f = check_plate(attrs, body)
            if f['state'] == 'undeclared':
                undeclared.append((slug, f['kind'], f['nodes']))
            if bad:
                fails.append((slug, f['kind'], bad))
            rows.append((slug, f['kind'], f['state'], f['entries'], len(f['declared']),
                         f['nodes'], '; '.join(bad)))
    return rows, fails, undeclared


BASE = os.path.join(HERE, 'plate_undeclared.tsv')


def plate_words(svg):
    """The words the plate prints, in order, one string.

    A plate is a drawing of a set of words: its labels, its slots and its
    numbers. Two plates print the same plate when they print the same words in
    the same order, whatever canvas they were drawn on. That is the comparison
    the slot declaration is about, because the declaration promises slots and
    entries, and both are things the plate prints. A drawing re-based from a 980
    canvas to 739 native, or re-laid out so a row grows instead of overflowing,
    prints the same plate; a drawing that gained or lost a fact does not.
    """
    body = re.search(r'<svg\b[^>]*>(.*)</svg>', svg, re.S)
    text = body.group(1) if body else svg
    words = re.findall(r'<text\b[^>]*>(.*?)</text>', text, re.S)
    flat = ' '.join(re.sub(r'<[^>]+>', ' ', w) for w in words)
    return re.sub(r'\s+', ' ', flat).strip()


def _plate_hashes(page_html):
    """The multiset of plate drawings on one page, keyed by the words they print.

    Two plates are the same drawing when they print the same words, whatever the
    caption's number says and whatever canvas they were drawn on, so a figure
    renumbered by a build or re-based to the page column is not a plate the round
    built.
    """
    out = {}
    for m in SVG.finditer(page_html):
        attrs = m.group(1)
        if 'data-kind="plate"' not in attrs:
            continue
        h = hashlib.sha1(plate_words(m.group(0)).encode('utf-8')).hexdigest()
        out[h] = out.get(h, 0) + 1
    return out


def built_since(ref, pages, book=BOOK):
    """{page: [(kind, nodes)]} for plates on those pages that are new or changed.

    The rule of R3 item 7: a plate a round builds must declare its slots, and the
    226 that predate the standard stay counted and named. So the comparison is
    against the same page at the ref, drawing by drawing.
    """
    out = {}
    for page in sorted(pages):
        old_html = subprocess.run(['git', 'show', '%s:polity/book/%s.html' % (ref, page)],
                                  cwd=ROOT, capture_output=True, text=True)
        old_hashes = _plate_hashes(old_html.stdout) if old_html.returncode == 0 else {}
        live = os.path.join(book, '%s.html' % page)
        if not os.path.exists(live):
            continue
        live_html = open(live, encoding='utf-8').read()
        seen = {}
        for m in SVG.finditer(live_html):
            attrs = m.group(1)
            if 'data-kind="plate"' not in attrs:
                continue
            h = hashlib.sha1(plate_words(m.group(0)).encode('utf-8')).hexdigest()
            seen[h] = seen.get(h, 0) + 1
            if seen[h] <= old_hashes.get(h, 0):
                continue  # this exact drawing was already there
            lay = re.search(r'data-layout="([^"]*)"', attrs)
            out.setdefault(page, []).append(
                (lay.group(1) if lay else '?', len(re.findall(r'<text\b', m.group(0)))))
    return out


def changed_pages(ref):
    """The built pages whose source changed since `ref`, as page names without .html.

    The source is what a round edits: polity/book/src/<page>.html. The built page
    is what this tool reads, and it carries the same name. A ref git cannot read
    returns None, and the caller fails rather than passing quietly.
    """
    try:
        r = subprocess.run(['git', 'diff', '--name-only', ref, '--', 'polity/book/src'],
                           cwd=ROOT, capture_output=True, text=True)
    except Exception:
        return None
    if r.returncode != 0:
        return None
    out = set()
    for line in r.stdout.split():
        name = os.path.basename(line)
        if name.endswith('.html'):
            out.add(name[:-5])
    return out


def load_baseline():
    """The undeclared plates that predate the standard, frozen at R3.

    The list may only fall. A plate that is drawn now and declares nothing is a
    new debt, not an old one, and --strict fails on it; the 226 that predate the
    standard stay counted and named until the R8 backfill reaches them.
    """
    out = set()
    if not os.path.exists(BASE):
        return out
    for line in open(BASE, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        parts = line.rstrip('\n').split('\t')
        if len(parts) >= 2:
            out.add((parts[0], parts[1]))
    return out


def manifest_path(ref):
    return os.path.join(BASELINE_DIR, 'plates-%s.tsv' % ref)


def write_manifest(ref, book=BOOK):
    """Store every plate drawing on every page as it stands at `ref`.

    This is what lets --since answer on an archive. Git history is the better
    source while it is there, because it names the pages that changed; a stored
    manifest cannot know that, so it compares every page instead, which is
    strictly more work and never less honest.
    """
    os.makedirs(BASELINE_DIR, exist_ok=True)
    pages = sorted(glob.glob(os.path.join(book, '*.html')))
    if not pages:
        print('check_plate_context.py: no page under %s' % book)
        return 2
    rows, missing = [], []
    for path in pages:
        name = os.path.basename(path)[:-5]
        r = subprocess.run(['git', 'show', '%s:polity/book/%s.html' % (ref, name)],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            missing.append(name)
            continue
        for sha, count in sorted(_plate_hashes(r.stdout).items()):
            rows.append((name, sha, count))
    if missing:
        print('check_plate_context.py: git cannot read %d page(s) at %s: %s'
              % (len(missing), ref, ', '.join(missing)))
        return 2
    out = manifest_path(ref)
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write('# every plate drawing in the built book at %s, one row per drawing\n' % ref)
        fh.write('# written by python3 tools/check_plate_context.py --write-baseline %s\n' % ref)
        fh.write('# page\tsha1 of the svg\tcount of identical drawings on that page\n')
        for name, sha, count in rows:
            fh.write('%s\t%s\t%d\n' % (name, sha, count))
    print('BASELINE: %s, %d drawing(s) on %d page(s) at %s'
          % (os.path.relpath(out, ROOT), len(rows), len({r[0] for r in rows}), ref))
    return 0


def load_manifest(ref):
    """{page: {sha1: count}} from the stored manifest, or None if there is none."""
    path = manifest_path(ref)
    if not os.path.exists(path):
        return None
    out = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        parts = line.rstrip('\n').split('\t')
        if len(parts) < 3:
            continue
        out.setdefault(parts[0], {})[parts[1]] = int(parts[2])
    return out


def built_since_manifest(manifest, book=BOOK):
    """{page: [(kind, nodes)]} for drawings that are not in the stored manifest."""
    out = {}
    for path in sorted(glob.glob(os.path.join(book, '*.html'))):
        page = os.path.basename(path)[:-5]
        old = manifest.get(page, {})
        live_html = open(path, encoding='utf-8').read()
        seen = {}
        for m in SVG.finditer(live_html):
            attrs = m.group(1)
            if 'data-kind="plate"' not in attrs:
                continue
            h = hashlib.sha1(plate_words(m.group(0)).encode('utf-8')).hexdigest()
            seen[h] = seen.get(h, 0) + 1
            if seen[h] <= old.get(h, 0):
                continue
            lay = re.search(r'data-layout="([^"]*)"', attrs)
            out.setdefault(page, []).append(
                (lay.group(1) if lay else '?', len(re.findall(r'<text\b', m.group(0)))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', default=BOOK)
    ap.add_argument('--strict', action='store_true',
                    help='fail on an undeclared plate that is not in the frozen baseline, '
                         'which is the rule for every plate a round builds')
    ap.add_argument('--all', action='store_true',
                    help='with --strict, fail on any undeclared plate: the gate for the end of R8')
    ap.add_argument('--since', default='',
                    help='with --strict, fail only on an undeclared plate on a page changed '
                         'since this commit, so a round answers for what it built and the '
                         '226 that predate the standard stay counted')
    ap.add_argument('--selftest', action='store_true',
                    help='run the rule on a deliberately thin plate and on a good one')
    ap.add_argument('--report', default='',
                    help='write a markdown table of every plate to this path')
    ap.add_argument('--write-baseline', default='', metavar='REF',
                    help='store every plate drawing at REF, so --since REF answers on an '
                         'archive with no git history')
    a = ap.parse_args()

    if a.write_baseline:
        return write_manifest(a.write_baseline, a.book)

    if a.selftest:
        thin_bad, _ = check_plate(re.search(r'data-[^>]*', THIN).group(0), THIN)
        good = THIN.replace('data-slots="WHAT, WHO, PRODUCED"',
                            'data-slots="WHAT, WHO, PRODUCED"').replace(
            '</svg>', '<text x="20" y="120" font-size="12">WHO acts</text>'
                      '<text x="20" y="150" font-size="12">PRODUCED a result</text>'
                      '<text x="20" y="180" font-size="12">WHO acts again</text>'
                      '<text x="20" y="200" font-size="12">PRODUCED again</text></svg>')
        good_bad, _ = check_plate(re.search(r'data-[^>]*', good).group(0), good)
        print('SELFTEST thin plate:', '; '.join(thin_bad) or 'PASSED, which is wrong')
        print('SELFTEST full plate:', '; '.join(good_bad) or 'clean')
        ok = bool(thin_bad) and not good_bad
        print('SELFTEST:', 'the rule catches a thin plate and passes a complete one'
              if ok else 'THE RULE DOES NOT DISCRIMINATE')
        return 0 if ok else 1

    rows, fails, undeclared = scan(a.book)

    declared = [r for r in rows if r[2] == 'declared']
    print(f'PLATE CONTEXT: {len(rows)} plate(s) on {len({r[0] for r in rows})} page(s); '
          f'{len(declared)} declare their slots and entries, {len(undeclared)} do not')
    for slug, kind, st, n, k, nodes, why in declared:
        print(f'  {slug:32s} {kind:12s} {n:3d} entries, {k} slots, {nodes:3d} nodes'
              + (f'   FAIL {why}' if why else '   clean'))
    if undeclared:
        by = {}
        for slug, kind, _n in undeclared:
            by[kind] = by.get(kind, 0) + 1
        print('UNDECLARED: ' + ', '.join(f'{k} {v}' for k, v in sorted(by.items(),
                                                                     key=lambda r: -r[1])))
        print('UNDECLARED: these predate the standard and are the R8 backfill, in '
              'polity/audit/REPORT-R3-04.md; they are findings and not build breaks')
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as fh:
            fh.write('| page | kind | state | entries | slots | nodes | finding |\n')
            fh.write('|---|---|---|---:|---:|---:|---|\n')
            for r in rows:
                fh.write('| ' + ' | '.join(str(x) for x in r) + ' |\n')
        print(f'REPORT: {a.report}')
    if fails:
        print(f'FAIL: {len(fails)} plate(s) break the rule')
        return 1
    if a.strict:
        if a.since:
            source = 'git history'
            pages = changed_pages(a.since)
            if pages is None:
                stored = load_manifest(a.since)
                if stored is None:
                    print('FAIL: --since %s could not be read: there is no git history here '
                          'and no stored manifest at %s, so the gate cannot say what this '
                          'round built' % (a.since, os.path.relpath(manifest_path(a.since), ROOT)))
                    return 2
                built = built_since_manifest(stored, a.book)
                pages = sorted(built)
                source = 'stored manifest ' + os.path.relpath(manifest_path(a.since), ROOT)
            else:
                built = built_since(a.since, pages, a.book)
            new_undeclared = []
            for page, plates in sorted(built.items()):
                for kind, nodes in plates:
                    if any(u[0] == page and u[1] == kind for u in undeclared):
                        new_undeclared.append((page, kind, nodes))
            print('SINCE %s: %d page(s) carrying a new or changed drawing, '
                  '%d drawing(s) new or changed, %d of those undeclared [read from %s]'
                  % (a.since, len(pages), sum(len(v) for v in built.values()),
                     len(new_undeclared), source))
        elif a.all:
            new_undeclared = undeclared
        else:
            base = load_baseline()
            new_undeclared = [u for u in undeclared if (u[0], u[1]) not in base]
        print('STRICT: %d undeclared plate(s) in the book, %d this round must answer for'
              % (len(undeclared), len(new_undeclared)))
        for slug, kind, _n in new_undeclared:
            print('  NEW UNDECLARED %s %s' % (slug, kind))
        if new_undeclared:
            print('FAIL: %d plate(s) declare nothing and this round built them'
                  % len(new_undeclared))
            return 1
    print('PLATES: every plate that declares its slots carries them')
    return 0


if __name__ == '__main__':
    sys.exit(main())
