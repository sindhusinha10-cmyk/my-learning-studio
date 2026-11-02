#!/usr/bin/env python3
"""The negative test for the gap register's patterns (S-14).

A register row is certified by searching the book for the subject's own phrases.
When the phrases collapse to one word, the search finds the word everywhere and
the row certifies itself: G-34 was "Parliament", 33 hits on page 13, and it read
TREATED while the register's own sentence said the committees' working had not
been written. That is a tautology with a green tick on it.

Five things are asked here:

  own phrases   every row of the register is measured by phrases and not by a
                word: the tool refuses a one word pattern
  refusal       a loose pattern never returns TREATED, whatever the page says
  column        a row may carry its phrases in the register, and the tool reads
                them instead of guessing from a prose subject line
  the report    `coverage_audit --gaps` prints no LOOSE row
  the page      the 2024 judgments are on page 16, three mentions of the
                Electoral Bonds judgment and two of Sita Soren, as the order's
                acceptance line requires

Run either way:

    python3 tools/tests/test_gap_patterns.py
    pytest -q tools/tests/test_gap_patterns.py
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)

import gap_gate  # noqa: E402

REGISTER = os.path.join(ROOT, 'polity', 'work', 'GAPS.md')
BOOK = os.path.join(ROOT, 'polity', 'book', 'src')
PAGE16 = os.path.join(BOOK, '16-supreme-court.html')


def test_every_row_has_its_own_phrases():
    loose = []
    for rid, subject, homes, _depth, phrases in gap_gate.register_rows(REGISTER):
        pattern, source, is_loose, _head = gap_gate.pattern_of(subject, phrases)
        if pattern is None or is_loose:
            loose.append('%s: %s -> %s' % (rid, subject, source or 'no pattern'))
    assert not loose, loose


def test_a_loose_pattern_is_never_treated():
    got = gap_gate.classify('Parliament', gap_gate.home_pages_for(BOOK, [13]), BOOK)
    assert got['state'] != 'TREATED', got


def test_phrases_column_is_read():
    text = ('| ID | Subject | Home page | Source chapter and pages | State | Closes with |\n'
            '|---|---|---|---|---|---|\n'
            '| G-99 | Parliament | 13 | 23 | open | phrases: Public Accounts Committee; '
            'Departmentally Related Standing Committees |\n')
    tmp = tempfile.mkdtemp()
    reg = os.path.join(tmp, 'GAPS.md')
    open(reg, 'w', encoding='utf-8').write(text)
    rows = gap_gate.register_rows(reg)
    assert rows and rows[0][0] == 'G-99', rows
    assert rows[0][4], rows[0]
    pattern, source, is_loose, head = gap_gate.pattern_of(rows[0][1], rows[0][4])
    assert not is_loose, source
    # `source` is a regex, so the phrase is checked where it is raw: the head,
    # and the pattern's own ability to match the phrase it was built from.
    # `head` is the compiled head pattern, and `phrases` is the raw text.
    assert head.search('The Public Accounts Committee sat'), head.pattern
    assert pattern.search('the Public Accounts Committee reported'), source
    assert not pattern.search('a committee of the House'), source
    assert rows[0][4] == ['Public Accounts Committee',
                          'Departmentally Related Standing Committees'], rows[0][4]


def test_the_report_has_no_loose_row():
    p = subprocess.run([sys.executable, os.path.join(TOOLS, 'coverage_audit.py'),
                        '--gaps'], capture_output=True, text=True)
    text = p.stdout or ''
    assert 'LOOSE' not in text, [l for l in text.splitlines() if 'LOOSE' in l][:4]
    assert p.returncode == 0, 'the report exited %d' % p.returncode


def test_the_two_judgments_are_on_page_16():
    html = open(PAGE16, encoding='utf-8').read()
    bonds = html.count('Electoral Bonds')
    soren = html.count('Sita Soren')
    assert bonds >= 3, 'Electoral Bonds appears %d time(s), needs 3' % bonds
    assert soren >= 2, 'Sita Soren appears %d time(s), needs 2' % soren


def main():
    tests = [v for k, v in sorted(globals().items())
             if k.startswith('test_') and callable(v)]
    bad = 0
    for t in tests:
        try:
            t()
        except Exception as e:
            bad += 1
            print('FAIL  %s: %s: %s' % (t.__name__, type(e).__name__, str(e)[:260]))
        else:
            print('ok    %s' % t.__name__)
    print('%d test(s), %d failing' % (len(tests), bad))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
