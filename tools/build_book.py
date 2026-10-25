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
import figcheck        # noqa: E402  (unchanged, reused for the SVG checks)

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
    ('03-preamble', '3', 'The Preamble', 'written',
     'Source of authority, nature of the state, the four promises, the one amendment, and 2024.'),
    ('03a-the-assembly', '3A', 'The Assembly: Who Was in the Room', 'written',
     'The mandate, the franchise, the committees, the sittings and the divisions.'),
    ('03b-the-charges', '3B', 'Six Charges, and What Survives Them', 'written',
     'Not elected, one party, lawyers, hurried, the League absent, no revolution.'),
    ('03c-the-legacy', '3C', 'The Legacy, the Exam and the Present', 'written',
     'Later amendments, the model answer, Madhya Pradesh and current affairs.'),
    ('04-mains-answer', '4', 'Mains Answer Lab', 'written',
     'Question decode, word budgets, a 249-word model answer, a Hindi version and the quote bank.'),
    ('05-preamble', '5', 'The Preamble (Archive)', 'written',
     'What it does, where every phrase came from, the doctrine, the one amendment, and 2024.'),
    ('06-citizenship', '6', 'Citizenship', 'written',
     'Part II, the five ways in, the three ways out, the OCI card and the CAA.'),
    ('07-union-and-territories', '7', 'The Union and its Territory', 'written',
     'Articles 1 to 4, cession and boundary, and every reorganisation since 1953.'),
    ('08a-architecture-of-rights', '8A', 'Rights I: The Architecture', 'written',
     'Articles 12, 13, 32, 226, 33 to 35, and the basic structure that grew out of Article 13.'),
    ('08b-equality-and-freedom', '8B', 'Rights II: Equality and Freedom', 'written',
     'Articles 14 to 22: the classification test, reservation, the six freedoms, and the growth '
     'of Article 21.'),
    ('08c-exploitation-religion-minorities', '8C',
     'Rights III: Exploitation, Religion, Minorities', 'written',
     'Articles 23 to 30: forced labour, the freedom of religion, the essential practices test and '
     'the minority school.'),
    ('09-dpsp', '9', 'Directive Principles and Fundamental Duties', 'written',
     'Part IV, the balance with the rights, and the eleven duties of Article 51A.'),
    ('10-amendment-basic-structure', '10', 'Amendment and Basic Structure', 'written',
     'Article 368, the three routes, and the doctrine from Kesavananda to 2024.'),
    ('11-system-of-government', '11', 'The System of Government', 'written',
     'Why India chose the parliamentary model, the five clauses that carry it, what it costs, and '
     'the six tests it survived.'),
    ('12-union-executive', '12', 'The Union Executive', 'written',
     'The President, the Vice-President, the Council of Ministers and the Attorney General, with '
     'the arithmetic of the electoral college.'),
    ('13-union-legislature', '13', 'Parliament', 'written',
     'The two Houses, the four majorities, the passage of a bill, and the committees of the purse.'),
    ('14-state-executive', '14', 'The State Executive', 'written',
     'The Governor, the Chief Minister and the state Council of Ministers, with the two judgments '
     'that closed the pocket veto.'),
    ('15-state-legislature', '15', 'The State Legislature', 'written',
     'The Assembly, the Council where there is one, and the four month machine that settles every '
     'disagreement.'),
    ('16-supreme-court', '16', 'The Supreme Court', 'written',
     'One court for the whole country, the collegium that no article mentions, and the jurisdictions '
     'sorted by who else may act.'),
    ('17-high-courts', '17', 'The High Courts', 'written',
     'A colonial court that the Constitution continued and enlarged, with the writ that is wider '
     'below than above.'),
    ('18-emergency', '18', 'Emergency Provisions', 'written',
     'Three proclamations, the clocks that now run on them, and the chapter that was rewritten by '
     'its own use.'),
    ('28-elite-document', '28', '“An Elite Document”?', 'planned',
     'The six charges against the Assembly, and what survives them.'),
]

CSS = r"""
:root{
  --ink:#14161b; --soft:#3f4551; --mute:#6d7480; --rule:#e0dbd0;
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
figcaption{font-family:var(--sans);font-size:.78rem;line-height:1.5;color:var(--soft);
  margin-top:.7rem;padding-left:.2rem;border-left:2px solid var(--saffron);
  padding-left:.8rem}
figcaption b{color:var(--ink);font-weight:600}
figcaption .fignum{display:block;font-size:.66rem;letter-spacing:.16em;
  text-transform:uppercase;color:var(--mute);margin-bottom:.2rem}
figcaption .what{display:block;margin-top:.35rem;color:var(--mute);font-size:.96em}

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

/* ---------- BY HAND: the margin sketch, the note card, the marks ---------- */
.byhand{margin:2.4rem 0 2rem;padding:1.1rem 1.25rem 1.25rem;border:1px solid var(--rule);
  border-left:3px solid var(--indigo);background:var(--panel);break-inside:auto}
.byhand h3{margin:0 0 .55rem;font-size:1.02rem;font-weight:600;line-height:1.35}
.byhand .bh-tag{display:inline-block;margin-right:.5rem;padding:.1rem .42rem;
  font-family:var(--sans);font-size:.62rem;font-weight:700;letter-spacing:.14em;
  color:var(--paper);background:var(--indigo);border-radius:3px}
.byhand .bh-q{margin:0 0 .45rem;font-size:.95rem}
.byhand .bh-q b{font-family:var(--sans);font-size:.8rem;letter-spacing:.06em;color:var(--indigo)}
.byhand .bh-say{margin:0 0 1rem;font-size:.82rem;color:var(--mute)}
.byhand figure{margin:.4rem 0 1.3rem}
.byhand figure svg{max-width:34rem}
.byhand .bh-card{margin:0 0 1.1rem;padding:.85rem 1rem .9rem;border:1px dashed var(--rule);
  background:var(--paper)}
.byhand .bh-cap{margin:0 0 .55rem;font-family:var(--sans);font-size:.66rem;
  letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.byhand .bh-list{margin:0;padding:0;list-style:none;counter-reset:bh;display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));gap:.3rem 1.5rem;font-size:.88rem}
.byhand .bh-list li{counter-increment:bh;position:relative;padding-left:1.4rem;
  margin:0;border:0}
.byhand .bh-list li::before{content:counter(bh);position:absolute;left:0;top:.02rem;
  font-family:var(--sans);font-size:.72rem;font-weight:700;color:var(--indigo)}
.byhand table.bh-order{margin:0;font-size:.85rem}
.byhand table.bh-order td:first-child{white-space:nowrap;font-weight:600}
.byhand table.bh-order td.n{text-align:right;font-family:var(--sans);white-space:nowrap}
.byhand table.bh-order tr.bh-tot td{border-top:1.5px solid var(--soft);font-weight:700}
@media(max-width:720px){.byhand .bh-list{grid-template-columns:1fr}}
@media print{.byhand{break-inside:auto}
  .byhand .bh-card,.byhand table.bh-order{break-inside:avoid}
  .byhand h3,.byhand .bh-q,.byhand .bh-say{break-after:avoid}}

.box p:last-child{margin-bottom:0}
.box ul{margin-bottom:0}

/* ---------- demands, cues, micro-stories ---------- */
ol.demands{margin:1rem 0 1.2rem;padding-left:1.5rem}
ol.demands li{margin:.35rem 0}
.cue{display:block;font-family:var(--sans);font-size:.76rem;color:var(--mute);
  border-left:2px dotted var(--rule-strong);padding:.25rem 0 .25rem .7rem;margin:.9rem 0}
.cue::before{content:"▸ ";color:var(--saffron)}
.box.story{border-top-color:var(--gold)}
.box.story .tag{color:var(--gold)}

/* ---------- tables ---------- */
table{width:100%;border-collapse:collapse;font-family:var(--sans);font-size:.8rem;
  margin:1.8rem 0;break-inside:avoid}
caption{caption-side:top;text-align:left;font-family:var(--sans);font-size:.72rem;
  letter-spacing:.12em;text-transform:uppercase;color:var(--mute);padding-bottom:.5rem}
th,td{text-align:left;vertical-align:top;padding:.5rem .6rem;border-bottom:1px solid var(--rule)}
th{font-size:.7rem;letter-spacing:.09em;text-transform:uppercase;color:var(--mute);
   border-bottom:1.5px solid var(--soft)}
tbody tr:nth-child(even){background:rgba(0,0,0,.017)}

/* ---------- the input-processing-output frame ---------- */
.stage{display:block;font-family:var(--sans);font-size:.64rem;letter-spacing:.22em;
  text-transform:uppercase;color:var(--mute);border-top:1px solid var(--rule);
  padding-top:.55rem;margin:2.2rem 0 .9rem}
.calc{font-family:var(--sans);font-size:.86em;color:var(--soft);
  background:rgba(51,57,127,.07);padding:.05em .3em;border-radius:2px;
  white-space:normal}
table.pillar{font-size:.78rem}
table.pillar th:nth-child(2){width:24%}
table.pillar th:nth-child(3){width:14%}
table.pillar td.ok,table.pillar td.ch{font-size:.68rem;letter-spacing:.06em;
  text-transform:uppercase;font-weight:600;white-space:nowrap}
table.pillar td.ok{color:var(--green)}
table.pillar td.ch{color:var(--crimson)}
/* comparison grid: six pillars x many Acts, horizontally scrollable */
.gridwrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:1.5rem 0;
  border:1px solid var(--rule-strong,#d9d0bd);border-radius:10px}
.gridwrap table.pillar{margin:0;min-width:920px;font-size:.73rem;border:0}
.gridwrap table.pillar th{font-size:.62rem;padding:.45rem .5rem}
.gridwrap table.pillar td{padding:.5rem .5rem;line-height:1.45}
.gridwrap{position:relative;cursor:grab;scrollbar-width:thin;scrollbar-color:var(--rule) transparent}
.gridwrap.dragging{cursor:grabbing;user-select:none}
.gridwrap::-webkit-scrollbar{height:10px}
.gridwrap::-webkit-scrollbar-thumb{background:var(--rule);border-radius:10px}
.gridwrap table.pillar th:first-child,.gridwrap table.pillar td:first-child{
  position:sticky;left:0;z-index:2;background:var(--panel);box-shadow:1px 0 0 var(--rule)}
.panhint{font-family:var(--sans);font-size:.7rem;line-height:1.5;color:var(--mute);
  margin:-.6rem 0 1.8rem}
.panhint::before{content:"\2194 ";font-weight:700}
/* ---------- the exam hall ---------- */
ol.drill{counter-reset:q;list-style:none;padding:0;margin:1.2rem 0}
ol.drill>li{position:relative;padding:.75rem 0 .75rem 2.4rem;border-bottom:1px solid var(--rule);
  font-size:.92rem;line-height:1.6}
ol.drill>li::before{counter-increment:q;content:counter(q);position:absolute;left:0;top:.8rem;
  font-family:var(--sans);font-size:.66rem;font-weight:700;color:var(--saffron);
  background:var(--panel);border:1px solid var(--rule);border-radius:99px;
  width:1.6rem;height:1.6rem;display:flex;align-items:center;justify-content:center}
p.statusline{font-family:var(--sans);font-size:.78rem;line-height:1.55;color:var(--soft);background:var(--panel);border-left:3px solid var(--green);padding:.55rem .8rem;margin:-.2rem 0 1.6rem}
ol.drill .mk{display:block;font-family:var(--sans);font-size:.72rem;color:var(--mute);
  margin-top:.3rem}

.gridwrap table.pillar td:first-child{min-width:120px}


/* ---------- answer canvas ---------- */
.answer{margin:2rem 0;border:1px solid var(--rule);background:#fff}
.answer .q{font-family:var(--sans);font-size:.84rem;padding:.9rem 1.1rem;
  border-bottom:1px solid var(--rule);background:var(--panel);color:var(--soft)}
.answer .q b{color:var(--ink)}
.answer .body{padding:1.1rem 1.2rem;font-size:.97rem}
.answer .body p{line-height:1.7}
.marks{font-family:var(--sans);font-size:.72rem;letter-spacing:.1em;
  text-transform:uppercase;color:var(--saffron)}

/* ---------- contents page ---------- */
.title-page{text-align:center;padding:5rem 3rem 4rem;max-width:42rem;margin:0 auto;
  background:var(--paper);box-shadow:0 1px 24px rgba(0,0,0,.08)}
.title-page .kicker{font-family:var(--sans);font-size:.7rem;letter-spacing:.3em;
  text-transform:uppercase;color:var(--saffron)}
.title-page h1{font-size:2.7rem;margin:1.2rem 0 .4rem;font-weight:600;line-height:1.15}
.title-page .sub{font-style:italic;color:var(--soft);font-size:1.1rem;margin-bottom:2.4rem}
.bookpage{display:grid;grid-template-columns:216px minmax(0,1fr);gap:30px;align-items:start}
.booktoc{position:sticky;top:18px;align-self:start;max-height:82vh;overflow:auto;
  font-size:.78rem;line-height:1.5;border-right:1px solid var(--rule);padding-right:14px}
.booktoc h2{font-family:var(--sans);font-size:.6rem;letter-spacing:.16em;text-transform:uppercase;
  color:var(--mute);margin:0 0 .6rem}
.booktoc .grp{margin:.9rem 0 .3rem;font-family:var(--sans);font-size:.58rem;letter-spacing:.12em;
  text-transform:uppercase;color:var(--mute);border-top:1px solid var(--rule);padding-top:.5rem}
.booktoc a{display:block;color:var(--ink-soft);text-decoration:none;padding:.22rem 0}
.booktoc a:hover{color:var(--ink);text-decoration:underline}
.booktoc a b{font-family:var(--sans);font-size:.62rem;color:var(--mute);margin-right:.4rem}
.bookbody{min-width:0}
@media (max-width:920px){.bookpage{grid-template-columns:1fr}.booktoc{position:static;max-height:none;
  border-right:0;padding-right:0;border-bottom:1px solid var(--rule);padding-bottom:12px}}
.toc{text-align:left;margin-top:2.4rem;border-top:1px solid var(--rule);padding-top:1.6rem}
.toc h2{font-family:var(--sans);font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;
  color:var(--mute);margin:0 0 1rem}
.toc ol{list-style:none;padding:0;margin:0}
.toc li{display:flex;gap:.8rem;align-items:baseline;padding:.55rem 0;
  border-bottom:1px dotted var(--rule);font-size:.95rem}
.toc li .num{font-family:var(--sans);font-size:.72rem;color:var(--mute);min-width:1.4rem}
.toc li .t{flex:1}
.toc li .state{font-family:var(--sans);font-size:.64rem;letter-spacing:.12em;
  text-transform:uppercase;color:var(--mute)}
.toc li.ready .state{color:var(--green)}
.toc li.pending .t{color:var(--mute)}
.foot{font-family:var(--sans);font-size:.76rem;color:var(--mute);margin-top:3rem;
  border-top:1px solid var(--rule);padding-top:1rem}

/* ---------- screen-only furniture ---------- */
.booknav{position:fixed;left:0;right:0;bottom:0;background:rgba(20,22,27,.94);
  font-family:var(--sans);font-size:.76rem;padding:.55rem 1rem;display:flex;
  gap:1.2rem;justify-content:center;color:#cfc9bd;z-index:9}
.booknav a{color:#f0ece2;border:0}
.booknav .sep{color:#6d7480}
@media (max-width:720px){
  html{font-size:17px}
  .page{padding:2.4rem 1.2rem 5rem}
  .chapopen h1{font-size:1.9rem}
  .booknav{gap:.7rem;font-size:.68rem}
}
/* ---------- print: the actual book ---------- */
@page{size:A4;margin:20mm 18mm 18mm}
@media print{
  html{font-size:11.2pt}
  body{background:#fff}
  .page{box-shadow:none;max-width:none;padding:0;margin:0;background:#fff}
  .booknav{display:none}
  a{color:var(--ink);border:0}
  h2{break-after:avoid;page-break-after:avoid}
  figure.fig,table,.box,.answer{break-inside:avoid;page-break-inside:avoid}
  .chapopen{break-after:page;page-break-after:avoid}
  .runhead{position:running(head);border:0}
}
"""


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
    on one sequence, because to a reader they are both figures."""
    figs = {'n': 0}

    def marker(m):
        kind, name = m.group(1), m.group(2)
        if kind == 'SCENE' and not figures_all.scene_html(name, '', prefix='../assets/'):
            return ''
        figs['n'] += 1
        label = f'Fig {figs["n"]}'
        if kind == 'SCENE':
            return figures_all.scene_html(name, label, prefix='../assets/')
        return figures_all.figure_html(name, label)

    return re.sub(r'<!--(FIG|SCENE):([\w-]+)(?:#[\w.]+)?-->', marker, body)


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
{nav(nxt=('01a-historical-background.html', 'Chapter 1A'))}'''
    return page('The Constitution and How It Was Made', body)


def build(check=False):
    if not os.path.isdir(SRC):
        sys.exit(f'missing {SRC}')
    os.makedirs(ROOT, exist_ok=True)
    written, problems, collected = [], [], []
    for name in sorted(os.listdir(SRC)):
        if not name.endswith('.html'):
            continue
        slug = name[:-5]
        raw = open(os.path.join(SRC, name), encoding='utf-8').read()
        if '<!--SCENE:' in raw or '<!--FIG:' in raw:
            body = resolve(raw)
        else:
            body = raw
        if '<!-- missing figure' in body:
            problems.append(f'{slug}: missing figure token')
        body = inline_svg.inline_all(body)
        n = int(re.search(r'data-chapter="(\d+)"', body).group(1)) if re.search(
            r'data-chapter="(\d+)"', body) else 0
        idx = [i for i, b in enumerate(BOOK) if b[0] == slug]
        prev = BOOK[idx[0] - 1] if idx and idx[0] > 0 else None
        nxt = BOOK[idx[0] + 1] if idx and idx[0] + 1 < len(BOOK) else None
        head = (f'<div class="runhead"><span>The Constitution and How It Was Made</span>'
                f'<span>Chapter {n}</span></div>')
        toc = chapter_toc(body)
        inner = (f'<div class="bookpage">{toc}<div class="bookbody">{head}{body}</div></div>'
                 if toc else head + body)
        html_out = page(f'{BOOK[idx[0]][2] if idx else slug}', '<div class="page">'
                        + inner + '</div>',
                        nav(prev=(prev[0] + '.html', f'Ch. {prev[1]}') if prev else None,
                            nxt=(nxt[0] + '.html', f'Ch. {nxt[1]}') if nxt else None))
        # every SVG in the book must pass the same structural checks as the notes
        svgs = re.findall(r'<svg\b.*?</svg>', html_out, re.S)
        for k, svg in enumerate(svgs, 1):
            for bad in figcheck.check(svg):
                # a figure that explains itself inside the frame is allowed to
                # carry more text than a one-line diagram on a notes page
                if 'WHAT THIS SHOWS' in svg and 'text nodes' in bad:
                    continue
                problems.append(f'{slug}: figure {k}: {bad}')
        collected.append((slug, BOOK[idx[0]][1] if idx else '',
                          BOOK[idx[0]][2] if idx else slug, body))
        hits = nodash.enforce(html_out, slug + '.html', soft=True)
        if hits:
            # refused, not repaired: the source sentence has to be rewritten
            problems.extend(hits)
        if not check and not hits:
            open(os.path.join(ROOT, slug + '.html'), 'w', encoding='utf-8').write(html_out)
        elif check:
            written.append((slug, len(html_out)))
    if not check:
        open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(index_page())
        read_page = reader.reader_page(collected, CSS)
        nodash.enforce(read_page, 'book/read.html')
        open(os.path.join(ROOT, 'read.html'), 'w', encoding='utf-8').write(read_page)
    for slug, s in written:
        print(f'{slug}: {s}')
    if problems:
        sys.exit('\n'.join(problems))
    print('book built' if not check else 'book checks out')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    build(ap.parse_args().check)
