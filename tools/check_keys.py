#!/usr/bin/env python3
"""The key gate: every keyed answer, set beside the sentence that states the fact.

The audit of chapter 01 part 3 found a key that answered a question wrongly while
the prose beside it was wrong in the same direction, and neither the year scan nor
the numeral scan could see it, because both numbers were present and in the
research. The only instrument that catches it is the pair: the key, and the
sentence in the station the key cites.

This gate does three things and reports, it does not judge:

  1. it lists every keyed answer in an exam station beside the sentence in the
     station the key cites that carries the same subject;
  2. it marks a pair DISAGREE when a number in the keyed answer is absent from
     that sentence, or when the same two numbers appear there attached to the
     opposite words (the 104 against 41 case);
  3. it checks every mains item the same way, against the whole page, because a
     mains question names its own facts.

    python3 tools/check_keys.py                      every page
    python3 tools/check_keys.py 01c-crown-and-transfer.html
"""
import argparse
import glob
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'polity', 'book', 'src')

PAIR_WORDS = ('elected', 'nominated', 'reserved', 'appointed', 'official')


def strip_tags(t):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))).strip()


def stations(src):
    """[(num, id, text)] for every station on the page."""
    out = []
    for m in re.finditer(r'<h2 id="([^"]+)" data-num="([\d.]+)"', src):
        start = m.start()
        nxt = src.find('<h2', m.end())
        chunk = src[start:nxt if nxt > 0 else len(src)]
        out.append((m.group(2), m.group(1), strip_tags(chunk)))
    return out


def exam_blocks(src):
    """[(station id, block html)] for every station that carries a drill list."""
    out = []
    for m in re.finditer(r'<h2 id="([^"]+)"', src):
        start = m.start()
        nxt = src.find('<h2', m.end())
        chunk = src[start:nxt if nxt > 0 else len(src)]
        if 'class="drill"' in chunk:
            out.append((m.group(1), chunk))
    return out


def items_of(block):
    """[(number, [(letter, text)])] from the first drill list."""
    m = re.search(r'<ol class="drill">(.*?)</ol>', block, re.S)
    if not m:
        return []
    out = []
    for n, li in enumerate(re.findall(r'<li>(.*?)</li>', m.group(1), re.S), 1):
        opts = [(l, strip_tags(t)) for l, t in
                re.findall(r'\(([a-d])\)\s*(.*?)(?=\([a-d]\)|$)', li, re.S)]
        out.append((n, strip_tags(li), opts))
    return out


def keys_of(block):
    """{item number: (letter, explanation, section)} from the key table."""
    out = {}
    for n, letter, rest in re.findall(
            r'<tr><td>(\d+)</td><td>\(([a-d])\)</td><td>(.*?)</td></tr>', block, re.S):
        sec = re.search(r'§\s*([\d.]+)', rest)
        out[int(n)] = (letter, strip_tags(rest), sec.group(1) if sec else '')
    return out


def nums(text):
    return re.findall(r'\b\d{1,4}\b', text)


def pairs_of(text):
    """[(number, following word)] so 41 elected and 104 nominated can be compared."""
    out = []
    for m in re.finditer(r'\b(\d{1,4})\b\s+([a-z]+)', text.lower()):
        if m.group(2) in PAIR_WORDS:
            out.append((m.group(1), m.group(2)))
    return out


def best_sentence(block_text, option_text):
    """The sentence in the cited station that shares most words with the option."""
    words = set(w for w in re.findall(r'[a-z]{4,}', option_text.lower()))
    best, score = '', 0
    for s in re.split(r'(?<=[.;])\s+', block_text):
        sc = len(words & set(re.findall(r'[a-z]{4,}', s.lower())))
        if sc > score:
            best, score = s, sc
    return best


def all_stations():
    """Every station in the book by data-num, so §2.3 can be checked from part 3.

    A key in part 3 cites the section that carries the fact, and half of those
    sections are in part 2 of the same chapter. The pair is only useful if the
    gate can follow the reference across the page it is printed on.
    """
    out = {}
    for p in sorted(glob.glob(os.path.join(SRC, '*.html'))):
        for num, _id, txt in stations(open(p).read()):
            out.setdefault(num, txt)
    return out


def check_page(path, verbose=True, global_st=None):
    src = open(path).read()
    st = dict(global_st or {})
    st.update({num: txt for num, _id, txt in stations(src)})
    pairs, bad = 0, []
    for sid, block in exam_blocks(src):
        items = items_of(block)
        keys = keys_of(block)
        if verbose:
            print('\n### %s · %s · %d items, %d keyed' %
                  (os.path.basename(path), sid, len(items), len(keys)))
        for n, item_text, opts in items:
            if n not in keys:
                continue
            letter, expl, sec = keys[n]
            chosen = dict(opts).get(letter, '')
            target = st.get(sec, '')
            sent = best_sentence(target, chosen + ' ' + expl) if target else ''
            pairs += 1
            why = ''
            if not chosen:
                why = 'key letter %s is not an option of this item' % letter
            elif not target:
                why = 'no station carries §%s' % (sec or '?')
            else:
                missing = [x for x in set(nums(chosen)) if x not in nums(target)]
                if missing:
                    why = 'number(s) %s in the keyed answer are not in §%s' % (','.join(missing), sec)
                else:
                    kp = set(pairs_of(chosen))
                    tp = set(pairs_of(sent))
                    clash = [(a) for a in kp if (a[0], a[1]) not in tp
                             and any(x[0] == a[0] for x in tp)]
                    if clash:
                        why = ('the number %s sits next to a different word in §%s'
                               % (clash[0][0], sec))
            if why:
                bad.append((sid, n, letter, chosen[:70], why))
            if verbose:
                print('  %2d %s  %-58s  %s' % (n, letter, chosen[:58], ('!! ' + why) if why else 'ok'))
    # mains items: check their numbers against the whole page
    whole = ' '.join(st.values())
    mains = 0
    for sid, block in exam_blocks(src):
        m = re.search(r'C · Mains.*?<ol[^>]*>(.*?)</ol>', block, re.S)
        if not m:
            continue
        for n, li in enumerate(re.findall(r'<li>(.*?)</li>', m.group(1), re.S), 1):
            text = strip_tags(li)
            mains += 1
            missing = [x for x in set(nums(text)) if x not in nums(whole)]
            if missing:
                bad.append((sid, 'M%d' % n, '', text[:60], 'numbers %s not on the page' % ','.join(missing)))
            if verbose:
                print('  M%-2d    %-72s %s' % (n, text[:70], ('!! numbers ' + ','.join(missing)) if missing else 'ok'))
    if verbose:
        print('\n  checked %d keyed answer(s) and %d mains item(s) on %s; %d pair(s) disagree.' %
              (pairs, mains, os.path.basename(path), len(bad)))
    return pairs, mains, bad


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('page', nargs='?')
    ap.add_argument('--quiet', action='store_true')
    a = ap.parse_args(argv)
    paths = ([os.path.join(SRC, a.page)] if a.page else
             sorted(glob.glob(os.path.join(SRC, '*.html'))))
    tp = tm = 0
    allbad = []
    GLOBAL = all_stations()
    for p in paths:
        if not os.path.exists(p):
            print('no such page: %s' % p)
            continue
        pairs, mains, bad = check_page(p, verbose=not a.quiet, global_st=GLOBAL)
        tp += pairs
        tm += mains
        allbad += [(os.path.basename(p),) + b for b in bad]
    print('\nSUMMARY: %d keyed answers and %d mains items checked; %d disagree.' %
          (tp, tm, len(allbad)))
    for row in allbad:
        page, sid, n, letter, chosen, why = (list(row) + [''] * 6)[:6]
        print('   %s · %s item %s %s: %s' % (page, sid, n, letter, why))
    return 0


if __name__ == '__main__':
    sys.exit(main())
