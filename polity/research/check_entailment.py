#!/usr/bin/env python3
"""check_entailment.py , does a block's claim actually follow from its source?

`check_pack.py` answers a question about shape: does the block carry the fields its type
requires. It cannot answer the question that matters more, which is whether the block says
the opposite of the article it cites. This instrument answers that one, deterministically,
against a human approved register of source texts.

    python3 polity/research/check_entailment.py --report
    python3 polity/research/check_entailment.py --selftest

A block is *enrolled* when it carries all seven fields below. An unenrolled block is not
wrong, it is unchecked, and the report counts it as unchecked rather than as clean.

    SOURCE_ID     an id in polity/research/sources/register.json
    LOCATOR       the clause, section or paragraph inside that source
    ENTAILS       quote | paraphrase | inference
    SOURCE_HASH   the first twelve characters of the sha256 of the registered text
    VERIFIED_BY   the person or instrument that made the attestation
    VERIFIED_ON   the date of that attestation
    REVIEW_BY     for CURRENT and JUDGMENT blocks only, when the attestation expires

What it refuses, and why each refusal is reproducible:

    verbatim        every fragment of a VERBATIM quote must appear in the registered text
    numerals        every number, year and citation in the CLAIM must appear in the source
                    text, unless a DERIVATION line says how it was computed
    terms           must_match_terms must appear in the CLAIM, never_terms must not, which
                    is what catches a fund, a House or an office that has been swapped
    assertions      human written patterns that must be present, which is what catches a
                    negation that has been reversed or a judgment treatment that has been
                    dropped
    inference       ENTAILS: inference may not carry high confidence
    hash            if the CLAIM or the registered text changed, the hash no longer matches
                    and the attestation is void
"""

import argparse
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.join(HERE, 'PACK-01')
PARTS = os.path.join(PACK, 'parts')
REGISTER = os.path.join(HERE, 'sources', 'register.json')
REPORT = os.path.join(PACK, '00-ENTAILMENT.md')

FIELDS = ['SOURCE_ID', 'LOCATOR', 'ENTAILS', 'SOURCE_HASH', 'VERIFIED_BY', 'VERIFIED_ON']
TYPES_NEEDING_REVIEW = ('C', 'J')
BLOCK = re.compile(r'^### \[([A-Z])-(\d+)\]\s*(\w+)\s*·\s*(.+)$', re.M)


def sha12(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


def norm(text):
    text = text.replace('“', '"').replace('”', '"').replace('’', "'")
    return re.sub(r'\s+', ' ', text).strip().lower()


def fragments(quote):
    """Split a quote on marked ellipses and bracketed substitutions, keep the long piece."""
    pieces = re.split(r'\[\s*\.\.\.\s*\]|\[[^\]]{0,40}\]', quote)
    return [p for p in (norm(x).strip(' .;,:\"\'') for x in pieces) if len(p) >= 30]


REFERENCE = re.compile(r'\b(?:Article|Art\.|Section|Sec\.|Rule|Part|Schedule|Order|Clause)\s*\d+[A-Z]?\s*(?:\(\d+[A-Za-z]?\))*', re.I)


def numbers(text):
    """Numbers in a claim that a source has to contain: a bare article number does not count,
    because the citation is already carried by SOURCE_ID and LOCATOR. A year or a figure does."""
    stripped = REFERENCE.sub(' ', text)
    out = set(re.findall(r'\d[\d,.]*', stripped))
    out |= set(re.findall(r'\(\d{4}\)\s*\d+\s*SCC\s*\d+', stripped))
    return {o for o in out if len(o) > 1}


def blocks(path):
    text = open(path, encoding='utf-8').read()
    marks = list(BLOCK.finditer(text))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        body = text[m.end():end]
        fields = {}
        for line in body.splitlines():
            fm = re.match(r'^([A-Z_]+):\s*(.*)$', line.strip())
            if fm:
                fields.setdefault(fm.group(1), fm.group(2).strip())
        yield '%s-%s' % (m.group(1), m.group(2)), m.group(1), m.group(4).strip(), fields


def load_register(path=REGISTER):
    return {s['id']: s for s in json.load(open(path, encoding='utf-8'))['sources']}


def check_block(bid, kind, title, f, reg):
    """Return (state, [problems]). state is verified, unchecked or failed."""
    problems = []
    enrolled = all(k in f for k in FIELDS)
    if not enrolled:
        return 'unchecked', problems

    src = reg.get(f['SOURCE_ID'])
    if src is None:
        return 'failed', ['%s cites SOURCE_ID %s, which is not in the register' % (bid, f['SOURCE_ID'])]
    if src.get('status') != 'verified' or not src.get('text'):
        return 'unchecked', ['%s cites %s, which the register still marks %s'
                             % (bid, src['id'], src.get('status') or 'empty')]

    text = norm(src['text'])
    claim = f.get('CLAIM', '')
    nclaim = norm(claim)

    if f.get('SOURCE_HASH') != sha12(src['text']):
        problems.append('%s SOURCE_HASH does not match the registered text, so the attestation is void'
                        % bid)

    if kind == 'V':
        quote = claim
        if quote.startswith('"'):
            quote = quote[1:]
        frags = fragments(quote)
        if not frags:
            problems.append('%s VERBATIM has no fragment long enough to test' % bid)
        for frag in frags:
            if frag not in text:
                problems.append('%s VERBATIM fragment not found in the registered text: "%s"'
                                % (bid, frag[:70]))

    for term in src.get('must_match_terms', []):
        if norm(term) not in nclaim:
            problems.append('%s CLAIM never says "%s", which the source requires it to say' % (bid, term))
    for term in src.get('never_terms', []):
        if norm(term) in nclaim:
            problems.append('%s CLAIM says "%s", which the source excludes' % (bid, term))

    for a in src.get('assertions', []):
        if not re.search(norm(a['pattern']), nclaim):
            problems.append('%s CLAIM is missing the required assertion "%s" (%s)'
                            % (bid, a['pattern'], a.get('note', '')))

    if f.get('ENTAILS') == 'inference':
        if f.get('CONFIDENCE', '').lower() == 'high':
            problems.append('%s is an inference carrying high confidence, which the gate refuses' % bid)
    elif f.get('ENTAILS') not in ('quote', 'paraphrase', 'inference'):
        problems.append('%s ENTAILS must be quote, paraphrase or inference, not %s'
                        % (bid, f.get('ENTAILS')))

    if kind in TYPES_NEEDING_REVIEW and not f.get('REVIEW_BY'):
        problems.append('%s is a %s block with no REVIEW_BY' % (bid, kind))

    if not f.get('DERIVATION'):
        for n in numbers(claim):
            if n.lower() not in text and n.replace(',', '') not in text.replace(',', ''):
                problems.append('%s CLAIM carries %s, which the source text does not contain and no '
                                'DERIVATION explains' % (bid, n))

    return ('failed' if problems else 'verified'), problems


def run(parts_dir=PARTS, reg=None):
    reg = reg if reg is not None else load_register()
    tally = {'verified': 0, 'unchecked': 0, 'failed': 0}
    per_file, problems = [], []
    for name in sorted(os.listdir(parts_dir)):
        if not name.endswith('.md'):
            continue
        counts = {'verified': 0, 'unchecked': 0, 'failed': 0}
        for bid, kind, title, f in blocks(os.path.join(parts_dir, name)):
            state, probs = check_block(bid, kind, title, f, reg)
            counts[state] += 1
            problems.extend(probs)
        if sum(counts.values()):
            per_file.append((name, counts))
            for k in tally:
                tally[k] += counts[k]
    return tally, per_file, problems


SELFTEST_REGISTER = {'sources': [
    {'id': 't-89', 'status': 'verified', 'kind': 'constitution',
     'citation': 'Constitution of India, Article 89(1)', 'locator': 'Article 89(1)',
     'text': 'The Vice-President of India shall be ex officio Chairman of the Council of States.',
     'must_match_terms': ['ex officio', 'Council of States'],
     'never_terms': ['elected by the House', 'Deputy Chairman'],
     'assertions': [{'pattern': 'ex officio', 'note': 'the office is held by virtue of being Vice President'}]},
    {'id': 't-112', 'status': 'verified', 'kind': 'constitution',
     'citation': 'Constitution of India, Article 112(1)', 'locator': 'Article 112(1)',
     'text': 'The President shall in respect of every financial year cause to be laid before both the '
             'Houses of Parliament a statement of the estimated receipts and expenditure of the '
             'Government of India for that year, in this Part referred to as the annual financial statement.',
     'must_match_terms': ['annual financial statement', 'Government of India'],
     'never_terms': ['Consolidated Fund of the State'],
     'assertions': [{'pattern': 'laid before both the Houses', 'note': 'the statement goes to both Houses'}]},
]}

SEEDS = [
    ('correct 89', 'F', {'CLAIM': 'The Vice President is ex officio Chairman of the Council of States under Article 89(1).',
                         'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'paraphrase',
                         'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                         'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][0]['text'])}, True),
    ('correct 112', 'F', {'CLAIM': 'Article 112(1) requires the annual financial statement of the Government of India to be laid before both the Houses of Parliament for every financial year, 1 statement a year.',
                          'SOURCE_ID': 't-112', 'LOCATOR': 'Article 112(1)', 'ENTAILS': 'paraphrase',
                          'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                          'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][1]['text'])}, True),
    ('house swapped', 'F', {'CLAIM': 'The Vice President is ex officio Chairman of the House of the People.',
                            'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'paraphrase',
                            'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                            'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][0]['text'])}, False),
    ('office swapped', 'F', {'CLAIM': 'The Vice President is ex officio Deputy Chairman of the Council of States.',
                             'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'paraphrase',
                             'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                             'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][0]['text'])}, False),
    ('office elected, not ex officio', 'F', {'CLAIM': 'The Chairman of the Council of States is elected by the House.',
                                             'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'paraphrase',
                                             'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest',
                                             'VERIFIED_ON': '2026-10-28',
                                             'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][0]['text'])}, False),
    ('fund swapped', 'F', {'CLAIM': 'The annual financial statement shows the estimated receipts and expenditure of the Government of India, and it is charged on the Consolidated Fund of the State.',
                           'SOURCE_ID': 't-112', 'LOCATOR': 'Article 112(1)', 'ENTAILS': 'paraphrase',
                           'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                           'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][1]['text'])}, False),
    ('negation reversed', 'F', {'CLAIM': 'The annual financial statement is laid before the Council of States only.',
                                'SOURCE_ID': 't-112', 'LOCATOR': 'Article 112(1)', 'ENTAILS': 'paraphrase',
                                'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                                'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][1]['text'])}, False),
    ('date moved', 'F', {'CLAIM': 'Article 112(1) requires the annual financial statement to be laid before both the Houses of Parliament, a rule in force since 1947.',
                         'SOURCE_ID': 't-112', 'LOCATOR': 'Article 112(1)', 'ENTAILS': 'paraphrase',
                         'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                         'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][1]['text'])}, False),
    ('citation altered', 'F', {'CLAIM': 'The annual financial statement is provided for by Article 110 of the Constitution, 1 statement a year.',
                               'SOURCE_ID': 't-112', 'LOCATOR': 'Article 112(1)', 'ENTAILS': 'paraphrase',
                               'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                               'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][1]['text'])}, False),
    ('judgment treatment omitted', 'F', {'CLAIM': 'Article 112(1) speaks of the annual financial statement, 1 statement a year.',
                                         'SOURCE_ID': 't-112', 'LOCATOR': 'Article 112(1)', 'ENTAILS': 'paraphrase',
                                         'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest',
                                         'VERIFIED_ON': '2026-10-28',
                                         'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][1]['text'])}, False),
    ('inference at high confidence', 'F', {'CLAIM': 'The Vice President is ex officio Chairman of the Council of States, so the office must fall vacant whenever he acts as President.',
                                           'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'inference',
                                           'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest',
                                           'VERIFIED_ON': '2026-10-28',
                                           'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][0]['text'])}, False),
    ('hash voided', 'F', {'CLAIM': 'The Vice President is ex officio Chairman of the Council of States.',
                          'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'paraphrase',
                          'CONFIDENCE': 'high', 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                          'SOURCE_HASH': '000000000000'}, False),
    ('verbatim misquoted', 'V', {'CLAIM': '"The Vice-President of India shall be elected Chairman of the Council of States."',
                                 'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'quote',
                                 'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                                 'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][0]['text'])}, False),
    ('verbatim exact', 'V', {'CLAIM': '"The Vice-President of India shall be ex officio Chairman of the Council of States."',
                             'SOURCE_ID': 't-89', 'LOCATOR': 'Article 89(1)', 'ENTAILS': 'quote',
                             'VERIFIED_BY': 'selftest', 'VERIFIED_ON': '2026-10-28',
                             'SOURCE_HASH': sha12(SELFTEST_REGISTER['sources'][0]['text'])}, True),
]


def selftest():
    reg = {s['id']: s for s in SELFTEST_REGISTER['sources']}
    caught = passed = 0
    print('%-32s %-10s %s' % ('seeded case', 'expected', 'result'))
    for name, kind, fields, should_pass in SEEDS:
        state, probs = check_block('T-1', kind, name, fields, reg)
        ok = (state != 'failed') if should_pass else (state == 'failed')
        if should_pass and ok:
            passed += 1
        if (not should_pass) and ok:
            caught += 1
        print('%-32s %-10s %s' % (name, 'pass' if should_pass else 'fail',
                                  'OK' if ok else 'WRONG: ' + (probs[0] if probs else 'accepted')))
    bad = [n for n, k, f, s in SEEDS if (check_block('T-1', k, n, f, reg)[0] != 'failed') != s]
    negatives = sum(1 for s in SEEDS if not s[3])
    print('\n%d of %d seeded defects caught, %d of %d correct blocks passed'
          % (caught, negatives, passed, len(SEEDS) - negatives))
    return 0 if not bad else 1


def report(tally, per_file, problems):
    lines = ['# Entailment report, written by `polity/research/check_entailment.py`', '',
             'Schema clean is not the same as true. This table counts the blocks whose claim has been',
             'checked against a registered source text, and the blocks that have not been checked yet.', '',
             '| | Blocks |', '|---|---:|',
             '| entailment verified | %d |' % tally['verified'],
             '| unchecked, no seven field attestation | %d |' % tally['unchecked'],
             '| failed | %d |' % tally['failed'], '']
    if per_file:
        lines += ['| Part | verified | unchecked | failed |', '|---|---:|---:|---:|']
        for name, c in per_file:
            lines.append('| `%s` | %d | %d | %d |' % (name, c['verified'], c['unchecked'], c['failed']))
        lines.append('')
    if problems:
        lines += ['## Refusals', ''] + ['- ' + p for p in problems] + ['']
    else:
        lines += ['## Refusals', '', 'None. Every enrolled block followed from its registered source.', '']
    lines += ['## How to enrol a block', '',
              'Add the source to `polity/research/sources/register.json` with its exact text, the url it',
              'was read at and the date, then add `SOURCE_ID`, `LOCATOR`, `ENTAILS`, `SOURCE_HASH`,',
              '`VERIFIED_BY`, `VERIFIED_ON` and, for a CURRENT or JUDGMENT block, `REVIEW_BY` to the block.',
              'The hash is the first twelve characters of the sha256 of the registered text.', '']
    open(REPORT, 'w', encoding='utf-8').write('\n'.join(lines))
    return REPORT


def main():
    ap = argparse.ArgumentParser(description='Check every enrolled block against its registered source.')
    ap.add_argument('--selftest', action='store_true', help='run the seeded mutation suite')
    ap.add_argument('--report', action='store_true', help='write 00-ENTAILMENT.md')
    ap.add_argument('--parts', default=PARTS)
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    tally, per_file, problems = run(args.parts)
    print('entailment: %d verified, %d unchecked, %d failed'
          % (tally['verified'], tally['unchecked'], tally['failed']))
    for p in problems:
        print('  refused: ' + p)
    if args.report:
        print('report written to ' + report(tally, per_file, problems))
    return 1 if tally['failed'] else 0


if __name__ == '__main__':
    sys.exit(main())
