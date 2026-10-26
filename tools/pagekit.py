#!/usr/bin/env python3
"""The mixed-carrier page kit: four carriers on one A4 sheet.

The grammar is the auditor's, from `polity/prompts/ch01-mixed-carrier-dispatch.md`:

  CARD   five fixed fields repeated across cases, read down the column
  ARROW  a wait, a lag, a sequence; length carries the number
  TABLE  a list to scan, one line a row
  TEXT   the argument as written in the hall, numbered

Support: two sentence rails of twenty words, a glossary strip of twelve word glosses,
and one answer box of 120 words.

Every builder under `tools/build_page_*.py` imports this and nothing in `polity/audit/`.
The kit refuses an overflow at build time: a cell over twelve words is two facts, and a
page whose total falls outside 600 to 950 words is a page that has not been compressed.
"""
import os
import re

W, H = 1240, 1754
M = 36
COL, GUT = 88, 10

INK, MUTE, RULE = '#23211e', '#6f675c', '#d8d0c0'
PAPER = '#faf7f0'
RED, GREEN, BLUE, OCHRE = '#9c3f33', '#4f6b45', '#37556b', '#8b7434'
TINTS = {'paper': '#fffdf8', 'flat': '#f2ece0', 'red': '#f6e7e3', 'green': '#e9efe4',
         'blue': '#e6ecf1', 'ochre': '#f4ecd6', 'ink': '#2b2a26'}
SERIF = 'DejaVu Serif, Georgia, serif'
SANS = 'DejaVu Sans, Verdana, sans-serif'

VERBS = set("""abolishes abolished abolishing asserts asserted begins began brings brought
buys came comes creates created cuts cut declares did does ends ended gives gave grants
granted hands handed holds held keeps kept makes made moves opened passed raises raised
removes removed repeals repealed replaces replaced restores restored sells sold sets set
stops stopped takes took tells told transfers transferred writes wrote""".split())


class Overflow(Exception):
    """A cell, a label or a page that breaks a budget in the dispatch."""


class Page:
    def __init__(self, title, subtitle, tag):
        self.o = []
        self.title = title
        self.subtitle = subtitle
        self.tag = tag
        self.marks = []
        self.o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                      f'data-kind="page" role="img" aria-label="{esc(title)}. {esc(subtitle)}">')
        self.o.append('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" '
                      'markerWidth="6" markerHeight="6" orient="auto">'
                      f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTE}"/></marker></defs>')
        self.o.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
        budget(title, 6, 'page title')
        budget(subtitle, 12, 'page subtitle')
        self.text(M, 54, title, 20, INK, True, family=SERIF)
        self.text(M, 78, subtitle, 10.5, MUTE)
        self.text(W - M, 54, tag, 9.5, OCHRE, True, 'end')
        self.line(M, 94, W - M, 94, INK, 1.6)

    # ---------------------------------------------------------------- primitives
    def text(self, x, y, t, size=11, colour=INK, bold=False, anchor='start',
             family=SANS, italic=False):
        fw = ' font-weight="700"' if bold else ''
        fs = ' font-style="italic"' if italic else ''
        self.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" '
                      f'font-size="{size}"{fw}{fs} fill="{colour}" '
                      f'text-anchor="{anchor}">{esc(t)}</text>')

    def line(self, x1, y1, x2, y2, colour=RULE, width=1.0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                      f'stroke="{colour}" stroke-width="{width}"{d}/>')

    def rect(self, x, y, w, h, tint='paper', stroke=RULE, width=1.1, rx=0):
        r = f' rx="{rx}"' if rx else ''
        self.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"{r} '
                      f'fill="{TINTS[tint]}" stroke="{stroke}" stroke-width="{width}"/>')

    def band(self, x, y, w, title, note=None, h=26):
        self.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" '
                      f'fill="none" stroke="{RULE}"/>')
        self.text(x + 12, y + 18, title.upper(), 10.6, INK, True)
        if note:
            self.text(x + w - 12, y + 18, note, 8.8, MUTE, False, 'end')

    # ---------------------------------------------------------------- CARD
    def cards(self, x, y, w, cases, per_row=3, h=None, gap=14, field_lead=13):
        """cases: [(name, years, [(FIELD, cell), ...]), ...]. Five fields, equal cards.

        With h left as None the card is sized to its fullest case, so no card carries a
        half empty band at the foot.
        """
        n = len(cases)
        cw = (w - gap * (per_row - 1)) / per_row
        if h is None:
            need = 0
            for _name, _years, fields in cases:
                body = 60
                for _label, cell in fields:
                    body += field_lead + 12.4 * len(wrap(cell, int(cw / 5.9))) + 7
                need = max(need, body)
            h = need + 12
        rows = (n + per_row - 1) // per_row
        for i, (name, years, fields) in enumerate(cases):
            cx = x + (i % per_row) * (cw + gap)
            cy = y + (i // per_row) * (h + gap)
            self.rect(cx, cy, cw, h, 'paper')
            self.o.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="42" '
                          f'fill="{TINTS["flat"]}"/>')
            self.text(cx + 12, cy + 19, name, 12.6, INK, True)
            self.text(cx + 12, cy + 34, years, 9.6, MUTE)
            fy = cy + 60
            for label, body in fields:
                budget(label, 1, 'card field label')
                budget(body, 12, f'card cell, {name}')
                self.text(cx + 12, fy, label.upper(), 8.4, OCHRE, True)
                fy += field_lead
                for row in wrap(body, int(cw / 5.9)):
                    self.text(cx + 12, fy, row, 9.4, INK)
                    fy += 12.4
                fy += 7
        return y + rows * h + (rows - 1) * gap

    # ---------------------------------------------------------------- ARROW
    def arrows(self, x, y, w, rows, unit='years', h=None, step=26):
        """rows: [(name, start, end, produced, lag)] with lag None for a broken arrow.

        Bar length carries the wait in years, so a 35 year lag is 35 units of ink and a
        case that produced nothing gets a broken arrow instead of a short one.
        """
        lags = [r[4] for r in rows if r[4]]
        top = max(lags) if lags else 1
        name_w, date_w, bar_w = 300, 120, 300
        bar_x = x + 24 + name_w + date_w + 20
        for i, (name, start, end, produced, lag) in enumerate(rows):
            ry = y + 34 + i * step
            self.text(x + 24, ry, name, 10.4, INK)
            self.text(x + 24 + name_w, ry, f'{start} to {end}' if end else str(start),
                      9.6, MUTE)
            if lag is None:
                self.line(bar_x, ry - 4, bar_x + bar_w * 0.75, ry - 4, RED, 2.2, '9 6')
                self.text(bar_x + bar_w * 0.75 + 8, ry, 'nothing', 9, RED, True)
            else:
                length = max(6.0, bar_w * lag / top)
                self.o.append(f'<line x1="{bar_x:.1f}" y1="{ry - 4:.1f}" x2="{bar_x + length:.1f}" '
                              f'y2="{ry - 4:.1f}" stroke="{BLUE}" stroke-width="2.4" '
                              f'marker-end="url(#ah)"/>')
                self.o.append(f'<circle cx="{bar_x:.1f}" cy="{ry - 4:.1f}" r="3.4" '
                              f'fill="{BLUE}"/>')
                budget_label = f'{lag} {unit.rstrip("s") if lag == 1 else unit}'
                self.text(bar_x + length + 8, ry, budget_label, 9, BLUE, True)
            self.text(bar_x + bar_w + 130, ry, produced, 9.4, INK)
        return y + 34 + len(rows) * step

    # ---------------------------------------------------------------- TABLE
    def table(self, x, y, w, cols, rows, colw, head=True, lead=19, size=9.4, note=None):
        """cols: header labels. rows: tuples of cells. First cell is a name, no verb.

        Row height follows the tallest cell, so a two line row never draws on the row
        below it. `lead` is the floor.
        """
        left = x + 10
        if head:
            for i, c in enumerate(cols):
                self.text(left + sum(colw[:i]), y, c.upper(), 8.4, OCHRE, True)
            self.line(x + 8, y + 8, x + w - 8, y + 8)
            ry = y + 26
        else:
            ry = y + 6
        for row in rows:
            parts = []
            for i, cell_text in enumerate(row):
                limit = 8 if i == 0 else 12
                budget(cell_text, limit, f'table cell {i}')
                if i == 0:
                    first = cell_text.split()[0].lower().strip('\u00b7')
                    if first in VERBS:
                        raise Overflow(f'table first cell opens with a verb: {cell_text}')
                parts.append(wrap(cell_text, int(colw[i] / (size * 0.545))))
            lines = max(len(p) for p in parts)
            for i, p in enumerate(parts):
                for j, part in enumerate(p):
                    self.text(left + sum(colw[:i]), ry + j * 11.6, part, size, INK, i == 0)
            step = max(lead, lines * 11.6 + 8)
            self.line(x + 8, ry + step - 12, x + w - 8, ry + step - 12, RULE, 0.7)
            ry += step
        if note:
            self.text(left, ry + 4, note, 8.6, MUTE, False, 'start', SANS, True)
        return ry

    # ---------------------------------------------------------------- TEXT
    def textblock(self, x, y, w, title, numbered, size=10.2, lead=15, tint='paper'):
        """The argument as written in the hall: numbered reasons, 120 words at most.

        The block measures itself, so a two line reason and a one line reason produce the
        same padding at the foot.
        """
        per = int((w - 44) / (size * 0.52))
        total = sum(len(i.split()) for i in numbered)
        if total > 120:
            raise Overflow(f'text block {title} has {total} words, limit 120')
        lines = sum(len(wrap(i, per)) for i in numbered)
        h = 50 + lines * lead + 12
        self.rect(x, y, w, h, tint)
        self.text(x + 14, y + 20, title.upper(), 10, INK, True)
        self.line(x + 12, y + 28, x + w - 12, y + 28)
        ry = y + 48
        for i, item in enumerate(numbered, 1):
            self.text(x + 14, ry, f'{i}.', 9.6, OCHRE, True)
            for row in wrap(item, per):
                self.text(x + 34, ry, row, size, INK)
                ry += lead
        return y + h


    def answerbox(self, x, y, w, h, parts, total_words, total_marks):
        self.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" '
                      f'fill="{TINTS["ink"]}"/>')
        self.text(x + 14, y + 20, 'WRITE THIS: THE ANSWER IN THE HALL', 10.4, '#f4ecd6', True)
        self.line(x, y + 28, x + w, y + 28, '#6a655c')
        step = (h - 62) / len(parts)
        ry = y + 46
        for part, words, marks in parts:
            self.text(x + 14, ry, part.upper(), 8.2, '#c9bda4', True)
            self.text(x + 108, ry, words, 8.2, '#a89c84')
            self.text(x + w - 14, ry, marks, 9.6, '#f4ecd6', True, 'end')
            ry += step
        self.line(x + 14, y + h - 30, x + w - 14, y + h - 30, '#6a655c')
        self.text(x + 14, y + h - 13, 'total', 8.2, '#c9bda4', True)
        self.text(x + 108, y + h - 13, total_words, 8.2, '#a89c84')
        self.text(x + w - 14, y + h - 13, total_marks, 9.6, '#f4ecd6', True, 'end')

    # ---------------------------------------------------------------- support
    def rails(self, y, lines, x=M, w=W - 2 * M):
        for i, rail in enumerate(lines):
            budget(rail, 20, 'sentence rail')
            self.text(x, y + i * 22, rail, 12.4, INK, False, family=SERIF)

    def glossary(self, x, y, w, terms, h=None):
        h = h or (30 + 24 * len(terms))
        self.rect(x, y, w, h, 'paper')
        self.text(x + 14, y + 18, 'TERMS TO USE', 9.6, INK, True)
        self.line(x + 12, y + 26, x + w - 12, y + 26)
        ry = y + 44
        for term, gloss in terms:
            budget(gloss, 12, f'gloss, {term}')
            self.text(x + 14, ry, term, 9.4, INK, True)
            self.text(x + 168, ry, f'({gloss})', 9, MUTE)
            ry += 24
        return y + h

    # ---------------------------------------------------------------- finish
    def words(self):
        return sum(len(re.sub(r'<[^>]+>', '', t).split())
                   for t in re.findall(r'<text[^>]*>(.*?)</text>', '\n'.join(self.o), re.S))

    def footer(self, note):
        self.line(M, 1646, W - M, 1646, RULE)
        self.text(M, 1666, note, 8.6, MUTE)

    def save(self, path, low=600, high=950):
        self.o.append('</svg>')
        svg = '\n'.join(self.o)
        n = self.words()
        if not low <= n <= high:
            raise Overflow(f'page has {n} words, budget is {low} to {high}')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(svg)
        print(f'written {path}, {len(svg)} bytes, {n} words, '
              f'{svg.count("<text")} labels')
        return svg


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def budget(t, limit, where):
    n = len(t.split())
    if n > limit:
        raise Overflow(f'{where}: {n} words, limit {limit}: {t}')
    return t


def wrap(text, chars):
    out, cur = [], ''
    for word in text.split():
        trial = (cur + ' ' + word).strip()
        if len(trial) <= chars:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def colx(i, span=1):
    return M + i * (COL + GUT), span * COL + (span - 1) * GUT


def reembed(chapter, station, next_station, svg_path):
    """Refresh the page already inlined in a station, leaving its caption alone."""
    src = open(chapter, encoding='utf-8').read()
    i = src.index(f'<h2 id="{station}"')
    j = src.index(f'<h2 id="{next_station}"') if next_station else len(src)
    body = src[i:j]
    a = body.index('<figure class="fig page"')
    b = body.index('</figure>', a)
    svg = open(svg_path, encoding='utf-8').read().strip()
    inner = re.sub(r'<svg\b.*?</svg>', lambda m: svg, body[a:b], count=1, flags=re.S)
    if '<svg' not in inner:
        raise Overflow(f'{station} holds a page figure without an svg')
    out = src[:i] + body[:a] + inner + body[b:] + src[j:]
    open(chapter, 'w', encoding='utf-8').write(out)
    return out.count('<figure class="fig page"')


def embed(chapter, station, next_station, svg, plan, caption):
    """Put the page back into its station, and prove the station holds exactly one."""
    src = open(chapter, encoding='utf-8').read()
    i = src.index(f'<h2 id="{station}"')
    j = src.index(f'<h2 id="{next_station}"') if next_station else len(src)
    body = src[i:j]
    body = re.sub(r'<figure class="fig page".*?</figure>\s*', '', body, flags=re.S)
    h2end = body.index('</h2>') + len('</h2>')
    figure = (f'<figure class="fig page" data-plan="{plan}">\n{svg.strip()}\n'
              f'<figcaption>{caption}</figcaption>\n</figure>\n\n')
    body = body[:h2end] + '\n\n' + figure + body[h2end:].lstrip('\n')
    out = src[:i] + body + (src[j:] if next_station else '')
    open(chapter, 'w', encoding='utf-8').write(out)
    return out.count('<figure class="fig page"')
