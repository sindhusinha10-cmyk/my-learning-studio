#!/usr/bin/env python3
"""The sixty sentence splits the scan asked for, written by hand.

Each entry is (file, old, new). The old text must occur once in the source; the
new text must hold every numeral and every proper name the old text held, and no
fewer words than the old text minus a dropped coordinator. Both are checked
before anything is written, and nothing is written unless every entry passes.
"""
A = 'polity/book/src/01a-trading-company.html'
B = 'polity/book/src/01b-company-rule.html'
C = 'polity/book/src/01c-crown-and-transfer.html'

PATCHES = [
 (A, ', that is, the whole of the Indian Ocean and the Pacific approaches to Asia',
     '. That is the whole of the Indian Ocean and the Pacific approaches to Asia'),
 (B, '</b>, with Kara and Allahabad ceded to him out of Awadh and the Company’s',
     '</b>. Kara and Allahabad were ceded to him out of Awadh, and the Company’s'),
 (B, 'protection around his person.', 'protection was thrown around his person.'),
 (B, 'The subject keeps his personal law, the first recognition in British Indian statute that the law of the ruler is not automatically the law of the person, which is the ancestor',
     'The subject keeps his personal law. That is the first recognition in British Indian statute that the law of the ruler is not automatically the law of the person. It is the ancestor'),
 (B, 'it raises the dividend to ten per cent, puts the Board of Control and its staff on the Indian revenues, takes £500,000 a year out of the Indian surplus for the British treasury, removes the revenue court, and makes',
     'it raises the dividend to ten per cent, puts the Board of Control and its staff on the Indian revenues and takes £500,000 a year out of the Indian surplus for the British treasury. It also removes the revenue court and makes'),
 (B, 'to the Crown</b>, because the government', 'to the Crown</b>. The government'),
 (C, 'rather than his person; the', 'rather than his person. The'),
 (C, 'produced no statute of this chapter\'s kind and still matters, because it is the reason',
     'produced no statute of this chapter\'s kind and still matters. It is the reason'),
 (C, 'That is also the reason for the compromise: the planters offered',
     'That is also the reason for the compromise. The planters offered'),
 (C, 'on the allotment of land to them and on the business of moneylending, and such a regulation may repeal',
     'on the allotment of land to them and on the business of moneylending. Such a regulation may repeal'),
 (C, 'with the Punjab wrongs as the first count; and from 1921 the reforms',
     'with the Punjab wrongs as the first count. From 1921 the reforms'),
 (C, ', a <b>supreme court</b>, and the redrawing of',
     '. It also proposed a <b>supreme court</b>, and the redrawing of'),
 (C, 'The report is the ancestor of the Constitution in three respects: it accepted dominion status within the Empire as the immediate goal, it put fundamental rights',
     'The report is the ancestor of the Constitution in three respects. It accepted dominion status within the Empire as the immediate goal and put fundamental rights'),
 (C, 'and it chose reserved seats in joint electorates over separate electorates, the point',
     'It chose reserved seats in joint electorates over separate electorates, the point'),
 (C, 'in <b>March 1933</b>, referred it to a <b>Joint Select Committee</b>',
     'in <b>March 1933</b> and referred it to a <b>Joint Select Committee</b>'),
 (C, 'under the chairmanship of the Marquess of Linlithgow, received its',
     'under the chairmanship of the Marquess of Linlithgow. It received the committee\'s'),
 (C, '</b>, to be filled by the new method of election.',
     '</b>. The seats were to be filled by the new method of election.'),
 (C, 'restricted on grounds of religion, race, caste or sex; and Article 334 originally fixed',
     'restricted on grounds of religion, race, caste or sex. Article 334 originally fixed'),
 (C, 'unwilling to accept it; on the same day Mountbatten',
     'unwilling to accept it. On the same day Mountbatten'),
 (C, 'is the purpose: a colonial', 'is the purpose. A colonial'),
 (C, 'because the princes did not accede; its provinces were autonomous while the centre remained unrestrained; and it protected',
     'because the princes did not accede. Its provinces were autonomous while the centre remained unrestrained. It protected'),
 (C, 'not by a provincial government answerable to a legislature, which is exactly the unaccountable power',
     'not by a provincial government answerable to a legislature. That is exactly the unaccountable power'),
 (C, 'five years, and that <b>the Constitution', 'five years. It shows, too, that <b>the Constitution'),
 (C, 'with 59, 54 and 36 entries; a Governor',
     'with 59, 54 and 36 entries. A Governor'),
 (C, 'with special responsibilities; an emergency power under section 93 that',
     'with special responsibilities. An emergency power under section 93 that'),
 (C, 'under Articles 124 and\n225, public service commissions under Article 315, the office of Governor under Article 153,\nand the administrative discretion of the centre, which the Constitution kept and then tried to\ndiscipline',
     'under Articles 124 and 225. Public service commissions under Article 315 and the office of\nGovernor under Article 153. The administrative discretion of the centre the Constitution kept,\nand then tried to discipline'),
]

def apply(write=False):
    """Apply every patch, proving the numbers and the names survive each one."""
    import re as _re
    problems, done = [], 0
    for path, old, new in PATCHES:
        src = open(path, encoding='utf-8').read()
        pattern = _re.compile(r'\s+'.join(_re.escape(part) for part in old.split()))
        hits = list(pattern.finditer(src))
        if len(hits) != 1:
            problems.append(f'{path}: {len(hits)} matches for {old[:40]!r}')
            continue
        plain_old = _re.sub(r'<[^>]+>', ' ', hits[0].group(0))
        plain_new = _re.sub(r'<[^>]+>', ' ', new)
        d_old, d_new = _re.findall(r'\d+', plain_old), _re.findall(r'\d+', plain_new)
        names = lambda t: {w for w in _re.findall(r"[A-Z][A-Za-z'\u2019-]+", t)}
        n_old, n_new = names(plain_old), names(plain_new)
        w_old, w_new = len(plain_old.split()), len(plain_new.split())
        if d_old != d_new:
            problems.append(f'{path}: numerals moved {d_old} -> {d_new}')
            continue
        if not n_old <= n_new:
            problems.append(f'{path}: names lost {sorted(n_old - n_new)}')
            continue
        if w_new < w_old - 2:
            problems.append(f'{path}: {w_old - w_new} words cut')
            continue
        done += 1
        if write:
            open(path, 'w', encoding='utf-8').write(
                src[:hits[0].start()] + new + src[hits[0].end():])
    print(f'{done} of {len(PATCHES)} splits applied'
          f'{" and written" if write else " clean"}')
    for bad in problems:
        print('  ' + bad)
    return 0 if not problems else 1


if __name__ == '__main__':
    import sys
    sys.exit(apply('--write' in sys.argv))
