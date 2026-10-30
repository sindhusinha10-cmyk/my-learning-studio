"""Drawings for chapter 26, administration and governance.

Three plates, built to polity/blueprints/PLATE-CONTEXT-STANDARD-01.md:

  ch26-services   the All India Services as a matrix: what Article 312 allows,
                  what the Act of 1951 made, how a cadre works, and the service
                  that was written in and never made
  ch26-reforms    the reform commissions from 1966 to 2020, each with the report
                  it produced and what reached a statute
  ch26-delivery   the citizen at the counter, the three layers under it, and the
                  one State Act that turns a charter into a right

Rows grow to hold the words and the canvas grows with them. The type floor of
11px does not move, and every plate stays under the plate ceiling of 90 nodes.
The block ids travel inside each drawing as a <desc>, not as a comment.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figkit as K

FIGS = {}

PAD = 12.0


def _desc(svg, blocks, aria):
    stamp = '<desc>blocks %s. %s</desc>' % (blocks, K.esc(aria))
    i = svg.find('>', svg.find('<svg')) + 1
    return svg[:i] + stamp + svg[i:]


def _field(x, y, label, value, w, size=11.5):
    lines = K.wrap(label + '  ' + value, size, w)
    out, _n = K.para(x, y + 11, label + '  ' + value, size, w)
    return out, max(1, len(lines)) * size * 1.35


def _fields_h(fields, w, size=11.5, gap=3.0):
    h = 0.0
    for label, value in fields:
        h += max(1, len(K.wrap(label + '  ' + value, size, w))) * size * 1.35 + gap
    return h


def ch26_services():
    """Article 312 on the left, what it put in place on the right."""
    rows = [
        ('WHAT ARTICLE 312 ALLOWS',
         'Parliament may create an All India Service, but only after the Council of States resolves '
         'by not less than two thirds of the members present and voting that it is necessary in the '
         'national interest',
         'The one service power in the Constitution that begins in the Upper House and not in the '
         'House of the People',
         'The Council of States, which resolves, and then Parliament, which legislates'),
        ('WHAT THE ACT OF 1951 MADE',
         'Three services exist under the All India Services Act, 1951: the Indian Administrative '
         'Service and the Indian Police Service from that year, and the Indian Forest Service from '
         '1966',
         'Three services, one Act, and a fourth that the Act has never been asked to carry',
         'Parliament, which made the Act of 1951, and the Union, which makes the rules under it'),
        ('HOW A CADRE WORKS',
         'An officer is allotted to a State cadre, is under the State government while serving there '
         'and under the Central Government on deputation, and rule 6 of the cadre rules, as amended '
         'in 2022, requires the State to relieve an officer the Centre asks for',
         'The rule that the disputes about central deputation in 2022 turned on, and the reason the '
         'cadre is the unit of the service',
         'The State government while the officer serves there, the Central Government on deputation'),
        ('THE SERVICE THAT WAS NEVER MADE',
         'The Forty-second Amendment of 1976 added the words "including an all India judicial '
         'service" to Article 312, so that the Council of States could create one',
         'No such service exists, and the proposal has failed twice on the objection that a national '
         'service would take the High Courts\' control of the subordinate judiciary away',
         'The Council of States and Parliament, which could create it, and the High Courts, which '
         'object'),
    ]
    x0, x1 = 28.0, 952.0
    lw = 210.0
    ca, cw = 250.0, 320.0
    cb, bw = 590.0, 340.0
    y = 96.0
    body = [K.text(x0 + 4, y - 12, 'THE PROVISION', 11.0, K.MUTE, True),
            K.text(ca, y - 12, 'WHAT THE TEXT SAYS', 11.0, K.MUTE, True),
            K.text(cb, y - 12, 'WHAT IT PUT IN PLACE', 11.0, K.MUTE, True)]
    for label, text, out, who in rows:
        la = len(K.wrap(text, 11.5, cw - 20)) + len(K.wrap('WHO  ' + who, 11.0, cw - 20))
        lb = len(K.wrap(out, 11.0, bw - 20))
        h = max(la * 15.6, lb * 15.0, 34.0) + 26
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT['indigo'], K.C['indigo'], 8, sw=1.1))
        p, _n = K.para(x0 + 12, y + 22, label, 11.5, lw, K.C['indigo'], True)
        body.append(p)
        p, _n = K.para(ca, y + 20, text, 11.5, cw - 20)
        body.append(p)
        p, _n = K.para(cb, y + 20, out, 11.0, bw - 20, K.INK)
        body.append(p)
        p, _n = K.para(ca, y + 22 + len(K.wrap(text, 11.5, cw - 20)) * 15.6 + 4,
                       'WHO  ' + who, 11.0, cw - 20, K.INK)
        body.append(p)
        y += h + 8

    y += 8
    note = ('The line to remember: a service is created by a resolution of the Council of States and '
            'a law of Parliament together, and the cadre rules decide where the officer actually '
            'serves. To verify as on 30 October 2026: the text of rule 6 as amended in January 2022.')
    lines = len(K.wrap(note, 11.0, x1 - x0 - 40))
    ph = 34 + lines * 15.6
    body.append(K.rect(x0, y, x1 - x0, ph, K.TINT['slate'], K.C['slate'], 8, dash='5 4', sw=1.3))
    body.append(K.text(x0 + 12, y + 20, 'THE TWO STEP THAT CREATES A SERVICE', 11.0, K.C['slate'],
                       True))
    p, _n = K.para(x0 + 12, y + 34, note, 11.0, x1 - x0 - 40)
    body.append(p)
    y += ph

    body, h = K.decides(body, y + 70,
                        'A service is made by the Upper House, staffed by the States and directed by '
                        'the Centre.', 'slate')
    svg = K.frame(h, '\n'.join(body),
                  'What Article 312 allows, what the Act of 1951 made, and the service never created',
                  'Four rows compare the text of Article 312 with what it put in place: the two '
                  'thirds resolution, the three services and their years, the cadre and the '
                  'deputation rule of 2022, and the all India judicial service inserted in 1976 that '
                  'has never been created. A dashed band carries the two step that creates a '
                  'service.',
                  note='Article 312 is the only place where the Constitution lets the Upper House '
                       'begin the creation of an office. The Forest Service came in 1966, fourteen '
                       'years after the Act, and the judicial service has been available since 1976 '
                       'and never used.',
                  layout='matrix', plate=True,
                  attrs=' data-slots="WHAT, WHO" data-entries="4"')
    return ('Article 312 and the three services', svg,
            'The text of Article 312 against what it put in place, row by row, with the cadre rule of '
            '2022 and the judicial service that was written in and never made.')


def ch26_reforms():
    """The commissions from 1966 to 2020, and what each one actually produced."""
    rows = [
        ('1966', 'First Administrative Reforms Commission, under Morarji Desai',
         'Twenty reports, and the one that recommended a Lokpal',
         'The recommendation reached a statute in 2013, forty seven years later', 'indigo'),
        ('2003', 'Surinder Nath Committee',
         'Performance appraisal and empanelment of All India Service officers',
         'Empanelment is by order, not by statute; the order number is to verify', 'amber'),
        ('2004', 'Hota Committee on Civil Services Reforms',
         'Recruitment, training and tenure, the reform agenda at large',
         'A report and no Act: the agenda is still on paper', 'amber'),
        ('2005', 'Second Administrative Reforms Commission, under Veerappa Moily',
         'Fifteen reports, the first in 2006 on the Right to Information',
         'The Act had come in 2005, before the report: the commission arrived after Parliament',
         'crimson'),
        ('2013', 'Lokpal and Lokayuktas Act',
         'The office the report of 1966 had asked for',
         'A statute, and the one reform of the first commission that became law', 'green'),
        ('2014 to 2018', 'Whistle Blowers Protection Act, 2014, and the Prevention of Corruption '
                         '(Amendment) Act, 2018',
         'Protection for the complainant, and a wider definition of the offence',
         'Two more reforms that reached a statute', 'green'),
        ('2020', 'Mission Karmayogi, approved on 2 September 2020',
         'The capacity building commission, the Karmayogi Bharat vehicle and the iGOT platform',
         'The unit of reform moves from the training course to the competency', 'slate'),
    ]
    x0, x1 = 28.0, 952.0
    y = 96.0
    body = [K.text(x0 + 4, y - 12, 'YEAR', 11.0, K.MUTE, True),
            K.text(x0 + 110, y - 12, 'THE BODY AND ITS REPORT', 11.0, K.MUTE, True),
            K.text(x0 + 430, y - 12, 'WHAT IT PROPOSED · WHAT HAPPENED', 11.0, K.MUTE, True)]
    for year, body_name, proposed, happened, tone in rows:
        fields = [('PROPOSED', proposed), ('WHAT HAPPENED', happened)]
        h = max(_fields_h(fields, x1 - x0 - 448), 34.0) + 2 * PAD + 4
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT[tone], K.C[tone], 8, sw=1.1))
        body.append(K.text(x0 + 12, y + 24, year, 12.0, K.C[tone], True))
        p, nl = K.para(x0 + 110, y + 22, body_name, 11.5, 300.0)
        body.append(p)
        fy = y + PAD
        for label, value in fields:
            out, fh = _field(x0 + 430, fy, label, value, x1 - x0 - 448)
            body.append(out)
            fy += fh + 3
        y += h + 7

    y += 6
    body, h = K.decides(body, y + 84,
                        'Four reforms from these reports reached a statute, and four did not: this '
                        'one did not.', 'crimson')
    svg = K.frame(h, '\n'.join(body),
                  'The reform commissions from 1966 to 2020 and what each one produced',
                  'Seven rows from the first Administrative Reforms Commission of 1966 to Mission '
                  'Karmayogi in 2020, each with the body, what it proposed and what happened, and a '
                  'closing line that counts the reforms which reached a statute against those that '
                  'did not.',
                  note='The two commissions are 1966 and 2005 and they are not the same body. The '
                       'four that reached a statute are the Lokpal in 2013, the Right to Information '
                       'in 2005, the Whistle Blowers Protection Act in 2014 and the Prevention of '
                       'Corruption amendment in 2018. The four that did not are a fixed tenure, the '
                       'abolition of the attestation of annual reports, a merged railways and '
                       'defence service, and the all India judicial service.',
                  layout='timeline', plate=True,
                  attrs=' data-slots="WHAT, PRODUCED, NUMBER" data-entries="7"')
    return ('The commissions and what became law', svg,
            'Seven rows from 1966 to 2020, each naming the body, what it proposed and what happened, '
            'closed by the count of four reforms that reached a statute and four that did not.')


def ch26_delivery():
    """The counter, the three layers under it, and the one Act that makes it a right."""
    steps = [
        ('THE COUNTER', 'A notified service is applied for at one window instead of four, and '
                        'Madhya Pradesh\'s Lok Seva Kendra is the State example',
         'The operator at the counter, who receives the papers and issues the receipt',
         'An application with one number, and a date to come back to'),
        ('THE MIDDLE', 'The State e governance society holds the workflow, and the district holds '
                       'the data the workflow reads, so the file moves without being carried',
         'The society that runs the workflow, and the district office that owns the record',
         'A file that moves, and a status the counter can read back'),
        ('THE BACK END', 'Direct benefit transfer from the scheme of 2013, and the Aadhaar Act of '
                         '2016, put the money and the identity at the end of the chain',
         'The paying bank, the identity platform, and no clerk between them',
         'Money in an account, and an identity that can be checked'),
        ('THE GRIEVANCE', 'The Centralised Public Grievance Redress and Monitoring System sits above '
                          'all three and records what went wrong',
         'The grievance officer of the department that owes the service',
         'A complaint with a number, and a clock that can be read'),
    ]
    x0, x1 = 28.0, 952.0
    y = 88.0
    body = []
    boxes = []
    for name, what, who, out in steps:
        h = max(len(K.wrap('WHAT  ' + what, 11.5, 370)), len(K.wrap('WHO ACTS  ' + who, 11.0, 162)),
                len(K.wrap('PRODUCED  ' + out, 11.0, 168))) * 15.6 + 34
        boxes.append((name, what, who, out, y, h))
        y += h + 22
    # the spine, drawn first so the boxes sit over it
    body.append(K.line(x0 + 70, boxes[0][4] + 18, x0 + 70, boxes[-1][4] + boxes[-1][5] - 18,
                       K.MUTE, 1.6, arrow=True))
    for name, what, who, out, by, h in boxes:
        body.append(K.rect(x0 + 22, by, x1 - x0 - 22, h, K.TINT['green'], K.C['green'], 8, sw=1.2))
        body.append(K.text(x0 + 40, by + 24, name, 11.5, K.C['green'], True))
        p, _n = K.para(x0 + 180, by + 22, 'WHAT  ' + what, 11.5, 370)
        body.append(p)
        p, _n = K.para(x0 + 566, by + 22, 'WHO ACTS  ' + who, 11.0, 162, K.INK)
        body.append(p)
        p, _n = K.para(x0 + 744, by + 22, 'PRODUCED  ' + out, 11.0, 168, K.MUTE)
        body.append(p)
    y = boxes[-1][4] + boxes[-1][5] + 14

    # the two documents that decide whether any of it is a right
    panel = [
        ('THE CHARTER', 'An administrative statement of service standards, with no statutory force, '
                        'given a structure of three parts by the Sevottam model of 2006: the '
                        'charter, the grievance redress and the capability.'),
        ('THE ACT', 'The Madhya Pradesh Public Service Guarantee Act, 2010, the first State law to '
                    'guarantee a notified service in a notified time, with an appeal and a penalty '
                    'for delay. About twenty States followed. There is no Union Act.'),
        ('THE CORRECTION', 'There is no Union statute called an e governance Act. The Information '
                           'Technology Act, 2000 gives legal recognition to electronic records and '
                           'signatures and creates the adjudicating officer, and the phrase describes '
                           'a programme and a set of rules.'),
    ]
    ph = 30 + _fields_h(panel, x1 - x0 - 40, 11.5, 6.0) + 14
    body.append(K.rect(x0, y, x1 - x0, ph, K.TINT['gold'], K.C['gold'], 8, dash='5 4', sw=1.3))
    py = y + 12
    for label, value in panel:
        out, fh = _field(x0 + 14, py, label, value, x1 - x0 - 40)
        body.append(out)
        py += fh + 6
    y += ph

    body, h = K.decides(body, y + 62,
                        'A charter is a promise and the State Act of 2010 is a right, and only the '
                        'right has a clock.', 'gold')
    svg = K.frame(h, '\n'.join(body),
                  'The citizen at the counter, the three layers under it, and the one Act that makes '
                  'it a right',
                  'Four steps run down a spine from the citizen at a service centre to a recorded '
                  'grievance, each naming what happens and what it produces. A dashed panel below '
                  'gives the citizen\'s charter, the State Act of 2010 that turns one part of it '
                  'into an enforceable right, and the correction that the Union has no e governance '
                  'Act.',
                  note='The Madhya Pradesh Public Service Guarantee Act of 2010 is the exception in '
                       'this chapter: every other citizen\'s charter in India is a statement with no '
                       'statutory force, and this one Act gives an appeal and a penalty for delay. '
                       'The digital layers sit under it and do not replace it.',
                  layout='flow', plate=True,
                  attrs=' data-slots="WHAT, WHO, PRODUCED" data-entries="4"')
    return ('The counter and the three layers under it', svg,
            'The citizen at a counter, the middle layer, the back end and the grievance recorder, '
            'then the charter, the State Act of 2010 and the correction that no Union e governance '
            'Act exists.')


FIGS.update({'ch26-services': ch26_services, 'ch26-reforms': ch26_reforms,
             'ch26-delivery': ch26_delivery})

if __name__ == '__main__':
    for name, fn in sorted(FIGS.items()):
        title, svg, caption = fn()
        print(name, len(svg), svg.count('<text'))
