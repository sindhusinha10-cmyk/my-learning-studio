"""Drawings for chapter 24, the regulators and the tribunals.

Three plates, all built to polity/blueprints/PLATE-CONTEXT-STANDARD-01.md. A
roster plate carries NAME, DATE, WHO, WHAT IT DID and WHY; a matrix plate
carries both sides of the comparison and the case on each; a fork plate carries
the lever, who holds it, the instance and the check.

  ch24-board       the eight regulators, each with the year it was made, who it
                   answers to, what it decides, and why it is on this page
  ch24-tribunals   Article 323A against 323B, then the five tribunals with the
                   statute and where their appeals go
  ch24-levers      the three levers of independence, with the section or case
                   that decides each

Rows grow to hold the words and the canvas grows with them. The type floor of
11px does not move, and every node count stays under the plate ceiling of 90.
The block ids each plate draws travel inside it as a <desc> element, because an
XML comment cannot hold the double hyphen in a citation.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figkit as K

FIGS = {}

PAD = 12.0
NAMEW = 196.0


def _desc(svg, blocks, aria):
    stamp = '<desc>blocks %s. %s</desc>' % (blocks, K.esc(aria))
    i = svg.find('>', svg.find('<svg')) + 1
    return svg[:i] + stamp + svg[i:]


def _field(x, y, label, value, w, size=11.5):
    """One labelled slot with the label inline in the same text runs."""
    lines = K.wrap(label + '  ' + value, size, w)
    out, _n = K.para(x, y + 11, label + '  ' + value, size, w)
    return out, max(1, len(lines)) * size * 1.35


def _fields_h(fields, w, size=11.5, gap=3.0):
    h = 0.0
    for label, value in fields:
        h += max(1, len(K.wrap(label + '  ' + value, size, w))) * size * 1.35 + gap
    return h


def ch24_board():
    """The eight regulators as a roster: name, year, who, what it did, why here.

    The point the roster makes is a count: eight bodies, eight statutes, and not
    one of them named in the Constitution. The dashed panel below the rows
    carries the two questions that separate a regulator from a court.
    """
    rows = [
        ('Reserve Bank of India', 'Act of 1934, open 1 April 1935',
         'The Governor, who chairs the Central Board and the Monetary Policy Committee',
         'Money, banking, foreign exchange and payments; the issuer of currency and the lender of '
         'last resort; opened in Calcutta, nationalised on 1 January 1949',
         'The oldest, the government\'s banker, and the one whose licence orders go to the securities '
         'tribunal', 'indigo'),
        ('Securities and Exchange Board', 'resolution of 1988, Act of 1992',
         'A Chairperson and members under section 4; the Act names no individual',
         'The securities market: section 11 to regulate, 11C to investigate, 15A to penalise',
         'The first of the three that began with no statute at all', 'amber'),
        ('Insurance Regulatory and Development Authority', 'Act of 1999, renamed since',
         'Ten members; the Authority sits at Hyderabad, the one financial regulator outside Mumbai '
         'and Delhi',
         'Insurance, and the terms on which a foreign insurer may hold capital',
         'The sector regulator whose orders go to the securities tribunal', 'amber'),
        ('Pension Fund Regulatory and Development Authority', 'resolution of 2003, Act of 2013',
         'The Authority; the Act names no individual',
         'Pensions: the National Pension System and the Atal Pension Yojana',
         'The second of the three born outside a statute, and it waited ten years', 'amber'),
        ('Competition Commission', 'Raghavan Committee 2000, constituted 2009',
         'The Commission; the party must be heard before an order under section 26(1)',
         'Anti-competitive agreements, abuse of dominance and combinations; a penalty of up to '
         '10 per cent of the average turnover of three years',
         'The one whose penalty the Supreme Court cut down to the relevant turnover', 'green'),
        ('Telecom Regulatory Authority', 'Act of 1997',
         'The Authority; the Act names no individual',
         'Tariffs and interconnection, and a recommendatory function on the licence',
         'The one whose dispute function was taken away in 2000', 'green'),
        ('Food Safety and Standards Authority', 'Act of 2006',
         'The Authority; the Act names no individual',
         'Standards for food, and the licensing of what is sold as food',
         'The regulator a State paper asks about after a food scare', 'crimson'),
        ('Insolvency and Bankruptcy Board', 'Code of 2016',
         'The Board; the Code names no individual',
         'The insolvency profession, the information utilities and the resolution process',
         'The youngest, and the one that regulates a process rather than a market', 'crimson'),
    ]
    x0, x1 = 28.0, 952.0
    fx = x0 + NAMEW
    fw = x1 - fx - 14
    y = 92.0
    body = [K.text(x0 + 4, y - 12, 'REGULATOR AND YEAR', 11.0, K.MUTE, True),
            K.text(fx, y - 12, 'WHO ANSWERS FOR IT · WHAT IT DECIDES · WHY IT IS ON THIS PAGE',
                   11.0, K.MUTE, True)]
    for name, date, who, did, why, tone in rows:
        fields = [('WHO', who), ('WHAT IT DID', did), ('WHY HERE', why)]
        h = max(_fields_h(fields, fw), 46.0) + 2 * PAD
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT[tone], K.C[tone], 8, sw=1.2))
        body.append(K.rect(x0, y, 4, h, K.C[tone], K.C[tone], 0))
        p, nl = K.para(x0 + 14, y + 22, name, 12.0, NAMEW - 24)
        body.append(p)
        ty = y + 22 + nl * 16.2 + 2
        p, _n = K.para(x0 + 14, ty, date, 11.0, NAMEW - 24, K.MUTE)
        body.append(p)
        fy = y + PAD
        for label, value in fields:
            out, fh = _field(fx, fy, label, value, fw)
            body.append(out)
            fy += fh + 3
        y += h + 7

    # the test, and the count, in a panel outside the roster
    top = y + 26
    panel = [
        ('ONE TEST', 'A body is quasi-judicial where a statute requires it to hear two parties and '
                     'give reasons, and regulatory where the same statute also lets it make rules '
                     'that bind a market.'),
        ('TWO QUESTIONS', 'Was the party heard, and is the order appealable as an order rather than '
                          'challengeable as a rule. The Reserve Bank answers yes to both, which is '
                          'why it sits on this board twice.'),
        ('THE COUNT', 'Eight bodies, eight statutes, and none of them in the Constitution. Three of '
                      'the eight were made by a resolution and given a statute years later.'),
    ]
    ph = 30 + _fields_h(panel, x1 - x0 - 40, 11.5, 6.0) + 14
    body.append(K.line(x0 + 84, y - 2, x0 + 84, top - 2, K.MUTE, 1.4, arrow=True))
    body.append(K.rect(x0, top, x1 - x0, ph, K.TINT['slate'], K.C['slate'], 8, dash='5 4', sw=1.4))
    py = top + 12
    for label, value in panel:
        out, fh = _field(x0 + 14, py, label, value, x1 - x0 - 40)
        body.append(out)
        py += fh + 6
    y = top + ph

    body, h = K.decides(body, y + 58,
                        'A regulator is a statute with a personality, and the Constitution '
                        'decides only its appeal.', 'slate')
    svg = K.frame(h, '\n'.join(body),
                  'Eight regulators, the year each was made, and what each decides',
                  'Eight rows, one per regulator, each with the statute and the year that made it, '
                  'who answers for it, what it decides, and why it is on this page. A dashed panel '
                  'below the roster carries the one test and the two questions that separate a '
                  'regulator from a court, and the count of eight bodies and eight statutes.',
                  note='Three of the eight began as a government resolution and were given a '
                       'statute later: the securities board in 1988 and 1992, the pensions '
                       'authority in 2003 and 2013, and the competition commission, recommended '
                       'in 2000 and constituted in 2009. None of the eight appears in the '
                       'Constitution, so none of them can be removed by an amendment to it.',
                  layout='ledger', plate=True,
                  attrs=' data-slots="NAME, DATE, WHO, WHAT, WHY HERE" data-entries="8"')
    return ('Eight regulators and the test that sorts them', svg,
            'Eight regulators with the year and the statute that made each, who answers for it, '
            'what it decides and why it is on this page, then the one test, the two questions '
            'and the count of eight bodies over eight statutes.')


def ch24_tribunals():
    """323A against 323B, then the five tribunals and where their appeals go."""
    sides = [
        ('WHO MAY CREATE ONE', 'Parliament alone', 'Parliament or a State legislature'),
        ('FOR WHAT', 'Recruitment and conditions of service of public servants, and nothing else',
         'Eight listed subjects: taxation, land reform, ceiling on urban property, elections, '
         'food stuffs, rent, and offences against laws on those subjects'),
        ('THE ACT THAT USED IT', 'Administrative Tribunals Act, 1985; the Central Administrative '
                                 'Tribunal opened on 1 November 1985',
         'The Companies Act, 2013 and the Insolvency and Bankruptcy Code, 2016'),
        ('THE DOOR THAT STAYS OPEN', 'Articles 226 and 227 by the judgment of 1997',
         'Articles 226 and 227 by the same judgment'),
    ]
    body = []
    y = 88.0
    lx, lw = 40.0, 250.0
    cx, cw = 300.0, 320.0
    rx, rw = 632.0, 320.0
    body.append(K.text(cx, y - 8, 'ARTICLE 323A', 12.0, K.C['indigo'], True))
    body.append(K.text(rx, y - 8, 'ARTICLE 323B', 12.0, K.C['green'], True))
    for label, a, b in sides:
        la = len(K.wrap(a, 11.5, cw))
        lb = len(K.wrap(b, 11.5, rw))
        h = max(la, lb) * 15.6 + 30
        body.append(K.text(lx, y + 16, label, 11.5, K.MUTE, True))
        body.append(K.rect(cx, y, cw, h, K.TINT['indigo'], K.C['indigo'], 7, sw=1.1))
        p, _n = K.para(cx + 10, y + 20, a, 11.5, cw - 20)
        body.append(p)
        body.append(K.rect(rx, y, rw, h, K.TINT['green'], K.C['green'], 7, sw=1.1))
        p, _n = K.para(rx + 10, y + 20, b, 11.5, rw - 20)
        body.append(p)
        y += h + 8

    # the five tribunals, each with its statute and the place an appeal goes
    y += 14
    body.append(K.text(lx, y - 4, 'THE FIVE TRIBUNALS A PAPER NAMES, AND WHERE THE APPEAL GOES',
                       11.0, K.MUTE, True))
    y += 10
    rows = [
        ('Central Administrative Tribunal', 'Act of 1985, under Article 323A',
         'Service matters of public servants', 'The Supreme Court by special leave'),
        ('National Company Law Tribunal', 'Companies Act, 2013, and the Code of 2016',
         'Company law and insolvency', 'Its own Appellate Tribunal, then the Supreme Court'),
        ('Income-tax Appellate Tribunal', 'Income-tax Act, 1961',
         'Appeals against assessment', 'The High Court, then the Supreme Court'),
        ('Securities Appellate Tribunal', 'SEBI Act, 1992, section 15T',
         'Orders of the securities, insurance and pensions regulators', 'The Supreme Court under section 15Z'),
        ('Debt Recovery Tribunal', 'Recovery of Debts Act, 1993',
         'Bank recovery above 20 lakh rupees', 'Its Appellate Tribunal, then the High Court'),
    ]
    tw = 300.0
    for name, statute, what, appeal in rows:
        ln = len(K.wrap(name, 11.5, tw))
        la = len(K.wrap('WHAT IT DECIDES  ' + what, 11.0, 250.0))
        lb = len(K.wrap('WHO HEARS THE APPEAL  ' + appeal, 11.0, 300.0))
        h = max(ln * 15.6 + 16, la * 15.0, lb * 15.0) + 18
        body.append(K.rect(lx, y, 912.0, h, K.TINT['amber'], K.C['amber'], 7, sw=1.0))
        p, _n = K.para(lx + 10, y + 20, name, 11.5, tw)
        body.append(p)
        p, _n = K.para(lx + 10, y + 20 + ln * 15.6, statute, 11.0, tw, K.MUTE)
        body.append(p)
        p, _n = K.para(lx + 330, y + 20, 'WHAT IT DECIDES  ' + what, 11.0, 250.0)
        body.append(p)
        p, _n = K.para(lx + 600, y + 20, 'WHO HEARS THE APPEAL  ' + appeal, 11.0, 300.0, K.INK)
        body.append(p)
        y += h + 6

    # the 2021 Act, and the line of litigation that is still open
    y += 8
    note = ('2019 and 2021: in Rojer Mathew the Court struck down the tribunal rules of 2017 for '
            'giving the executive control over appointments and qualifications, and in 2021 it struck '
            'down the Finance Act provisions that fixed a four year term and half pay. Parliament then '
            'put the same design into the Tribunals Reforms Act, 2021, which fixed four years and 50 '
            'per cent of the last drawn pay, folded nine appellate tribunals into existing bodies, and '
            'left the names with a committee the government notifies. The Act has been before the Court '
            'again, so the page gives the years and says the question is open. To verify as on 30 '
            'October 2026.')
    lines = len(K.wrap(note, 11.0, 872.0))
    ph = 34 + lines * 15.6
    body.append(K.rect(lx, y, 912.0, ph, K.TINT['crimson'], K.C['crimson'], 7, dash='5 4', sw=1.3))
    body.append(K.text(lx + 12, y + 20, 'THE REFORM THAT WAS STRUCK DOWN AND RE-ENACTED', 11.0,
                       K.C['crimson'], True))
    p, _n = K.para(lx + 12, y + 34, note, 11.0, 872.0)
    body.append(p)
    y += ph

    body, h = K.decides(body, y + 88,
                        'A tribunal may decide, but it may not close the door of the High Court: '
                        'that was settled in 1997 and the appointments have not been.', 'crimson')
    svg = K.frame(h, '\n'.join(body),
                  'Article 323A against 323B, the five tribunals, and the 2021 reform',
                  'Two columns compare Article 323A, which only Parliament may use and only for '
                  'service disputes, with Article 323B, which a State too may use and over eight '
                  'subjects, each column naming the Act that used it and the door that stays open. '
                  'Five rows then give a tribunal, its statute, what it decides and where its '
                  'appeal goes, and a dashed band carries the reform of 2021.',
                  note='The two Articles came in together, by the Forty-second Amendment of 1976. '
                       'The difference that a paper tests is that 323A is a power of Parliament '
                       'alone and covers one subject, while 323B can be used by a State and covers '
                       'eight. Both were read down in 1997, so the appeal routes in the table are '
                       'the statutory route and never the only one.',
                  layout='matrix', plate=True,
                  attrs=' data-slots="WHAT, WHO, NUMBER" data-entries="5"')
    return ('323A against 323B and the five tribunals', svg,
            'The two Articles compared by who may create a tribunal, for what, and by which Act, '
            'then five tribunals each with its statute, what it decides and where the appeal goes, '
            'then the reform of 2021 with the question left open.')


GLOSS = {'APPOINTMENT': 'the door in', 'TENURE': 'the term', 'FUNDING': 'the purse'}


def ch24_levers():
    """The three levers, each with the instance that shows where it fails."""
    rows = [
        ('APPOINTMENT', 'The executive, unless the statute writes a committee into it',
         'The search committee is composed and notified by the government itself',
         'The Election Commission is the exception: a committee of the Prime Minister, a Cabinet '
         'Minister and the Leader of the Opposition, by the Act of 2023',
         'A committee the government composes cannot bind the government', 'indigo'),
        ('TENURE', 'The executive, unless the statute fixes a term and a removal test',
         'Removal on insolvency, conviction, incapacity, conflict of interest or abuse, after an '
         'inquiry, by the Central Government',
         'No regulator has the protection Article 324(5) gives the Chief Election Commissioner',
         'The independence of a regulator rests on its statute and not on the Constitution',
         'amber'),
        ('FUNDING', 'The annual appropriation, unless receipts sit in a fund of the body',
         'The Reserve Bank and the securities board hold their own funds; most others do not',
         'Section 7 of the Reserve Bank Act lets the government direct the Bank in the public '
         'interest after consulting the Governor',
         'A direction is lawful and rare, and it is the clause a question asks for', 'crimson'),
    ]
    x0, x1 = 28.0, 952.0
    y = 96.0
    body = [K.text(x0 + 4, y - 12, 'THE LEVER', 11.0, K.MUTE, True),
            K.text(x0 + 190, y - 12,
                   'WHO HOLDS IT · WHERE IT FAILS · THE INSTANCE · WHAT IT SETTLES',
                   11.0, K.MUTE, True)]
    for name, who, fails, instance, settles, tone in rows:
        fields = [('WHO HOLDS IT', who), ('WHERE IT FAILS', fails),
                  ('THE INSTANCE', instance), ('WHAT IT SETTLES', settles)]
        h = max(_fields_h(fields, x1 - x0 - 210), 40.0) + 2 * PAD
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT[tone], K.C[tone], 8, sw=1.2))
        loop = K.line(x0 + 14, y + h - 6, x0 + 14, y + 6, K.C[tone], 2.0, arrow=True)
        body.append(loop)
        p, nl = K.para(x0 + 30, y + 24, name, 12.0, 160.0)
        body.append(p)
        p, _n = K.para(x0 + 30, y + 24 + nl * 16.2, GLOSS[name], 11.0, 160.0, K.MUTE)
        body.append(p)
        fy = y + PAD
        for label, value in fields:
            out, fh = _field(x0 + 190, fy, label, value, x1 - x0 - 210)
            body.append(out)
            fy += fh + 3
        y += h + 9

    # the section that makes the direction lawful, drawn as the door out of the fork
    y += 6
    body.append(K.rect(x0, y, x1 - x0, 96, K.TINT['slate'], K.C['slate'], 8, dash='5 4', sw=1.3))
    body.append(K.text(x0 + 14, y + 22, 'THE ONE SECTION TO QUOTE', 11.0, K.C['slate'], True))
    p, _n = K.para(x0 + 14, y + 42,
                   'Section 7, Reserve Bank of India Act, 1934: the Central Government may give '
                   'the Bank directions in the public interest after consulting the Governor. '
                   'Section 16 of the Securities and Exchange Board Act, 1992 carries the same '
                   'power over the Board. A question on the independence of a regulator is a '
                   'question about these sections, not about a speech.', 11.5, x1 - x0 - 34)
    body.append(p)
    y += 96

    body, h = K.decides(body, y + 58,
                        'Three levers, one statute each, and the Constitution protects none of '
                        'them.', 'slate')
    svg = K.frame(h, '\n'.join(body),
                  'The three levers of a regulator\'s independence and where each one fails',
                  'Three rows, one per lever: appointment, tenure and funding. Each row names who '
                  'holds the lever, where it fails, the instance that shows the failure, and what '
                  'the instance settles. A dashed panel below carries section 7 of the Reserve Bank '
                  'Act, the one section a question quotes on the independence of a regulator.',
                  note='The levers are the argument of the chapter: a regulator is independent '
                       'where the statute takes the appointment, the tenure and the money out of '
                       'the government\'s hands, and the Reserve Bank and the securities board '
                       'differ from the rest on all three. The footnote of the whole chapter is '
                       'that Article 324(5) protects one officer and no statute protects the rest.',
                  layout='fork', plate=True,
                  attrs=' data-slots="WHAT, WHO" data-entries="3"')
    return ('The three levers and where each fails', svg,
            'Three levers of independence, each with who holds it, where it fails, the instance '
            'that shows the failure and what it settles, closed by section 7 of the Reserve Bank '
            'Act.')


FIGS.update({'ch24-board': ch24_board, 'ch24-tribunals': ch24_tribunals,
             'ch24-levers': ch24_levers})

if __name__ == '__main__':
    for name, fn in sorted(FIGS.items()):
        title, svg, caption = fn()
        print(name, len(svg), svg.count('<text'))
