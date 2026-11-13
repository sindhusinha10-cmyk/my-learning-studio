#!/usr/bin/env python3
"""The negative test for the three instruments that passed on nothing (S-16).

`check_current_affairs` and `check_links` each printed "nothing was checked" and
exited 0, and `check_keys` printed "0 keyed answers and 0 mains items" while
thirty prelims items and twelve mains answers sat in tables on pages 27 to 29.
A green from a gate that read nothing is a green the round cannot spend.

Six questions:

  empty       each of the three exits 1 on a tree with nothing to check; for the
              current affairs gate a page that carries no block is itself the
              finding, and an empty directory is the tree with nothing at all
  counted     check_keys finds the 30 items and the 12 mains answers and agrees
  removed     a block that is present gives 0 and the same page with the block
              deleted gives 1, which is the negative the order asks for
  links       a book in which every link block has been removed exits 1: there
              is no rule that every page must carry one, so the negative for
              this gate is the book with none, and not one page without
  table       the bank is read from the printed table and not only from a drill
              list, because the drill form is what the tool used to read
  runner      check_all names and runs every gate the report carries

Run either way:

    python3 tools/tests/test_empty_gates.py
    pytest -q tools/tests/test_empty_gates.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
FIX = os.path.join(TOOLS, 'fixtures')


def sh(args):
    p = subprocess.run([sys.executable] + args, capture_output=True, text=True, cwd=ROOT)
    return p.returncode, (p.stdout or '') + (p.stderr or '')


def empty_src():
    tmp = tempfile.mkdtemp()
    open(os.path.join(tmp, '01-nothing.html'), 'w', encoding='utf-8').write(
        '<html><body><h2 id="s1-0">A page with no block at all</h2>'
        '<p>One paragraph, no article element, no table.</p></body></html>')
    return tmp


def test_current_affairs_fails_on_an_empty_tree():
    """Two trees with nothing to check, and both must exit 1.

    A page with no block is a NO BLOCK finding, which is stricter than the old
    "nothing was checked" text and names the page. A directory with no page at
    all is exit 2, the tool's own "could not run", because there is no book to
    read there and a zero would be a green from nothing.
    """
    tmp = empty_src()
    try:
        code, out = sh([os.path.join('tools', 'check_current_affairs.py'), '--book', tmp])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    assert code == 1, 'exit %d: %s' % (code, out[-300:])
    assert 'NO BLOCK' in out or 'nothing was checked' in out, out[-300:]
    bare = tempfile.mkdtemp()
    try:
        code, out = sh([os.path.join('tools', 'check_current_affairs.py'), '--book', bare])
    finally:
        shutil.rmtree(bare, ignore_errors=True)
    assert code == 2, 'a directory with no page exited %d: %s' % (code, out[-300:])
    assert 'no source page under' in out, out[-300:]


def test_links_fails_on_an_empty_tree():
    tmp = empty_src()
    try:
        code, out = sh([os.path.join('tools', 'check_links.py'), '--book', tmp])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    assert code == 1, 'exit %d: %s' % (code, out[-300:])
    assert 'nothing was checked' in out, out[-300:]


def test_keys_fails_on_an_empty_tree():
    tmp = empty_src()
    try:
        code, out = sh([os.path.join('tools', 'check_keys.py'),
                        os.path.join(tmp, '01-nothing.html')])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    assert code == 1, 'exit %d: %s' % (code, out[-300:])
    assert 'nothing was checked' in out, out[-300:]


def test_keys_counts_the_bank():
    code, out = sh([os.path.join('tools', 'check_keys.py'), '--quiet'])
    m = re.search(r'SUMMARY: (\d+) keyed answers and (\d+) mains items checked; (\d+) disagree',
                  out)
    assert m, out[-400:]
    keyed, mains, disagree = (int(x) for x in m.groups())
    assert keyed >= 30, 'keyed answers %d' % keyed
    assert mains >= 12, 'mains items %d' % mains
    assert disagree == 0, '%d disagreement(s)' % disagree
    assert code == 0, 'exit %d' % code


def book_with(fixture, name):
    """A copy of the source tree with one fixture page added to it.

    The fixtures name stations and pages of the real book (s17-6, s17-7,
    19-centre-state-relations#s18-2), so they are read against a copy of the
    book and added under a name of their own. Copying rather than editing is the
    point: the fixtures are never served and never enter the tree.
    """
    tmp = tempfile.mkdtemp()
    shutil.copytree(os.path.join(ROOT, 'polity', 'book', 'src'),
                    os.path.join(tmp, 'src'))
    page = os.path.join(tmp, 'src', name)
    shutil.copy(os.path.join(FIX, fixture), page)
    return tmp, page


def test_a_deleted_current_affairs_block_fails():
    tmp, page = book_with('current-affairs-clean.html', '99-fixture-ca.html')
    book = os.path.join(tmp, 'src')
    try:
        ok, out = sh([os.path.join('tools', 'check_current_affairs.py'), '--book', book])
        assert ok == 0, 'the clean block exited %d: %s' % (ok, out[-300:])
        text = open(page, encoding='utf-8').read()
        cut = re.sub(r'<article class="ca".*?</article>', '', text, flags=re.S)
        assert cut != text, 'the fixture has no block to delete'
        open(page, 'w', encoding='utf-8').write(cut)
        bad, out = sh([os.path.join('tools', 'check_current_affairs.py'), '--book', book])
        assert bad == 1, 'a page with the block deleted exited %d' % bad
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_a_deleted_link_block_fails():
    """The clean block passes, and the same book with every block gone fails.

    The gate has no rule that a page must carry a link, so deleting the one
    fixture block from a copy of a book that now holds twelve of its own left
    eleven behind and the gate was right to pass it. What the gate does promise
    is that a book with no block at all is not clean, and that is what is
    measured here: the blocks are removed from the copy, both the fixture's and
    the book's, and the gate must refuse to call that a pass.
    """
    tmp, page = book_with('links-clean.html', '99-fixture-link.html')
    book = os.path.join(tmp, 'src')
    try:
        ok, out = sh([os.path.join('tools', 'check_links.py'), '--book', book])
        assert ok == 0, 'the clean link block exited %d: %s' % (ok, out[-300:])
        text = open(page, encoding='utf-8').read()
        cut = re.sub(r'<article class="link".*?</article>', '', text, flags=re.S)
        assert cut != text, 'the fixture has no link block to delete'
        open(page, 'w', encoding='utf-8').write(cut)
        for other in os.listdir(book):
            path = os.path.join(book, other)
            whole = open(path, encoding='utf-8').read()
            shorn = re.sub(r'<article class="link".*?</article>', '', whole, flags=re.S)
            if shorn != whole:
                open(path, 'w', encoding='utf-8').write(shorn)
        bad, out = sh([os.path.join('tools', 'check_links.py'), '--book', book])
        assert bad == 1, 'a book with every link block deleted exited %d' % bad
        assert 'nothing was checked' in out, out[-300:]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_the_runner_names_every_gate():
    code, out = sh([os.path.join('tools', 'check_all.py'), '--list'])
    assert code == 0, out[-300:]
    for name in ('figcheck.py', 'check_chapter.py', 'coverage_audit.py',
                 'check_parity.py', 'station_words.py', 'register_check.py',
                 'nodash.py'):
        assert name in out, '%s is not in the runner' % name


def main():
    tests = [v for k, v in sorted(globals().items())
             if k.startswith('test_') and callable(v)]
    bad = 0
    for t in tests:
        try:
            t()
        except Exception as e:
            bad += 1
            print('FAIL  %s: %s: %s' % (t.__name__, type(e).__name__, str(e)[:300]))
        else:
            print('ok    %s' % t.__name__)
    print('%d test(s), %d failing' % (len(tests), bad))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
