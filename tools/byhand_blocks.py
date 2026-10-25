#!/usr/bin/env python3
"""Build the seven BY HAND blocks of chapter 01, round 1.

One round is one dispatch: seven stations, three artifacts each. The station list
and the order come from `polity/audit/COMPLETION-PLAN-01.md` section 3, phase 1.

The block is deliberately three things and no more, because the whole point is
that it fits on a palm card and in a margin:

  * the sketch, as a figure from the bank of twelve, eight words and two numbers;
  * the note card, six bullets, sixty words or fewer;
  * the order of the answer, with the marks adding to the question's marks.

Run `python3 tools/byhand_check.py` afterwards: it measures the three rules on the
built chapter rather than trusting this script.
"""
import re
import sys

SRC = 'polity/book/src/01c-crown-and-transfer.html'

MARK = '<span class="bh-tag">BY HAND</span> '


def block(head, question, marks, say, fig, card, rows, words, anchor):
    total_marks = sum(r[3] for r in rows)
    assert total_marks == marks, (head, total_marks, marks)
    n_words = sum(len(c.split()) for c in card)
    assert n_words <= 60, (head, n_words)
    assert len(card) == 6, (head, len(card))
    ol = '\n'.join(f'<li>{c}</li>' for c in card)
    tr = '\n'.join(
        f'<tr><td>{p}</td><td>{c}</td><td class="n">{w}</td>'
        f'<td class="n">{m}</td></tr>' for p, c, w, m in rows)
    return f'''<section class="byhand" id="byhand-{anchor}" aria-label="BY HAND: the margin sketch, the note card, and the order of the answer">
<h3>{MARK}{head}</h3>
<p class="bh-q"><b>Q.</b> {question}</p>
<p class="bh-say"><b>The sketch</b> {say}, and it carries 2 of the {marks} marks. It is drawn before the first sentence.</p>
<!--FIG:{fig}-->
<div class="bh-card">
<p class="bh-cap">The note card, six bullets, sixty words</p>
<ol class="bh-list">
{ol}
</ol>
</div>
<p class="bh-cap">The order of the answer, with the marks</p>
<div class="tablewrap">
<table class="tbl bh-order">
<caption>What is written in the hall: {words} words, one diagram, {marks} marks</caption>
<thead><tr><th>Part</th><th>What is written</th><th>Words</th><th>Marks</th></tr></thead>
<tbody>
{tr}
<tr class="bh-tot"><td>total</td><td>one answer, one diagram, nothing else</td><td class="n">{words}</td><td class="n">{marks}</td></tr>
</tbody>
</table>
</div>
</section>
'''


BLOCKS = {}

BLOCKS['p3-s10'] = block(
    'the ten mark answer on dyarchy',
    '“Dyarchy failed less because the principle was wrong than because the money '
    'stayed on the reserved side.” Examine. (10)',
    10,
    'answers why the experiment failed',
    'ch01-bh-1919',
    ['1917 declaration promised responsible government',
     'two lists, 47 central and 50 provincial, by the Devolution Rules',
     'the province split into transferred and reserved, dyarchy',
     'finance, police, justice reserved, education and health transferred',
     'Assembly 145, Council of State 60, 205 seats, 41 Muslim',
     'failed from 1921, Rowlatt and Jallianwala, abolished 1935'],
    [
     ('opening', 'the Act gave responsibility and withheld the purse, so it failed on its own arithmetic', '25', 1),
     ('the instrument', '1919 Act, in force 1921, transferred and reserved subjects, finance and police reserved, budgets split, certification and veto kept', '70', 3),
     ('the diagram', 'the fork, with the purse drawn on the reserved side', '45 s', 2),
     ('the argument', 'a minister could propose and not fund, the finance member held the allotments, certification defeated the vote, no majority existed, Rowlatt and Jallianwala spent the credit', '80', 3),
     ('the close', '1935 abolished dyarchy in the provinces and moved the split to the centre', '25', 1)],
    200, 's10')

BLOCKS['p3-s13'] = block(
    'the fifteen mark answer on the Act of 1935',
    '“The Government of India Act 1935 was a constitution written for a country '
    'that was never asked to consent to it.” Critically examine. (15)',
    15,
    'answers what the Act settled, what it left undone, and why the federation '
    'never formed',
    'ch01-bh-1935',
    ['three lists, 59 federal, 54 provincial, 36 concurrent',
     'dyarchy abolished in the provinces, autonomy from 1937',
     'federation needed the princes, and they waited',
     'Federal Court 1937, Reserve Bank, three service commissions',
     'franchise to 14 per cent, ministries resigned in 1939',
     'no bill of rights, no independence, the Assembly supplied both'],
    [
     ('opening', 'the Act gave the provinces autonomy, drafted a federation the princes declined, and supplied machinery the Republic reused', '30', 2),
     ('the instrument', 'autonomy from 1937, dyarchy moved to the centre, three lists of 59 and 54 and 36, Federal Court, Reserve Bank, franchise at 14 per cent', '85', 4),
     ('the diagram', 'three columns running into the Seventh Schedule', '45 s', 2),
     ('the argument', 'the Commission was boycotted, no Indian body voted, the princes could wait, the centre kept the veto, the Act carried no rights', '105', 4),
     ('the close', 'the machinery was kept and three purposes reversed, electorates, federation by consent, the Viceroy reserve', '30', 3)],
    250, 's13')

BLOCKS['p3-s14'] = block(
    'the ten mark answer on the Act of 1947',
    '“The Indian Independence Act, 1947 transferred power and left the '
    'constitution to be written.” Discuss. (10)',
    10,
    'answers what the Act transferred, what it divided, and what it left undone',
    'ch01-bh-1947',
    ['Attlee deadline of 20 February 1947',
     'Mountbatten plan of 3 June, the Act passed in six weeks',
     'the Assemblies may frame a constitution and repeal this Act',
     'paramountcy lapses, five hundred states free to accede',
     'the 1935 Act as interim constitution for two and a half years',
     'power transferred, the text left to the Assembly'],
    [
     ('opening', 'the Act ended Crown sovereignty in six weeks, made two dominions, and left the text to assemblies already sitting', '25', 1),
     ('the instrument', 'Act of 1947, Secretary of State and Viceroy abolished, Assemblies empowered to frame and repeal, paramountcy lapsed, 1935 Act interim', '70', 3),
     ('the diagram', 'the Act to two dominions, the Assembly to a dashed box', '45 s', 2),
     ('the argument', 'repeal of the Act itself is sovereignty, paramountcy left five hundred units to assemble, and the Act settled power and not purpose', '80', 3),
     ('the close', 'two and a half years under the adapted Act, repealed with it by Article 395 in 1950', '25', 1)],
    200, 's14')

BLOCKS['p3-s20'] = block(
    'the fifteen mark answer on the graft',
    '“The Constitution repealed the Government of India Act 1935 and continued '
    'its law.” Examine, with reference to Articles 372, 395 and 361. (15)',
    15,
    'answers how a repealed statute keeps its force, and where the carrying '
    'stopped',
    'ch01-bh-graft',
    ['395 repeals the 1935 and 1947 Acts',
     '372 continues the law in force',
     '361 carries section 306, drops personal capacity',
     '105 and 194 repeat section 28, clauses one and two',
     'clause three adds the privileges of the House of Commons',
     '1978 dropped the Commons, frozen at 20 June 1979'],
    [
     ('opening', 'two clauses pull opposite ways, 395 repeals the colonial constitution and 372 keeps the law made under it', '30', 2),
     ('the instrument', '395 repeals 1935 and 1947, 372 continues the law, 361 carries section 306 and drops personal capacity, 105 and 194 add the Commons privileges', '85', 4),
     ('the diagram', 'two boxes and two arrows, the law kept and the authority cut', '45 s', 2),
     ('the argument', 'the repeal moves the source and not the statute book, the immunity narrowed in 1961, clause three added contempt and 1978 froze it, Ambedkar on patent rights', '105', 4),
     ('the close', '1935 supplied the machinery and 1950 supplied the author', '30', 3)],
    250, 's20')

BLOCKS['p3-s17'] = block(
    'the fifteen mark answer on the ladder and the ledger',
    '“The ladder of self-government is a better test of constitutional progress '
    'than the six pillars.” Examine, with the demand audit of 1885 to 1947. (15)',
    15,
    'answers how far India had got, and why each rung was reached when it was',
    'ch01-bh-ladder',
    ['eight rungs, L0 company rule to L7 republic',
     'each rung is a test, not a mood',
     'no Act climbed two rungs at once',
     'every rung followed a crisis, never preceded one',
     'order conceded, presence, voice, money, responsibility',
     'Article 356 pushes a state back to L1 or L2'],
    [
     ('opening', 'the pillars record what changed, and the ladder records how far India had got', '30', 2),
     ('the instrument', 'eight rungs, L0 to L7, presence 1861, voice 1892 to 1909, autonomy 1937, dominion 1947, republic 1950', '85', 4),
     ('the diagram', 'the eight rungs with four named and the arrow up', '45 s', 2),
     ('the argument', 'no Act climbed two rungs, every rung followed a crisis, the order was presence and voice and money and responsibility, and the one outright refusal was the cheapest', '105', 4),
     ('the close', 'responsibility came last, in the units furthest from Delhi, under a deadline', '30', 3)],
    250, 's17')

BLOCKS['p3-s18'] = block(
    'the ten mark answer on the emergency clause',
    '“Section 93 of 1935 and Article 356 are the same device with a different '
    'master.” Critically examine. (10)',
    10,
    'answers what changed between the two clauses and what was added',
    'ch01-bh-356',
    ['section 93, the Governor, discretion, no vote',
     'Article 356, the President, report or otherwise',
     'approval by both Houses within two months',
     'six months at a time, ceiling of three years',
     '1978 wrote the ceiling after 1971 to 1977',
     'Bommai 1994, justiciable, majority on the floor'],
    [
     ('opening', 'both clauses suspend a government, and only one of them has to ask a legislature', '25', 1),
     ('the instrument', 'section 93, Governor in discretion, no vote, Article 356, President on report, approval in two months, ceiling of three years', '70', 3),
     ('the diagram', 'two columns and three rows, ticked only on the right', '45 s', 2),
     ('the argument', 'the check is political and recurrent, the ceiling followed 1971 to 1977, and Bommai made the proclamation justiciable in 1994', '80', 3),
     ('the close', 'the device survived and the 1950 clause is the colonial clause with a parliament attached', '25', 1)],
    200, 's18')

BLOCKS['p3-s31'] = block(
    'the fifteen mark answer on the chain of statutes',
    '“No single step in Indian constitutional history was planned as the next.” '
    'Examine, with the ladder of eight stages. (15)',
    15,
    'answers the chapter as one chain, from the Regulating Act to the Republic',
    'ch01-bh-spine',
    ['fifteen statutes, 1773 to 1947',
     'one rung per Act, no Act climbed two',
     'twelve numbers, each tied to one section',
     'no step was planned as the next',
     'each Act answered what the last left open',
     'the Republic kept the machinery, not the author'],
    [
     ('opening', 'fifteen statutes form a chain and not a plan, and each link is the question the last one left open', '30', 2),
     ('the instrument', 'fifteen dates in order, 1773, 1781, 1784, 1786, 1793, 1813, 1833, 1853, 1858, 1861, 1892, 1909, 1919, 1935, 1947, one line each', '85', 4),
     ('the diagram', 'four eras on one line, with fifteen counted beside it', '45 s', 2),
     ('the argument', 'every rung followed a crisis, the order was presence and money and responsibility, the centre went last in 1947 and to a partition, and the machinery was kept', '105', 4),
     ('the close', 'the dates are the structure, and the clause that outlived its problem is the one to remember', '30', 3)],
    250, 's31')


# Where each block closes its station: the token that follows the station's last
# element. Inserting before it puts the block at the end of the section and not
# inside the Act card, which is a different thing.
ANCHORS = {
    'p3-s10': '<a id="s1-15"></a>',
    'p3-s13': '<a id="s1-18"></a>',
    'p3-s14': '<a id="s1-18b"></a>',
    'p3-s17': '<a id="s1-19"></a>',
    'p3-s18': '<a id="s1-19a"></a>',
    'p3-s20': '<a id="s1-21"></a>',
    'p3-s31': '<p class="foot">Sources: M. Laxmikanth',
}


def main():
    s = open(SRC, encoding='utf-8').read()
    if 'class="byhand"' in s:
        print('a BY HAND block is already on the page; refusing to insert twice',
              file=sys.stderr)
        return 1
    for sid, token in ANCHORS.items():
        assert s.count(token) == 1, (sid, token, s.count(token))
        s = s.replace(token, BLOCKS[sid] + '\n' + token, 1)
    open(SRC, 'w', encoding='utf-8').write(s)
    print('inserted', len(BLOCKS), 'blocks')
    return 0


if __name__ == '__main__':
    sys.exit(main())
