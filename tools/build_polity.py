#!/usr/bin/env python3
"""Build the polity notes site.

Every page is authored as a *partial* in polity/src/<file>.html containing only
the article body (hero + sections). This script wraps each partial in the shared
shell, generates the sidebar from the page's own <h2> ids, wires prev/next and
rebuilds the hub grid. One source of truth for navigation across 27 pages.

    python3 tools/build_polity.py          # build all
    python3 tools/build_polity.py --check  # build to memory + verify only
"""
import argparse
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inline_svg  # noqa: E402  (local module, next to this file)
import nodash  # noqa: E402  (punctuation guard; see tools/nodash.py)
import plates
import figures_all  # noqa: E402
import panels  # noqa: E402  (the revision panel every content chapter closes with)

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = {}
GALLERY = []   # (slug, chapter title, figure html) in reading order
ROOT = os.path.join(HERE, '..', 'polity')
SRC = os.path.join(ROOT, 'src')

MODULES = [
    ('M1', 'Foundations', 'How the Constitution came to exist: the colonial acts, '
                          'the Assembly, and the argument about who wrote it.'),
    ('M2', 'The Constitutional Core', 'The Preamble, citizenship, territory, rights, '
                                      'directive principles and amendment.'),
    ('M3', 'Government Machinery', 'The system of government, and the Executive and '
                                   'Legislature at the Union and the State.'),
    ('M4', 'Judiciary & Emergency', 'The Supreme Court, the High Courts, and the '
                                    'three kinds of emergency.'),
    ('M5', 'Federalism & Local Government', 'Centre-state and inter-state relations, '
                                            'local government, UTs and tribal areas.'),
    ('M6', 'Bodies, Elections & Governance', 'Constitutional and statutory bodies, '
                                             'elections, administration and governance.'),
]

# num, slug, title, module, dek, tags, minutes
CHAPTERS = [
    ('00', 'index', 'Overview & study map', 'M1',
     'The whole course on one page: how to read it, what to study in what order, and the numbers worth memorising.',
     ['study map'], 6),
    ('01a', 'trading-company', 'Part 1 · A Licence Becomes a Power, 1600-1757', 'M1',
     'The charter of 1600, the factory system, the farman of 1717, the French war in the Carnatic, and Plassey.',
     ['charter', 'factory', 'Plassey'], 20),
    ('01b', 'company-rule', 'Part 2 · A Power Becomes a Government, 1757-1857', 'M1',
     'The diwani and the drain, the famine of 1770, and every Act from 1773 to 1853 with the failure it answered.',
     ['diwani', 'company rule', 'charter acts'], 75),
    ('01c', 'crown-and-transfer', 'Part 3 · A Government Becomes a Constitution, 1857-1947', 'M1',
     'Nine instruments from the Crown’s takeover to the Constitution: dyarchy, the federation that never formed, the transfer of power, and the machinery a republic kept.',
     ['crown rule', 'dyarchy', 'transfer of power'], 190),
    ('02', 'making-of-constitution', 'Making of the Constitution, 1946-50', 'M1',
     'The Constituent Assembly: how it was designed, what it did, and the eleven sessions that wrote the text.',
     ['constituent assembly', 'drafting committee'], 40),
    ('03', 'preamble', 'The Preamble', 'M2',
     'The Constitution’s identity card: source of authority, nature of the state, objectives, and the date.',
     ['42nd amendment', 'basic structure'], 30),
    ('03a', 'the-assembly', 'The Assembly · Who Was in the Room', 'M1',
     'The mandate, the franchise, the committees, the sittings and the divisions: the evidence file for the six charges.',
     ['constituent assembly', 'franchise', 'committees'], 30),
    ('03b', 'the-charges', '“An Elite Document”? · The Six Charges', 'M1',
     'Not elected, one party, lawyers, hurried, the League absent, no social revolution: six charges at their strongest, and the verdict.',
     ['debate', 'Austin', 'defeated amendments'], 34),
    ('03c', 'the-legacy', 'The Legacy, the Exam and the Present', 'M1',
     'What later generations did with the text, a model Mains answer, ten prelims items, Madhya Pradesh, and the two current affairs windows.',
     ['Mains', 'current affairs', 'Madhya Pradesh'], 28),
    ('04', 'mains-answer', 'Mains Answer Lab', 'M1',
     'Question decode, word budgets, a 249-word model answer, a Hindi version and the quote bank.',
     ['15 marks', 'answer writing'], 22),
    ('05', 'preamble', 'The Preamble (Archive)', 'M2',
     'The Constitution’s identity card: source of authority, nature of the state, objectives, and the date.',
     ['42nd amendment', 'basic structure'], 30),
    ('06', 'citizenship', 'Citizenship', 'M2',
     'Part II, the Citizenship Act 1955, five ways to become a citizen and three ways to stop being one.',
     ['Part II', 'CAA', 'OCI'], 28),
    ('07', 'union-and-territories', 'The Union and its Territory', 'M2',
     'Articles 1-4, the difference between “Union of States” and federation, and every reorganisation since 1953.',
     ['Article 3', 'states reorganisation'], 30),
    ('08a', 'architecture-of-rights', 'Rights I · The Architecture', 'M2',
     'Articles 12, 13 and 32: who can be sued, what counts as a law, which court enforces it, and how a right may lawfully be cut.',
     ['Article 12', 'Article 13', 'writs'], 44),
    ('08b', 'equality-and-freedom', 'Rights II · Equality & Freedom', 'M2',
     'Articles 14 to 22: intelligible differentia, the six freedoms of Article 19, and Article 21 from Gopalan to Puttaswamy.',
     ['Articles 14-22', 'Article 21'], 52),
    ('08c', 'exploitation-religion-minorities', 'Rights III · Exploitation, Religion, Minorities', 'M2',
     'Articles 23-30: forced labour, the freedom of religion, the essential-practices test, and the minority institution.',
     ['Articles 23-30', 'secularism'], 40),
    ('09', 'dpsp', 'Directive Principles & Fundamental Duties', 'M2',
     'Part IV and Part IVA: the conscience of the Constitution, and the conflict it was born into.',
     ['Part IV', 'welfare state', 'Minerva Mills'], 42),
    ('10', 'amendment-basic-structure', 'Amendment & Basic Structure', 'M2',
     'Article 368, three routes of amendment, and the doctrine that Parliament discovered it could not cross.',
     ['Article 368', 'Kesavananda'], 36),
    ('11', 'system-of-government', 'System of Government', 'M3',
     'Parliamentary, presidential and semi-presidential: why India chose the British model, and what it costs.',
     ['parliamentary', 'presidential'], 28),
    ('12', 'union-executive', 'Union Executive', 'M3',
     'President, Vice-President, Prime Minister and the Council of Ministers, their powers, elections and the real locus of authority.',
     ['President', 'Article 74'], 44),
    ('13', 'union-legislature', 'Union Legislature', 'M3',
     'Lok Sabha and Rajya Sabha: composition, officers, procedures, committees and the money chain.',
     ['Parliament', 'budget', 'committees'], 52),
    ('14', 'state-executive', 'State Executive', 'M3',
     'Governor, Chief Minister and the state council of ministers, and the office that answers to two masters.',
     ['Governor', 'Article 356'], 34),
    ('15', 'state-legislature', 'State Legislature', 'M3',
     'Vidhan Sabha and Vidhan Parishad: composition, the council question, and state law-making.',
     ['Vidhan Sabha', 'MLC'], 28),
    ('16', 'supreme-court', 'Supreme Court', 'M4',
     'Jurisdiction, judges, collegium, judicial review and the landmark cases that built Indian constitutional law.',
     ['collegium', 'judicial review'], 48),
    ('17', 'high-courts', 'High Courts', 'M4',
     'Organisation, jurisdiction, writ powers and the subordinate judiciary below them.',
     ['High Court', 'writs'], 30),
    ('18', 'emergency', 'Emergency Provisions', 'M4',
     'National, State and Financial emergency: the articles, the safeguards, and the 1975 precedent.',
     ['Article 352', 'Article 356', '44th amendment'], 40),
    ('19', 'centre-state-relations', 'Centre-State Relations', 'M5',
     'Legislative, administrative and financial relations, plus the commissions and conflicts.',
     ['three lists', 'Finance Commission'], 44),
    ('20', 'inter-state-relations', 'Inter-State Relations', 'M5',
     'Cooperative and contentious federalism: water disputes, councils, and the institutions of coordination.',
     ['Article 262', 'Inter-State Council'], 26),
    ('21', 'local-government', 'Local Government', 'M5',
     'Panchayati Raj and municipalities: the 73rd and 74th Amendments, structures, finances and committees.',
     ['73rd amendment', '74th amendment'], 38),
    ('22', 'uts-scheduled-tribal-areas', 'UTs, Scheduled & Tribal Areas', 'M5',
     'Union Territories, Articles 244 and 244A, the Sixth and Fifth Schedules, and the special provisions.',
     ['Sixth Schedule', 'Article 371'], 32),
    ('23', 'constitutional-bodies', 'Constitutional Bodies', 'M6',
     'EC, CAG, UPSC, Finance Commission, AG and the rest: who appoints them, what they do, and how independent they are.',
     ['ECI', 'CAG', 'UPSC'], 46),
    ('24', 'non-constitutional-bodies', 'Non-Constitutional Bodies', 'M6',
     'NITI Aayog, NHRC, CIC, CVC, CBI and Lokpal ,  statutory and executive bodies that do the state’s work.',
     ['NITI Aayog', 'NHRC', 'CBI'], 40),
    ('25', 'regulatory-quasi-judicial', 'Regulatory & Quasi-Judicial Bodies', 'M6',
     'SEBI, TRAI, RBI, CCI, NCLT and tribunals: the fourth branch nobody voted for.',
     ['regulators', 'tribunals'], 30),
    ('26', 'elections-rpa', 'Elections & Electoral Reforms', 'M6',
     'RPA 1950 and 1951, the Election Commission, expenditure limits, criminalisation and the reform debate.',
     ['RPA', 'electoral reform'], 36),
    ('27', 'administration-governance', 'Administration & Governance', 'M6',
     'Civil services, the administrative structure, and the governance themes that dominate Mains GS-II.',
     ['civil services', 'governance', 'transparency'], 40),
    ('28a', 'prelims-how-and-method', 'Prelims Bank · How It Works', 'M6',
     'Three tracks, the negative marking arithmetic, the elimination method and the time budget of a paper.',
     ['prelims', 'negative marking'], 16),
    ('28b', 'prelims-upsc', 'Prelims Bank · The UPSC Track', 'M6',
     'The Union prelims items, each with the key, the reason and the trap.',
     ['UPSC prelims', 'elimination'], 18),
    ('28c', 'prelims-mppsc', 'Prelims Bank · The State Tracks', 'M6',
     'The MPPSC items in the State vocabulary, and a column for the other State commissions.',
     ['MPPSC', 'State PSC'], 18),
    ('28d', 'prelims-mocks', 'Prelims Bank · Two Mocks', 'M6',
     'One timed mock in each pattern, with the marking and the key withheld.',
     ['mock', 'timed'], 12),
    ('28e', 'prelims-ledger', 'Prelims Bank · The Ledger', 'M6',
     'The disputed keys, the items by track, and the defect the ledger names.',
     ['ledger', 'disputed key'], 12),
    ('29a', 'mains-method', 'Mains Lab · Form and Budget', 'M6',
     'The facsimile page, the word band, and the four parts of an answer.',
     ['mains', 'word budget'], 14),
    ('29b', 'mains-upsc-bank', 'Mains Lab · The Union Bank', 'M6',
     'Instruction words, the limbs of a question, and the Union questions by chapter.',
     ['mains question', 'decode'], 14),
    ('29c', 'mains-models', 'Mains Lab · Twelve Answers', 'M6',
     'Twelve model answers in facsimile, each inside its band, each with a margin diagram.',
     ['model answer', 'facsimile'], 30),
    ('29d', 'mains-mppsc', 'Mains Lab · The State Lab', 'M6',
     'The State mains question, and where the State material sits.',
     ['MPPSC mains'], 12),
    ('29e', 'mains-ledger', 'Mains Lab · The Ledger', 'M6',
     'Twelve answers against their bands, and the six checks of a page.',
     ['ledger', 'check'], 12),
    ('28', 'mains-answer', 'Mains Answer Lab', 'M6',
     'Question decode, word budgets, a 249-word model answer, a Hindi version and the quote bank.',
     ['15 marks', 'answer writing'], 22),
]
BY_SLUG = {c[1]: c for c in CHAPTERS}


def nav_groups():
    out = []
    for mid, name, blurb in MODULES:
        items = [c for c in CHAPTERS if c[3] == mid]
        out.append((mid, name, blurb, items))
    return out


def extract_outline(body):
    """Sidebar entries from the page's own headings.

    Optional attributes on a heading:
      data-nav="Short label"   shorter sidebar label than the printed heading
      data-group="Part 1 ..."  starts a new labelled block in the sidebar
    """
    rows = []
    for m in re.finditer(r'<h([23])\b([^>]*)>(.*?)</h\1>', body, re.S):
        level, attrs, text = m.group(1), m.group(2), m.group(3)
        idm = re.search(r'id="([^"]+)"', attrs)
        want = level == '2' or 'data-nav' in attrs
        if not idm or not want:
            continue
        num = re.search(r'<span class="n">([\d.]+)</span>', text)
        short = re.search(r'data-nav="([^"]*)"', attrs)
        grp = re.search(r'data-group="([^"]*)"', attrs)
        label = re.sub(r'<[^>]+>', '', text)
        if short:
            label = short.group(1)
        else:
            label = re.sub(r'^\s*\d+[a-z]?[\d.]*\s*', '', label)
        label = ' '.join(label.split())
        if label:
            rows.append((level, idm.group(1), label,
                         num.group(1) if num else '',
                         grp.group(1) if grp else ''))
    return rows


def sidebar(slug, body, figs=()):
    out = ['<aside class="sidebar">']
    out.append('<h4>On this page</h4>')
    rows = extract_outline(body)
    if rows:
        for level, hid, label, num, grp in rows:
            if grp:
                out.append(f'<div class="navgroup">{html.escape(grp)}</div>')
            cls = ' class="sub"' if level == '3' else ''
            badge = f'<span>{html.escape(num)}</span>' if num else ''
            out.append(f'<a href="#{hid}"{cls} data-spy="1">{badge}{html.escape(label)}</a>')
    else:
        out.append('<a href="#top">Contents</a>')
    if figs:
        out.append(f'<details class="navbox"><summary>Figures and plates · {len(figs)}</summary>')
        for fid, label, brief in figs:
            out.append(f'<a class="figlink" href="#{fid}" title="{html.escape(brief)}">'
                       f'<span>{label}</span> {html.escape(brief[:34])}'
                       f'{"…" if len(brief) > 34 else ""}</a>')
        out.append('</details>')
    out.append('<details class="navbox"><summary>The course · 27 chapters</summary>')
    for mid, name, _, items in nav_groups():
        live = [c for c in items if c[1] != 'index']
        out.append(f'<div class="modnav"><a href="index.html#{mid}">'
                   f'<span class="mn">{mid}</span>{html.escape(name)}</a>')
        for c in live:
            active = ' class="active"' if c[1] == slug else ''
            out.append(f'<a href="{c[0]}-{c[1]}.html"{active} class="chap">'
                       f'<span>{c[0]}</span> {html.escape(c[2])}</a>'
                       if not active else
                       f'<a href="{c[0]}-{c[1]}.html" class="chap active">'
                       f'<span>{c[0]}</span> {html.escape(c[2])}</a>')
        out.append('</div>')
    out.append('</details>')
    out.append('</aside>')
    return '\n    '.join(out)


def crumb(slug):
    c = BY_SLUG.get(slug)
    if not c:
        return ''
    module = next((m for m in MODULES if m[0] == c[3]), None)
    mod = (f'<a href="index.html#{c[3]}">{html.escape(module[1])}</a>' if module else '')
    return (f'<nav class="crumb" aria-label="Breadcrumb">'
            f'<span class="sep">/</span>{mod}'
            f'<span class="sep">/</span><b>{html.escape(c[2])}</b></nav>')
    

def topbar(slug):
    links = ''.join(
        f'<a href="index.html#{mid}">{html.escape(name)}</a>'
        for mid, name, _ in MODULES)
    return f"""<header class="topbar">
  <button class="iconbtn" data-nav-toggle aria-label="Open contents">☰</button>
  <a class="brand" href="index.html"><b>Polity</b><span>Notes</span></a>
  {crumb(slug)}
  <div class="spacer"></div>
  <nav class="toplinks"><a href="book/read.html"><b>Read</b></a><a href="book/index.html">Book</a><a href="figures.html">Figures</a><a href="scenes.html">Scenes</a>{links}</nav>
  <button class="iconbtn" data-theme-toggle aria-label="Toggle theme">◐</button>
  <button class="iconbtn" data-print aria-label="Print">Print</button>
</header>"""


def prevnext(slug):
    order = [c for c in CHAPTERS if c[1] != 'index']
    idx = next((i for i, c in enumerate(order) if c[1] == slug), None)
    if idx is None:
        return ''
    parts = ['<div class="prevnext">']
    if idx > 0:
        p = order[idx - 1]
        parts.append(f'<a href="{p[0]}-{p[1]}.html"><span class="dir">Previous</span>'
                     f'<span class="nm">← {p[0]} · {html.escape(p[2])}</span></a>')
    else:
        parts.append('<a href="index.html"><span class="dir">Back</span>'
                     '<span class="nm">← Overview</span></a>')
    if idx < len(order) - 1:
        n = order[idx + 1]
        parts.append(f'<a href="{n[0]}-{n[1]}.html"><span class="dir">Next</span>'
                     f'<span class="nm">{n[0]} · {html.escape(n[2])} →</span></a>')
    else:
        parts.append('<a href="index.html"><span class="dir">Finish</span>'
                     '<span class="nm">Back to overview →</span></a>')
    parts.append('</div>')
    return '\n      '.join(parts)


def hub_grid(slug):
    out = []
    for mid, name, blurb, items in nav_groups():
        out.append(f'<h2 id="{mid}" class="mod"><span class="num">{mid}</span>'
                   f'{html.escape(name)}</h2>')
        out.append(f'<p class="modblurb">{html.escape(blurb)}</p>')
        out.append('<div class="topicgrid">')
        for num, cslug, title, _m, dek, tags, mins in items:
            if cslug == 'index':
                continue
            taghtml = ''.join(f'<span>{html.escape(t)}</span>' for t in tags)
            out.append(
                f'<a class="topic" href="{num}-{cslug}.html" data-filterable>'
                f'<div class="n">{num} · '
                + (mins if isinstance(mins, str) else f'{mins} min') + '</div>'
                f'<h3>{html.escape(title)}</h3>'
                f'<p>{html.escape(dek)}</p>'
                f'<div class="tags">{taghtml}</div></a>')
        out.append('</div>')
    return '\n      '.join(out)


# The attribution line. It names the three works the notes are checked against and
# nothing else: no coaching brand, no handout, no aggregator. Chapter 01 states the
# page range it was read against; every other chapter states the works.
FOOTER_CH01 = ('Sources: M. Laxmikanth, Indian Polity, 8th edition, chapter 1, pages 25 to 35; '
               'the Government of India Act 1935 as printed; Constituent Assembly Debates, '
               'volume VII. Every figure is hand authored SVG and prints at A4.')
FOOTER_GENERAL = ('Sources: M. Laxmikanth, Indian Polity, 8th edition; the Constitution of India '
                  'as printed; D.D. Basu, Introduction to the Constitution of India. Every figure '
                  'is hand authored SVG and prints at A4.')
FOOTER_INDEX = ('Polity Notes · complete GS-II course · static HTML, no dependencies, A4 print '
                'stylesheet.')

FONTS_CSS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "polity", "assets", "fonts.css")


def fonts_block():
    """The two @font-face rules, with the prefix this build needs.

    The site pages sit in polity/ beside assets/, so from a page here the files are
    at assets/fonts/. assets/fonts.css carries the token {{A}} because the book build
    inlines the same file from polity/book/, where the same files are at
    ../assets/fonts/. A page left holding the token fetches nothing and still looks
    handwritten, so tools/check_fonts.py resolves every url() after either build.
    """
    sheet = open(FONTS_CSS, encoding="utf-8").read()
    return '<style>\n' + sheet.replace("url({{A}}", "url(assets/") + '</style>\n'


PAGE = """<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Polity Notes</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="assets/notes.css">
{fonts}</head>
<body>
<div class="readbar"></div>

{topbar}

<div class="shell">
  {sidebar}

  <main class="main">
    <div class="wrap">
{body}
      {prevnext}

      <div class="footer">
        <p>{footer}</p>
      </div>
    </div>
  </main>
</div>
<script src="assets/notes.js"></script>
</body>
</html>
"""


def build(check=False):
    written, problems = 0, []
    if not os.path.isdir(SRC):
        sys.exit(f'missing {SRC}')
    for name in sorted(os.listdir(SRC)):
        if not name.endswith('.html'):
            continue
        slug = name[:-5]
        if slug == 'index':
            slug = 'index'
        else:
            slug = re.sub(r'^\d+[a-z]?-', '', slug)
        chapter = BY_SLUG.get(slug)
        if not chapter:
            problems.append(f'{name}: no manifest entry')
            continue
        # Chapter 01 has one source of truth: the book chapter. The site page is
        # the same text in the site's shell, so the two can never drift apart.
        BOOK_SRC = {'trading-company': '01a-trading-company.html',
                    'company-rule': '01b-company-rule.html',
                    'crown-and-transfer': '01c-crown-and-transfer.html',
                    'making-of-constitution': '02-making-of-constitution.html',
                    'citizenship': '06-citizenship.html',
                    'union-and-territories': '07-union-and-territories.html',
                    'equality-and-freedom': '08b-equality-and-freedom.html',
                    'exploitation-religion-minorities': '08c-exploitation-religion-minorities.html',
                    'architecture-of-rights': '08a-architecture-of-rights.html',
                    'dpsp': '09-dpsp.html',
                    'amendment-basic-structure': '10-amendment-basic-structure.html',
                    'system-of-government': '11-system-of-government.html',
                    'union-executive': '12-union-executive.html',
                    'union-legislature': '13-union-legislature.html',
                    'state-executive': '14-state-executive.html',
                    'state-legislature': '15-state-legislature.html',
                    'supreme-court': '16-supreme-court.html',
                    'high-courts': '17-high-courts.html',
                    'emergency': '18-emergency.html',
                    'the-assembly': '03a-the-assembly.html',
                    'the-charges': '03b-the-charges.html',
                    'the-legacy': '03c-the-legacy.html',
                    'preamble': '05-preamble.html',
                    'centre-state-relations': '19-centre-state-relations.html',
                    'inter-state-relations': '20-inter-state-relations.html',
                    'local-government': '21-local-government.html',
                    'uts-scheduled-tribal-areas': '22-uts-scheduled-tribal-areas.html',
                    'constitutional-bodies': '23-constitutional-bodies.html',
                    'non-constitutional-bodies': '24-non-constitutional-bodies.html',
                    'regulatory-quasi-judicial': '25-regulatory-quasi-judicial.html',
                    'elections-rpa': '26-elections-rpa.html',
                    'administration-governance': '27-administration-governance.html',
                    'prelims-how-and-method': '28a-prelims-how-and-method.html',
                    'prelims-upsc': '28b-prelims-upsc.html',
                    'prelims-mppsc': '28c-prelims-mppsc.html',
                    'prelims-mocks': '28d-prelims-mocks.html',
                    'prelims-ledger': '28e-prelims-ledger.html',
                    'mains-method': '29a-mains-method.html',
                    'mains-upsc-bank': '29b-mains-upsc-bank.html',
                    'mains-models': '29c-mains-models.html',
                    'mains-mppsc': '29d-mains-mppsc.html',
                    'mains-ledger': '29e-mains-ledger.html'}.get(slug, '')
        if BOOK_SRC:
            BOOK_SRC = os.path.join(ROOT, 'book', 'src', BOOK_SRC)
        if BOOK_SRC and os.path.exists(BOOK_SRC):
            body = open(BOOK_SRC, encoding='utf-8').read()
        else:
            body = open(os.path.join(SRC, name), encoding='utf-8').read()

        # tokens -> figures. The numbering is done once, at the end of the page,
        # by inline_svg.number_figures, so drawings and photographs share one
        # sequence (Fig 1 to Fig N) instead of two competing ones.
        def _marker(m):
            kind, name, flag = m.group(1), m.group(2), (m.group(3) or '')
            if kind == 'SCENE':
                return figures_all.scene_html(name, '')
            if kind == 'PLATE':
                return plates.plate_html(name, '')
            return figures_all.figure_html(name, '', bare=(flag == 'bare'))

        body = re.sub(r'<!--(FIG|SCENE|PLATE):([\w][\w -]*?)(?:#([\w.]+))?-->', _marker, body)

        # A marker the substitution did not recognise stays behind as an HTML
        # comment: an invisible hole where a figure should be. Say so loudly.
        for stray in re.findall(r'<!--(?:FIG|SCENE|PLATE|STORY)[^>]*-->', body):
            print(f'  UNEXPANDED {stray}  in {name}')

        # a wide table on a narrow screen should scroll, not shear the page
        if '<div class="tablewrap">' not in body:
            body, n_wrapped = re.subn(
                r'(<table\b[^>]*>)(.*?)(</table>)',
                r'<div class="tablewrap">\1\2\3</div>',
                body, flags=re.S)

        # every figure carries its own appearance, an id, and a visible label
        body = inline_svg.inline_all(body)
        # the same revision panel the book closes each content chapter with, so the
        # two surfaces of a chapter are one text and not two (D-52)
        _ch = re.search(r'data-chapter="(\d+)"', body)
        if _ch and 0 < int(_ch.group(1)) <= 26 and 'id="panel-' not in body:
            body = body + '\n' + panels.panel(body, slug)
        body, figs = inline_svg.anchor_figures(body, slug)
        body = inline_svg.number_figures(body)
        FIGS[slug] = figs
        if slug != 'index':
            for blk in re.findall(r'<figure\b.*?</figure>', body, re.S):
                GALLERY.append((slug, chapter[2], chapter[0], blk))

        if '<!--CHAPTERS-->' in body:
            body = body.replace('<!--CHAPTERS-->', hub_grid(slug))

        if slug == 'index':
            sb = '<aside class="sidebar"><h4>Modules</h4>' + ''.join(
                f'<a href="#{m}">{html.escape(n)}</a>' for m, n, _ in MODULES
            ) + '<h4>Reference</h4><a href="#numbers">Numbers</a>' \
                '<a href="#sources">Sources</a></aside>'
            pn = ''
        else:
            sb = sidebar(slug, body, figs)
            pn = prevnext(slug)

        desc = html.escape(chapter[4])[:180]
        footer = FOOTER_CH01 if slug in ('trading-company', 'company-rule',
                                'crown-and-transfer') else \
            (FOOTER_GENERAL if slug != 'index' else FOOTER_INDEX)

        page = PAGE.format(
            title=html.escape(chapter[2]), desc=desc, topbar=topbar(slug),
            sidebar=sb, body=body, prevnext=pn, footer=footer, fonts=fonts_block())

        out_path = os.path.join(ROOT, name)
        hits = nodash.enforce(page, name, soft=True)
        if hits:
            # the page is refused, not repaired: a mechanical swap would change
            # the sentence's meaning, so the source has to be fixed by hand
            problems.extend(hits)
            continue
        if check:
            if not os.path.exists(out_path):
                problems.append(f'{name}: would create')
        else:
            with open(out_path, 'w', encoding='utf-8') as fh:
                fh.write(page)
            written += 1
        print(f'  {"would build" if check else "built"}: {name}  '
              f'({len(page)//1024} KB)')
    if inline_svg.UNRESOLVED:
        problems.append('unresolved CSS variables in figures: '
                        + ', '.join(sorted(inline_svg.UNRESOLVED)))
    if not check:
        write_gallery()
        scenes_page()
    return written, problems


# The reading time badges are measured, not asserted: the counts come from the built
# pages, at the two rates stated in tools/reading_time.py. A page whose badge was written by
# hand is a page that lies about what it costs to read.
import reading_time  # noqa: E402

for _i, _ch in enumerate(CHAPTERS):
    if _ch[1] in ('trading-company', 'company-rule', 'crown-and-transfer'):
        _badge = reading_time.badge(_ch[1])
        if _badge:
            CHAPTERS[_i] = _ch[:6] + (_badge,)


CHAPTERS_TITLE = {'01': 'Historical Background', '08b': 'Rights II · Equality and Freedom'}


def scenes_page():
    """All generated scenes, in chapter order, each with the fact it illustrates.

    A scene carries no fact inside the picture, so the caption beside it does the
    work: the event, the year, and the one line saying what it changed.
    """
    sys.path.insert(0, HERE)
    import events_curated as E
    from figures_all import FACTS
    imgdir = os.path.join(ROOT, 'assets', 'img')
    have = {}
    if os.path.isdir(imgdir):
        for f in os.listdir(imgdir):
            if f.endswith(('.webp', '.png')):
                have[f.split('-')[0] + '-' + f.split('-')[1]] = f
    out = ['<div class="hero"><div class="eyebrow">Illustrated</div>',
           '<h1>The scenes</h1>',
           '<p class="dek">Every event in the course that has to be <em>seen</em> rather '
           'than tabulated: a battle, a crowd, a committee room. The picture carries the '
           'scene; the caption carries the fact, because a drawing must never become an '
           'unverifiable claim.</p></div>',
           '<p class="gallery-note">One scene per event, drawn in a single style. '
           'Diagrams are on <a href="figures.html">the figures page</a>.</p>']
    for key, scenes in E.SCENES.items():
        cur = {e[1]: e for e in E.CURATED.get(key, []) if e[3] == 'IMAGE'}
        out.append(f'<h2 id="ch{key}"><span class="num">{key}</span>'
                   f'{CHAPTERS_TITLE.get(key, key)}</h2>')
        for sid, title, _prompt, part in scenes:
            want = have.get(sid.lower())
            if not want:
                # a longer slug: 01-p29-bhagnadih belongs to the scene 01-P29-BHAGNADIH
                for f in sorted(os.listdir(imgdir)) if os.path.isdir(imgdir) else []:
                    if f.lower().startswith(sid.lower()) and f.endswith(('.webp', '.png')):
                        want = f
                        break
            if not want:
                continue
            # the curated row whose title matches this scene's title
            row = next((v for k, v in cur.items() if v[1].lower()[:14] in title.lower()
                        or title.lower()[:10] in v[1].lower()), None)
            if row:
                fact = f'<b>{html.escape(str(row[0]))}</b>: {html.escape(row[2])}'
            else:
                fact = FACTS.get(sid, '')
            out.append(
                f'<figure class="fig scene" id="{sid.lower()}">'
                f'<img src="assets/img/{want}" alt="{html.escape(title)}" loading="lazy">'
                f'<figcaption><span class="fignum">{sid}</span>'
                f'<b>{html.escape(title)}</b>'
                f'<span class="what">{fact}</span></figcaption></figure>')
    body = '\n'.join(out)
    sb = ('<aside class="sidebar"><h4>Scenes</h4>' + ''.join(
        f'<a href="#ch{k}">{k}</a>' for k in E.SCENES) + '</aside>')
    page = PAGE.format(title='The scenes', desc='Every illustrated event in the polity course',
                       topbar=topbar('scenes'), sidebar=sb, body=body, prevnext='',
                       footer='Generated illustrations in one house style. No date, name or '
                              'number appears inside a picture; the caption carries it.',
                       fonts=fonts_block())
    nodash.enforce(page, 'scenes.html')
    open(os.path.join(ROOT, 'scenes.html'), 'w', encoding='utf-8').write(page)
    print(f'  built: scenes.html')


def write_gallery():
    """Every figure in the course on one page, grouped by chapter."""
    out = ['<div class="hero"><div class="eyebrow">All figures</div>',
           '<h1>The diagrams, on one page</h1>',
           f'<p class="dek">Every one of the {len(GALLERY)} figures in the course, in reading '
           'order, each linked back to the paragraph it belongs to. If a diagram is doing its '
           'job you should be able to redraw it from memory a day later.</p></div>']
    seen = None
    nfig = 0
    for slug, title, num, blk in GALLERY:
        # every figure carries the same internal marker ids; make them unique on
        # this page, or two figures on one page share a marker and one renders wrong
        nfig += 1
        # every figkit figure numbers its marker ar-1 and every hand-drawn one
        # calls its markers ah and ahr, so both families collide on one page
        blk = inline_svg.unique_ids(blk, nfig)
        if slug != seen:
            seen = slug
            out.append(f'<h2 id="{slug}"><span class="num">{num}</span>'
                       f'<a href="{num}-{slug}.html">{html.escape(title)}</a></h2>')
        out.append(blk)
    body = '\n'.join(out)
    sb = ('<aside class="sidebar"><h4>Chapters</h4>' + ''.join(
        f'<a href="#{c[1]}">{c[0]} · {html.escape(c[2])}</a>'
        for c in {g[0]: (g[2], g[0], g[1]) for g in GALLERY}.values()) + '</aside>')
    page = PAGE.format(title='All figures', desc='Every diagram in the Polity Notes course',
                       topbar=topbar('figures'), sidebar=sb, body=body, prevnext='',
                       footer='Hand-authored SVG. Each figure is self-contained: no stylesheet '
                              'needed, so it prints, exports and embeds correctly.',
                       fonts=fonts_block())
    nodash.enforce(page, 'figures.html')
    open(os.path.join(ROOT, 'figures.html'), 'w', encoding='utf-8').write(page)
    print(f'  built: figures.html  ({len(GALLERY)} figures)')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    written, problems = build(check=args.check)
    print(f'\n{written} page(s)')
    for p in problems:
        print(' !', p)
    sys.exit(1 if problems else 0)
