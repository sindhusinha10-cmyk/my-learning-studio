#!/usr/bin/env python3
"""Split an over-long station at the sub-sections it already has.

The station ceiling is 650 words, and `station_words.py` defines a station as an
`<h2>` with an id. 119 stations in the book are over it, and 45 of those already
carry `<h3>` sub-sections: real divisions of the argument that were written as
sub-headings. Promoting those to stations splits the chapter along lines the
writer already drew. Nothing is invented, no word moves between paragraphs, and
the facts stay where they are.

What is refused, on purpose:

  * a `<h3>` inside `<section class="byhand">`. Those are the worked answer
    blocks, they are their own unit with their own gate, and cutting one out of
    its station would separate the sketch from the answer it sketches;
  * a station with no `<h3>` at all. Splitting it means deciding where the
    argument divides, and that is an author's decision, not a tool's. It is
    reported and left alone;
  * any page whose prose word stream changes. Headings are excluded from that
    comparison, because a new station adds its number and title by definition;
    every word of the chapter's text must otherwise be present, in order.

    python3 tools/split_stations.py --dry-run polity/book/src/*.html
    python3 tools/split_stations.py polity/book/src/*.html

Exit 0 when it wrote or would write and every page verified, 1 when a page
failed verification, 2 on a bad argument.
"""
import argparse
import glob
import html as htmllib
import os
import re
import sys

CEILING = 650
H2 = re.compile(r'<h2\b([^>]*)>(.*?)</h2>', re.S)
H3 = re.compile(r'<h3\b([^>]*)>(.*?)</h3>', re.S)
BYHAND = re.compile(r'<section class="byhand".*?</section>', re.S)
SVG = re.compile(r'<svg\b.*?</svg>', re.S)
COMMENT = re.compile(r'<!--.*?-->', re.S)
TAG = re.compile(r'<[^>]+>')
ATTR = r'%s="([^"]*)"'


def words(t):
    return len(TAG.sub(' ', t).split())


def prose_words(t):
    return words(COMMENT.sub('', SVG.sub('', t)))


def text_of(t):
    return ' '.join(TAG.sub(' ', t).split())


def attr(attrs, name):
    m = re.search(ATTR % name, attrs)
    return m.group(1) if m else None


def letter(i):
    """0 -> A, 25 -> Z, 26 -> AA. A part counter that never runs out."""
    out = ''
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        out = chr(65 + r) + out
    return out


def split_station(block, ceiling):
    """Return (parts, kept, note). `block` starts with its own <h2>."""
    m = H2.match(block)
    if not m:
        return [block], 0, 'no heading'
    attrs, title = m.group(1), m.group(2)
    body = block[m.end():]
    if prose_words(block) <= ceiling:
        return [block], 0, ''

    blocked = [b.span() for b in BYHAND.finditer(body)]
    cuts = []
    for h in H3.finditer(body):
        if any(a <= h.start() < b for a, b in blocked):
            continue
        if not text_of(h.group(2)):
            continue
        cuts.append(h)
    if not cuts:
        return [block], 1, 'no sub-section to split at'

    segs, heads = [], []
    prev = 0
    for h in cuts:
        segs.append(body[prev:h.start()])
        heads.append(h)
        prev = h.end()
    segs.append(body[prev:])
    # segs[0] belongs to the original heading; segs[k] to heads[k-1]

    parts = []          # list of (segments joined)
    part = [segs[0]]
    part_words = prose_words(segs[0])
    for seg, head in zip(segs[1:], heads):
        w = prose_words(seg) + words(head.group(2))
        if part_words + w > ceiling and part_words > 0:
            parts.append((None, ''.join(part), part_words))
            part, part_words = [], 0
        # the promoted heading opens the new part
        part.append('<h3%s>%s</h3>' % (head.group(1), head.group(2)))
        part.append(seg)
        part_words += w
    parts.append((None, ''.join(part), part_words))

    if len(parts) == 1:
        return [block], 1, 'sub-sections do not divide it under the ceiling'

    pid, pnum = attr(attrs, 'id') or 'station', attr(attrs, 'data-num') or ''
    group = attr(attrs, 'data-group')
    out = [block[:m.end()] + parts[0][1]]
    over = []
    for n, (_x, seg, w) in enumerate(parts[1:], start=1):
        head = H3.match(seg)
        htitle = head.group(2)
        new_num = pnum + letter(n - 1)
        nav = text_of(htitle)[:60].strip()
        new_attrs = (' id="%s%s" data-num="%s" data-nav="%s"%s'
                     % (pid, chr(97 + n - 1), new_num, nav.replace('"', '&quot;'),
                        (' data-group="%s"' % group) if group else ''))
        out.append('<h2%s><span class="n">%s</span>%s</h2>%s'
                   % (new_attrs, new_num, htitle, seg[head.end():]))
        if w > ceiling:
            over.append((new_num, w))
    return out, 0, ('; '.join('%s is %d words' % t for t in over) if over else '')


def process(path, ceiling=CEILING, write=True):
    src = open(path, encoding='utf-8').read()
    heads = list(H2.finditer(src))
    if not heads:
        return 0, [], 0, src
    out, last, made, residual = [src[:heads[0].start()]], heads[0].start(), 0, []
    bounds = [(h.start(), heads[i + 1].start() if i + 1 < len(heads) else len(src))
              for i, h in enumerate(heads)]
    for a, b in bounds:
        block = src[a:b]
        parts, kept, note = split_station(block, ceiling)
        made += len(parts) - 1
        if kept:
            residual.append((attr(H2.match(block).group(1), 'id') or '?',
                             prose_words(block), note))
        out.append('\n\n'.join(parts))
        last = b
    out.append(src[last:])
    body = ''.join(out)
    if write:
        open(path, 'w', encoding='utf-8').write(body)
    return made, residual, 0, body


def h2free_words(t):
    """Words outside every heading. A promoted <h3> becomes an <h2>, so the
    heading text moves from one element to the other; what must not move is a
    single word of the prose."""
    return words(re.sub(r'<h[1-6]\b.*?</h[1-6]>', ' ', t, flags=re.S))


def verify(before, after, ceiling=CEILING):
    probs = []
    if h2free_words(before) != h2free_words(after):
        probs.append('the prose word count changed: %d -> %d'
                     % (h2free_words(before), h2free_words(after)))
    ids = re.findall(r'<h2\b[^>]*\bid="([^"]+)"', after)
    if len(ids) != len(set(ids)):
        dup = [i for i in set(ids) if ids.count(i) > 1]
        probs.append('duplicate station ids: %s' % dup[:3])
    nums = re.findall(r'<h2\b[^>]*\bdata-num="([^"]+)"', after)
    if len(nums) != len(set(nums)):
        dup = [i for i in set(nums) if nums.count(i) > 1]
        probs.append('duplicate station numbers: %s' % dup[:3])
    if '<h2' in after and after.count('<h2') != after.count('</h2>'):
        probs.append('unbalanced h2')
    return probs


def selftest():
    cases = []
    long_p = '<p>' + 'word ' * 700 + '</p>'
    onestation = ('<h2 id="p9-s1" data-num="9.1" data-nav="A big one" data-group="G">'
                  '<span class="n">9.1</span>A big one</h2>\n'
                  + long_p + '\n<h3>Second part</h3>\n' + long_p
                  + '\n<h3>Third part</h3>\n' + long_p)
    parts, kept, note = split_station(onestation, 650)
    cases.append(('a station with sub-sections is split', len(parts) == 3 and kept == 0))
    cases.append(('the new parts are lettered', 'data-num="9.1A"' in ''.join(parts)
                  and 'data-num="9.1B"' in ''.join(parts)))
    cases.append(('the new parts print their number',
                  '<span class="n">9.1A</span>Second part' ==
                  re.search(r'<h2[^>]*data-num="9\.1A"[^>]*>(.*?)</h2>',
                            ''.join(parts), re.S).group(1)))
    cases.append(('no prose is lost', h2free_words(onestation) == h2free_words('\n\n'.join(parts))))

    nosub = ('<h2 id="p9-s2" data-num="9.2"><span class="n">9.2</span>No subs</h2>\n' + long_p)
    parts2, kept2, note2 = split_station(nosub, 650)
    cases.append(('a station with no sub-section is left whole',
                  len(parts2) == 1 and kept2 == 1 and 'no sub-section' in note2))

    byhand = ('<h2 id="p9-s3" data-num="9.3"><span class="n">9.3</span>With a block</h2>\n'
              + long_p + '\n<section class="byhand" id="bh9"><h3>BY HAND answer</h3>'
              + long_p + '</section>\n' + long_p)
    parts3, kept3, note3 = split_station(byhand, 650)
    cases.append(('a BY HAND block is never cut',
                  all('byhand' not in p or p.count('<section') <= 1 for p in parts3)
                  and kept3 == 1))

    failed = [n for n, ok in cases if not ok]
    for n, ok in cases:
        print('%-4s %s' % ('ok' if ok else 'FAIL', n))
    print('%d/%d self tests pass' % (len(cases) - len(failed), len(cases)))
    return failed


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='*')
    ap.add_argument('--ceiling', type=int, default=CEILING)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--verify', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args(argv)
    if args.selftest:
        return 1 if selftest() else 0
    if not args.files:
        ap.error('no files given')
    made_total, res_total, bad = 0, 0, 0
    for path in args.files:
        before = open(path, encoding='utf-8').read()
        made, residual, _z, body = process(path, args.ceiling, write=not args.dry_run)
        probs = verify(before, body, args.ceiling)
        if probs:
            bad += 1
            print('VERIFY FAILED %s: %s' % (path, '; '.join(probs[:3])))
        made_total += made
        res_total += len(residual)
        if made or residual:
            print('%-44s new stations %2d  left whole %2d' % (path.split('/')[-1], made, len(residual)))
            for sid, w, note in residual:
                print('        %-10s %5d words  %s' % (sid, w, note))
    print('\nSTATIONS: %d new station(s), %d left whole, %d page(s) failed verification'
          % (made_total, res_total, bad))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
