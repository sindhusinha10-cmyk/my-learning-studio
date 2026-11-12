# -*- coding: utf-8 -*-
import io
import re

FILES = {
    'F:/Code by Akshat/mppsc/language/english/book/src/09-vocabulary-comprehension.html': [
        ('Administrative Term</th><th>Legal Synonym</th><th>Antonym</th>',
         [
             '<td>Abrogate</td><td>Repeal, Revoke</td><td>Enact, Institute</td>',
             '<td>Ad hoc</td><td>For this specific purpose</td><td>Permanent, standing</td>',
             '<td>Quorum</td><td>Minimum attendance</td><td>Deficiency</td>',
             '<td>Sine qua non</td><td>Essential condition</td><td>Dispensable</td>',
             '<td>Sub judice</td><td>Under judicial consideration</td><td>Not pending in court</td>',
             '<td>Ultra Vires</td><td>Beyond legal powers</td><td>Intra Vires</td>',
             '<td>De jure</td><td>By law</td><td>By force</td>',
             '<td>De facto</td><td>In practice</td><td>Officially</td>',
         ]),
        ('Description</th><th>One-Word Term</th><th>Governance Context</th>',
         [
             '<td>Holding office by virtue of another status</td><td>Ex-officio</td><td>Divisional Commissioner</td>',
             '<td>An officer appointed to investigate administrative grievances</td><td>Ombudsman</td><td>Lokayukta</td>',
             '<td>A temporary prohibition of an activity</td><td>Moratorium</td><td>Loan recovery suspension</td>',
             '<td>A representative vested with full powers</td><td>Plenipotentiary</td><td>Diplomat</td>',
             '<td>A formal record of official proceedings</td><td>Minutes</td><td>Log</td>',
             '<td>Right to hold property until debt is discharged</td><td>Lien</td><td>Service post retention</td>',
             '<td>A legal order compelling action</td><td>Warrant</td><td>Summons</td>',
         ]),
        ('Idiom</th><th>Intended Administrative Meaning</th><th>Official Usage Model</th>',
         [
             '<td>Red tapism</td><td>Excessive formal bureaucracy</td><td>Delay caused by red tapism</td>',
             '<td>To call off</td><td>To cancel or postpone</td><td>Withdrawn order</td>',
             '<td>Sine die</td><td>Without appointing a date</td><td>Adjourned sine die</td>',
             '<td>To see to</td><td>To attend to or manage</td><td>Handled by the office</td>',
             '<td>Moot point</td><td>Subject to debate</td><td>A moot point in policy</td>',
             '<td>To fall through</td><td>To fail to happen</td><td>Deal fell through</td>',
             '<td>To put off</td><td>To postpone or delay</td><td>Deferred order</td>',
             '<td>To turn down</td><td>To reject</td><td>Declined application</td>',
         ]),
    ],
    'F:/Code by Akshat/mppsc/language/english/book/src/10-composition-translation.html': [
        ('Word Pair</th><th>Distinct Meaning</th><th>Administrative Distinction</th>',
         [
             '<td>Council vs Counsel</td><td>Assembly vs Legal Advice</td><td>Bar Council vs Standing Counsel</td>',
             '<td>Apprise vs Appraise</td><td>To inform vs To evaluate</td><td>Apprised of the order; appraised value</td>',
             '<td>Ordinance vs Ordnance</td><td>Executive Law vs Military Munition</td><td>Governor Ordinance under Art 213</td>',
             '<td>Formally vs Formerly</td><td>In a formal manner vs In an earlier time</td><td>Formally notified; formerly held office</td>',
             '<td>Judicial vs Judicious</td><td>Of the Court vs Wise Decision</td><td>Judicial review vs Judicious spending</td>',
             '<td>Stationary vs Stationery</td><td>Not moving vs Writing materials</td><td>Stationary bike; stationery order</td>',
             '<td>Affect vs Effect</td><td>To influence vs To bring about</td><td>Affected the record; effect order</td>',
             '<td>Principal vs Principle</td><td>Main person or thing vs Rule</td><td>Principal approved it; principle of fairness</td>',
         ]),
        ('Stage</th><th>Core Operation</th><th>Candidate Output</th>',
         [
             '<td>First Reading</td><td>Extract main thesis</td><td>Single central theme statement</td>',
             '<td>Select the central thesis</td><td>Isolate the controlling sentence</td><td>One stated thesis</td>',
             '<td>Second Reading</td><td>Identify core supporting points</td><td>Numbered essential notes</td>',
             '<td>Merge repeated support</td><td>Combine overlapping examples</td><td>One consolidated note</td>',
             '<td>Drafting</td><td>Synthesize in one-third length</td><td>Tight cohesive summary paragraph</td>',
             '<td>Drop unrelated illustrations</td><td>Remove examples not needed for meaning</td><td>A lean draft</td>',
             '<td>Rewrite in indirect form</td><td>Convert direct speech to reported speech</td><td>Reported prose only</td>',
         ]),
        ('Hindi Gazette Term</th><th>English Administrative Equivalent</th><th>Statutory Phrasing</th>',
         [
             '<td>इसके द्वारा</td><td>By this order</td><td>The order shall be issued its way</td>',
             '<td>अधिकृत</td><td>Authorized</td><td>Authorized officer shall sign</td>',
             '<td>रद्द</td><td>Cancelled</td><td>Order revoked with effect from</td>',
             '<td>अधिसूचना</td><td>Notification</td><td>Notification published in the gazette</td>',
             '<td>सूचना</td><td>Notice</td><td>Notice given to the affected party</td>',
         ]),
    ],
}

def expand_tbody(html, header, new_rows):
    marker = '<div data-part="application">'
    idx = 0
    while True:
        start = html.find(marker, idx)
        if start == -1:
            break
        h_start = html.find(header, start)
        if h_start == -1:
            idx = start + 1
            continue
        t_start = html.find('<tbody>', h_start)
        t_close = html.find('</tbody>', t_start)
        if t_start == -1 or t_close == -1:
            idx = start + 1
            continue
        tbody_html = html[t_start:t_close + len('</tbody>')]
        rows = [r.strip() for r in re.findall(r'<tr>(.*?)</tr>', tbody_html, re.S)]
        body = ''.join('<tr>%s</tr>' % r for r in rows + new_rows)
        new_tbody = '<tbody>\n' + body + '\n</tbody>'
        html = html[:t_start] + new_tbody + html[t_start + len(tbody_html):]
        idx = start + len(marker)
    return html

for path, specs in FILES.items():
    with io.open(path, encoding='utf-8') as f:
        html = f.read()
    for header, new_rows in specs:
        html = expand_tbody(html, header, new_rows)
    with io.open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('expanded', path)
