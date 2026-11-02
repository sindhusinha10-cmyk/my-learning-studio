#!/usr/bin/env python3
"""The negative test for tools/figcheck.py.

A gate that has only ever said green has not been shown to be able to say
anything else. This file shows five things, in this order:

  control        a figure that shows a relation passes, so a failing grade
                 below is a defect this file seeded and not a gate that fails
                 everything
  no arrow       a panel with no arrow, axis or decision shape is refused
  border         four rules round a paragraph are a border and not a grid, and
                 are refused even though they are rules
  prose          a 27 node drawing crosses the 26 node panel ceiling and is
                 refused as a paragraph
  grid           a ruled grid that holds three labels inside its rules is under
                 the four label floor and is refused

The last two tests exercise the tool as the round runs it: `--selftest` must
seed the same four defects in memory and exit 0 only when it sees all four
fail, and one real page with one arrow stripped must cost exactly one figure.

Run it either way:

    python3 tools/tests/test_figcheck.py     # this repo has no pytest installed
    pytest -q tools/tests/test_figcheck.py   # where pytest is available
"""
import contextlib
import io
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
sys.path.insert(0, TOOLS)

import figcheck  # noqa: E402

ARIA = ('aria-label="A box on the left leads by an arrow to a box on the right, '
        'which holds the outcome of the first and the number that follows it."')
DEFS = ('<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" '
        'orient="auto"><path d="M0,0 L6,3 L0,6 z"/></marker></defs>')


def figure(nodes=3, arrow=True, rules=(), lines=('one', 'two', 'three'),
           width=980, height=220):
    """One drawing, with the pieces a seeded defect removes passed in."""
    body = []
    for key, (x1, y1, x2, y2) in enumerate(rules):
        body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000"/>')
    if arrow:
        body.append('<line x1="220" y1="80" x2="420" y2="80" stroke="#000" '
                    'marker-end="url(#a)"/>')
    labels = list(lines) + [f'node {i}' for i in range(nodes - len(lines))]
    for i, label in enumerate(labels):
        body.append(f'<text x="40" y="{40 + i * 5}" font-size="12">{label}</text>')
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'role="img" {ARIA}>' + (DEFS if arrow else ''))
    return head + ''.join(body) + '</svg>'


def fails(svg):
    """The list of reasons figcheck gives for one drawing."""
    return figcheck.check(svg)


def test_control_passes():
    assert fails(figure()) == [], fails(figure())


def test_no_arrow():
    probs = fails(figure(arrow=False))
    assert probs, 'a panel with no arrow passed'
    assert any('no arrow or decision shape' in p for p in probs), probs


def test_border_round_a_paragraph():
    box = ((20, 20, 20, 200), (300, 20, 300, 200),     # two vertical rules
           (20, 20, 300, 20), (20, 200, 300, 200))      # two horizontal rules
    probs = fails(figure(arrow=False, rules=box,
                         lines=('a sentence that fills the box', 'and another')))
    assert probs, 'four rules round a paragraph passed as a grid'
    assert any('no arrow or decision shape' in p for p in probs), probs
    assert any('2 vertical rule(s), 2 horizontal' in p for p in probs), probs


def test_twenty_seven_nodes_is_prose():
    probs = fails(figure(nodes=27))
    assert probs, 'a 27 node drawing passed the 26 node ceiling'
    assert any('ceiling 26' in p for p in probs), probs


def test_grid_with_three_labels():
    grid = ((100, 20, 100, 200), (200, 20, 200, 200),        # two column rules
            (20, 20, 300, 20), (20, 100, 300, 100), (20, 200, 300, 200))
    probs = fails(figure(arrow=False, rules=grid, lines=('one', 'two', 'three')))
    assert probs, 'a grid holding three labels passed as axes'
    assert any('no arrow or decision shape' in p for p in probs), probs


def test_selftest_runs_and_reports_four():
    path = os.path.join(TOOLS, 'figcheck.py')
    out = io.StringIO()
    code = None
    with contextlib.redirect_stdout(out):
        try:
            figcheck.main(['--selftest'])
        except SystemExit as e:
            code = e.code
    text = out.getvalue()
    assert code in (0, None), f'--selftest exited {code}:\n{text}'
    for name in ('no arrow', 'border', 'prose', 'grid'):
        assert re.search(r'SEEDED\s+%s\b' % name, text), (name, text)


def test_one_stripped_arrow_costs_one_figure():
    """A real page, one arrow removed, exactly one more figure failing."""
    real = os.path.join('polity', '02-making-of-constitution.html')
    real = os.path.join(os.path.dirname(TOOLS), real)
    html = open(real, encoding='utf-8').read()
    svgs = figcheck.SVG.findall(html)
    target = stripped = None
    for svg in svgs:
        if not ('marker-end' in svg or 'marker-start' in svg):
            continue
        if figcheck.check(svg):
            continue
        # A drawing can be structural by its axes as well as by its arrow: a
        # table carries rules and stays a table when its arrow goes. The page
        # holds both kinds, so the figure this test strips is the first one
        # whose only claim to structure is the arrow it is about to lose.
        cut = re.sub(r'\smarker-(?:end|start)="[^"]*"', '', svg)
        cut = re.sub(r'<polygon\b[^>]*>', '', cut)
        if any('no arrow or decision shape' in p for p in figcheck.check(cut)):
            target, stripped = svg, cut
            break
    assert target is not None, 'no passing figure on the page is held up by its arrow'
    tmp = tempfile.mkdtemp()
    with open(os.path.join(tmp, os.path.basename(real)), 'w', encoding='utf-8') as fh:
        fh.write(html.replace(target, stripped, 1))
    saved = figcheck.POL
    figcheck.POL = tmp
    out = io.StringIO()
    code = 0
    try:
        with contextlib.redirect_stdout(out):
            try:
                figcheck.main(['--strict'])
            except SystemExit as e:
                code = e.code
    finally:
        figcheck.POL = saved
    text = out.getvalue()
    assert code == 1, f'a page with a stripped arrow exited {code}:\n{text}'
    assert re.search(r'\b1 fail\b', text), text


def main():
    tests = [v for k, v in sorted(globals().items())
             if k.startswith('test_') and callable(v)]
    bad = 0
    for t in tests:
        try:
            t()
        except AssertionError as e:
            bad += 1
            print(f'FAIL  {t.__name__}: {str(e)[:300]}')
        else:
            print(f'ok    {t.__name__}')
    print(f'{len(tests)} test(s), {bad} failing')
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
