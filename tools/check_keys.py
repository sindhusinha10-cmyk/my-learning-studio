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




# ---------------------------------------------------------------- the plate gate
# Added 29 October 2026, on the audit of chapter 01 part 2: "read every plate
# against the sentence it draws". For every plate on a page the gate takes each
# quantity the plate carries, finds the same quantity in the prose of the same
# station (in digits, in lakh and crore, or in words, because the prose writes
# "two crore eighty seven lakh" where the plate writes 28,700,000), and then
# compares the verb or the role word beside it in the two places. A quantity the
# station does not state, or a quantity that is paid in one place and retained in
# the other, is the pair the gate reports. That is the 1765 plate in one line.

VERBS = ('paid', 'retained', 'received', 'collected', 'kept', 'gave', 'cost',
         'spent', 'owed', 'granted', 'left')
ROLE_WORDS = PAIR_WORDS + VERBS

_ONES = ('', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine',
         'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen',
         'seventeen', 'eighteen', 'nineteen')
_TENS = ('', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy',
         'eighty', 'ninety')


def _words(n):
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + (' ' + _ONES[n % 10] if n % 10 else '')
    return str(n)


def _quantities(text):
    """[value] for every count on a plate or a page, years and articles dropped."""
    out = []
    for tok in re.findall(r'\d[\d,]{1,}', text):
        tok = tok.rstrip(',.')
        try:
            v = int(tok.replace(',', ''))
        except ValueError:
            continue
        if 1500 <= v <= 2100:
            continue          # a year, and the year is not this gate's business
        if v <= 12:
            continue          # an article number or a list position
        out.append((v, tok))
    return out


def _forms(v):
    """Every spelling of a value the prose might use instead of digits."""
    out = {str(v), f'{v:,}'}
    for unit, name in ((10000000, 'crore'), (100000, 'lakh')):
        if v % unit == 0 and 0 < v // unit < 100:
            out.add(f'{v // unit} {name}')
            out.add(f'{_words(v // unit)} {name}')
    if v >= 10000000:
        cr, rem = divmod(v, 10000000)
        if rem and rem % 100000 == 0:
            out.add(f'{cr} crore {rem // 100000} lakh')
            out.add(f'{_words(cr)} crore {_words(rem // 100000)} lakh')
    return out


def _in(text, words):
    """The first of `words` that appears in `text`, or an empty string."""
    low = text.lower()
    for w in words:
        if w in low:
            return w
    return ''


def _near(text, pos, words, reach=70):
    best, dist = '', 10 ** 6
    low = text.lower()
    for w in words:
        start = 0
        while True:
            i = low.find(w, start)
            if i < 0:
                break
            d = min(abs(i - pos), abs(i + len(w) - pos))
            if d < dist:
                best, dist = w, d
            start = i + 1
    return best if dist <= reach else ''


def _pct_words(text):
    """[(value, the words around it)] for every per cent claim on a plate."""
    out = []
    for m in re.finditer(r'([a-z ]{0,24}?)(\d+(?:\.\d+)?|[a-z]+)\s*(?:per cent|percent|%)',
                         text.lower()):
        tok = m.group(2).strip()
        try:
            v = float(tok)
        except ValueError:
            v = _NUMBER_WORDS.get(tok)
            if v is None:
                continue
        if 0 < v <= 100:
            out.append((v, text[max(0, m.start() - 40):m.end() + 20].replace('\n', ' ')))
    return out


_NUMBER_WORDS = {}
for _i in range(1, 100):
    _NUMBER_WORDS[_words(_i)] = _i
for _i in range(1, 20):
    _NUMBER_WORDS[_words(_i) + ' point five'] = _i + 0.5
_NUMBER_WORDS['half'] = 50


def plate_pairs(path, verbose=True):
    """Two low-noise pairs per plate: the percentage it claims, and the role word."""
    src = open(path).read()
    out = []
    for m in re.finditer(r'<h2 id="([^"]+)"', src):
        start = m.start()
        nxt = src.find('<h2', m.end())
        chunk = src[start:nxt if nxt > 0 else len(src)]
        prose = re.sub(r'<svg\b.*?</svg>', ' ', chunk, flags=re.S)
        prose = re.sub(r'<figure\b.*?</figure>', ' ', prose, flags=re.S)
        prose = strip_tags(prose)
        for k, fig in enumerate(re.findall(
                r'<figure\b.*?</figure>', chunk, re.S), 1):
            svgs = re.findall(r'<svg\b.*?</svg>', fig, re.S)
            if not svgs:
                continue
            plate = strip_tags(' '.join(svgs))
            capt = re.search(r'<figcaption>(.*?)</figcaption>', fig, re.S)
            capt = strip_tags(capt.group(1)) if capt else ''
            every = plate + ' ' + capt

            # 1. the percentage the plate claims against the ratio of its own numbers
            qs = [v for v, _t in _quantities(plate)]
            for v, ctx in _pct_words(every):
                ratios = []
                for x in qs:
                    for y in qs:
                        if x > y:
                            ratios.append(round(100.0 * y / x, 1))
                if ratios:
                    near = min(ratios, key=lambda r: abs(v - r))
                    # a percentage is flagged only when it is near enough to be the
                    # same division of the plate's own numbers and far enough to be
                    # wrong: that is "eight per cent" where the bars give 9.1
                    # a whole per cent is a rounding, so it is allowed to sit up to
                    # half a point from the exact ratio; a decimal claim is not
                    tol = 0.55 if float(v).is_integer() else 0.15
                    if tol < abs(v - near) <= 2.0:
                        out.append((m.group(1), k, '%g per cent' % v,
                                    'the plate states this and the ratio of its own numbers '
                                    'is %g per cent' % near))

            # 2. the role word in the label that carries the quantity, against the role
            #    word in the prose sentence that carries the same quantity. A label is
            #    the unit on a plate and a sentence is the unit in prose, so neither
            #    comparison can reach across into its neighbour.
            labels = [strip_tags(t) for t in re.findall(r'<text\b[^>]*>(.*?)</text>', fig, re.S)]
            sentences = re.split(r'(?<=[.;:])\s+', prose)
            for v, tok in _quantities(plate):
                lab = next((l for l in labels if tok in l), '')
                # a number that names a chapter, article, section, part or figure is a
                # pointer and not a count, and the audit was right that a gate which
                # reports one of those as a defect teaches a reader to ignore it
                before = lab[:lab.find(tok)].lower()[-18:] if tok in lab else ''
                if re.search(r'(chapter|article|section|part|figure|fig\.|schedule|annexure)\W*$', before):
                    continue
                pw = _in(lab, ROLE_WORDS)
                if not pw:
                    continue
                for f in sorted(_forms(v), key=len, reverse=True):
                    sent = next((x for x in sentences if f.lower() in x.lower()), '')
                    if sent:
                        pp = _in(sent, ROLE_WORDS)
                        if pp and pp != pw:
                            out.append((m.group(1), k, tok,
                                        'the label says "%s" and the sentence says "%s"'
                                        % (pw, pp)))
                        break
    if verbose:
        print('\nTHE PLATE AGAINST THE PROSE · %s' % os.path.basename(path))
        if not out:
            print('  every plate agrees with the prose of its own station: no percentage')
            print('  contradicts the numbers the plate prints, and no quantity is paid in')
            print('  the prose and retained on the plate.')
        for sid, k, tok, why in out:
            print('  %s plate %d: %s  %s' % (sid, k, tok, why))
    return out


BANK_TABLE = re.compile(r'<table\b.*?</table>', re.S)
BANK_ROW = re.compile(r'<tr\b.*?</tr>', re.S)
BANK_TH = re.compile(r'<th\b[^>]*>(.*?)</th>', re.S)
BANK_TD = re.compile(r'<td\b[^>]*>(.*?)</td>', re.S)
OPTION = re.compile(r'\((\d)\)')

# A reason carries the authority for its key, and the authority is one of four
# things: an article of the Constitution, a section or an Act, a Schedule, or a
# case. A case is named in prose ("stated in Kesavananda Bharati in 1973") and
# not always with a `v.`, so a pair of capitalised words counts, and a maxim
# counts because a maxim is the name of a doctrine in this book.
SOURCE_IN_REASON = re.compile(
    r'Article\s+\d+|\bSection\s+\d+|\bAct\b|\bSchedule\b|'
    r'\b[A-Z][a-zA-Z]+\s+[A-Z][a-zA-Z]+\b|\bquo warranto\b|\bmandamus\b|'
    r'\bcertiorari\b|\bhabeas corpus\b', re.I)


def _plain(cell):
    return ' '.join(re.sub(r'<[^>]+>', ' ', cell).split())


def bank_rows(src):
    """[dict] for every row of every printed table that carries an item.

    The question bank is a table and not a drill list: the tool read only
    `<ol class="drill">`, found none on the pages that print the bank, and
    reported zero keyed answers while the items sat in a table on the same page.
    A gate that reads one of the two forms and calls the other absent is
    reporting its own reading and not the book.

    Two shapes are printed. A UPSC or MPPSC row carries the question with its
    four options, the key and the reason in one row. A mock row is split: one
    table of questions and one table of keys, joined by the item id. Both are
    read here, and neither is guessed at.
    """
    out = []
    for table in BANK_TABLE.findall(src):
        heads = [_plain(h).lower() for h in BANK_TH.findall(table)]
        if not heads:
            continue
        col = {}
        for i, h in enumerate(heads):
            for name in ('item', 'chapter', 'key', 'why', 'question', 'marks'):
                if name in h and name not in col:
                    col[name] = i
        if 'question' not in col:
            continue
        for row in BANK_ROW.findall(table):
            cells = BANK_TD.findall(row)
            if len(cells) <= col['question']:
                continue
            get = lambda k: cells[col[k]] if k in col and col[k] < len(cells) else ''
            item = _plain(get('item'))
            question = _plain(get('question'))
            if not item:
                # a mains row prints its id at the head of the question, as
                # "M-01 · The doctrine ...", because the table has no item column
                head = re.match(r'([A-Z]{1,2}-\d+)\s*·', question)
                if head:
                    item = head.group(1)
                    question = question[head.end():].strip()
            out.append({
                'item': item,
                'chapter': _plain(get('chapter')),
                'question': question,
                'key': _plain(get('key')),
                'reason': _plain(get('why')),
                'marks': _plain(get('marks')),
            })
    return out


def check_bank(paths, pages):
    """(keyed, mains, failures) over the printed question bank."""
    tp = tm = 0
    bad = []
    seen_mains = set()
    for p in paths:
        if not os.path.exists(p):
            continue
        rows = bank_rows(open(p, encoding='utf-8').read())
        by_item = {}
        for r in rows:
            if r['item']:
                by_item.setdefault(r['item'], []).append(r)
        page = os.path.basename(p)
        for item, group in by_item.items():
            where = '%s %s' % (page, item)
            keyed = [r for r in group if r['key']]
            questions = [r for r in group if not r['key']]
            if not keyed:
                continue
            for r in keyed:
                tp += 1
                letter = re.search(r'\((\d)\)', r['key'])
                if not letter:
                    bad.append((where, 'no key is printed'))
                    continue
                options = OPTION.findall(r['question'])
                if not options:
                    # a mock: the question is printed on one table and the key on
                    # another, so the four options are not in the row to compare
                    # against; the key still has to be one of four
                    if letter.group(1) not in ('1', '2', '3', '4'):
                        bad.append((where, 'key %s is not one of four options'
                                    % letter.group(1)))
                    if not questions and len(r['question'].split()) < 8:
                        bad.append((where, 'the mock item has no question of its own'))
                    continue
                if letter.group(1) not in options:
                    bad.append((where, 'key %s is not one of the options (%s)'
                                % (letter.group(1), ','.join(options))))
                if r['chapter'] and r['chapter'] not in pages:
                    bad.append((where, 'chapter %s is not a page of the book'
                                % r['chapter']))
                if len(r['reason'].split()) < 12:
                    bad.append((where, 'the reason for the key is under twelve words'))
                elif not SOURCE_IN_REASON.search(r['reason']):
                    bad.append((where, 'the reason names no article, case, Act or Schedule'))
        for r in rows:
            if not r['marks'] or r['key'] or not r['item']:
                continue
            if r['item'] in seen_mains:
                continue
            seen_mains.add(r['item'])
            tm += 1
            where = '%s %s' % (page, r['item'] or 'mains')
            if len(r['question'].split()) < 8:
                bad.append((where, 'the mains question is under eight words'))
            if r['chapter'] and r['chapter'] not in pages:
                bad.append((where, 'chapter %s is not a page of the book' % r['chapter']))
    return tp, tm, bad


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('page', nargs='?')
    ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--plates', action='store_true', help='the plate against the prose only')
    a = ap.parse_args(argv)
    book = os.path.join(ROOT, 'polity', 'book')
    if a.plates:
        # the plate gate reads the built page, because the source carries tokens
        # where the drawing is, and the drawing is the thing being read
        # the chapter pages, not the compilation: read.html reprints every chapter
        # into one file, so its plates and other chapters' prose share a chunk
        skip = {'read.html', 'index.html'}
        paths = ([os.path.join(book, a.page)] if a.page else
                 [p for p in sorted(glob.glob(os.path.join(book, '*.html')))
                  if os.path.basename(p) not in skip])
    else:
        paths = ([os.path.join(SRC, a.page)] if a.page else
                 sorted(glob.glob(os.path.join(SRC, '*.html'))))
    tp = tm = 0
    allbad = []
    GLOBAL = all_stations()
    for p in paths:
        if not os.path.exists(p):
            print('no such page: %s' % p)
            continue
        if a.plates:
            bad_plates = plate_pairs(p)
            allbad += [(os.path.basename(p), sid, n, '', '') + (why,) for sid, _k, n, why in bad_plates]
            continue
        pairs, mains, bad = check_page(p, verbose=not a.quiet, global_st=GLOBAL)
        tp += pairs
        tm += mains
        allbad += [(os.path.basename(p),) + b for b in bad]
    if not a.plates:
        pages = set()
        for q in sorted(glob.glob(os.path.join(SRC, '[0-9]*.html'))):
            num = re.match(r'(\d+[a-z]?)', os.path.basename(q)).group(1)
            pages.add(num)
            pages.add(re.sub(r'^0', '', num))
            bare = re.match(r'(\d+)', num)
            if bare:
                pages.add(bare.group(1))
                pages.add(bare.group(1).zfill(2))
                pages.add(str(int(bare.group(1))))
        bank_tp, bank_tm, bank_bad = check_bank(paths, pages)
        tp += bank_tp
        tm += bank_tm
        allbad += [(os.path.basename(p), '', '', '', '') for p in []]
        allbad += [(b[0], '', '', '', b[1]) for b in bank_bad]
    print('\nSUMMARY: %d keyed answers and %d mains items checked; %d disagree.' %
          (tp, tm, len(allbad)))
    for row in allbad:
        page, sid, n, letter, chosen, why = (list(row) + [''] * 6)[:6]
        if sid or n:
            print('   %s · %s item %s %s: %s' % (page, sid, n, letter, why))
        else:
            print('   %s · %s: %s' % (page, chosen, why))
    if not tp and not tm:
        print('KEYS: no keyed answer and no mains item anywhere in the source tree, so '
              'nothing was checked')
        return 1
    return 1 if allbad else 0


if __name__ == '__main__':
    sys.exit(main())
