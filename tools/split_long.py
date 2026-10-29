#!/usr/bin/env python3
"""Split the sentences the clarity scan calls SENT45, without losing a fact.

The scan splits a block into sentences at a full stop and flags any sentence over
forty five words. The cure is a split at the sentence's own joint: a semicolon or
a comma becomes a full stop, and the word after it takes a capital. The rule is
split, never cut, so this tool proves on every block it touches that the digit
count and the proper name count are the same before and after, and that the word
count is unchanged (a dropped "and" is reported, not hidden).

    python3 tools/split_long.py            report, change nothing
    python3 tools/split_long.py --write    apply, then rewrite the sources
"""
import os
import re
import sys

FILES = ['polity/book/src/01a-trading-company.html',
         'polity/book/src/01b-company-rule.html',
         'polity/book/src/01c-crown-and-transfer.html']

# A sentence may not begin with one of these; the second half would be a fragment.
NO_START = {'and', 'but', 'or', 'so', 'because', 'which', 'who', 'whom', 'whose',
            'that', 'although', 'though', 'while', 'whereas', 'if', 'unless',
            'since', 'as', 'than', 'then', 'yet', 'nor', 'for', 'to', 'of', 'in',
            'on', 'at', 'by', 'with', 'from', 'into', 'over', 'under', 'after',
            'before', 'during', 'without', 'within', 'upon', 'against', 'between',
            'among', 'about', 'like', 'not', 'whose', 'whose', 'is', 'was', 'were',
            'are', 'be', 'been', 'has', 'have', 'had', 'does', 'did', 'its', 'his',
            'her', 'their', 'whose', 'such', 'both', 'either', 'neither', 'only',
            'also', 'thus', 'hence', 'there', 'here', 'this', 'these', 'those'}
# ... and the word after a joint should be able to carry a sentence: a subject.
GOOD_START = {'it', 'this', 'these', 'those', 'they', 'he', 'she', 'the', 'a', 'an',
              'by', 'in', 'on', 'at', 'from', 'under', 'within', 'between', 'after',
              'before', 'for', 'to', 'no', 'not', 'each', 'every', 'both', 'all',
              'one', 'two', 'three', 'four', 'five', 'six', 'its', 'his', 'her',
              'their', 'there', 'what', 'who', 'when', 'then'}
SENT_END = re.compile(r'[.!?][\'"’”)\]]*$')

BLOCK = re.compile(r'<(p|h2|h3|h4)\b[^>]*>(.*?)</\1>', re.S)


def words_of(inner):
    """[(text, item_index, start, end)] over the text nodes of a block."""
    items, out, pos = [], [], 0
    for m in re.finditer(r'<[^>]+>', inner):
        items.append(('text', inner[pos:m.start()]))
        items.append(('tag', m.group(0)))
        pos = m.end()
    items.append(('text', inner[pos:]))
    for item_index, (kind, chunk) in enumerate(items):
        if kind != 'text':
            continue
        for w in re.finditer(r'\S+', chunk):
            out.append([w.group(0), item_index, w.start(), w.end()])
    return items, out


def sentences(words):
    """[(first, last)] word indices, one per sentence."""
    spans, first = [], 0
    for i, w in enumerate(words):
        if SENT_END.search(w[0]) and i >= first:
            spans.append((first, i))
            first = i + 1
    if first < len(words):
        spans.append((first, len(words) - 1))
    return spans


def bare(token):
    return re.sub(r'^[^\w]+|[^\w]+$', '', token).lower()


def digits(text):
    return len(re.findall(r'\d', text))


def digit_runs(text):
    return re.findall(r'\d+', text)


def cap_words(words):
    """Capitalised words, with the punctuation that a split may change stripped off."""
    out = set()
    for w in words:
        token = re.sub(r"[^A-Za-z\u2019'\-]", '', w[0])
        if re.match(r'^[A-Z]', token):
            out.add(token)
    return out


def lowered(words):
    return [bare(w[0]) for w in words]


def names(words, spans):
    """Capitalised words that are not sentence-initial and not initials."""
    starts = {s for s, _ in spans}
    count = 0
    for i, w in enumerate(words):
        if i in starts:
            continue
        token = re.sub(r'^[^\w]+', '', w[0])
        token = re.sub(r'[^\w]+$', '', token)
        if len(token) > 1 and token[0].isupper() and not token.isupper():
            count += 1
    return count


def joints(words, first, last):
    """Places a sentence can be broken safely, best first.

    Only two joints are safe without rewriting the clause: a semicolon, and a
    coordinator that has a comma in front of it. A comma inside a list cannot be
    seen from the words alone, so it is never used, and an Oxford comma is
    excluded by looking at the word before the comma: if that word already ends
    in a comma, the coordinator is closing a list of three.
    """
    out = []
    for i in range(first, last):
        w = words[i][0]
        nxt = bare(words[i + 1][0]) if i + 1 <= last else ''
        left, right = i - first + 1, last - i
        if left < 12 or right < 12:
            continue
        if nxt in NO_START:
            continue
        if w.endswith(';'):
            out.append((abs(left - right) / 20.0 - 1, i, 'semicolon'))
        elif w.endswith(':'):
            out.append((abs(left - right) / 20.0, i, 'colon'))
        elif bare(w) in ('and', 'but') and words[i - 1][0].endswith(','):
            prev = words[i - 2][0]
            if prev.endswith(','):
                continue          # "A, B, and C": a list, not two clauses
            out.append((2 + abs(left - right) / 20.0, i, 'drop ' + bare(w)))
    out.sort()
    return out


def capitalise(token):
    for i, ch in enumerate(token):
        if ch.isalpha():
            return token[:i] + ch.upper() + token[i + 1:]
    return token


def apply_split(items, words, joint):
    """Capitalise the first word of the new sentence, then break the joint.

    The capital comes first because it does not change any length, while the
    break does: applying them in that order keeps the recorded offsets valid.
    """
    _, i, kind = joint
    nxt, n_item, n_start, n_end = words[i + 1]
    nchunk = items[n_item][1]
    items[n_item] = ('text', nchunk[:n_start] + capitalise(nchunk[n_start:n_end])
                     + nchunk[n_end:])
    word, item_index, start, end = words[i]
    chunk = items[item_index][1]
    if kind in ('comma', 'semicolon', 'colon'):
        # the punctuation is the word's last character; keep everything else
        chunk = chunk[:end - 1] + '.' + chunk[end:]
        items[item_index] = ('text', chunk)
    else:  # drop the coordinator, and the space before it
        drop_from = start
        while drop_from > 0 and chunk[drop_from - 1] == ' ':
            drop_from -= 1
        while drop_from > 0 and chunk[drop_from - 1] in ',;':
            drop_from -= 1
        items[item_index] = ('text', chunk[:drop_from] + '.' + chunk[end:])
    return items


def rebuild(items):
    return ''.join(chunk for _, chunk in items)


def process(inner, verbose):
    items, words = words_of(inner)
    plain_before = re.sub(r'<[^>]+>', ' ', inner)
    before = (digit_runs(plain_before), lowered(words), len(words),
              cap_words(words))
    expected = lowered(words)          # the word sequence the block must still hold
    notes, splits = [], 0
    for _ in range(12):
        spans = sentences(words)
        longests = [(e - s + 1, s, e) for s, e in spans if e - s + 1 > 45]
        if not longests:
            break
        longests.sort(reverse=True)
        _, first, last = longests[0]
        options = joints(words, first, last)
        if not options:
            notes.append(f'MANUAL {last - first + 1}w: '
                         f'{" ".join(w[0] for w in words[first:first + 9])}')
            break
        joint = options[0]
        if joint[2].startswith('drop'):
            del expected[joint[1]]      # the coordinator goes, nothing else does
        if verbose:
            left = ' '.join(w[0] for w in words[first:joint[1] + 1])[-48:]
            right = ' '.join(w[0] for w in words[joint[1] + 1:last + 1])[:48]
            notes.append(f'  {joint[2]:10} {left} || {right}')
        items = apply_split(items, words, joint)
        splits += 1
        items, words = words_of(rebuild(items))
    plain_after = re.sub(r'<[^>]+>', ' ', rebuild(items))
    after = (digit_runs(plain_after), lowered(words), len(words),
             cap_words(words))
    checks = (before[0] == after[0],          # every numeral survives, in order
              expected == after[1],           # every word survives, in order
              before[3] <= after[3])          # no capitalised word is lost
    return rebuild(items), splits, notes, before, after, all(checks)


def report():
    """Print every sentence over 45 words in full, numbered, for hand splitting."""
    n = 0
    for path in FILES:
        src = open(path, encoding='utf-8').read()
        figures = [(m.start(), m.end()) for m in re.finditer(r'<figure.*?</figure>', src, re.S)]
        in_fig = lambda pos: any(a <= pos < b for a, b in figures)
        for m in BLOCK.finditer(src):
            if in_fig(m.start()):
                continue
            words = words_of(m.group(2))[1]
            spans = sentences(words)
            if max((e - s + 1 for s, e in spans), default=0) <= 45:
                continue
            before = src[:m.start()]
            sec = re.findall(r'id="(p[123]-s[0-9]+)"', before)
            for s, e in spans:
                if e - s + 1 <= 45:
                    continue
                n += 1
                text = ' '.join(w[0] for w in words[s:e + 1])
                print(f'[{n:02d}] {path.split("/")[-1]} {sec[-1] if sec else "?"} '
                      f'{e - s + 1}w')
                print('    ' + re.sub(r'\s+', ' ', text))
    print(f'\n{n} sentence(s) over 45 words')
    return 0


def main(argv):
    if '--report' in argv:
        return report()
    write = '--write' in argv
    verbose = '--verbose' in argv
    total = kept = 0
    for path in FILES:
        src = open(path, encoding='utf-8').read()
        figures = [(m.start(), m.end()) for m in re.finditer(r'<figure.*?</figure>', src, re.S)]
        in_fig = lambda pos: any(a <= pos < b for a, b in figures)
        out, changed = [], 0
        pos = 0
        for m in BLOCK.finditer(src):
            if in_fig(m.start()):
                continue
            inner = m.group(2)
            plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', inner)).strip()
            spans = sentences(words_of(inner)[1])
            if max((e - s + 1 for s, e in spans), default=0) <= 45:
                continue
            new_inner, splits, notes, before, after, ok = process(inner, verbose)
            if not splits:
                continue
            total += 1
            verdict = 'counts equal' if ok else 'COUNTS MOVED, not applied'
            kept += 1 if ok else 0
            print(f'--- {os.path.basename(path)} {m.group(1)} '
                  f'[{len(before[0])} numerals, {len(before[3])} names, '
                  f'{before[2]} words] -> [{len(after[0])}, {len(after[3])}, '
                  f'{after[2]}] {verdict}')
            for note in notes:
                print('   ' + note)
            if ok and write:
                out.append((m.start(2), m.end(2), new_inner))
                changed += 1
        if write and out:
            for a, b, new in reversed(out):
                src = src[:a] + new + src[b:]
            open(path, 'w', encoding='utf-8').write(src)
        if write:
            print(f'{os.path.basename(path)}: {changed} block(s) rewritten')
    print(f'\n{total} block(s) with a long sentence, {kept} safe to split'
          f'{" and written" if write else ""}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
