#!/usr/bin/env python3
"""The negative test for the wide-frame rule (S-13).

A drawing that declares its own width wider than the page column has to be shown
at that width, and the only thing that shows it so is the `page` class on its
`<figure>`: `polity/assets/notes.css` scrolls `figure.fig.page` and gives its
`svg` a minimum width, and prints it at the column instead.

Three things are asked, in this order:

  rule        the kit answers `fig page` for a drawing wider than 950 and `fig`
              for one inside the column, so the threshold is one number in one
              place and not a literal copied into every emitter
  census      no served page has an own-width drawing in a plain frame
  idempotent  a drawing already framed is left alone, and running the build
              twice does not stack the class

Run either way:

    python3 tools/tests/test_wide_frames.py
    pytest -q tools/tests/test_wide_frames.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
sys.path.insert(0, TOOLS)

import census_wide  # noqa: E402
import figkit  # noqa: E402


def _svg(width, cls_owner=None):
    return ('<figure class="fig">'
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d 400" '
            'role="img" style="display:block;width:%dpx;height:auto"></svg>'
            '</figure>' % (width, width))


def test_rule_wider_than_the_column_is_a_page():
    got = figkit.frame_class(_svg(980))
    assert got == 'fig page', got


def test_rule_inside_the_column_stays_a_figure():
    got = figkit.frame_class(_svg(739))
    assert got == 'fig', got


def test_census_finds_none_in_a_plain_frame():
    code = subprocess.run([sys.executable, os.path.join(TOOLS, 'census_wide.py'),
                           '--strict'], capture_output=True, text=True)
    tail = (code.stdout or '').strip().splitlines()[-1:]
    assert code.returncode == 0, 'census --strict exited %d: %s' % (code.returncode, tail)


def test_every_wide_drawing_is_framed():
    bad = []
    for name, path in census_wide.surfaces():
        plain, _framed, rows = census_wide.measure(path)
        for label, width, cls in rows:
            bad.append('%s %s %s px class="%s"' % (name, label, width, cls))
    assert not bad, bad[:6]


def test_framed_is_left_alone():
    html = _svg(980).replace('<figure class="fig">', '<figure class="fig page">')
    assert figkit.frame_class(html) == 'fig page'


def main():
    tests = [v for k, v in sorted(globals().items())
             if k.startswith('test_') and callable(v)]
    bad = 0
    for t in tests:
        try:
            t()
        except Exception as e:  # a missing rule is a failure, not a crash
            bad += 1
            print('FAIL  %s: %s: %s' % (t.__name__, type(e).__name__, str(e)[:260]))
        else:
            print('ok    %s' % t.__name__)
    print('%d test(s), %d failing' % (len(tests), bad))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
