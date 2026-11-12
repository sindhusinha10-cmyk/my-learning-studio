#!/usr/bin/env python3
"""Make every inline SVG self-contained.

The figures were authored with CSS classes (`class="box-amber"`, `t-label`) and
`var(--palette)` fills that live in `assets/notes.css`. That is fine in a
browser and fatal everywhere else: a rasteriser, a PDF export, an EPUB, an
email, or any page where the stylesheet has not loaded renders the boxes black
and the text invisible. It is the single reason the notes look like they have
no images.

This module resolves each class and each `var(--x)` into an inline `style=`
attribute at build time, so the SVG carries its own appearance.

    from inline_svg import inline_all
    html_out = inline_all(html_in)
"""
import re

PALETTE = {
    'paper': '#fbfaf7', 'panel': '#ffffff',
    'ink': '#16181d', 'ink-soft': '#3d434e', 'ink-mute': '#6b7280',
    'rule': '#e3ded2', 'rule-strong': '#cfc7b4',
    'saffron': '#c2410c', 'saffron-soft': '#fdf1e3',
    'indigo': '#3b3b98', 'indigo-soft': '#ecebfa',
    'green': '#14684f', 'green-soft': '#e7f4ef',
    'crimson': '#a51d2d', 'crimson-soft': '#fbeaec',
    'gold': '#8a6d1f', 'gold-soft': '#f8f1dc',
}

ALIAS = {'amber': 'saffron', 'amber-soft': 'saffron-soft',
         'red': 'crimson', 'red-soft': 'crimson-soft',
         'blue': 'indigo', 'blue-soft': 'indigo-soft'}
SANS = "DejaVu Sans,Segoe UI,Roboto,Helvetica,Arial,sans-serif"
MONO = "DejaVu Sans Mono,Consolas,Menlo,monospace"

# class -> style properties
CLASSES = {
    't-title': {'font-size': '15px', 'font-weight': '700', 'fill': 'ink'},
    't-label': {'font-size': '12px', 'fill': 'ink-soft'},
    't-mute': {'font-size': '11px', 'fill': 'ink-mute'},
    't-year': {'font-family': MONO, 'font-size': '12px', 'font-weight': '700'},
    't-strong': {'font-weight': '700'},
    'box': {'fill': 'panel', 'stroke': 'rule-strong', 'stroke-width': '1.4'},
    'box-tint': {'fill': 'rule', 'stroke': 'rule-strong', 'stroke-width': '1.2'},
    'box-amber': {'fill': 'saffron-soft', 'stroke': 'saffron', 'stroke-width': '1.4'},
    'box-indigo': {'fill': 'indigo-soft', 'stroke': 'indigo', 'stroke-width': '1.4'},
    'box-green': {'fill': 'green-soft', 'stroke': 'green', 'stroke-width': '1.4'},
    'box-crimson': {'fill': 'crimson-soft', 'stroke': 'crimson', 'stroke-width': '1.4'},
    'box-gold': {'fill': 'gold-soft', 'stroke': 'gold', 'stroke-width': '1.4'},
    'ln': {'stroke': 'rule-strong', 'stroke-width': '1.6', 'fill': 'none'},
    'ln-strong': {'stroke': 'ink-soft', 'stroke-width': '2', 'fill': 'none'},
    'ln-dash': {'stroke': 'ink-mute', 'stroke-width': '1.4', 'stroke-dasharray': '5 4',
                'fill': 'none'},
    'arrow': {'stroke': 'ink-soft', 'stroke-width': '1.8', 'fill': 'none'},
    'dot': {'fill': 'saffron'},
}

VAR = re.compile(r'var\(--([a-z-]+)\)')
TAG = re.compile(r'<(text|rect|line|path|circle|polygon|polyline|g|tspan)\b([^>]*)>')
CLASS_ATTR = re.compile(r'\s*class="([^"]*)"')
# The lookbehind matters: without it this also matches the style="italic"
# inside font-style="italic", and leaves a broken "font-" behind.
STYLE_ATTR = re.compile(r'(?<![-\w])\s*style="([^"]*)"')
PAINT_ATTR = re.compile(r'\b(fill|stroke)="(var\(--[a-z-]+\))"')


UNRESOLVED = set()


def resolve_vars(s):
    def sub(m):
        name = m.group(1)
        name = ALIAS.get(name, name)
        if name == 'font-sans':
            return SANS
        if name == 'font-mono':
            return MONO
        if name == 'font-serif':
            return "Georgia,'Times New Roman',serif"
        if name in PALETTE:
            return PALETTE[name]
        UNRESOLVED.add(m.group(1))
        return '#6b7280'          # never black: an unknown name is a bug, not a colour
    return VAR.sub(sub, s)


def parse_style(s):
    out = {}
    for part in s.split(';'):
        if ':' in part:
            k, v = part.split(':', 1)
            out[k.strip()] = v.strip()
    return out


def class_style(classes):
    out = {}
    for c in classes.split():
        out.update(CLASSES.get(c, {}))
    return out


def fix_tag(m):
    tag, attrs = m.group(1), m.group(2)

    cm = CLASS_ATTR.search(attrs)
    sm = STYLE_ATTR.search(attrs)
    classes = cm.group(1) if cm else ''
    inline = parse_style(sm.group(1)) if sm else {}

    props = {k: PALETTE.get(v, v) for k, v in class_style(classes).items()}
    # defaults for text tags that had no class
    # Only where the drawing has not chosen a face itself: a plate title set in
    # the serif must not be overridden by a house default injected as a style.
    if tag in ('text', 'tspan') and 'font-family' not in attrs:
        props.setdefault('font-family', SANS)
    props.update({k: resolve_vars(v) for k, v in inline.items()})   # author wins

    # painting attributes that still carry a var()
    for attr, val in PAINT_ATTR.findall(attrs):
        props[attr] = resolve_vars(val)

    attrs = CLASS_ATTR.sub('', attrs)
    attrs = STYLE_ATTR.sub('', attrs)
    attrs = PAINT_ATTR.sub('', attrs)
    attrs = resolve_vars(attrs)

    if props:
        css = ';'.join(f'{k}:{v}' for k, v in props.items())
        attrs = f'{attrs} style="{css}"'
    return f'<{tag}{attrs}>'


def inline_svg(svg):
    """Resolve classes and vars inside one <svg>...</svg>."""
    if 'xmlns=' not in svg.split('>')[0]:
        svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    out = TAG.sub(fix_tag, svg)
    # anything left in attributes (e.g. stop-color) is still a var
    out = resolve_vars(out)
    return out


SVG_BLOCK = re.compile(r'<svg\b.*?</svg>', re.S)


_IDS = re.compile(r'\bid="([^"]+)"')
_URLREF = re.compile(r'url\(#([^)]+)\)')


def unique_ids(svg, n):
    """Give one SVG's internal ids a page-unique suffix.

    Every figkit figure defines a marker called "ar", so a page holding more
    than one figure has duplicate ids and the second figure's arrows come out
    with no head at all. Renaming per figure fixes the whole class of bug.
    """
    ids = _IDS.findall(svg)
    if not ids:
        return svg
    for old in set(ids):
        svg = svg.replace(f'id="{old}"', f'id="{old}-{n}"')
        svg = svg.replace(f'url(#{old})', f'url(#{old}-{n})')
        svg = svg.replace(f'href="#{old}"', f'href="#{old}-{n}"')
    return svg


SIZING = 'display:block;width:100%;height:auto'


def sized(svg):
    """Make the drawing take the width of whatever contains it.

    Rules and colours are only half of self-containment. An <svg> with a
    viewBox and no width, opened without the site stylesheet, falls back to the
    browser's default replaced size of 300 by 150 pixels: the drawing is there,
    the words inside it are unreadable, and the page looks as though no figures
    were generated. The layout rule belongs on the element, not in the sheet.
    """
    head, sep, rest = svg.partition('>')
    if f'width:100%' in head.replace(' ', ''):
        return svg
    if 'style="' in head:
        head = head.replace('style="', f'style="{SIZING};', 1)
    else:
        head = head + f' style="{SIZING}"'
    return head + sep + rest


FIGURE_BLOCK = re.compile(r'<figure\b.*?</figure>', re.S)


def frame_wide(html):
    """Give a drawing shown past the page column the frame that scrolls it.

    `figkit.frame_class()` decides, from the width the drawing declares, whether
    its figure is a `fig` or a `fig page`; this walks the figures and applies it.
    It runs in both builders, so a drawing is framed on the site surface, in the
    book chapter and in the assembled book from one rule rather than three.

    A figure whose class does not carry `fig` is left alone: a scene is a
    photograph and is shown full width by its own stylesheet, and a class this
    builder has never heard of is not this builder's to rewrite.
    """
    import figkit

    def one(m):
        block = m.group(0)
        tag = re.match(r'<figure\b[^>]*>', block)
        if not tag:
            return block
        cls = re.search(r'class="([^"]*)"', tag.group(0))
        if not cls or 'fig' not in cls.group(1).split():
            return block
        want = figkit.frame_class(block, base=cls.group(1))
        if want == cls.group(1):
            return block
        head = tag.group(0).replace('class="%s"' % cls.group(1),
                                    'class="%s"' % want, 1)
        return head + block[tag.end():]

    return FIGURE_BLOCK.sub(one, html)


def inline_all(html):
    counter = {'n': 0}

    def one(m):
        counter['n'] += 1
        return unique_ids(sized(inline_svg(m.group(0))), counter['n'])
    return frame_wide(SVG_BLOCK.sub(one, html))


def anchor_figures(html, slug=''):
    """Give each <figure> an id and return [(id, label, caption-text)]."""
    found = []

    def repl(m):
        block = m.group(0)
        cap = re.search(r'<figcaption>(.*?)</figcaption>', block, re.S)
        text = re.sub(r'<[^>]+>', ' ', cap.group(1)) if cap else ''
        text = ' '.join(text.split())
        lab = re.search(r'Figure\s*(\d+[a-z]?(?:\.\d+)?)', text)
        label = lab.group(1) if lab else str(len(found) + 1)
        fid = 'fig-' + label.replace('.', '-')
        if slug:
            fid = f'{slug}-{fid}'
        if 'id=' not in block.split('>')[0]:
            block = block.replace('<figure', f'<figure id="{fid}"', 1)
        # short caption: first sentence after the dash
        short = re.split(r'[ - --]\s', text, maxsplit=1)
        brief = (short[1] if len(short) > 1 else text)
        brief = re.sub(r'^Figure\s*[\d.]+\s*', '', brief).strip()
        found.append((fid, label, brief[:90]))
        return block

    return re.sub(r'<figure\b.*?</figure>', repl, html, flags=re.S), found


def number_figures(html, chapter=None):
    """Prefix each caption with a small tag: 'Fig 8.3' when the author numbered
    it, 'Fig 2' when they did not. Numbers are never invented."""
    n = [0]

    def repl(m):
        block = m.group(0)
        n[0] += 1
        cap = re.search(r'<figcaption>(.*?)</figcaption>', block, re.S)
        if not cap:
            return block
        inner = cap.group(1).strip()
        m2 = re.search(r'<b>\s*Figure\s*(\d+[a-z]?(?:\.\d+)?)', inner)
        label = f'Fig {m2.group(1)}' if m2 else f'Fig {n[0]}'
        new = (f'<figcaption><span class="fignum">{label}</span>'
               f'{inner}</figcaption>')
        return block.replace(cap.group(0), new)

    return re.sub(r'<figure\b.*?</figure>', repl, html, flags=re.S)


if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        s = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8').write(number_figures(inline_all(s)))
        print('inlined', p)
