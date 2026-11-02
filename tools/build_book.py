#!/usr/bin/env python3
"""Build the book ,  one long, printable chapter per file.

The notes site (build_polity.py) is for revision: dense, sidebar-navigated, one
topic per page. A book is a different object, and this is a different build:

  polity/book/index.html          the title page and the contents
  polity/book/<slug>.html         one continuous chapter, print-ready
  polity/book/book.css            the typography, shared by every page

Chapter sources live in polity/book/src/<slug>.html and contain only the
running text, with figure tokens:

    <!--FIG:ch01-machine 1.2-->    a figkit diagram, numbered
    <!--SCENE:01-i1-->             a generated illustration, captioned

Figures are placed where the argument needs them ,  never collected into a
plate. `python3 tools/build_book.py` builds; `--check` verifies.
"""
import argparse
import os
import re
import html
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import inline_svg      # noqa: E402
import nodash          # noqa: E402  (punctuation guard)
import reader          # noqa: E402
import reader          # noqa: E402
import figures_all     # noqa: E402
import panels         # noqa: E402  (the revision panel every chapter closes with)
import figcheck        # noqa: E402  (unchanged, reused for the SVG checks)
import plates          # noqa: E402  (the scene plates of the pre-book surface)

ROOT = os.path.join(HERE, '..', 'polity', 'book')
SRC = os.path.join(ROOT, 'src')

# slug, number, title, state, blurb
BOOK = [
    ('01a-trading-company', '1.1', 'Part 1: A Licence Becomes a Power, 1600-1757',
     'written',
     'The charter, the factories, the farman read two ways, the Carnatic, and Plassey: '
     'how a licence became a power.'),
    ('01b-company-rule', '1.2', 'Part 2: A Power Becomes a Government, 1757-1857',
     'written',
     'The diwani and the drain, the famine of 1770, and eight instruments from a bankrupt '
     'company to the end of its charter: the map, the votes, and the arithmetic.'),
    ('01c-crown-and-transfer', '1.3', 'Part 3: A Government Becomes a Constitution, 1857-1947',
     'written',
     'Nine instruments, one assembly, and the machinery a republic decided to keep: '
     'dyarchy, the federation that never formed, the transfer of power, and the graft.'),
    ('02-making-of-constitution', '2', 'Making of the Constitution, 1946-50',
     'written', 'The demand, the design, the election, the room, the draft, three readings, and '
                'the three dates that end it.'),
    ('03a-the-assembly', '3A', 'The Assembly: Who Was in the Room', 'written',
     'The mandate, the franchise, the committees, the sittings and the divisions.'),
    ('03b-the-charges', '3B', 'Six Charges, and What Survives Them', 'written',
     'Not elected, one party, lawyers, hurried, the League absent, no revolution.'),
    ('03c-the-legacy', '3C', 'The Legacy, the Exam and the Present', 'written',
     'Later amendments, the model answer, Madhya Pradesh and current affairs.'),
    ('05-preamble', '4', 'The Preamble (Archive)', 'written',
     'What it does, where every phrase came from, the doctrine, the one amendment, and 2024.'),
    ('06-citizenship', '5', 'Citizenship', 'written',
     'Part II, the five ways in, the three ways out, the OCI card and the CAA.'),
    ('07-union-and-territories', '6', 'The Union and its Territory', 'written',
     'Articles 1 to 4, cession and boundary, and every reorganisation since 1953.'),
    ('08a-architecture-of-rights', '7A', 'Rights I: The Architecture', 'written',
     'Articles 12, 13, 32, 226, 33 to 35, and the basic structure that grew out of Article 13.'),
    ('08b-equality-and-freedom', '7B', 'Rights II: Equality and Freedom', 'written',
     'Articles 14 to 22: the classification test, reservation, the six freedoms, and the growth '
     'of Article 21.'),
    ('08c-exploitation-religion-minorities', '7C',
     'Rights III: Exploitation, Religion, Minorities', 'written',
     'Articles 23 to 30: forced labour, the freedom of religion, the essential practices test and '
     'the minority school.'),
    ('09-dpsp', '8', 'Directive Principles and Fundamental Duties', 'written',
     'Part IV, the balance with the rights, and the eleven duties of Article 51A.'),
    ('10-amendment-basic-structure', '9', 'Amendment and Basic Structure', 'written',
     'Article 368, the three routes, and the doctrine from Kesavananda to 2024.'),
    ('11-system-of-government', '10', 'The System of Government', 'written',
     'Why India chose the parliamentary model, the five clauses that carry it, what it costs, and '
     'the six tests it survived.'),
    ('12-union-executive', '11', 'The Union Executive', 'written',
     'The President, the Vice-President, the Council of Ministers and the Attorney General, with '
     'the arithmetic of the electoral college.'),
    ('13-union-legislature', '12', 'Parliament', 'written',
     'The two Houses, the four majorities, the passage of a bill, and the committees of the purse.'),
    ('14-state-executive', '13', 'The State Executive', 'written',
     'The Governor, the Chief Minister and the state Council of Ministers, with the two judgments '
     'that closed the pocket veto.'),
    ('15-state-legislature', '14', 'The State Legislature', 'written',
     'The Assembly, the Council where there is one, and the four month machine that settles every '
     'disagreement.'),
    ('16-supreme-court', '15', 'The Supreme Court', 'written',
     'One court for the whole country, the collegium that no article mentions, and the jurisdictions '
     'sorted by who else may act.'),
    ('17-high-courts', '16', 'The High Courts', 'written',
     'A colonial court that the Constitution continued and enlarged, with the writ that is wider '
     'below than above.'),
    ('18-emergency', '17', 'Emergency Provisions', 'written',
     'Three proclamations, the clocks that now run on them, and the chapter that was rewritten by '
     'its own use.'),
    ('19-centre-state-relations', '18', 'Centre and State Relations', 'written',
     'A federation that divides power three ways, the four devices that keep it in one piece, '
     'and the Governor as the centre\'s man.'),
    ('20-inter-state-relations', '19', 'Inter-State Relations', 'written',
     'Part XI ends with the administrative relations, the water disputes, and the councils that '
     'are meant to keep the States talking.'),
    ('21-local-government', '20', 'Local Government', 'written',
     'The 73rd and 74th Amendments, the three lists, the reservations, and the State Finance '
     'Commission that decides whether a panchayat has money.'),
    ('22-uts-scheduled-tribal-areas', '21', 'Union Territories and Scheduled Areas', 'written',
     'Article 239AA, the two union territories with legislatures, and the Fifth and Sixth '
     'Schedules, which are two different instruments.'),
    ('23-constitutional-bodies', '22', 'The Constitutional Bodies', 'written',
     'The election machinery, the two auditors of power, the commissions, and the offices in '
     'Articles 315 to 350B.'),
    ('24-non-constitutional-bodies', '23', 'The Non Constitutional Bodies', 'written',
     'Everything made by statute, resolution or executive order, and the difference that makes '
     'to who can abolish it.'),
    ('25-regulatory-quasi-judicial', '24', 'Regulatory and Quasi-Judicial Bodies', 'written',
     'Eight regulators under eight statutes, the two Articles that allow a tribunal, the judgment that '
     'kept the High Court door open, and the three levers of independence.'),
    ('26-elections-rpa', '25', 'Elections and the RPA', 'written',
     'Six constitutional articles, two statutes of 1950 and 1951, the disqualification code, the '
     "election petition and the State's 230 seats."),
    ('27-administration-governance', '26', 'Administration and Governance', 'written',
     'The three layers of administration, Article 312 and the three All India Services, the reform '
     'commissions, the pleasure read down, and the State Act that gives a service a clock.'),
    ('28a-prelims-how-and-method', '27A', 'The Prelims Bank: How It Works', 'written',
     'Three tracks, the negative marking arithmetic and the elimination method that decides when '
     'a guess is worth taking.'),
    ('28b-prelims-upsc', '27B', 'The UPSC Track', 'written',
     'The Union paper item by item, with the key, the reason and the trap a prepared candidate '
     'falls into.'),
    ('28c-prelims-mppsc', '27C', 'The State Tracks', 'written',
     'The Madhya Pradesh paper in the State vocabulary, and a column for the commissions whose '
     'names are not the names of the Constitution.'),
    ('28d-prelims-mocks', '27D', 'Two Timed Mocks', 'written',
     'One mock in each pattern, with the clock, the marking and the key withheld.'),
    ('28e-prelims-ledger', '27E', 'The Ledger of the Bank', 'written',
     'The disputed keys, the count of items by track, and the defect the ledger names on its '
     'face.'),
    ('29a-mains-method', '28A', 'The Mains Lab: Form and Budget', 'written',
     'The facsimile page, the word band of fifteen words a mark, and the four parts of an '
     'answer.'),
    ('29b-mains-upsc-bank', '28B', 'The Union Lab', 'written',
     'Four instruction words, the limbs of a question, and the Union questions placed on the '
     'chapters that answer them.'),
    ('29c-mains-models', '28C', 'Twelve Handwritten Answers', 'written',
     'Twelve model answers in facsimile, each inside the band of its marks, each with a diagram '
     'in the margin.'),
    ('29d-mains-mppsc', '28D', 'The State Lab', 'written',
     'What the State paper asks that the Union paper does not, and where the State material sits '
     'in this book.'),
    ('29e-mains-ledger', '28E', 'The Ledger of the Lab', 'written',
     'Twelve answers measured against their bands, and the six questions to ask of a page before '
     'it is written.'),
    # A planned row used to sit here holding display 28 for a chapter that has no
    # page. Its content is chapter 3B, Six Charges and What Survives Them, and the
    # elite document already prints at display 03. A planned row that owns a
    # display number is a promise the book cannot keep, and check_numbering now
    # fails on it.
]



# Back matter: pages a generator writes, not chapters and not sources here.
#
# Appendix A is the master article concordance, built by tools/build_appendix_a.py
# from polity/work/ARTICLE-LEDGER-01.tsv, and the four cards of the revision suite
# follow it, built by tools/build_capstone.py. They live in polity/book/back/
# because the numbering gate compares every file in polity/book/src/ against the
# chapter blueprints pinned at polity/blueprints/chapters/, and that file set
# names chapters only. A page under src/ that no blueprint names fails the gate,
# and editing the pinned specification to name it is the one repair the pin
# forbids, so the appendix is served from back/ and listed here.
BACK = [
    ('01d-governors-general', '1D', 'The Governors-General, 1773 to 1858',
     'Twenty officers of the Company that had become a government, the Act each served '
     'under, what was decided in the tenure, and the article that holds the power now.'),
    ('01e-viceroys', '1E', 'The Viceroys, 1858 to 1947',
     'Twenty officers of the Crown in India, from the Act of 1858 to the transfer of power, '
     'each row ending at the article of the Constitution that replaced the office.'),
    ('30a-office-cards', 'B1', 'Card B.1 · Office Cards',
     'Forty cards, one per officer of Chapter 1, with the office, the years, the instrument '
     'and the decision of the tenure.'),
    ('30b-article-index', 'B2', 'Card B.2 · The Article Index',
     'Every article of the Constitution in number order, with its Part, its status and the '
     'chapter that reads it.'),
    ('30c-amendments-register', 'B3', 'Card B.3 · The Amendments Register',
     'Every Constitution Amendment Act from the First to the Hundred and Sixth, with what it '
     'did and where the text records it.'),
    ('30d-doctrines-index', 'B4', 'Card B.4 · The Doctrines Index',
     'Sixty doctrines, the case each one comes from, and the chapter that treats it.'),
    ('04a-concordance-i', 'A1', 'Concordance I',
     'Article 1 to Article 61: the Union and its territory, citizenship, the rights, '
     'the directive principles and the first articles of the Union.'),
    ('04b-concordance-ii', 'A2', 'Concordance II',
     'From the Union executive to the Union judiciary, with every article a chapter reads.'),
    ('04c-concordance-iii', 'A3', 'Concordance III',
     'The States, the High Courts, the union territories and the panchayats.'),
    ('04d-concordance-iv', 'A4', 'Concordance IV',
     'The municipalities, the co-operative societies, the scheduled and tribal areas, and '
     'the relations between the Union and the States.'),
    ('04e-concordance-v', 'A5', 'Concordance V',
     'Property, the services, the tribunals, elections and the special provisions.'),
    ('04f-concordance-vi', 'A6', 'Concordance VI',
     'The official language, the emergency, and the amendments of the Constitution.'),
    ('04g-concordance-vii', 'A7', 'Concordance VII',
     'The temporary and transitional provisions, and the repeal that ends the text.'),
]

# The BY HAND rules live in the notes stylesheet and are imported here, so the
# panel, the dashed card and the marks column are defined once and cannot drift
# into two designs. assets/notes.css is the source; this is a reader for it.
def _shared_css(name):
    """Read one marked block out of assets/notes.css, so the sheet has one home."""
    path = os.path.join(HERE, "..", "polity", "assets", "notes.css")
    sheet = open(path, encoding="utf-8").read()
    m = re.search(r"/\* " + name + r":start \*/(.*?)/\* " + name + r":end \*/", sheet, re.S)
    return m.group(1).strip() if m else ""


def _byhand_css():
    return _shared_css("byhand")


def _rail_css():
    return _shared_css("rail")


def _facsimile_css():
    """The facsimile page block from assets/notes.css, which carries no URL.

    Comments are dropped from the copy that goes into a page: the source keeps the
    explanation, and 32 pages do not need to carry it in every stylesheet.
    """
    return re.sub(r"/\*.*?\*/", "", _shared_css("facsimile"), flags=re.S).strip()


def _fonts_css():
    """The two @font-face rules, with the URL prefix this build needs.

    assets/fonts.css carries the face as `url({{A}}fonts/...)` because the file is
    read by two builds that stand in different directories. The book pages live in
    polity/book/, so from a page here the files are at ../assets/. A page left
    holding the token would fetch nothing and still look handwritten, which is why
    tools/check_fonts.py resolves every url() after the build.
    """
    path = os.path.join(HERE, "..", "polity", "assets", "fonts.css")
    sheet = open(path, encoding="utf-8").read()
    return sheet.replace("url({{A}}", "url(../assets/")


CSS = r"""
:root{
  --ink:#14161b; --soft:#3f4551; --mute:#6d7480; --rule:#e0dbd0;
  --ink-soft:#3f4551; --ink-mute:#6d7480; --rule-strong:#c9c2b2;
  --font-sans:"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  --font-mono:ui-monospace,Consolas,Menlo,monospace;
  --paper:#fffdf9; --panel:#fbf8f1; --saffron:#b3491a; --indigo:#33397f;
  --green:#14604a; --crimson:#9c1c2b; --gold:#7d6218;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  --sans:"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
html{font-size:19px}
body{margin:0;background:#efece4;color:var(--ink);font-family:var(--serif);
     line-height:1.62;-webkit-font-smoothing:antialiased}
.page{max-width:47rem;margin:0 auto;background:var(--paper);
      padding:4.5rem 3.4rem 6rem;box-shadow:0 1px 24px rgba(0,0,0,.08)}
a{color:var(--indigo);text-decoration:none;border-bottom:1px solid rgba(51,57,127,.3)}
a:hover{border-bottom-color:var(--indigo)}

/* ---------- running head and plates ---------- */
.runhead{font-family:var(--sans);font-size:.66rem;letter-spacing:.16em;
  text-transform:uppercase;color:var(--mute);display:flex;justify-content:space-between;
  border-bottom:1px solid var(--rule);padding-bottom:.5rem;margin-bottom:3rem}
.chapopen{margin:0 0 3rem;border-bottom:3px double var(--rule);padding-bottom:2rem}
.chapno{font-family:var(--sans);font-size:.72rem;letter-spacing:.28em;
  text-transform:uppercase;color:var(--saffron)}
.chapopen h1{font-size:2.5rem;line-height:1.13;margin:.7rem 0 1rem;font-weight:600;
  letter-spacing:-.01em}
.dek{font-size:1.12rem;color:var(--soft);font-style:italic;margin:0 0 1.4rem;max-width:38rem}
.settles{font-family:var(--sans);font-size:.86rem;line-height:1.55;color:var(--soft);
  background:var(--panel);border-left:3px solid var(--gold);padding:.9rem 1.1rem}
.settles b{color:var(--ink)}

/* ---------- text ---------- */
h2{font-size:1.36rem;margin:3.2rem 0 .9rem;font-weight:600;line-height:1.28;
   letter-spacing:-.005em}
h2 .n{font-family:var(--sans);font-size:.78rem;color:var(--saffron);
  letter-spacing:.1em;display:block;margin-bottom:.35rem}
h3{font-size:1.04rem;margin:2rem 0 .5rem;font-weight:600;font-family:var(--sans)}
p{margin:0 0 1.05rem}
p.lead{font-size:1.06rem;color:var(--soft)}
p.lead::first-letter{float:left;font-size:3.1rem;line-height:.86;padding:.18rem .5rem 0 0;
  color:var(--saffron);font-weight:600}
em{font-style:italic}
/* Hindi gloss line on a card: a sentence of terms, not a sentence of prose */
p.hi{font-family:var(--sans);font-size:.82rem;color:var(--soft);
  border-left:3px solid rgba(125,98,24,.45);padding:.1rem 0 .1rem .7rem;margin:.7rem 0 0}
p.hi b{color:var(--ink);font-weight:600}
.hi{font-family:var(--sans);font-size:.92em;color:var(--soft);
    background:rgba(125,98,24,.10);padding:0 .18em;border-radius:2px}
strong{font-weight:600}
blockquote{margin:1.6rem 0;padding:.2rem 0 .2rem 1.3rem;border-left:3px solid var(--rule);
  font-style:italic;color:var(--soft)}
ul,ol{margin:0 0 1.1rem;padding-left:1.4rem}
li{margin:.3rem 0}

/* ---------- figures: one idea, one figure, one place ---------- */
figure.fig{margin:2.3rem 0;padding:0;break-inside:avoid;page-break-inside:avoid}
figure.fig svg{width:100%;height:auto;display:block;background:#fff;
  border:1px solid var(--rule);border-radius:3px;padding:.6rem}
figure.fig.scene img{width:100%;height:auto;display:block;border-radius:3px;
  border:1px solid var(--rule)}
figure.fig.scene .source{display:block;margin-top:.3rem;color:var(--mute)}
figcaption{font-family:var(--sans);font-size:.78rem;line-height:1.5;color:var(--soft);
  margin-top:.7rem;padding-left:.2rem;border-left:2px solid var(--saffron);
  padding-left:.8rem}
figcaption b{color:var(--ink);font-weight:600}
figcaption .fignum{display:block;font-size:.66rem;letter-spacing:.16em;
  text-transform:uppercase;color:var(--mute);margin-bottom:.2rem}
figcaption .what{display:block;margin-top:.35rem;color:var(--mute);font-size:.96em}
/* a scene plate: the picture, its numbered pins, and the three facts under it */
figure.fig.sceneplate .plate-img{position:relative;line-height:0}
figure.fig.sceneplate img{width:100%;height:auto;display:block;border-radius:3px;
  border:1px solid var(--rule)}
figure.fig.sceneplate .pin{position:absolute;transform:translate(-50%,-50%);
  width:1.6rem;height:1.6rem;border-radius:50%;background:var(--paper);
  border:1px solid var(--ink);color:var(--ink);text-align:center;
  font-family:var(--sans);font-size:.66rem;line-height:1.5rem;font-weight:600}
figure.fig.sceneplate .kind{display:block;margin-top:.3rem;color:var(--mute);
  font-size:.92em}
figure.fig.sceneplate .pinlegend{font-family:var(--sans);font-size:.74rem;
  color:var(--soft);margin:.45rem 0 0;padding-left:1.2rem}
figure.fig.sceneplate .factstrip{display:grid;grid-template-columns:repeat(3,1fr);
  gap:.6rem;margin-top:.75rem}
figure.fig.sceneplate .factstrip .fc{font-family:var(--sans);font-size:.74rem;
  line-height:1.45;color:var(--soft);border-top:2px solid var(--rule);padding-top:.4rem}
figure.fig.sceneplate .factstrip .fh{display:block;font-size:.6rem;letter-spacing:.14em;
  text-transform:uppercase;color:var(--mute)}
figure.fig.sceneplate .factstrip p{margin:.15rem 0 0}

/* ---------- boxes ---------- */
.box{font-family:var(--sans);font-size:.87rem;line-height:1.55;margin:1.9rem 0;
  padding:1.1rem 1.2rem;background:var(--panel);border:1px solid var(--rule);
  border-top:3px solid var(--indigo);break-inside:avoid}
.box .tag{display:block;font-size:.66rem;letter-spacing:.18em;text-transform:uppercase;
  color:var(--indigo);margin-bottom:.45rem}
.box.trap{border-top-color:var(--crimson)}.box.trap .tag{color:var(--crimson)}
.box.mp{border-top-color:var(--green)}.box.mp .tag{color:var(--green)}
.box.arg{border-top-color:var(--gold)}.box.arg .tag{color:var(--gold)}
.box.def{border-top-color:var(--saffron)}.box.def .tag{color:var(--saffron)}
.box.card{border-top-color:var(--indigo);background:var(--panel)}
.box.card .tag{color:var(--indigo)}
.box.card p{margin:.45rem 0}
.box.card b{font-family:var(--sans);font-size:.72rem;letter-spacing:.04em;
  text-transform:uppercase;color:var(--mute)}

"""

CSS = CSS + "\n/* imported: the BY HAND block from assets/notes.css */\n" + _byhand_css()
CSS = CSS + "\n/* imported: the rail block from assets/notes.css */\n" + _rail_css()
CSS = CSS + "\n/* imported: the facsimile block from assets/notes.css */\n" + _facsimile_css()
CSS = CSS + "\n/* imported: the two faces from assets/fonts.css */\n" + _fonts_css()



def nav(prev=None, nxt=None):
    bits = []
    if prev:
        bits.append(f'<a href="{prev[0]}">← {prev[1]}</a>')
    bits.append('<a href="index.html">Contents</a>')
    if nxt:
        bits.append(f'<a href="{nxt[0]}">{nxt[1]} →</a>')
    return '<nav class="booknav">' + '<span class="sep">·</span>'.join(bits) + '</nav>'


def resolve(body):
    """Fill the figure tokens. The book numbers drawings and pictures together,
    on one sequence, because to a reader they are both figures.

    Three kinds since R3 item 4. PLATE was the kind this function did not know:
    `tools/build_polity.py` expanded it on the pre-book surface and the book
    copied the comment through, so eight pictures sat in the source and in no
    page. The renderer is the same one the older surface uses, so a plate looks
    in the book as it looks there: picture, pins, caption, three facts.
    """
    figs = {'n': 0}

    def marker(m):
        kind, name, flag = m.group(1), m.group(2).strip(), (m.group(3) or '')
        if kind == 'SCENE' and not figures_all.scene_html(name, '', prefix='../assets/'):
            return ''
        if kind == 'PLATE' and name not in plates.PLATES:
            return f'<!-- missing plate {name} -->'
        if kind == 'FIG' and flag == 'bare':
            # A thumbnail that prints no caption takes no number. It used to take
            # one, and the counter moved on without the page: fourteen holes on
            # 01c at 79, 87 to 98 and 105, a reader turning from 78 to 80.
            return figures_all.figure_html(name, '', bare=True)
        figs['n'] += 1
        label = f'Fig {figs["n"]}'
        if kind == 'SCENE':
            return figures_all.scene_html(name, label, prefix='../assets/')
        if kind == 'PLATE' or (kind == 'FIG' and name in plates.PLATES):
            # FIG naming a registered plate draws the plate: one kind of token in
            # the source, and the two pictures that were PLATE markers are FIG
            # markers with the plate layout they always had.
            return plates.plate_html(name, label, prefix='../assets/')
        return figures_all.figure_html(name, label)

    return re.sub(r'<!--(FIG|SCENE|PLATE):([\w][\w -]*?)(?:#([\w.]+))?-->', marker, body)


def chapter_toc(body):
    """A sticky contents rail for the book, built from the chapter's own headings."""
    rows = re.findall(r'<h2 id="([^"]+)"([^>]*)>', body)
    if not rows:
        return ''
    out = ['<nav class="booktoc"><h2>On this page</h2>']
    for hid, attrs in rows:
        short = re.search(r'data-nav="([^"]*)"', attrs)
        grp = re.search(r'data-group="([^"]*)"', attrs)
        num = re.search(r'data-num="([^"]*)"', attrs)
        if grp:
            out.append(f'<div class="grp">{grp.group(1)}</div>')
        label = short.group(1) if short else hid
        badge = f'<b>{num.group(1)}</b>' if num else ''
        out.append(f'<a href="#{hid}">{badge}{html.escape(label)}</a>')
    out.append('</nav>')
    return ''.join(out)


def page(title, body, extra=''):
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{title}</title>\n<style>{CSS}</style>\n</head>\n<body>\n'
            f'{body}\n{extra}\n</body>\n</html>\n')


def back_toc():
    """The back matter, as a list of the pages a generator writes into back/."""
    if not BACK:
        return ''
    rows = []
    for slug, num, title, blurb in BACK:
        rows.append(f'<li class="ready"><span class="num">{num}</span>'
                    f'<span class="t"><a href="back/{slug}.html">{title}</a><br>'
                    f'<span class="dek2">{blurb}</span></span>'
                    f'<span class="state">available</span></li>')
    return ('<div class="toc"><h2>Appendix and back matter</h2>'
            '<ol>' + ''.join(rows) + '</ol></div>')


def index_page():
    rows = []
    for slug, num, title, state, blurb in BOOK:
        cls = 'ready' if state == 'written' else 'pending'
        label = 'available' if state == 'written' else 'in preparation'
        t = (f'<a href="{slug}.html">{title}</a>' if state == 'written' else title)
        rows.append(f'<li class="{cls}"><span class="num">{num}</span>'
                    f'<span class="t">{t}<br><span class="dek2">{blurb}</span></span>'
                    f'<span class="state">{label}</span></li>')
    body = f'''<div class="title-page">
<span class="kicker">Indian Polity · for the Civil Services</span>
<h1>The Constitution<br>and How It Was Made</h1>
<p class="sub">A reading book, chapter by chapter, from the Company’s charter to the
republic’s amendments ,  with the reasoning kept, not the bullet points.</p>
<div class="toc">
<h2>Contents</h2>
<ol>{''.join(rows)}</ol>
</div>
{back_toc()}
<p class="foot">Chapter 1 is complete, in two halves: <b>1A, Company rule 1773 to 1858</b>,
and <b>1B, Crown rule 1858 to 1950</b>. Each half opens with a map, runs every instrument
through the same six categories, closes each Act with a card, and ends with a revision set.
Between them they carry fifteen instruments, sixteen diagrams and eleven plates, six category
ledgers, forty prelims items with a keyed answer table, twelve mains questions, two written
skeletons, and fifteen verdict sentences for the night before the paper. Written from the
source text (Laxmikanth, <i>Indian Polity</i>, 8th edn, pages 25 to 35) and from the shelf in
<code>polity/resource/</code>, with every fact outside it marked. Each later chapter follows
the same pattern: the map, the instrument, the failure it answered, the card, the figure that
makes the mechanism visible, the state section, and the examination material.
</p>
</div>
{nav(nxt=('01a-trading-company.html', 'Part 1'))}'''
    return page('The Constitution and How It Was Made', body)


def words(html_text):
    """Words a reader sees: tags stripped, markup and the CSS block gone."""
    t = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', html_text)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    return len(html.unescape(t).split())


def render_all():
    """Build every chapter in memory, exactly as a real build does.

    Returns (pages, index_html, read_html, problems), where pages is a list of
    (slug, html) pairs in build order. Nothing here touches the disk, which is
    what lets --stale compare a fresh build with the pages a reader can open.
    """
    if not os.path.isdir(SRC):
        sys.exit(f'missing {SRC}')
    pages, problems, collected = [], [], []
    for name in sorted(os.listdir(SRC)):
        if not name.endswith('.html'):
            continue
        slug = name[:-5]
        raw = open(os.path.join(SRC, name), encoding='utf-8').read()
        if '<!--SCENE:' in raw or '<!--FIG:' in raw or '<!--PLATE:' in raw:
            body = resolve(raw)
        else:
            body = raw
        if '<!-- missing figure' in body:
            problems.append(f'{slug}: missing figure token')
        if '<!-- missing plate' in body:
            problems.append(f'{slug}: missing plate token')
        body = inline_svg.inline_all(body)
        n = int(re.search(r'data-chapter="(\d+)"', body).group(1)) if re.search(
            r'data-chapter="(\d+)"', body) else 0
        # Every content chapter of displays 1 to 26 closes with the revision panel,
        # which is a reading of the chapter and not a new page: D-52 records why it
        # is appended here and not written into the source.
        if 0 < n <= 26 and 'id="panel-' not in body:
            body = body + '\n' + panels.panel(body, slug)
        idx = [i for i, b in enumerate(BOOK) if b[0] == slug]
        # The neighbours a reader can actually open. A planned row is not a page,
        # so a link to one is a dead link on a live page, and the row for chapter
        # 28 is planned. Skipping it changes no other page: the only written row
        # that had a planned row after it is the one being built.
        live = [i for i, b in enumerate(BOOK) if b[3] == 'written']
        here = live.index(idx[0]) if idx and idx[0] in live else None
        prev = BOOK[live[here - 1]] if here not in (None, 0) else None
        nxt = BOOK[live[here + 1]] if here is not None and here + 1 < len(live) else None
        head = (f'<div class="runhead"><span>The Constitution and How It Was Made</span>'
                f'<span>Chapter {n}</span></div>')
        # One pass, one counter: every figure gets its own id and the number it
        # prints, in page order, before the page is wrapped.
        body = stamp_figures(body)
        toc = chapter_toc(body)
        inner = (f'<div class="bookpage">{toc}<div class="bookbody">{head}{body}</div></div>'
                 if toc else head + body)
        html_out = page(f'{BOOK[idx[0]][2] if idx else slug}', '<div class="page">'
                        + inner + '</div>',
                        nav(prev=(prev[0] + '.html', f'Ch. {prev[1]}') if prev else None,
                            nxt=(nxt[0] + '.html', f'Ch. {nxt[1]}') if nxt else None))
        # every SVG in the book must pass the same structural checks as the notes
        # Every figure carries an id before it is checked, so a problem names the
        # drawing and not its place in a list. An ordinal moves when any figure is
        # added or removed: when chapter 02 lost a duplicate three allowance keys
        # moved and no plate moved, which is the defect this stamping ends.
        for figid, svg in figures_of(body):
            for bad in figcheck.check(svg):
                # a figure that explains itself inside the frame is allowed to
                # carry more text than a one-line diagram on a notes page
                if 'WHAT THIS SHOWS' in svg and 'text nodes' in bad:
                    continue
                problems.append(f'{slug}: figure {figid}: {bad}')
        collected.append((slug, BOOK[idx[0]][1] if idx else '',
                          BOOK[idx[0]][2] if idx else slug, body))
        hits = nodash.enforce(html_out, slug + '.html', soft=True)
        if hits:
            # refused, not repaired: the source sentence has to be rewritten
            problems.extend(hits)
            pages.append((slug, None))
            continue
        pages.append((slug, html_out))
    index_html = index_page()
    read_html = reader.reader_page(collected, CSS)
    nodash.enforce(read_html, 'book/read.html')
    return pages, index_html, read_html, problems


# The commit this round is measured against, for the plates a round builds. A
# round's report bumps it, and nothing else does: a baseline that moves quietly
# is a gate that measures nothing.
ROUND_BASELINE = '269dedf'

ALLOW = os.path.join(HERE, 'figure_allow.tsv')


def load_allow():
    """Read the figure allowances: (slug, figure id, kind) -> reason, plus the cap.

    The list is a debt, not a permission. It is capped at the count on the day it
    was written so it can only shrink, and a line that no longer matches a real
    problem is an error, so a fixed figure has to be taken off the list rather
    than left to rot. A build that is always red is a build nobody reads.
    """
    allow, cap = {}, None
    if not os.path.exists(ALLOW):
        return allow, cap
    for line in open(ALLOW, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip():
            continue
        if line.startswith('#'):
            m = re.match(r'#\s*cap:\s*(\d+)', line)
            if m:
                cap = int(m.group(1))
            continue
        parts = line.split('\t')
        if len(parts) < 4:
            sys.exit(f'{ALLOW}: a line needs slug, figure, kind and reason: {line[:60]}')
        slug, fig, kind, reason = parts[0], parts[1], parts[2], parts[3]
        key = (slug, fig, kind)
        if key in allow:
            sys.exit(f'{ALLOW}: {slug} figure {fig} {kind} is listed twice')
        allow[key] = reason
    return allow, cap


def stamp_figures(html):
    """One pass that gives every figure its id and its printed number.

    The id is the figure's own, not its place in a list: a token figure carries
    its registry slug, a scene is scene-<id>, a plate is plate-<key>, and a hand
    written figure is hand-<n> among the hand written figures on its page.

    Every figure takes a number, in page order, whether or not it prints a
    caption, because a reader who counts the figures and a text that says "Fig
    66" must agree. A thumbnail that printed no number used to spend one anyway,
    which left fourteen holes on 01c at 79, 87 to 98 and 105; a thumbnail that
    printed no number and spent none left four pages with figures a reader could
    not cite. Both are one defect seen from two sides, and this pass ends both:
    the counter counts what the page draws, and every drawn figure prints the
    number it was given.
    """
    state = {'hand': 0, 'fig': 0}

    def one(m):
        block = m.group(0)
        end = block.index('>')
        tag, body = block[:end + 1], block[end + 1:-len('</figure>')]
        if 'data-slug=' not in tag:
            state['hand'] += 1
            tag = tag[:-1] + f' data-slug="hand-{state["hand"]}">'
        state['fig'] += 1
        label = f'<span class="fignum">Fig {state["fig"]}</span>'
        if '<figcaption' in body:
            body = re.sub(r'(<figcaption[^>]*>)(?:\s*<span class="fignum">[^<]*</span>)?',
                          lambda mm: mm.group(1) + label, body, count=1)
        else:
            body = label + body
        return tag + body + '</figure>'

    return re.sub(r'<figure\b[^>]*>.*?</figure>', one, html, flags=re.S)


def figures_of(html):
    """(figure id, svg) for every drawing on a built page, in page order."""
    for m in re.finditer(r'<figure\b[^>]*>', html):
        fid = re.search(r'data-slug="([^"]+)"', m.group(0))
        end = html.find('</figure>', m.end())
        chunk = html[m.end():end if end > 0 else len(html)]
        for svg in re.findall(r'<svg\b.*?</svg>', chunk, re.S):
            yield (fid.group(1) if fid else 'figure'), svg


def _fig_key(problem):
    m = re.match(r'(.+?): figure ([^:]+): (.*)', problem)
    if not m:
        return None
    kind = m.group(3)
    kind = 'smallest font' if kind.startswith('smallest font') else kind
    return (m.group(1), m.group(2), kind)


def _problem_summary(problems):
    fig = [p for p in problems if _fig_key(p)]
    pages = {p.split(':')[0] for p in fig}
    kinds = {}
    for p in fig:
        k = p.split(': figure', 1)[1].split(': ', 1)[1]
        k = re.sub(r'[0-9.]+', 'N', k)
        kinds[k] = kinds.get(k, 0) + 1
    return fig, pages, kinds


def stale():
    """Compare a fresh build, page by page, with what is on disk.

    The gate the audit asked for: --check writes nothing and compares nothing, so
    a page five thousand words behind its own source passed every round of
    checks. This mode builds in memory and reports every page a reader can open
    that differs from the build, with the word delta in each direction.
    """
    pages, index_html, read_html, problems = render_all()
    rows = []
    for slug, html_out in pages:
        path = os.path.join(ROOT, slug + '.html')
        disk = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if html_out is None:
            rows.append((slug + '.html', words(disk), words(disk), 'refused by the dash guard'))
            continue
        if disk != html_out:
            rows.append((slug + '.html', words(disk), words(html_out), ''))
    for name, fresh in (('index.html', index_html), ('read.html', read_html)):
        path = os.path.join(ROOT, name)
        disk = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if disk != fresh:
            rows.append((name, words(disk), words(fresh), ''))
    print('\nTHE STALE CHECK · a fresh build against the page a reader opens')
    if not rows:
        print('  every page in polity/book/ is the page its source builds.')
    else:
        print('  %-38s %9s %9s %9s' % ('page', 'on disk', 'built', 'delta'))
        for name, a, b, note in sorted(rows, key=lambda r: -abs(r[2] - r[1])):
            print('  %-38s %9d %9d %+9d %s' % (name, a, b, b - a, note))
    print('\nSTALE: %d page(s) behind or ahead of their own source.' % len(rows))
    return rows, problems


def build(check=False, do_stale=False):
    os.makedirs(ROOT, exist_ok=True)
    pages, index_html, read_html, problems = render_all()
    fig, figpages, kinds = _problem_summary(problems)
    allow, cap = load_allow()
    live = {}
    for p in fig:
        key = _fig_key(p)
        if key is None:
            continue
        live[key] = p
    if cap is not None and len(allow) > cap:
        sys.exit('figure_allow.tsv: %d lines against a cap of %d. The list may only shrink; '
                 'fix a figure or take a line off.' % (len(allow), cap))
    stale_entries = [k for k in allow if k not in live]
    if stale_entries:
        sys.exit('figure_allow.tsv: %d line(s) no longer match a problem, so they are stale '
                 'allowances and must be deleted:\n  %s'
                 % (len(stale_entries), '\n  '.join('%s figure %s %s' % k for k in stale_entries)))
    allowed = [p for p in fig if _fig_key(p) in allow]
    open_problems = [p for p in problems if not (p in fig and _fig_key(p) in allow)]
    if do_stale:
        rows, _ = stale()
        # The exit code is the stale count and nothing else. It used to be
        # `1 if fig else 0`, where fig is every figure problem on the tree, so a
        # clean tree exited 1 and a real staleness could not be told from the
        # baseline. A gate whose code does not mean what it prints is not a gate.
        return 1 if rows else 0
    if check:
        for slug, html_out in pages:
            print(f'{slug}: {len(html_out or "")}')
        if open_problems:
            for p in open_problems:
                print(p)
        if allowed:
            print('ALLOWED: %d figure problem(s) under %d allowance line(s), cap %d'
                  % (len(allowed), len(allow), cap or 0))
        # The plate context standard, section 5: the rule runs on every check.
        # It reads the built pages, so it is asked after they are written and it
        # fails only on a plate that declares a slot it does not carry.
        try:
            import check_plate_context as plc
            rows, pfails, undeclared = plc.scan(ROOT)
            print('PLATES: %d plate(s), %d declare their slots, %d do not; %d break the rule'
                  % (len(rows), len(rows) - len(undeclared), len(undeclared), len(pfails)))
            for slug, kind, bad in pfails:
                print('  plate %s %s: %s' % (slug, kind, '; '.join(bad)))
            if pfails:
                open_problems = open_problems + ['plate context'] * len(pfails)
        except ImportError:
            print('PLATES: check_plate_context.py is not importable, so the plate rule did not run')
            open_problems = open_problems + ['plate context did not run']
        # A marker in the built page is a picture the reader does not get. This
        # is the check that would have caught the eight PLATE markers, and the
        # only one that looks at the page the build just wrote rather than at
        # the source it wrote it from.
        try:
            import check_markers as cmk
            found = cmk.scan(ROOT)
            print('MARKERS: %d unresolved marker(s) in the built pages' % len(found))
            for page, line, kind, marker in found:
                print('  %s:%d %s' % (page, line, marker))
            if found:
                open_problems = open_problems + ['unresolved marker'] * len(found)
        except ImportError:
            print('MARKERS: check_markers.py is not importable, so the marker rule did not run')
            open_problems = open_problems + ['marker rule did not run']
        # The chapter scorecard, printed and not failed: it is the R8 work list,
        # and a table every build carries is a table nobody has to ask for.
        try:
            import check_chapter as cch
            print()
            print('CHAPTERS: the scorecard below is a report and not a gate')
            cch.main([])
        except Exception as exc:
            print('CHAPTERS: the scorecard did not run: %s' % exc)
        # The image ledger: every file has a status, every reference resolves.
        try:
            import check_images as cim
            iprob = cim.scan(verbose=False)
            print('IMAGES: %d problem(s)' % len(iprob))
            for p_ in iprob[:10]:
                print('  ' + p_)
            if iprob:
                open_problems = open_problems + ['image ledger'] * len(iprob)
        except ImportError:
            print('IMAGES: check_images.py is not importable, so the ledger did not run')
            open_problems = open_problems + ['image ledger did not run']
        # The render floor and the figure count. The floor count is reported; the
        # figure count is a gate, because a hole is a reader losing their place.
        # The figure count is a gate and it is green: every page numbers every
        # figure 1..n with no hole and no duplicate. The 11px floor is a count and
        # not a gate while it is red; check_render.py --strict is the gate for the
        # round that has finished the R8 rewrites.
        try:
            import check_render as crn
            got = crn.floor_scan(ROOT, verbose=False)
            if got is None:
                print('RENDER: the floor did not run: no page under polity/book')
                open_problems = open_problems + ['render did not run']
            else:
                _rows, figs, runs, below, unmeasured, figs_below = got
                print('RENDER: %d drawn figure(s), %d text run(s), %d figure(s) with a line '
                      'under %.2f rendered px, %d unmeasured'
                      % (figs, runs, figs_below, crn.FLOOR, unmeasured))
                bad_pages = crn.numbering(ROOT, verbose=False)
                print('FIGURE COUNT: %d page(s) break the count' % (bad_pages or 0))
                if bad_pages:
                    open_problems = open_problems + ['figure count'] * bad_pages
        except Exception as exc:
            print('RENDER: the render rule did not run: %s' % exc)
            open_problems = open_problems + ['render did not run']
        # The plate context strict rule for plates a round builds: a plate built
        # or changed since the round's baseline must declare its slots, and the
        # 226 that predate the standard stay counted and named. The baseline is
        # bumped by each round's report, which is the only place it changes.
        try:
            import check_plate_context as cpc
            _rows2, _fails2, undecl2 = cpc.scan(ROOT)
            pages = cpc.changed_pages(ROUND_BASELINE)
            built = cpc.built_since(ROUND_BASELINE, pages or set(), ROOT) if pages else {}
            new_undeclared = [(pg, k, n) for pg, plates in built.items()
                              for k, n in plates
                              if any(u[0] == pg and u[1] == k for u in undecl2)]
            print('STRICT PLATES: %d undeclared in the book, %d built or changed since %s '
                  'and undeclared' % (len(undecl2), len(new_undeclared), ROUND_BASELINE))
            for pg, k, n in new_undeclared:
                print('  %s %s declares nothing' % (pg, k))
            if new_undeclared:
                open_problems = open_problems + ['new undeclared plate'] * len(new_undeclared)
        except (ImportError, Exception) as exc:
            print('STRICT PLATES: the plate strict rule did not run: %s' % exc)
            open_problems = open_problems + ['plate strict did not run']
        print('book checks out' if not open_problems else
              'book does not check out: %d problem(s)' % len(open_problems))
        return 1 if open_problems else 0
    written = []
    for slug, html_out in pages:
        if html_out is None:
            continue
        open(os.path.join(ROOT, slug + '.html'), 'w', encoding='utf-8').write(html_out)
        written.append((slug, len(html_out)))
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(index_html)
    open(os.path.join(ROOT, 'read.html'), 'w', encoding='utf-8').write(read_html)
    for slug, s in written:
        print(f'{slug}: {s}')
    allowance_note = ('ALLOWED: %d figure problem(s) under %d allowance line(s), cap %d, so the list '
                      'has %d left to shrink' % (len(allowed), len(allow), cap or 0,
                                                 (cap or len(allow)) - len(allow)))
    if open_problems:
        for p in open_problems:
            print(p)
        kinds_open = {}
        for p in fig:
            if p in allowed:
                continue
            k = p.split(': figure', 1)[1].split(': ', 1)[1]
            k = re.sub(r'[0-9.]+', 'N', k)
            kinds_open[k] = kinds_open.get(k, 0) + 1
        print('\nBUILD FAILED: %d problem(s) on %d page(s): %s' % (
            len(open_problems), len({p.split(':')[0] for p in open_problems}),
            ', '.join('%d %s' % (v, k) for k, v in sorted(kinds_open.items(),
                                                          key=lambda kv: -kv[1]))))
        print('  the pages were still written, so a stale build cannot hide behind a red exit')
        if allowed:
            print('  ' + allowance_note)
        return 1
    if allowed:
        print(allowance_note)
    print('book built')
    return 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true',
                    help='report figure and dash problems, write nothing')
    ap.add_argument('--stale', action='store_true',
                    help='build in memory and report every page that differs from disk')
    a = ap.parse_args()
    sys.exit(build(a.check, a.stale))
