#!/usr/bin/env python3
"""Fail a page whose figure promises a linear transcript and does not carry one.

A drawing is not readable by everyone who has to read it. The book meets that
with three things, and `polity/audit/IMPLEMENTOR-HANDOFF-NEXT-02.md` section 6
asks for all three: a `<title>` naming the drawing, a `<desc>` describing it, and
a linear transcript in the page that carries the drawing's own text in the order
a reader would meet it.

`figcheck.py` checks the first two on a drawing. Nothing checked the third, and
two figures were shipped with no transcript at all: the auditor refused the two
stations, and the repair added the transcripts by hand. A hand repair is not a
rule. This is the rule.

A figure asks to be checked by carrying `data-transcript="required"` on its
`<figure>` tag. That is a promise, and this tool treats an unkept promise as a
failure:

    the figure must carry a `<title>`
    the figure must carry a non-empty `<desc>`
    a `<div class="transcript">` must follow the figure, and it must contain
    text once the markup is stripped

The tool reads the built pages in `polity/book/`, because the transcript is page
content and only the built page shows whether the marker and the transcript
survived the build.

    python3 tools/check_transcripts.py                  # every built page, exit 1 on a failure
    python3 tools/check_transcripts.py --selftest       # prove the rule on drawn pages
    python3 tools/check_transcripts.py --book DIR

Exit 0 clean, 1 a failure was found, 2 the tool could not run.

This is an implementor tool. It reads no Auditor instrument and writes nothing.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_BOOK = os.path.join(HERE, '..', 'polity', 'book')

FIGURE = re.compile(r'<figure\b[^>]*>.*?</figure>', re.S)
MARKED = re.compile(r'<figure\b[^>]*data-transcript="required"[^>]*>', re.S)
TRANSCRIPT = re.compile(r'<div\s+class="transcript"\s*>(.*?)</div>', re.S)
TAG = re.compile(r'<[^>]+>')
# whitespace a browser collapses to nothing: a transcript of spaces is not a transcript
BLANK = re.compile(r'^[\s\u00a0\u200b]*$')


def text_of(html):
    return re.sub(r'\s+', ' ', TAG.sub(' ', html)).strip()


def check_page(path):
    """Every marked figure on one page, and why it fails if it does."""
    with open(path, encoding='utf-8') as handle:
        source = handle.read()
    fails = []
    for mark in MARKED.finditer(source):
        start, tag = mark.start(), mark.group(0)
        # the figure that the marked tag opens, from the tag to its own close
        end = source.find('</figure>', start)
        if end < 0:
            fails.append((start, 'marked figure has no closing tag'))
            continue
        figure = source[start:end + len('</figure>')]
        name = re.search(r'data-slug="([^"]*)"', tag)
        label = name.group(1) if name else 'unsluggared figure'

        title = re.search(r'<title\b[^>]*>(.*?)</title>', figure, re.S)
        if not title or BLANK.match(title.group(1)):
            fails.append((start, '%s: marked for a transcript and has no <title>' % label))

        desc = re.search(r'<desc\b[^>]*>(.*?)</desc>', figure, re.S)
        if not desc or BLANK.match(desc.group(1)):
            fails.append((start, '%s: marked for a transcript and has no <desc>' % label))

        after = source[end + len('</figure>'):]
        nxt = re.match(r'\s*', after)
        body = after[nxt.end():] if nxt else after
        transcript = TRANSCRIPT.match(body)
        if not transcript:
            fails.append((start, '%s: promised data-transcript="required" and no '
                                 'div.transcript follows it' % label))
        elif BLANK.match(transcript.group(1)) or not text_of(transcript.group(1)):
            fails.append((start, '%s: has a transcript and it carries no text' % label))
    return fails


def run(book):
    pages = sorted(glob.glob(os.path.join(book, '*.html')))
    if not pages:
        print('check_transcripts: no pages under %s' % book, file=sys.stderr)
        return 2
    total = marked = bad = 0
    for path in pages:
        name = os.path.basename(path)
        with open(path, encoding='utf-8') as handle:
            source = handle.read()
        total += len(FIGURE.findall(source))
        marked += len(MARKED.findall(source))
        fails = check_page(path)
        if fails:
            bad += len(fails)
            print('\n%s  %d problem(s)' % (name, len(fails)))
            for _at, why in fails:
                print('  ' + why)
    print('\nTRANSCRIPTS: %d figure(s) on %d page(s), %d marked as requiring a transcript, '
          '%d problem(s)' % (total, len(pages), marked, bad))
    return 1 if bad else 0


# --------------------------------------------------------------------------
# The negative test. Two defects are drawn here rather than found in the tree,
# because a defect that exists once cannot be run again tomorrow. The control is
# the point: a tool that refuses the good page too has been broken, not tested.

GOOD_FIGURE = (
    '<figure class="fig" data-transcript="required" data-slug="selftest-good">'
    '<svg viewBox="0 0 100 100" role="img" aria-label="one box leading to another, with a number">'
    '<title>A good drawing</title><desc>A description long enough to be a description.</desc>'
    '<rect width="100" height="100"/></svg>'
    '<figcaption><b>A good drawing</b>. A caption.</figcaption>'
    '</figure>\n'
    '<div class="transcript"><p>The drawing read in order: one box, then the number.</p></div>\n'
)


def selftest():
    cases = [
        ('control', GOOD_FIGURE, None),
        ('no transcript', GOOD_FIGURE.replace(
            '<div class="transcript"><p>The drawing read in order: one box, then the number.</p></div>',
            '<p>Prose that is not a transcript.</p>'), 'no div.transcript follows it'),
        ('empty transcript', GOOD_FIGURE.replace(
            'The drawing read in order: one box, then the number.', ' '), 'carries no text'),
        ('no description', GOOD_FIGURE.replace(
            '<desc>A description long enough to be a description.</desc>', ''), 'has no <desc>'),
        ('no title', GOOD_FIGURE.replace('<title>A good drawing</title>', ''),
         'has no <title>'),
    ]
    page = os.path.join(HERE, '..', '.transcript-selftest.html')
    missed = 0
    try:
        for name, html, want in cases:
            with open(page, 'w', encoding='utf-8') as handle:
                handle.write('<!DOCTYPE html><html><body>' + html + '</body></html>')
            fails = check_page(page)
            seen = [why for _at, why in fails]
            if want is None:
                if seen:
                    print('CONTROL  refused, so the rules cannot be shown to fire: %s'
                          % '; '.join(seen))
                    return 2
                print('CONTROL  a marked figure with a transcript passes')
                continue
            if any(want in why for why in seen):
                print('SEEDED   %-16s refused: %s' % (name, [w for w in seen if want in w][0]))
            else:
                missed += 1
                print('MISSED   %-16s passed, reported: %s'
                      % (name, '; '.join(seen) or 'nothing'))
    finally:
        if os.path.exists(page):
            os.remove(page)
    seeded = len(cases) - 1
    print('SELFTEST: %d of %d seeded defects refused' % (seeded - missed, seeded))
    return 0 if not missed else 1


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--book', default=DEFAULT_BOOK)
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    return run(args.book)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
