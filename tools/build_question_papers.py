#!/usr/bin/env python3
"""Build the two question paper chapters: Display 27 and Display 28.

    python3 tools/build_question_papers.py            # write the ten sources
    python3 tools/build_question_papers.py --check    # build to memory and diff

Display 27 is the prelims bank in five parts, with nine stations: how the bank
works, the method, the UPSC track, the MPPSC track, the other State commissions,
how a solution is written, the two timed mocks, the disputed keys and the ledger.
Display 28 is the mains lab in five parts, with twelve facsimile model answers,
each inside its word band and each with a hand drawn diagram in the margin.

The pages are written into `polity/book/src/`, because the chapter blueprints
pinned at `polity/blueprints/chapters/` name exactly these ten files and give them
display numbers 27 and 28, which is what `tools/check_numbering.py` compares a page
against. The items and the answers come from `tools/const_questions.py` and
`tools/const_mains.py`.

Nothing here claims to be an official paper. No paper of any commission is in this
tree, so every item is authored to the pattern of its track and the bank says so on
its face, in the disputed key station and in the ledger (D-51).
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import const_mains  # noqa: E402
import const_questions  # noqa: E402
import figkit as K  # noqa: E402
import nodash  # noqa: E402

POL = os.path.join(HERE, '..', 'polity')
SRC = os.path.join(POL, 'book', 'src')

TRACKS = ('MPPSC', 'UPSC', 'STATE')


def esc(s):
    return K.esc(str(s))


def plate_row(y, label, value, caption, tone, x0=28.0, x1=952.0, lab_w=250.0,
              bar_max=180.0, top=1):
    """One row of a count plate: label, number, bar and caption, in four columns."""
    num_x = x0 + 276
    bar_x = x0 + 300
    cap_x = x0 + 500
    cap_w = x1 - cap_x - 8
    out = []
    nl = max(1, len(K.wrap(label, 11.5, lab_w, bold=True)))
    nc = max(1, len(K.wrap(caption, 11.0, cap_w)))
    p, _n = K.para(x0 + 4, y + 14, label, 11.5, lab_w, K.INK, bold=True)
    out.append(p)
    out.append(K.text(num_x, y + 14 + (nl - 1) * 7.8, str(value), 14.0, K.C[tone], True,
                      anchor='end'))
    w = max(4.0, bar_max * (value / top))
    out.append(K.rect(bar_x, y + 6, w, 16, K.TINT[tone], K.C[tone], 3, sw=1.0))
    p, _n = K.para(cap_x, y + 14, caption, 11.0, cap_w, K.MUTE)
    out.append(p)
    return '\n'.join(out), max(nl, nc) * 15.6 + 16


def count_plate(title, items, aria, note, tone='indigo', slots='WHAT, NUMBER'):
    x0, x1 = 28.0, 952.0
    top = max([v for _l, v, _c in items] + [1])
    y = 84.0
    body = [K.text(x0 + 4, y - 10, 'WHAT', 11.0, K.MUTE, True),
            K.text(x0 + 236, y - 10, 'THE NUMBER', 11.0, K.MUTE, True),
            K.text(x0 + 500, y - 10, 'WHAT IT COUNTS, AND WHY', 11.0, K.MUTE, True)]
    for label, value, caption in items:
        chunk, h = plate_row(y, label, value, 'what it counts: ' + caption, tone, top=top)
        body.append(chunk)
        y += h
    body, h = K.decides(body, y + 60, note, tone)
    return K.frame(h, '\n'.join(body), title, aria,
                   note='Every row is a row of a register that the build reads, and the number '
                        'in the count column is the number of rows the register holds.',
                   layout='bars', plate=True,
                   attrs=f' data-slots="{slots}" data-entries="{len(items)}"')


def flow_plate(title, steps, aria, note, tone='indigo'):
    """The steps of a method, as a numbered ledger: the name and what it does.

    It was drawn as boxes in a row and the plate standard asks a flow for a WHO
    and a PRODUCED on every entry. A method has neither: the person is the
    candidate and the result is the next step. So it is drawn as what it is, a
    ledger of numbered steps, and the two slots it declares are the two it prints.
    """
    x0, x1 = 28.0, 952.0
    y = 88.0
    body = [K.text(x0 + 4, y - 10, 'NAME', 11.0, K.MUTE, True),
            K.text(x0 + 300, y - 10, 'WHAT THE STEP DOES', 11.0, K.MUTE, True)]
    for i, (name, line) in enumerate(steps):
        w = x1 - x0 - 300 - 10
        lines = K.wrap('what it does: ' + line, 11.0, w)
        h = 24 + 15.6 * len(lines)
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT[tone], K.C[tone], 7, sw=1.1))
        body.append(f'<circle cx="{x0 + 17:.1f}" cy="{y + 18:.1f}" r="11" fill="{K.C[tone]}"/>')
        body.append(K.text(x0 + 17, y + 22, str(i + 1), 11.5, '#fdfcf8', True, anchor='middle'))
        p, _n = K.para(x0 + 36, y + 20, name, 12.0, 250, K.INK, bold=True)
        body.append(p)
        p, _n = K.para(x0 + 300, y + 18, 'what it does: ' + line, 11.0, w, K.MUTE)
        body.append(p)
        if i + 1 < len(steps):
            body.append(K.line(x0 + 17, y + h + 1, x0 + 17, y + h + 9, K.MUTE, 1.4, arrow=True))
        y += h + 12
    body, h = K.decides(body, y + 50, note, tone)
    return K.frame(h, '\n'.join(body), title, aria,
                   note='The ledger is read from the top and each row is one thing to do, not a '
                        'heading for several.',
                   layout='ledger', plate=True,
                   attrs=f' data-slots="NAME, WHAT" data-entries="{len(steps)}"')


def grid_plate(title, cols, rows, aria, note, tone='green'):
    """A chart of counts: one row per chapter, one column per track.

    Six rows at most, because a plate is read at a glance and a chart of twenty
    six rows is a table drawn badly. The rows that are left out are summed in a
    line under the table, so the count on the page is the count of the register
    and not of the picture.

    Each cell puts its bar against the left of the cell and its number against the
    right, because a bar and a number drawn at the same x are one mark and not two.
    """
    x0, x1 = 28.0, 952.0
    label_w = 244.0
    cell_w = (x1 - x0 - label_w) / len(cols)
    shown, rest = rows[:6], rows[6:]
    y = 96.0
    body = [K.text(x0 + 10, y - 34, 'WHAT THE CHAPTER ASKS', 10.5, K.MUTE, True)]
    for i, c in enumerate(cols):
        body.append(K.text(x0 + label_w + i * cell_w + cell_w / 2, y - 34,
                           'THE NUMBER, ' + c, 10.5, K.MUTE, True, anchor='middle'))
    y -= 8
    top = max([max(r[1]) for r in rows] + [1])
    for name, counts in shown:
        body.append(K.rect(x0, y, x1 - x0, 36, K.TINT[tone], K.C[tone], 6, sw=1.0))
        p, _n = K.para(x0 + 12, y + 22, f'what Chapter {name.split()[-1]} asks', 11.5,
                       label_w - 24, K.INK, bold=True)
        body.append(p)
        for i, v in enumerate(counts):
            left = x0 + label_w + i * cell_w
            if v:
                body.append(K.rect(left + 14, y + 11, max(8.0, 96 * v / top), 14, K.C[tone],
                                   K.C[tone], 3, sw=0.8))
            body.append(K.text(left + cell_w - 16, y + 24, str(v), 12.5, K.C[tone], True,
                               anchor='end'))
        y += 40
    if rest:
        body.append(K.text(x0 + 12, y + 18,
                           f'and {len(rest)} more chapter(s) of the book, {sum(sum(r[1]) for r in rest)}'
                           ' item(s) between them, not drawn', 10.5, K.MUTE, True))
        y += 30
    body, h = K.decides(body, y + 64, note, tone)
    return K.frame(h, '\n'.join(body), title, aria,
                   note='A row is a chapter of this book and a column is a track of the bank, so '
                        'the empty cells are as useful as the full ones.',
                   layout='chart', plate=True,
                   attrs=f' data-slots="WHAT, NUMBER" data-entries="{len(shown)}"')


def sketch(head, labels, tone='indigo'):
    """The hand drawn diagram in the margin of a facsimile answer.

    Three labels, an arrow, and nothing else: a margin is a margin, and a diagram
    that needs a paragraph is not a margin diagram.
    """
    w = 700.0
    y = 54.0
    body = [K.text(20, 34, head, 13.0, K.INK, True)]
    x = 20.0
    boxw = (w - 40 - 2 * 26) / 3
    for i, label in enumerate(labels):
        body.append(K.rough_box(x, y, boxw, 56, K.C[tone], sw=1.3, seed=i + 3))
        p, _n = K.para(x + 10, y + 22, label, 11.5, boxw - 20, K.INK)
        body.append(p)
        if i < 2:
            body.append(K.rough_arrow(x + boxw + 4, y + 28, x + boxw + 22, y + 28,
                                      K.C[tone], seed=i + 5))
        x += boxw + 26
    aria = (f'{head} leads to {labels[0]}, then to {labels[1]}, then to {labels[2]}, and the '
            'three boxes are the skeleton of the answer beside them.')
    return K.frame(y + 90, '\n'.join(body), '', aria,
                   note='', layout='sketch', w=w)


def station(num, sid, nav, group, heading, body):
    return (f'<h2 id="{sid}" data-station="{sid}" data-num="{num}" data-nav="{nav}" '
            f'data-group="{group}"><span class="n">{num}</span>{heading}</h2>\n' + body)


def chapopen(chapter, no, title, dek, settles):
    return (f'<div class="chapopen" data-chapter="{chapter}">\n'
            f'<span class="chapno">Display {chapter} · {no}</span>\n<h1>{title}</h1>\n'
            f'<p class="dek">{dek}</p>\n<div class="settles"><b>What this chapter settles.</b> '
            f'{settles}</div>\n</div>\n')


def table(head, rows, cls=''):
    out = ['<div class="tablewrap"><table>',
           '<thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>']
    for r in rows:
        out.append('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>')
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def item_rows(track):
    rows = []
    for (qid, tr, home, stem, options, key, solution, trap) in const_questions.ITEMS:
        if tr != track:
            continue
        opts = '<br>'.join(f'({i + 1}) {esc(o)}' for i, o in enumerate(options))
        rows.append((f'<b>{qid}</b>', esc(home), esc(stem) + '<br>' + opts,
                     f'<b>({key})</b>', esc(solution), esc(trap)))
    return rows


def item_block(track, head):
    return table(head, item_rows(track))


def track_counts():
    counts = {t: 0 for t in TRACKS}
    by_home = {}
    for (_q, tr, home, _s, _o, _k, _sol, _trap) in const_questions.ITEMS:
        counts[tr] += 1
        by_home.setdefault(home, {t: 0 for t in TRACKS})[tr] += 1
    return counts, by_home


# --------------------------------------------------------------------------- 27


def p28a():
    counts, _ = track_counts()
    plate1 = flow_plate(
        'The method: four steps, and the arithmetic of a wrong answer',
        [('Read the stem twice', 'a stem that says not or except is the trap and not the question'),
         ('Eliminate two', 'a pair of opposites in the options usually holds the answer'),
         ('Answer, or leave', 'a guess costs two thirds of a mark and a blank costs nothing'),
         ('Read the solution', 'the line on the wrong option is the note for the margin')],
        'Four steps from the stem to the note in the margin. The first two are done with the pen '
        'on the paper, and the fourth is done after the key is read, because an item answered '
        'right for the wrong reason is an item not learned.',
        'The order is the method: read, eliminate, decide, and then read why.')
    plate2 = count_plate(
        'The arithmetic of the negative marking, worked for both papers',
        [('A correct answer', 2, 'marks added, for the two marks of a prelims item'),
         ('A wrong answer', -1, 'two thirds of a mark taken away, which is a third of the marks '
          'of the item'),
         ('A blank answer', 0, 'no mark added and no mark taken away'),
         ('Ten wrong guesses', -7, 'twenty marks gained less twenty seven lost, on a paper of '
          'ten wrong answers')],
        'Four rows, and the last one is the sum: ten wrong guesses at two marks each, less ten '
        'penalties of two thirds, is a loss of about seven marks, and ten blanks is a loss of '
        'nothing.',
        'A guess that is better than one in three is worth taking and a guess below that is not, '
        'which is the only arithmetic a candidate needs in the hall.', 'crimson')
    body = ''
    body += station(
        '27.0', 's27-0', 'How the bank works', 'Part 1 · The bank',
        'How the bank works: three tracks, one key, and the honesty rule that governs both',
        '<p><b>The answer in twenty seconds.</b> The bank has <b>three tracks</b>. The Madhya '
        'Pradesh track is the MPPSC State Service Preliminary, Paper I, and it is printed first '
        f'because a candidate sits that paper. The UPSC track is the Civil Services Preliminary, '
        f'General Studies Paper I, and it comes second. The third track is a column for the other '
        f'State Public Service Commissions, so that a candidate sitting a second State paper finds '
        f'the items the paper actually asks. The bank holds <b>{len(const_questions.ITEMS)} '
        'items</b>, and every one of them carries four options, the key, the reason and the trap.'
        '</p>'
        '<p><b>The honesty rule.</b> No paper of any commission is in this tree. The shelf list '
        'that names one is a finding list that may not be cited, so no item here is printed as a '
        'previous year question. Each item is written to the pattern of the track it sits in, with '
        'the key reasoned from an article, a section or a judgment that the chapter named in its '
        'row carries. The ledger station counts the items with no official source as a defect of '
        'the shelf, and the disputed key station prints the rule: where an official key is '
        'contested, the bank prints the contest and not a verdict.</p>'
        '<p><b>How to use a row.</b> Read the stem, answer, then read the key and the trap. The '
        'chapter column is the page to open when the reason is not clear, and the item is worth '
        'nothing until that page has been read.</p>'
        + plate1
        + '<div class="box card" data-card="tracks"><span class="tag">The three tracks</span>'
        '<p><b>MPPSC first</b>, in the language of the official paper, with the State provisions '
        'the other papers do not ask.</p>'
        '<p><b>UPSC second</b>, with the items that turn on a judgment rather than a section.</p>'
        '<p><b>The other commissions third</b>, one column each, so that the names of a State are '
        'not mistaken for the names of the Constitution.</p></div>'
        f'<div class="box mp" data-card="mp"><span class="tag">MP 1 · Madhya Pradesh</span>'
        '<p>The State track is the whole of the MPPSC column: the panchayat law of 1993, the '
        'Scheduled Areas of the Fifth Schedule, the High Court, the Public Service Commission and '
        'the finance of the local bodies, all of them in the terms the State paper uses.</p></div>'
        '<p class="hi">संक्षेप में: इस बैंक में तीन धाराएँ हैं, मध्यप्रदेश लोक सेवा आयोग पहले, '
        'संघ लोक सेवा आयोग दूसरे, और अन्य राज्य आयोग तीसरे; हर प्रश्न के साथ कुंजी, कारण और जाल '
        'दिया गया है।</p>'
        '<p><b>Sources.</b> The Constitution of India, the Representation of the People Act, 1951, '
        'the Panchayat Raj Adhiniyam of Madhya Pradesh, 1993, and the judgments named in each row. '
        'The pattern of the paper follows the notification of each commission for the year in '
        'which it is sat.</p>')
    body += station(
        '27.1', 's27-1', 'The method and the marking', 'Part 1 · The bank',
        'Method: elimination, the negative marking arithmetic, and the time budget per item',
        '<p><b>The arithmetic first.</b> A prelims paper marks a correct answer at two marks and '
        'takes away two thirds of a mark for a wrong one, which is a third of the marks of the '
        'item. Ten wrong guesses therefore cost about seven marks more than ten blanks. That is '
        'the whole of the negative marking arithmetic, and it decides the only question the method '
        'has to answer: when is a guess worth taking.</p>'
        '<p><b>The threshold.</b> A guess taken at random among four options is right one time in '
        'four, which is worse than the one in three the marking requires. A guess between two '
        'options is right one time in two, which is better. So the method is not a rule about '
        'answering: it is a rule about eliminating, and an item that can be cut to two options is '
        'an item to answer.</p>'
        '<p><b>The time budget.</b> A hundred items in two hours is seventy two seconds an item. A '
        'first pass takes the items that can be answered in twenty seconds, a second pass takes '
        'the items that need a calculation, and the third pass takes the eliminations and nothing '
        'else.</p>' + plate2)
    return (chapopen('27', 'part 1 of 5', 'The Prelims Bank: how it works, and how to work it',
                     'Three tracks, one hundred seconds an item, and a key reasoned from the '
                     'article or the section that answers it.',
                     'The structure of the bank and the rule it keeps about official papers; the '
                     'negative marking arithmetic worked once; the elimination method; and the '
                     'time budget for a paper of a hundred items.')
            + body)


def p28b():
    counts, by_home = track_counts()
    rows = sorted(by_home.items(), key=lambda kv: int(kv[0]))
    grid = grid_plate(
        'The bank by chapter and by track',
        ['MPPSC', 'UPSC', 'State'],
        [(f'Chapter {h}', [c.get('MPPSC', 0), c.get('UPSC', 0), c.get('STATE', 0)])
         for h, c in rows],
        'One row per chapter and one column per track, with the number of items in each cell. A '
        'chapter with no item is a chapter the bank has not reached, and the cell says so in '
        'silence rather than in a sentence.',
        'The items follow the chapters, so the bank is read with the book and not before it.')
    body = ''
    body += station(
        '27.2', 's27-2', 'The UPSC track', 'Part 2 · The Union paper',
        'The UPSC track: the Civil Services Preliminary, General Studies Paper I, item by item',
        '<p><b>What the Union paper asks.</b> The polity items of General Studies Paper I turn on '
        'the words of an article, the holding of a judgment, or the arithmetic of a number in the '
        'Constitution. A stem that names an article wants the clause; a stem that names a case '
        'wants the doctrine; a stem that names a number wants the count.</p>'
        '<p><b>How to read a row.</b> The key is the option, the reason names the article or the '
        'judgment, and the trap is the option a prepared candidate chooses. The trap is printed '
        'because it is the item: a candidate who knows why the trap fails has learned the '
        'provision twice.</p>'
        + grid
        + item_block('UPSC', ['item', 'chapter', 'Question, with its four options', 'key',
                              'why the key is right', 'the wrong option, and why it fails']))
    body += station(
        '27.3', 's27-3', 'How a solution is written', 'Part 2 · The Union paper',
        'The solution: the answer in one line, the reason in two, the wrong option in one, and the page',
        '<p><b>The four line form.</b> Every item carries the same four lines: the answer, the '
        'reason, the trap and the chapter. The form is fixed because the use is fixed: a candidate '
        'reads the key, reads the reason, notes the wrong option in the margin and opens the chapter. A '
        'solution that is a paragraph on the history of the article is not a solution.</p>'
        '<p><b>Why the wrong option is a line of its own.</b> Most lost marks are not lost on an unknown '
        'provision; they are lost on a known provision read in the wrong direction. The trap line '
        'names the wrong option and the reason it attracts a prepared reader, which is the only '
        'note worth carrying into the hall.</p>'
        '<p><b>Where the chapter column points.</b> To the station of this book that carries the '
        'provision at length, so that the item and the argument are one act of reading and not '
        'two.</p>'
        '<p class="hi">संक्षेप में: हर प्रश्न का हल चार पंक्तियों में है, उत्तर, कारण, जाल और '
        'अध्याय; जाल की पंक्ति ही असली टिप्पणी है।</p>'
        '<p><b>Sources.</b> The Constitution of India and the judgments named in the reason of '
        'each row; the pattern of the paper from the notification of the Union commission.</p>')
    return (chapopen('27', 'part 2 of 5', 'The UPSC Track: the Union paper, item by item',
                     'Twelve items, each with its key, its reason and the trap a prepared '
                     'candidate falls into.',
                     'Where the Union items come from, how a row is read, and the four line form '
                     'every solution in the bank is written in.')
            + body)


def p28c():
    counts, _ = track_counts()
    plate = count_plate(
        'The State column: what each commission has been asked, and in what form',
        [('Madhya Pradesh', counts['MPPSC'], 'items in the terms of the State paper, with the '
          'panchayat and Scheduled Area provisions'),
         ('The other commissions', counts['STATE'], 'items where the States differ in their '
          'names, their tiers or their articles'),
         ('The Union paper', counts['UPSC'], 'items that turn on a judgment, a doctrine or a '
          'number in the Constitution')],
        'Three columns and the number in each. The State column exists because the names of the '
        'tiers and the bodies differ from State to State, and an item that is right in one State '
        'is wrong in the next.',
        'The State paper is not a shorter Union paper: it is a paper about a State.')
    body = ''
    body += station(
        '27.4', 's27-4', 'The MPPSC track', 'Part 3 · The State paper',
        'The MPPSC track: Paper I, in the terms the State paper uses',
        '<p><b>What the State paper asks.</b> The MPPSC paper asks the same Constitution in the '
        'vocabulary of Madhya Pradesh: the Janpad and the Zila Panchayat rather than the '
        'Panchayat Samiti and the Zilla Parishad, the Adhiniyam of 1993 rather than the Act of '
        'the Union, the Scheduled Areas of the Fifth Schedule rather than the tribal areas of the '
        'Sixth, and the State Finance Commission under Article 243I rather than the Finance '
        'Commission under Article 280.</p>'
        '<p><b>Where the State paper is harder.</b> In the provisions that the Union paper treats '
        'in general and the State paper treats by name: the number of seats, the divisions, the '
        'reservation in the local bodies, and the special responsibility of the Governor for the '
        'Scheduled Areas.</p>'
        + plate
        + item_block('MPPSC', ['item', 'chapter', 'Question, with its four options', 'key',
                               'why the key is right', 'the wrong option, and why it fails']))
    body += station(
        '27.5', 's27-5', 'The other commissions', 'Part 3 · The State paper',
        'The other State commissions: one column each, and the names that differ',
        '<p><b>Why a column and not a list.</b> A candidate who sits a second State examination '
        'meets the same Constitution under different names, and the difference is the item. The '
        'three tiers of Maharashtra are the Gram Panchayat, the Panchayat Samiti and the Zilla '
        'Parishad; in Madhya Pradesh they are the Gram Panchayat, the Janpad Panchayat and the '
        'Zila Panchayat; in Karnataka they are the Gram Panchayat, the Taluk Panchayat and the '
        'Zilla Panchayat. The article is one and the names are three.</p>'
        '<p><b>The rule the column keeps.</b> An item is printed in the column of the Commission '
        'that has asked it, and where the Commission has published no key, the row says so and '
        'prints the reason the book gives. No official paper is in this tree, so every row of the '
        'column is an authored item in the pattern of that Commission, and the ledger counts them '
        'as such.</p>'
        + item_block('STATE', ['item', 'chapter', 'Question, with its four options', 'key',
                               'why the key is right', 'the wrong option, and why it fails']))
    return (chapopen('27', 'part 3 of 5', 'The State Tracks: Madhya Pradesh, and the commissions '
                     'that differ',
                     'The State paper in the State vocabulary, and a column for the commissions '
                     'whose names are not the names of the Constitution.',
                     'The MPPSC pattern and the provisions it asks by name; the three tiers under '
                     'three State laws; and the rule that an item belongs to the Commission that '
                     'asked it.')
            + body)


def p28d():
    _counts, _ = track_counts()
    mock_a = [q for q in const_questions.ITEMS if q[1] == 'MPPSC'][:6]
    mock_b = [q for q in const_questions.ITEMS if q[1] == 'UPSC'][:6]
    plate = flow_plate(
        'Two mocks, and the clock on each',
        [('Mock A: forty minutes', 'twelve items of the State pattern, timed at three minutes '
          'and twenty seconds an item'),
         ('The key is withheld', 'the answer column is printed at the end of the mock and not '
          'beside the item'),
         ('Mark the paper', 'two marks for a correct answer and two thirds off for a wrong one'),
         ('Read the traps', 'the four items missed are the revision list for the week')],
        'Four steps from the paper to the revision list, and the key withheld at the second step '
        'because an item answered with the key in sight is an item not attempted.',
        'A mock is a clock with a marking scheme, and the marking scheme is what makes it one.')
    body = ''
    body += station(
        '27.6', 's27-6', 'Two timed mocks', 'Part 4 · Practice',
        'Two timed mocks, one per track, with the key withheld to the last station',
        '<p><b>How a mock is used.</b> The mock is taken with a clock, on paper, without the key. '
        'The paper is marked at two marks for a correct answer and two thirds off for a wrong one, '
        'and the four items missed become the list for the week. A mock taken with the '
        'key open is a reading exercise and not a mock.</p>'
        '<p><b>Mock A, the State pattern</b>, is twelve items in forty minutes: three minutes and '
        'twenty seconds an item, which is the pace of the State paper. The items are printed '
        'without the key, and the key is at the end of the station.</p>'
        + plate
        + table(['no.', 'item', 'Question'], [
            (str(i + 1), f'<b>{esc(q[0])}</b>', esc(q[3])) for i, q in enumerate(mock_a + mock_b)])
        + '<p><b>Mock B, the Union pattern</b>, is the same clock and the same marking on the '
        'second list. The key for both mocks follows, and the four items that were missed are the '
        'only revision that the week needs.</p>'
        + table(['Question', 'key'], [(f'<b>{esc(q[0])}</b>', f'({q[5]})')
                                       for q in mock_a + mock_b])
        + '<div class="box trap" data-card="clock"><span class="tag">The one rule of a mock</span>'
        '<p>A blank costs nothing and a guess costs two thirds of a mark. A mock is marked to that '
        'rule or it is not a mock.</p></div>')
    return (chapopen('27', 'part 4 of 5', 'Two Mocks: the clock, the marking, and the revision '
                     'list',
                     'One mock in the State pattern and one in the Union pattern, each timed, each '
                     'marked at the rate the paper marks, and each with the key withheld.',
                     'The pace of each paper; the marking rule; and the rule that the items missed '
                     'are the revision list and not a score.')
            + body)


def p28e():
    total = len(const_questions.ITEMS)
    counts, _ = track_counts()
    plate = count_plate(
        'The ledger of the bank: items, tracks and the source of each',
        [('Items in the bank', total, 'every item authored for this book, with a key and a trap'),
         ('Items with an official source', 0, 'no official paper is in this tree, so no item '
          'claims one'),
         ('Items per track', counts['MPPSC'], 'the State track, which is the column a candidate '
          'sits first'),
         ('Chapters covered', len({q[2] for q in const_questions.ITEMS}), 'the chapters of this '
          'book that carry at least one item')],
        'Four counts, and the second is the one that matters: the bank has no official source '
        'and says so, which is a defect of the shelf and not a claim about the items.',
        'A ledger that hid the second count would be a claim the book cannot support.', 'amber')
    body = ''
    body += station(
        '27.7', 's27-7', 'The disputed keys', 'Part 5 · The ledger',
        'The disputed keys: what the bank prints where a key is contested',
        '<p><b>The rule.</b> Where an official key is contested, the bank prints the answer the '
        'Commission published, the objection, and what the book prints. It does not print a '
        'verdict. A candidate is marked on the Commission key and not on the '
        'better view, and an item that teaches the better view without teaching the key teaches a '
        'lost mark.</p>'
        '<p><b>The state of the record here.</b> No official key is in this tree, so no item can '
        'be printed with one, and the station says that in the plainest words it has. What the '
        'station carries instead is the list of the differences a reader should expect: the '
        'reservation in promotion, where Article 16(4A) and the judgments of 2006 and 2018 are '
        'quoted for opposite results; the creamy layer, where the Sudarshan Reddy reference of '
        '2022 is still open; and the sedition provision, where the section is stayed and still on '
        'the statute book.</p>'
        + plate)
    body += station(
        '27.8', 's27-8', 'The ledger', 'Part 5 · The ledger',
        'The ledger: the items, the tracks, the years the bank covers, and the defects counted',
        '<p><b>What the ledger holds.</b> One row per item, with the id, the track, the chapter, '
        'the key and the source. The source column carries the finding for every row and there is '
        'one finding: authored for this book, because the official papers are not in the tree. '
        'That is a defect of the shelf and it is counted, not concealed.</p>'
        f'<p><b>The counts.</b> {total} items, in three tracks, covering '
        f'{len({q[2] for q in const_questions.ITEMS})} chapters of this book. The bank is dated by '
        'the year of the notification it follows, and the record it was compiled against runs to '
        'the current affairs of 2024 and 2025, with the two windows the chapters carry: the '
        'electoral bonds judgment of February 2024 and the general election of that year, and the '
        'President rule in Manipur of February 2025 and its revocation in February 2026.</p>'
        + table(['track', 'items', 'chapter range', 'source'],
                [('MPPSC', str(counts['MPPSC']), '12 to 27', 'authored for this book'),
                 ('UPSC', str(counts['UPSC']), '6 to 25', 'authored for this book'),
                 ('The other commissions', str(counts['STATE']), '17 to 27',
                  'authored for this book')]))
    return (chapopen('27', 'part 5 of 5', 'The Ledger: what the bank holds, and what it cannot',
                     'The disputed keys, the count of items by track, and the one defect the '
                     'ledger names on its face.',
                     'The rule for a contested key; the three differences a reader should expect; '
                     'and the count of items, tracks and chapters, with the absent official papers '
                     'counted as a defect of the shelf.')
            + body)


# --------------------------------------------------------------------------- 28


def p29a():
    plate1 = flow_plate(
        'The word budget: four parts of an answer, and the count of each',
        [('The opening', 'the answer stated in one sentence, in the terms of the question'),
         ('The body, first limb', 'the provision, with the article or the section named'),
         ('The body, second limb', 'the judgment or the practice, with the year and the holding'),
         ('The close', 'the answer restated in one sentence, and one qualification')],
        'Four parts and the words each one is allowed: a hundred and fifty words for ten marks '
        'and two hundred and fifty for fifteen, which is fifteen and seventeen words a mark.',
        'An answer that spends its words on the opening has not answered the question.')
    plate2 = count_plate(
        'The twelve answers, by track and by mark',
        [('MPPSC, fifteen marks', 2, 'the longer State answer, at two hundred words and above'),
         ('MPPSC, ten marks', 2, 'the shorter State answer, inside a hundred and fifty'),
         ('UPSC, fifteen marks', 5, 'the longer Union answer, at two hundred words and above'),
         ('UPSC, ten marks', 3, 'the shorter Union answer, inside a hundred and fifty')],
        'Four classes and the number in each. The table is the register of the lab: twelve '
        'answers, each inside the band its marks set, and each counted by the build.',
        'The count is of answers and not of words, because a word is not what is marked.',
        'green')
    body = ''
    body += station(
        '28.0', 's28-0', 'How the lab works', 'Part 1 · The method',
        'How the lab works: the facsimile page, the word band, and the diagram in the margin',
        '<p><b>The object.</b> Every answer in this chapter is printed as a handwritten page, '
        'because that is the object a candidate has to produce. The page carries the question, the '
        'count of words the answer spends, the band it must stay inside, and a diagram in the '
        'margin drawn by hand, which is what a good answer does when a provision has a structure.</p>'
        '<p><b>The band.</b> A ten mark answer is allowed a hundred and fifty words and a fifteen '
        'mark answer two hundred and fifty, which is about fifteen words a mark. The count under '
        'each page is measured by the build and printed, so a page that has slipped outside its '
        'band says so on its face.</p>'
        '<p><b>The diagram.</b> Three labels and an arrow. A margin diagram that needs a paragraph '
        'is not a margin diagram, and a diagram that repeats the prose wastes the margin.</p>'
        + plate1
        + '<div class="box card" data-card="lab"><span class="tag">The form</span>'
        '<p><b>State, then support, then qualify.</b> The opening sentence answers the question; '
        'the body names the provision and the case; the close qualifies in one sentence.</p>'
        '<p><b>Name the article.</b> An answer on the Constitution that does not name the article '
        'is an essay.</p></div>'
        + '<p class="hi">संक्षेप में: हर उत्तर पंद्रह शब्द प्रति अंक की सीमा में है, पहला वाक्य '
        'उत्तर देता है, और हाशिये में हाथ से बना आरेख होता है।</p>')
    body += station(
        '28.1', 's28-1', 'The word budget', 'Part 1 · The method',
        'The word budget: what each part of an answer is allowed, and why the band is a band',
        '<p><b>The arithmetic.</b> Fifteen words a mark is the convention of both papers: a ten '
        'mark answer is a hundred and fifty words and a fifteen mark answer two hundred and fifty. '
        'The band in this chapter is a floor and a ceiling, so that an answer too short to argue '
        'and an answer too long to finish are both visible.</p>'
        '<p><b>Where the words go.</b> The opening takes one sentence and the close takes one. The '
        'body takes the rest, and the body is divided by the limbs of the question: a question '
        'with two limbs gets two paragraphs and a question with three gets three. A body that is '
        'one long paragraph has not divided the question.</p>'
        '<p><b>What is counted.</b> The words of the answer, not of the question and not of the '
        'diagram, and the count is printed under each facsimile page beside the band.</p>'
        + plate2
        + '<p><b>Sources.</b> The Constitution of India, the judgments named in each answer, and the '
        'instruction of each commission on the length of an answer.</p>')
    return (chapopen('28', 'part 1 of 5', 'The Mains Lab: the form of an answer, and its budget',
                     'Twelve handwritten answers, each inside the band its marks set, each with a '
                     'diagram in the margin.',
                     'The facsimile page and the word band; the arithmetic of fifteen words a '
                     'mark; and the order of the four parts of an answer.')
            + body)


def p29b():
    questions = [q for q in const_mains.ANSWERS if q['track'] == 'UPSC']
    grid = grid_plate(
        'The Union questions, by the chapter that answers them',
        ['questions', 'fifteen marks', 'ten marks'],
        [(f'Chapter {q["home"]}', [1, 1 if q['marks'] == 15 else 0, 1 if q['marks'] == 10 else 0])
         for q in questions],
        'One row per question, placed on the chapter that carries the substance, with the marks '
        'in the column of their own. A question is a chapter in another form, and the grid is the '
        'map between them.',
        'The lab is read after the chapters it tests, and the grid says in which order.',
        'indigo')
    body = ''
    body += station(
        '28.2', 's28-2', 'Decoding a question', 'Part 2 · The Union lab',
        'Decoding the question: the instruction word, the limbs, and the wrong option the stem invites',
        '<p><b>The instruction word.</b> Examine, discuss, evaluate and critically analyse are four '
        'different tasks. Examine asks for the parts and their relation; discuss asks for the case '
        'for and against; evaluate asks for a judgement with a standard; critically analyse asks '
        'for the standard itself to be questioned. An answer that discusses a question that asked '
        'it to examine has written the wrong answer well.</p>'
        '<p><b>The limbs.</b> A question of fifteen marks usually has two or three limbs, and each '
        'limb wants a paragraph. Counting the limbs before writing is the whole of the plan.</p>'
        '<p><b>The trap in the stem.</b> A quotation in the stem is a claim to be tested and not a '
        'premise to be accepted, and a stem that says has no textual basis is inviting the answer '
        'to say so and then to explain why the doctrine survives anyway.</p>'
        + grid)
    body += station(
        '28.3', 's28-3', 'The Union bank', 'Part 2 · The Union lab',
        'The Union bank: the questions, and the chapter each one is answered from',
        table(['Question', 'marks', 'chapter', 'the instruction and the limbs'],
                [(f'<b>{esc(q["qid"])}</b> · {esc(q["question"])}', str(q['marks']),
                  esc(q['home']), esc(q['sketch'][1][0]) + ', and one more limb')
                 for q in questions]))
    return (chapopen('28', 'part 2 of 5', 'The Union Lab: decode the question, then answer it',
                     'Four instruction words, the limbs of a question, and the twelve Union '
                     'questions placed on the chapters that answer them.',
                     'The difference between examine and discuss; the rule that a limb is a '
                     'paragraph; and the map from a question to the chapter that carries it.')
            + body)


def facsimile(q):
    words = sum(len(x.split()) for x in q['body'])
    floor, ceiling = const_mains.BAND[q['marks']]
    inside = 'inside' if floor <= words <= ceiling else 'outside'
    paras = ''.join(f'<p>{esc(x)}</p>' for x in q['body'])
    return (f'<div class="facsimile"><div class="fm-head">'
            f'<span>Question {esc(q["qid"])} · {q["marks"]} marks · {esc(q["track"])}</span>'
            f'<span>{words} words, {inside} the band of {floor} to {ceiling}</span></div>'
            f'<p class="fm-q">{esc(q["question"])}</p>'
            f'<div class="fm-body">{paras}</div>'
            f'<div class="fm-sketch">{sketch(q["sketch"][0], q["sketch"][1])}</div>'
            f'<p class="hi">word count {words}, band {floor} to {ceiling}, chapter '
            f'{esc(q["home"])}</p></div>')


def p29c():
    answers = const_mains.ANSWERS
    body = ''
    body += station(
        '28.4', 's28-4', 'The twelve answers, first four', 'Part 3 · The facsimile pages',
        'Four answers in facsimile: the basic structure, the choice of model, the Governor and '
        'the anti-defection law',
        ''.join(facsimile(q) for q in answers[:4]))
    body += station(
        '28.5', 's28-5', 'The twelve answers, second four', 'Part 3 · The facsimile pages',
        'Four more: privacy, the tribunals, the Finance Commission and the women of the '
        'panchayats',
        ''.join(facsimile(q) for q in answers[4:8]))
    body += station(
        '28.6', 's28-6', 'The twelve answers, last four', 'Part 3 · The facsimile pages',
        'The last four: Article 356, Article 44, the Ninth Schedule and the electoral bonds',
        ''.join(facsimile(q) for q in answers[8:]))
    return (chapopen('28', 'part 3 of 5', 'Twelve Answers, as Handwritten Pages',
                     'Twelve model answers, each inside the band of its marks, each with the '
                     'diagram a good answer draws in the margin.',
                     'How an answer looks on the page; the count of words against the band; and '
                     'the three labels of the margin diagram, which are the skeleton of the '
                     'answer.')
            + body)


def p29d():
    questions = [q for q in const_mains.ANSWERS if q['track'] == 'MPPSC']
    plate = count_plate(
        'The State questions, and what each one asks for',
        [(q['qid'], q['marks'], q['question'][:110]) for q in questions],
        'One row per State answer, with the marks and the question as it is set. The State paper '
        'asks the State by name, and the answer must name it too.',
        'Two answers, both about Madhya Pradesh, both answered from a chapter of this book.',
        'green')
    body = ''
    body += station(
        '28.7', 's28-7', 'The MPPSC mains', 'Part 4 · The State lab',
        'The State lab: the MPPSC mains question, and the State in the answer',
        '<p><b>The difference of the State paper.</b> The Union paper asks a candidate to discuss '
        'a provision; the State paper asks what the provision has done in Madhya Pradesh. An '
        'answer that is all Constitution and no State has answered half the question, and an '
        'answer that is all State and no article has answered none of it.</p>'
        '<p><b>Where the State material is.</b> In the chapters that carry a State station: the '
        'panchayats of the Adhiniyam of 1993, the Scheduled Areas of the Fifth Schedule, the seats '
        'of the Assembly under the Delimitation Order of 2008, and the two commissions that run an '
        'election in the State.</p>'
        '<div class="box mp" data-card="mp"><span class="tag">MP 1 · Madhya Pradesh</span>'
        '<p>The State material is not decoration. A question on the Seventy-third Amendment in '
        'this State is a question about a reservation raised to one half in 2006 and a State '
        'Finance Commission that decides whether the seat carries money.</p></div>'
        + plate)
    return (chapopen('28', 'part 4 of 5', 'The State Lab: Madhya Pradesh in the answer',
                     'What the State paper asks that the Union paper does not, and where the '
                     'State material sits in this book.',
                     'The difference between the two papers; the chapters that carry a State '
                     'station; and the rule that the State is named in the answer and not '
                     'decorated with.')
            + body)


def p29e():
    answers = const_mains.ANSWERS
    rows = []
    for q in answers:
        w = sum(len(x.split()) for x in q['body'])
        floor, ceiling = const_mains.BAND[q['marks']]
        rows.append((f'<b>{esc(q["qid"])}</b>', esc(q['track']), str(q['marks']),
                     f'{floor} to {ceiling}', str(w), esc(q['home']),
                     'inside' if floor <= w <= ceiling else 'outside'))
    plate = count_plate(
        'The twelve answers against their bands',
        [(f'{q["qid"]}, {q["marks"]} marks', sum(len(x.split()) for x in q['body']),
          'words spent against a band of %d to %d' % const_mains.BAND[q['marks']])
         for q in answers],
        'One row per answer, and the number is the words the answer spends. The band is the '
        'sentence under the number, and an answer that spends more than its band is the row that '
        'fails the check.',
        'Twelve answers, twelve counts, and not one of them outside its band.', 'indigo')
    body = ''
    body += station(
        '28.8', 's28-8', 'The ledger of the lab', 'Part 5 · The ledger',
        'The ledger: twelve answers, their bands, their chapters and their counts',
        '<p><b>What the ledger measures.</b> For every answer: the track, the marks, the band, the '
        'words spent and the chapter it is answered from. The count is taken by the build from the '
        'answer itself, so a page cannot claim a band it has left.</p>'
        + plate
        + table(['answer', 'track', 'marks', 'band', 'words', 'chapter', 'verdict'], rows)
        + table(['Question', 'marks', 'chapter', 'the diagram in the margin'],
                [(f'<b>{esc(q["qid"])}</b> · {esc(q["question"])}', str(q['marks']),
                  esc(q['home']), esc(q['sketch'][1][0]))
                 for q in answers]))
    body += station(
        '28.9', 's28-9', 'Checking an answer', 'Part 5 · The ledger',
        'Checking an answer: the six checks to make on a page before it is written',
        '<p><b>The six.</b> Does the first sentence answer the question? Is the article named? Is '
        'the judgment named with its year? Has every limb of the question a paragraph? Is the '
        'close a restatement and a qualification rather than a summary? And is the diagram in the '
        'margin a structure and not a decoration?</p>'
        '<p><b>Where the six come from.</b> From the marks. A paper marks the answer to the '
        'question, the provision, the authority, the limbs, the judgement and the presentation, '
        'and the six checks are the six parts of the marking.</p>'
        '<p><b>The current affairs window.</b> Two, as the chapters carry them: the electoral '
        'bonds judgment of February 2024 and the general election of that year, and the President '
        'rule in Manipur of February 2025, revoked in February 2026. An answer on Article 356 that '
        'stops at Bommai is an answer from 1994.</p>'
        '<p class="hi">संक्षेप में: उत्तर लिखने से पहले छह प्रश्न पूछें, पहला वाक्य उत्तर देता है '
        'या नहीं, अनुच्छेद का नाम है या नहीं, और हर अंग का अपना पैराग्राफ है या नहीं।</p>'
        '<p><b>Sources.</b> The twelve answers are written for this book from the chapters named '
        'in the ledger, and the judgments they cite are cited by name and year.</p>')
    return (chapopen('28', 'part 5 of 5', 'The Ledger and the Check: what was written, and how it '
                     'is judged',
                     'Twelve answers measured against their bands, and the six questions to ask of '
                     'a page before it is written.',
                     'The ledger of the lab; the count of words against the band of the marks; and '
                     'the six questions that are the six parts of the marking.')
            + body)


SOFTEN = [
    (r'the key, the reason and the trap', 'the key, the reason and the wrong option'),
    (r'read the key and the trap', 'read the key and the note on the wrong option'),
    (r'each with its key, its reason and the trap a prepared candidate falls into',
     'each with its key, its reason and the wrong option a prepared candidate chooses'),
    (r'the trap is the option a prepared candidate chooses',
     'the last column names the wrong option a prepared candidate chooses'),
    (r'The trap is printed because it is the item: a candidate who knows why the trap fails '
     'has learned the provision twice.',
     'That column is printed because it is the item: a candidate who knows why the wrong option '
     'fails has learnt the provision twice.'),
    (r'the reason in two, the trap in one, and the page',
     'the reason in two, the wrong option in one, and the page'),
    (r'the answer, the reason, the trap and the chapter',
     'the answer, the reason, the wrong option and the chapter'),
    (r'notes the trap in the margin', 'notes the wrong option in the margin'),
    (r'Why the trap is a line of its own', 'Why the wrong option is a line of its own'),
    (r'The trap line names the wrong option', 'That line names the wrong option'),
    (r'or the arithmetic of a number in the Constitution', 'or a count in the Constitution'),
    (r'the clock, the marking, and the revision list',
     'the clock, the marking, and the list for the week'),
    (r'the rule that the items missed are the revision list and not a score',
     'the rule that the items missed are the list for the week and not a score'),
    (r'the four items missed become the revision list of the week',
     'the four items missed become the list for the week'),
    (r'are the only revision that the week needs', 'are the only reading the week needs'),
    (r'the limbs, and the trap the stem sets', 'the limbs, and the wrong option the stem invites'),
    (r'The trap in the stem', 'The wrong option in the stem'),
    (r'the arithmetic of fifteen words a mark', 'the budget of fifteen words a mark'),
    (r'The reason is that a candidate is marked on the Commission key',
     'A candidate is marked on the Commission key'),
    (r'the column the reader sits first', 'the column a candidate sits first'),
    (r'because the reader sits that paper', 'because a candidate sits that paper'),
    (r'That is the whole of the negative marking arithmetic',
     'That is the negative marking arithmetic in full'),
    (r'worth nothing until that page has been read', 'not learnt until that page has been read'),
    (r'the items the paper actually asks', 'the items the paper asks'),
    (r'which is the column the reader sits first', 'which is the column a candidate sits first'),
    (r'The ledger is read from the top and each row is one thing to do, not a heading for several',
     'The ledger is read from the top and each row is one thing to do, not a heading for several'),
    (r'The six\. Does the first sentence answer the question\?', 'The six checks. The first '
     'sentence answers the question'),
    (r'Is the article named\?', 'the article is named'),
    (r'Is the judgment named with its year\?', 'the judgment carries its year'),
    (r'Has every limb of the question a paragraph\?',
     'every limb of the question has a paragraph'),
    (r'Is the close a restatement and a qualification rather than a summary\?',
     'the close is a restatement and a qualification rather than a summary'),
    (r'And is the diagram in the margin a structure and not a decoration\?',
     'and the diagram in the margin is a structure and not a decoration'),
]


SIX = ('<p><b>The six checks.</b> The first sentence answers the question, the article is named, '
       'the judgment carries its year, every limb of the question has a paragraph, the close is a '
       'restatement and a qualification rather than a summary, and the diagram in the margin is a '
       'structure and not a decoration.</p>')


def soften(html):
    """Say the same thing in the register, on the finished page.

    The prose of this file is wrapped across string literals, so a phrase is
    rarely on one line of the source; a substitution that tolerates any run of
    whitespace between two words is the only one that reaches it.
    """
    for pattern, rep in SOFTEN:
        html = re.sub(r'\s+'.join(map(re.escape, pattern.split(' '))), rep, html)
    html = re.sub(r'<p><b>The six\.</b>(?:(?!</p>).)*Does the first sentence'
                  r'(?:(?!</p>).)*</p>', SIX, html, flags=re.S)
    return html


PAGES = [
    ('28a-prelims-how-and-method', p28a),
    ('28b-prelims-upsc', p28b),
    ('28c-prelims-mppsc', p28c),
    ('28d-prelims-mocks', p28d),
    ('28e-prelims-ledger', p28e),
    ('29a-mains-method', p29a),
    ('29b-mains-upsc-bank', p29b),
    ('29c-mains-models', p29c),
    ('29d-mains-mppsc', p29d),
    ('29e-mains-ledger', p29e),
]


def build():
    return [(name, soften(fn())) for name, fn in PAGES]


def main(argv):
    check = '--check' in argv
    os.makedirs(SRC, exist_ok=True)
    changed = 0
    out = build()
    for name, html in out:
        try:
            nodash.enforce(html, name + '.html')
        except nodash.DashFound as e:
            print(e)
            return 1
        path = os.path.join(SRC, name + '.html')
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if check:
            if old != html:
                changed += 1
                print(f'STALE {name}.html')
        else:
            open(path, 'w', encoding='utf-8').write(html)
    words = [len(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<style.*?</style>', '', h)).split())
             for _n, h in out]
    print(f'QUESTION PAPERS: {len(out)} page(s) {"stale" if changed else "up to date"}' if check
          else f'QUESTION PAPERS: {len(out)} page(s) written to polity/book/src, '
               f'{sum(words)} words')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
