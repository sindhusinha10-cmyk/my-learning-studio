#!/usr/bin/env python3
"""The in-chapter revision panel: four parts, derived from the chapter it closes.

    from panels import panel
    panel(html_of_chapter, '18-emergency')   # the panel, or '' if the page is bare

Every content chapter ends with the same four parts, and not one of them is a new
fact. Each is a reading of what the chapter already prints, so a panel cannot
disagree with the chapter it closes:

  1. the key articles, counted, with the station that argues each one
  2. the landmark cases, found by looking for the cases of the doctrines table in
     the chapter's own text, with the doctrine and the year
  3. the timeline, the years the chapter prints, each with the station that
     prints it
  4. the State paper, the Provisions the chapter's Madhya Pradesh station names,
     which are the ones a State commission asks by name

The panel is appended at build time and not written into the sources, so the
sources stay the author's and a rebuilt panel follows a rebuilt chapter.
"""
import re

import html as _html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import const_doctrines  # noqa: E402

TAG = re.compile(r'<[^>]+>')
SVG = re.compile(r'<svg\b.*?</svg>', re.S)
H2 = re.compile(r'<h2\b([^>]*)>(.*?)</h2>', re.S)
ARTICLE = re.compile(r'\bArticles?\s+(\d{1,3}[A-Z]{0,4})\b')
YEAR = re.compile(r'\b(1[89]\d\d|20[0-2]\d)\b')


def esc(s):
    return _html.escape(str(s), quote=False)


def stations(html):
    """[(id, number, heading, body)] in reading order, the body without drawings."""
    out = []
    marks = list(H2.finditer(html))
    for i, m in enumerate(marks):
        attrs, head = m.group(1), TAG.sub(' ', m.group(2))
        sid = re.search(r'id="([^"]+)"', attrs)
        num = re.search(r'data-num="([^"]+)"', attrs)
        end = marks[i + 1].start() if i + 1 < len(marks) else len(html)
        body = SVG.sub(' ', html[m.end():end])
        out.append((sid.group(1) if sid else '', num.group(1) if num else '',
                    ' '.join(head.split()), body))
    return out


def key_articles(sts, limit=6):
    """Articles by the number of times the chapter names them, with their station."""
    counts, where = {}, {}
    for sid, num, head, body in sts:
        for art in ARTICLE.findall(head + ' ' + body):
            counts[art] = counts.get(art, 0) + 1
            where.setdefault(art, (num or sid, head))
    rows = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return [(art, n) + where[art] for art, n in rows[:limit]]


def cases(text, limit=6):
    """The doctrines table cases this chapter names, with the station that names them."""
    low = text.lower()
    found = []
    for case, year, bench, doctrine, _status, key in const_doctrines.DOCTRINES:
        if key.lower() in low:
            found.append((case, year, doctrine))
    found.sort(key=lambda r: r[1])
    return found[:limit]


def timeline(sts, limit=8):
    """The years the chapter prints, in order, with the station that prints each."""
    seen = {}
    for sid, num, head, body in sts:
        for y in YEAR.findall(head + ' ' + body):
            seen.setdefault(y, num or sid)
    return sorted(seen.items())[:limit]


def state_paper(sts, limit=5):
    """What the Madhya Pradesh station names, which is the State paper's own list."""
    for sid, num, head, body in sts:
        if 'Madhya Pradesh' in head:
            arts = []
            for art in ARTICLE.findall(head + ' ' + body):
                if art not in arts:
                    arts.append(art)
            return (num or sid, head, arts[:limit])
    return ('', '', [])


def panel(html, slug):
    """The four parts, as HTML to append to a built chapter. '' when there is nothing."""
    sts = stations(html)
    if not sts:
        return ''
    body_text = ' '.join(TAG.sub(' ', SVG.sub(' ', html)).split())
    keys = key_articles(sts)
    found = cases(body_text)
    years = timeline(sts)
    sid_mp, head_mp, arts_mp = state_paper(sts)
    out = ['<h2 id="panel-' + esc(slug) + '">The revision panel</h2>']
    out.append('<p>Four parts, and each one is a reading of the chapter and not a new fact: the '
               'articles it names most, the cases it names at all, the years it prints, and the '
               'provisions the State station names.</p>')
    if keys:
        out.append('<h3>The key articles, and where each is argued</h3>')
        out.append('<div class="tablewrap"><table><thead><tr><th>article</th>'
                   '<th>named how often</th><th>the station that argues it</th>'
                   '</tr></thead><tbody>')
        for art, n, _sid, head in keys:
            out.append(f'<tr><td><b>Article {esc(art)}</b></td><td>{n}</td>'
                       f'<td>{esc(head[:90])}</td></tr>')
        out.append('</tbody></table></div>')
    if found:
        out.append('<h3>The cases, and what each one settled</h3>')
        out.append('<div class="tablewrap"><table><thead><tr><th>the case</th><th>year</th>'
                   '<th>the doctrine</th></tr></thead><tbody>')
        for case, year, doctrine in found:
            out.append(f'<tr><td><b>{esc(case)}</b></td><td>{year}</td>'
                       f'<td>{esc(doctrine)}</td></tr>')
        out.append('</tbody></table></div>')
    else:
        out.append('<h3>The cases, and what each one settled</h3><p>This chapter names none of '
                   'the cases of the doctrines index; its argument runs on the text of the '
                   'Constitution and on the record, and the cases belong to the chapters that '
                   'carry them.</p>')
    if years:
        out.append('<h3>The years it prints, in order</h3>')
        out.append('<div class="tablewrap"><table><thead><tr><th>year</th>'
                   '<th>where the chapter prints it</th></tr></thead><tbody>')
        for year, where in years:
            out.append(f'<tr><td><b>{year}</b></td><td>{esc(where)}</td></tr>')
        out.append('</tbody></table></div>')
    if head_mp:
        out.append('<h3>The State paper: what the Madhya Pradesh station names</h3>')
        named = ', '.join('Article ' + a for a in arts_mp) if arts_mp else 'no article'
        out.append(f'<div class="box mp"><span class="tag">MP 1 · Madhya Pradesh</span>'
                   f'<p>The station <b>{esc(head_mp)}</b> names {esc(named)}, and those are the '
                   'provisions a State commission asks by name.</p></div>')
    else:
        out.append('<h3>The State paper: what the Madhya Pradesh station names</h3>'
                   '<p>This chapter carries no station of its own for Madhya Pradesh; the State '
                   'provisions it needs are in the chapter that does.</p>')
    out.append('<p>Sources. The chapter above, read back: the articles are its own citations, the '
               'cases are the doctrines index matched against its own text, and the years are its '
               'own dates.</p>')
    return '\n'.join(out)
