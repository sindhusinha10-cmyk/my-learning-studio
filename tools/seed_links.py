#!/usr/bin/env python3
"""Write the LINK blocks into the page sources (S-19, T-2).

A link block says that one station of this book carries a fact that changes how
another station is read, names the relation, states the claim in one sentence of
25 to 40 words, and gives the source and the date it was checked. The twelve
fields are the ruling's eight relations and the seven rules of check_links.py.

Nothing here is a summary of a summary: each claim names an instrument, a date
or a number that both pages already print, and the block sits inside the station
on the FROM page that restates it, which is what `restated-in` has to name.

    python3 tools/seed_links.py --check
    python3 tools/seed_links.py
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'polity', 'book', 'src')

AS_OF = '2026-11-01'
CURRENT_BY = '2027-01-15'     # 75 days: inside the 120 day cycle for a current fact
DOCTRINE_BY = '2027-06-30'    # 241 days: inside the 365 day cycle for a doctrine

LINKS = [
    dict(page='26-elections-rpa', sid='s25-24', id='L-0001', ca='CA-0027',
         to='16-supreme-court.html#s15-16', relation='consequence',
         older='section 29C of the Representation of the People Act, 1951, as it stood after the Finance Act of 2017',
         claim='The bond judgment removed the exemption that section 29C had carried since 2017, so every corporate donation to a party is now a donation the law requires to be reported.',
         exam='GS2 polity', status='changed',
         source='Association for Democratic Reforms v. Union of India, 15 February 2024, and the Finance Act, 2017',
         body='The link runs one way: the election law question of section 29C is answered by the judgment, and the judgment is read here for what it does to the reporting of a donation.'),
    dict(page='23-constitutional-bodies', sid='s22-21', id='L-0002', ca='CA-0024',
         to='16-supreme-court.html#s15-11', relation='institution',
         older='the decision of 1993 that made the Election Commission a body of three',
         claim='The Act of 2023 changed who chooses the Election Commissioners, and the split verdict of 23 September 2026 leaves the appointment question open before a larger bench.',
         exam='GS2 polity', status='changed',
         source='The Chief Election Commissioner and Other Election Commissioners Act, 2023, and the order of 23 September 2026',
         body='An appointment rule is the institution, and the case law of the Court is where the rule is tested; the two stations together are the whole of the question.'),
    dict(page='07-union-and-territories', sid='s6-8', id='L-0003', ca='CA-0006',
         to='16-supreme-court.html#s15-17', relation='federal',
         older='the Instrument of Accession of 1947 and Article 370 as it stood before August 2019',
         claim='The reorganisation of 2019 was upheld in December 2023, and the affirmation turned on the holding that Article 370 was a temporary provision rather than a charter of State autonomy.',
         exam='GS2 polity', status='changed',
         source='In re Article 370, Supreme Court of India, 11 December 2023',
         body='The two stations are one argument: the union territory is the instrument, and the judgment is the reasoning that lets the instrument stand.'),
    dict(page='18-emergency', sid='s17-12', id='L-0004', ca='CA-0019',
         to='07-union-and-territories.html#s6-8', relation='consequence',
         older='the proclamation of 20 June 2018 in Jammu and Kashmir',
         claim='The last use of Article 356 before 2025 ended by reorganisation and not by revocation, which is why the emergency chapter and the union territories chapter have to be read together.',
         exam='GS2 polity', status='changed',
         source='The Jammu and Kashmir Reorganisation Act, 2019, and the presidential orders of August 2019',
         body='A proclamation that ends because the State ceases to exist is a different event from one that is revoked, and the difference is carried on the other page.'),
    dict(page='05-preamble', sid='s4-10', id='L-0005', ca='CA-0004',
         to='09-dpsp.html#s8-9', relation='doctrine',
         older='the Forty Second Amendment of 1976, which inserted socialist and secular',
         claim='The words socialist and secular were read in November 2024 as describing a welfare state and equal respect, and that reading is the bridge from the Preamble to the directive principles.',
         exam='GS2 polity', status='held',
         source='The judgment of 25 November 2024 on the Preamble, and the Forty Second Amendment, 1976',
         body='The bridge is the whole point of the pair: the Preamble states the aim and Part IV states the means, and a judgment that defines the words joins them.'),
    dict(page='10-amendment-basic-structure', sid='s9-9', id='L-0006', ca='CA-0011',
         to='05-preamble.html#s4-10', relation='doctrine',
         older='the Kesavananda Bharati holding of 1973 on the basic structure',
         claim='If the Preamble may be amended under Article 368 without touching the basic structure, the reservation of a third of the seats in 2023 is a test of where that line now sits.',
         exam='GS2 polity', status='held',
         source='The One Hundred and Sixth Amendment Act, 2023, and the judgment of 25 November 2024',
         body='An amendment is judged against the structure, and the structure is read through the Preamble; the reservation of 2023 is the newest case that asks both questions at once.'),
    dict(page='08b-equality-and-freedom', sid='s7b-11', id='L-0007', ca='CA-0008',
         to='08a-architecture-of-rights.html#s7a-9', relation='doctrine',
         older='Article 14 as it stood before the sub classification question was taken up',
         claim='Sub classification inside the Scheduled Castes was allowed in August 2024, and it is the equality article rather than the enabling article that the seven judges read.',
         exam='GS2 polity', status='held',
         source='State of Punjab v. Davinder Singh, Supreme Court of India, 1 August 2024',
         body='The two pages divide the work: one states the architecture of the rights, and the other states what the equality article now permits inside a list.'),
    dict(page='25-regulatory-quasi-judicial', sid='s24-6', id='L-0008',
         to='24-non-constitutional-bodies.html#s23-17', relation='comparison',
         older='none',
         claim='A tribunal whose members the executive times and pays sits beside a commission the executive recreates every three years, and the difference between them is the tenure rather than the function.',
         exam='GS2 polity', status='doubtful',
         source='The Finance Act, 2017, and the resolution constituting the twenty third Law Commission, 2024',
         body='Both bodies are made by the executive and neither is in the Constitution, so the comparison is between two ways of being outside the text rather than between two statutes.'),
    dict(page='19-centre-state-relations', sid='s18-14', id='L-0009', ca='CA-0020',
         to='20-inter-state-relations.html#s19-7', relation='federal',
         older='the Thirteenth Finance Commission award for 2010 to 2015',
         claim='The vertical share fell to 41 per cent for 2021 to 2026, and the Council that decides the indirect taxes was being reconstituted in the same period with ten Union Ministers.',
         exam='GS3 economy', status='changed',
         source='The Fifteenth Finance Commission report for 2021 to 2026, and the reconstitution of November 2024',
         body='Two federal instruments moved in the same period, one by an award and one by a notification, and the pair is the fiscal half of the centre and State question.'),
    dict(page='27-administration-governance', sid='s26-27', id='L-0010',
         to='20-inter-state-relations.html#s19-7', relation='federal',
         older='the Cadre Rules of 1954 as they stood before the amendment of 2022',
         claim='Rule 6 as amended in 2022 lets the Centre require a State to relieve an officer, and that single rule is where the administrative service meets the federal question.',
         exam='GS2 polity', status='held',
         source='The Indian Administrative Service (Cadre) Rules, 1954, rule 6 as amended in 2022',
         body='A service that both levels of government administer is the clearest place where administration stops being technical and becomes a question about the Union.'),
    dict(page='09-dpsp', sid='s8-9', id='L-0011', ca='CA-0010',
         to='08b-equality-and-freedom.html#s7b-11', relation='doctrine',
         older='the reading of Article 37 before the equality article was used to test a welfare scheme',
         claim='A directive principle is not enforceable on its own, and the equality article is the door through which a welfare promise is enforced when a State classification is challenged.',
         exam='GS2 polity', status='held',
         source='Article 37 of the Constitution and the judgment of 1 August 2024',
         body='The pair states the enforcement question exactly: Part IV says what the State should do, and Part III says what a court can order when it does not.'),
    dict(page='21-local-government', sid='s20-8', id='L-0012', ca='CA-0021',
         to='22-uts-scheduled-tribal-areas.html#s21-7', relation='institution',
         older='the extension of Part IX to the Fifth Schedule areas in 1996',
         claim='The extension of Part Nine to the Fifth Schedule areas made the panchayat the first institution of those areas, and the report the Governor sends the President is the account of it.',
         exam='GS2 polity', status='held',
         source='The Panchayats (Extension to Scheduled Areas) Act, 1996, and paragraph 3 of the Fifth Schedule',
         body='An institution that exists in the Constitution and another that exists by a law of 1996 meet in the scheduled areas, and neither page alone says how.'),
]


def esc(text):
    return (text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def main(argv):
    check = '--check' in argv
    done = 0
    for L in LINKS:
        path = os.path.join(SRC, L['page'] + '.html')
        text = open(path, encoding='utf-8').read()
        if 'data-id="%s"' % L['id'] in text:
            print('skip %s: already there' % L['id'])
            continue
        m = re.search(r'<h2\b[^>]*\bid="%s"[^>]*>.*?</h2>' % re.escape(L['sid']), text, re.S)
        if not m:
            print('MISSING STATION %s %s' % (L['page'], L['sid']))
            continue
        nxt = text.find('<h2', m.end())
        end = nxt if nxt > 0 else len(text)
        current = ' data-current="%s"' % L['ca'] if L.get('ca') else ''
        block = (
            f'\n\n<article class="link" data-id="{L["id"]}" '
            f'data-from="{L["page"]}.html#{L["sid"]}"\n'
            f' data-to="{L["to"]}" data-relation="{L["relation"]}"\n'
            f' data-older-context="{esc(L["older"])}"\n'
            f' data-claim="{esc(L["claim"])}"\n'
            f' data-exam-use="{L["exam"]}" data-status="{L["status"]}"\n'
            f' data-as-of="{AS_OF}" data-review-by="'
            f'{CURRENT_BY if L.get("ca") else DOCTRINE_BY}"\n'
            f' data-source="{esc(L["source"])}" data-restated-in="{L["sid"]}"'
            f'{current}>\n'
            f'<p>{esc(L["body"])}</p>\n</article>\n')
        new = text[:end].rstrip('\n') + block + '\n' + text[end:]
        if not check:
            open(path, 'w', encoding='utf-8').write(new)
        done += 1
    print('%d link block(s) written%s' % (done, ' (check only)' if check else ''))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
