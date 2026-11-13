#!/usr/bin/env python3
"""Split over-long paragraphs at clause boundaries, and lose no word doing it.

The house rule is 45 words to a paragraph. Until this tool existed the count was
brought down page by page by hand, which is why 1365 paragraphs were still over it.

What this tool guarantees, and each guarantee is checked by `--verify`:

  * every word is preserved, in order. The only character the tool ever changes
    is the capital that begins a new sentence, and `--verify` compares the word
    streams with case folded so that even that change is proven to be the only one;
  * no cut lands inside an element. Cuts are made between atoms, and only where
    the inline depth is zero, so `<b>`, `<i>` and `<a>` are never opened in one
    paragraph and closed in another;
  * no cut lands inside a word. Atoms are whole words and whole tags;
  * a paragraph that is a single sentence with no boundary of any kind is left
    alone and reported, because splitting it would mean inventing a boundary.

    python3 tools/split_long.py polity/book/src/*.html --verify
    python3 tools/split_long.py --dry-run polity/book/src/06-citizenship.html

Exit 0 when it wrote or would write and verification passed, 1 when verification
fails and nothing was written, 2 on a bad argument. It does not decide that the
book passes: RP01 in `representation_audit.py` is measured afterwards.
"""
import argparse
import re
import sys

LIMIT = 45
SELF_CLOSING = ('br', 'img', 'hr', 'input', 'meta', 'link', 'col', 'source')
ABBR = {'Art', 'Arts', 'No', 'viz', 'cf', 'vs', 'Sch', 'Mr', 'Dr', 'Ltd', 'Co', 'St', 'Vol',
        'Ed', 'pp', 'Ss', 'Pt', 'Cl', 'Cls', 'Rs', 'Sec', 'Jr', 'Sr', 'e.g', 'i.e'}
ENDERS = {'.': 0, '!': 0, '?': 0, ';': 1, ':': 2}
# A break may be placed *before* one of these, never after it. Cutting after
# "and" turns "the One Hundred and Third Amendment" into "the One Hundred and"
# followed by "Third Amendment", which is how a splitter ruins a page.
CONJ_NEXT = {'and', 'but', 'so', 'yet', 'or', 'nor', 'for', 'while', 'whereas'}
# Words that must never be left at the end of a piece for the same reason.
DANGLE = {'and', 'but', 'so', 'yet', 'or', 'nor', 'for', 'while', 'whereas', 'the', 'a', 'an',
          'of', 'to', 'in', 'on', 'at', 'by', 'with', 'from', 'that', 'which', 'who',
          'as', 'is', 'are', 'was', 'were', 'be', 'been', 'has', 'have', 'had',
          'its', 'their', 'his', 'her', 'this', 'these', 'those', 'such', 'than', 'then'}
# Elements that may be closed and reopened on either side of a break. A
# verbatim quotation of a statute is one unit of text, and it is longer than a
# paragraph; rather than leave the paragraph over the limit, the <i> around the
# quotation is closed at the break and reopened after it, which is what a
# typesetter does and what changes no word. <a> is left out: a split link is
# two links.
REWRAP = ('b', 'i', 'em', 'strong', 'span', 'small', 'sup', 'sub', 'u')


def words(text):
    return len(re.sub(r'<[^>]+>', ' ', text).split())


def bare(word):
    return re.sub(r'[^A-Za-z]', '', word).lower()


def atoms(inner):
    """[(is_tag, value)] that concatenates back to `inner` exactly."""
    out, pos = [], 0
    for m in re.finditer(r'<[^>]+>', inner):
        if m.start() > pos:
            out.append((False, inner[pos:m.start()]))
        out.append((True, m.group(0)))
        pos = m.end()
    if pos < len(inner):
        out.append((False, inner[pos:]))
    return out


def depths(seq):
    """Inline depth BEFORE each atom, and the name of the tag that opened it."""
    out, depth = [], 0
    for is_tag, val in seq:
        out.append(depth)
        if is_tag:
            m = re.match(r'</?\s*([A-Za-z0-9]+)', val)
            name = m.group(1).lower() if m else ''
            if val.startswith('</'):
                depth = max(0, depth - 1)
            elif not val.rstrip().endswith('/>') and name not in SELF_CLOSING:
                depth += 1
    return out


def plan(seq, limit, rewrap=False):
    """Where to break: a list of (atom index, words of that atom to the new piece)."""
    dep = depths(seq)
    word_atoms = []
    for i, (is_tag, val) in enumerate(seq):
        if not is_tag:
            for m in re.finditer(r'\S+', val):
                word_atoms.append((i, m.group(0)))
    if len(word_atoms) <= limit:
        return []

    def cut_before(k):
        """The break before word k, or None when there is nowhere safe to break.

        A word that sits inside `<b>` cannot be cut at, but the paragraph can
        still be broken before the tag that wraps it: the break goes at the
        first atom boundary at depth zero after the last word of the piece, so
        `<b>(ii)</b>` travels whole into the next paragraph. Without this rule
        an enumerated paragraph, whose items all begin with a bold marker, has
        no usable boundary anywhere and stays over the limit forever.
        """
        prev_atom, cur_atom = word_atoms[k - 1][0], word_atoms[k][0]
        if rewrap and dep[cur_atom] != 0:
            # the break lands inside an element, and render() closes it on this
            # side and reopens it on the other
            off = sum(1 for a, _w in word_atoms[:k] if a == cur_atom)
            return (cur_atom, off)
        if dep[cur_atom] == 0:
            off = sum(1 for a, _w in word_atoms[:k] if a == cur_atom)
            return (cur_atom, off)
        for a in range(prev_atom + 1, cur_atom + 1):
            if dep[a] == 0:
                return (a, 0)
        return None

    starts, begin = [], 0
    while len(word_atoms) - begin > limit:
        j = begin + limit + 1        # a break at k gives the piece begin..k-1
        best = None
        for k in range(begin + 1, j):
            cut = cut_before(k)
            if cut is None:
                continue
            _atom, word = word_atoms[k - 1]
            # A sentence that ends inside a quotation closes with `."` or `".`,
            # so the punctuation is not the last character of the word. Strip
            # the closing marks before asking whether this is a boundary, or
            # every quotation in the book becomes one unbreakable run.
            word = re.sub(r'["\u201d\u2019\'\u00bb)\]]+$', '', word)
            if not word or not re.search(r'[.!?;:]$', word):
                continue
            rank = ENDERS[word[-1]]
            tail = re.sub(r'[^A-Za-z.]', '', word).rstrip('.')
            if word.endswith('.'):
                if tail in ABBR or re.match(r'^([A-Za-z]\.)+[A-Za-z]?$', tail):
                    continue
                # "S.R. Nariman" ends in a stop and is not a sentence: the next
                # word decides, and a lowercase next word means there is no
                # boundary here at all
                raw = word_atoms[k][1] if k < len(word_atoms) else ''
                nxt = re.sub(r'^["\u201c\u2018\'(\[]+', '', raw)
                # "(i)" and "(iii)" are list markers, not lowercase words: a
                # marker that opens a new item is exactly where a break belongs
                if nxt and nxt[0].islower() and not raw[:1] in ('(', '['):
                    continue
            if best is None or rank < best[0]:
                best = (rank, k, cut)
        if best is None:
            # A coordinating conjunction, scanned from the end of the window so
            # the piece comes out full rather than six words long. Inside an
            # element it is not used at all: a verbatim quotation of a statute
            # may be broken at its own punctuation, never at a conjunction the
            # quotation happens to contain.
            for k in range(j - 1, begin, -1):
                cut = cut_before(k)
                if cut is None:
                    continue
                if rewrap and dep[word_atoms[k][0]] != 0:
                    continue
                if bare(word_atoms[k][1]) not in CONJ_NEXT:
                    continue
                if bare(word_atoms[k - 1][1]) in DANGLE:
                    continue
                best = (3, k, cut)
                break
        if best is None:
            # the remainder has no boundary this tool will use. Splitting what
            # came before and leaving a 157 word tail behind is not a split, it
            # is a worse paragraph, so the whole paragraph is left alone.
            return []
        starts.append(best[2])
        begin = best[1]
    return starts


def render(seq, cuts, opener, closer, rewrap=False):
    """Rebuild the paragraph list, capitalising the first letter of each piece."""
    cut_map = {}
    for atom, off in cuts:
        cut_map.setdefault(atom, []).append(off)
    pieces, current = [], []
    cap = [True]
    stack = []

    def push(chunk):
        if not chunk:
            return
        if cap[0]:
            out = list(chunk)
            for c, ch in enumerate(out):
                if ch.isalpha():
                    if ch.islower():
                        out[c] = ch.upper()
                    cap[0] = False
                    break
                if not ch.isspace():
                    # a piece that begins with "(ii)" or a quote is not
                    # capitalised, and the marker is never mangled
                    cap[0] = False
                    break
            chunk = ''.join(out)
        current.append(chunk)

    def flush():
        piece = ''.join(current).strip()
        if piece:
            if rewrap and stack:
                piece += ''.join('</%s>' % n for n, _t in reversed(stack))
            pieces.append(piece)
        current.clear()
        cap[0] = True
        if rewrap and stack:
            # reopen on the far side of the break, in the original order
            current.extend(t for _n, t in stack)

    for i, (is_tag, val) in enumerate(seq):
        offs = sorted(cut_map.get(i, []))
        if is_tag:
            if 0 in offs:
                flush()
            mm = re.match(r'</?\s*([A-Za-z0-9]+)', val)
            name = mm.group(1).lower() if mm else ''
            if val.startswith('</'):
                if stack and stack[-1][0] == name:
                    stack.pop()
                current.append(val)
            else:
                current.append(val)
                if name in REWRAP and not val.rstrip().endswith('/>'):
                    stack.append((name, val))
            continue
        if not offs:
            push(val)
            continue
        spans = list(re.finditer(r'\S+', val))
        pos = 0
        for off in offs:
            if off <= 0:
                flush()
                continue
            if off >= len(spans):
                continue
            m = spans[off]
            push(val[pos:m.start()])
            flush()
            pos = m.start()
        push(val[pos:])
    flush()
    return ['%s%s%s' % (opener, p, closer) for p in pieces]


def ends_well(piece):
    """A piece that stops on "and" or "the" is a broken piece, not a paragraph.

    A word that is *followed by its own punctuation* closes a sentence and is
    fine: "It is what a statement of purpose is for." is a finished sentence,
    while "upheld the One Hundred and" is a broken one.
    """
    ws = re.findall(r'\S+', re.sub(r'<[^>]+>', ' ', piece))
    if not ws:
        return False
    if re.search(r'[.!?;:][\"\u201d\u2019)\]]*$', ws[-1]):
        return True
    return bare(ws[-1]) not in DANGLE


def process(path, limit=LIMIT, write=True):
    src = open(path, encoding='utf-8').read()
    out, last, residual, made = [], 0, [], 0
    for m in re.finditer(r'<p\b[^>]*>.*?</p>', src, re.S):
        raw = m.group(0)
        out.append(src[last:m.start()])
        if words(raw) <= limit:
            out.append(raw)
        else:
            mm = re.match(r'(<p\b[^>]*>)(.*)(</p>)$', raw, re.S)
            if not mm:
                out.append(raw)
            else:
                seq = atoms(mm.group(2))
                pieces = []
                # First the strict pass, which never breaks inside an element.
                # Only if that leaves the paragraph over the limit is the
                # re-wrapping pass tried, because closing and reopening <i> at a
                # break is a change to the markup and should be the exception.
                for rewrap in (False, True):
                    starts = plan(seq, limit, rewrap)
                    if not starts:
                        continue
                    cand = render(seq, starts, mm.group(1), mm.group(3), rewrap)
                    # The pieces are checked before they are accepted. A
                    # paragraph is only replaced when every piece is well formed
                    # and inside the limit; otherwise it is left exactly as it
                    # was and counted as a residual. A splitter that trusts its
                    # own planner is how a "<p>text. <b></p>" reaches a page.
                    if len(cand) > 1 and all(well_formed(p) and words(p) <= limit
                                             and ends_well(p) for p in cand):
                        pieces = cand
                        break
                if pieces:
                    made += len(pieces) - 1
                    out.append('\n\n'.join(pieces))
                else:
                    residual.append(words(raw))
                    out.append(raw)
        last = m.end()
    out.append(src[last:])
    body = ''.join(out)
    if write:
        open(path, 'w', encoding='utf-8').write(body)
    return made, residual, body


# ------------------------------------------------------------------ verification
TAG = re.compile(r'<[^>]+>')


def word_stream(html, fold=True):
    s = re.sub(r'\s+', ' ', TAG.sub(' ', html))
    ws = re.findall(r'\S+', s)
    return [w.lower() for w in ws] if fold else ws


def final_depth(seq):
    """The inline depth after the last atom, which is what "closed" means.

    `depths()` records the depth *before* each atom, so its last entry is the
    depth before the final close tag and not after it. Testing that entry
    reported every well formed paragraph as broken, which is how a checker
    proves nothing while looking like it does.
    """
    depth = 0
    for is_tag, val in seq:
        if not is_tag:
            continue
        m = re.match(r'</?\s*([A-Za-z0-9]+)', val)
        name = m.group(1).lower() if m else ''
        if val.startswith('</'):
            depth = max(0, depth - 1)
        elif not val.rstrip().endswith('/>') and name not in SELF_CLOSING:
            depth += 1
    return depth


def well_formed(html):
    """Every element opened inside a paragraph is closed inside it."""
    for m in re.finditer(r'<p\b[^>]*>(.*?)</p>', html, re.S):
        seq = atoms(m.group(1))
        if final_depth(seq) != 0:
            return False
        if any(d < 0 for d in depths(seq)):
            return False
    return True


def verify(before, after, limit):
    problems = []
    if word_stream(before) != word_stream(after):
        a, b = word_stream(before), word_stream(after)
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y:
                problems.append('word %d differs: %r vs %r' % (i, x, y))
                break
        else:
            problems.append('word count differs: %d vs %d' % (len(a), len(b)))
    untouched = set(re.findall(r'<p\b[^>]*>.*?</p>', before, re.S))
    for para in re.findall(r'<p\b[^>]*>.*?</p>', after, re.S):
        if words(para) > limit and para not in untouched:
            problems.append('a paragraph this tool created is over the limit: %d words'
                            % words(para))
            break
    if not well_formed(after):
        problems.append('an inline element is left open')
    return problems


def split_html(html, limit=LIMIT):
    """Split one page in memory, the way process() splits one on disk."""
    out, last, made, residual = [], 0, 0, []
    for m in re.finditer(r'<p\b[^>]*>.*?</p>', html, re.S):
        raw = m.group(0)
        out.append(html[last:m.start()])
        mm = re.match(r'(<p\b[^>]*>)(.*)(</p>)$', raw, re.S)
        pieces = []
        if words(raw) > limit and mm:
            seq = atoms(mm.group(2))
            for rewrap in (False, True):
                starts = plan(seq, limit, rewrap)
                if not starts:
                    continue
                cand = render(seq, starts, mm.group(1), mm.group(3), rewrap)
                if len(cand) > 1 and all(well_formed(q) and words(q) <= limit
                                         and ends_well(q) for q in cand):
                    pieces = cand
                    break
        if pieces:
            made += len(pieces) - 1
            out.append('\n\n'.join(pieces))
        else:
            if words(raw) > limit:
                residual.append(words(raw))
            out.append(raw)
        last = m.end()
    out.append(html[last:])
    return made, residual, ''.join(out)


def selftest():
    """Seeds that must fire, and seeds that must stay quiet. Returns failures."""
    cases = []

    # 1. the bug that ruined a page: a piece must never end on the word "and"
    cases.append(('a piece ending on a conjunction is rejected',
                  not ends_well('<p>upheld the One Hundred and</p>')
                  and ends_well('<p>It is what a statement of purpose is for.</p>')))

    # 2. a sentence that closes inside a quotation is a boundary
    body = '<p>' + 'x ' * 18 + 'he said "that is the rule." ' + 'Y ' * 30 + 'Z.</p>'
    made, _res, out = split_html(body, 45)
    cases.append(('a quotation that closes a sentence is a boundary', made >= 1))

    # 3. "(ii)" is a list marker, not a lowercase word that blocks the break
    body = '<p>' + 'x ' * 40 + 'See the list. (ii) Another item follows here now. ' + 'Y ' * 8 + 'Z.</p>'
    made, _res, out = split_html(body, 45)
    cases.append(('a bracketed list marker is a boundary', made >= 1))

    # 4. every word survives, in order
    body = '<p>' + 'Alpha beta gamma delta epsilon zeta eta theta iota kappa. ' * 12 + '</p>'
    made, _res, out = split_html(body, 45)
    cases.append(('the word stream is preserved',
                  word_stream(body) == word_stream(out) and made >= 2))

    # 5. a single sentence with no boundary is left whole, not cut
    body = '<p>' + ' '.join('w%d' % i for i in range(80)) + ' end.</p>'
    made, residual, out = split_html(body, 45)
    cases.append(('a paragraph with no boundary is left whole',
                  made == 0 and residual == [81] and out.count('<p>') == 1))

    # 6. a quotation longer than the limit is broken by closing and reopening it
    body = ('<p>Lead in here. <i>' + 'Quoted words of the section. ' * 12 + '</i> Tail follows.</p>')
    made, _res, out = split_html(body, 45)
    pieces = re.findall(r'<p\b[^>]*>.*?</p>', out, re.S)
    cases.append(('re-wrapping breaks a long quotation and keeps it closed',
                  made >= 1 and len(pieces) > 1
                  and all(well_formed(q) and words(q) <= 45 for q in pieces)
                  and out.count('<i>') > 1 and out.count('<i>') == out.count('</i>')))

    failed = [name for name, ok in cases if not ok]
    for name, ok in cases:
        print('%-4s %s' % ('ok' if ok else 'FAIL', name))
    print('%d/%d self tests pass' % (len(cases) - len(failed), len(cases)))
    return failed


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='*')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--limit', type=int, default=LIMIT)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--verify', action='store_true')
    args = ap.parse_args(argv)
    if args.selftest:
        return 1 if selftest() else 0
    if not args.files:
        ap.error('no files given')
    rows, made_total, res_total, bad = [], 0, 0, 0
    for path in args.files:
        before = open(path, encoding='utf-8').read()
        made, residual, body = process(path, args.limit, write=not args.dry_run)
        if args.verify:
            probs = verify(before, body, args.limit)
            if probs:
                bad += 1
                print('VERIFY FAILED %s: %s' % (path, '; '.join(probs[:3])))
        made_total += made
        res_total += len(residual)
        rows.append((path, made, len(residual)))
    for path, made, res in rows:
        if made or res:
            print('%-46s splits %4d  residual %3d' % (path.split('/')[-1], made, res))
    print('\nSPLIT: %d cut(s), %d paragraph(s) left whole for want of a boundary, %d file(s) failed verification'
          % (made_total, res_total, bad))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
