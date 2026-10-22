#!/usr/bin/env python3
"""Generate one standalone, copy-paste research prompt per chapter.

The prompt protocol lives in polity/prompts/_TEMPLATE.md with @@TOKENS@@.
The chapter-specific content lives in tools/chapter_data_{a,b,c}.py.
This script substitutes one into the other, so each output file is a single
self-contained instruction document — no references to this repository, no
cross-references to other files, nothing the reader has to look up.

    python3 tools/make_prompts.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import chapter_data_a  # noqa: E402
import chapter_data_b  # noqa: F401,E402
import chapter_data_c  # noqa: F401,E402

OUT = os.path.join(HERE, '..', 'polity', 'prompts')
TEMPLATE = os.path.join(OUT, '_kit', '_TEMPLATE.md')

# short search anchor per chapter, used for the ready-made queries in the prompt
ANCHOR = {
    '01': 'Government of India Act 1935',
    '02': 'Constituent Assembly of India',
    '03': 'Constituent Assembly criticism elite',
    '04': 'UPSC GS Paper 2 answer writing',
    '05': 'Preamble of the Constitution of India',
    '06': 'Citizenship Amendment Act 2019',
    '07': 'Article 370 Jammu and Kashmir',
    '08a': 'Article 32 Supreme Court writ jurisdiction',
    '08b': 'Article 14 equality reservation sub-classification',
    '08c': 'freedom of religion Article 25',
    '09': 'Directive Principles of State Policy',
    '10': 'basic structure doctrine Kesavananda Bharati',
    '11': 'parliamentary system of government India',
    '12': 'President of India powers Article 74',
    '13': 'Parliament of India legislative process',
    '14': 'Governor of state Article 163 discretion',
    '15': 'State Legislature Vidhan Sabha',
    '16': 'Supreme Court of India jurisdiction Article 131',
    '17': 'High Court Article 226 writ jurisdiction',
    '18': 'Emergency provisions Article 356 India',
    '19': 'Centre State relations Finance Commission',
    '20': 'Inter State River Water Disputes Act tribunal',
    '21': 'Panchayati Raj 73rd Amendment',
    '22': 'Sixth Schedule autonomous district council',
    '23': 'Election Commission of India Article 324',
    '24': 'NITI Aayog NHRC statutory bodies',
    '25': 'tribunals India Madras Bar Association',
    '26': 'Election Commission electoral bonds 2024',
    '27': 'civil services India governance reform RTI',
}


def bullets(items, indent=''):
    return '\n'.join(f'{indent}- {x}' for x in items)


def genesis_table(rows):
    out = ['| Year | The problem | The instrument | What it changed, and what it broke |',
           '|---|---|---|---|']
    for y, p, i, e in rows:
        out.append(f'| {y} | {p} | **{i}** | {e} |')
    return '\n'.join(out)


def queries(c):
    """Eight ready-to-paste searches, specific to this chapter."""
    a = ANCHOR[c['key']]
    qs = [f'{a} latest Supreme Court judgment 2025 2026',
          f'{a} amendment act 2024 2025',
          f'site:indiacode.nic.in {a}',
          f'site:prsindia.org {a}',
          f'{a} Madhya Pradesh 2025 2026',
          f'{a} UPSC prelims mains question paper 2023 2024 2025']
    for name, year in c['judgments'][-2:]:
        qs.append(f'{name} {year} Supreme Court judgment held ratio')
    return '\n'.join(qs[:8])


def build(c):
    tpl = open(TEMPLATE, encoding='utf-8').read()
    subs = {
        '@@KEY@@': c['key'],
        '@@TITLE@@': c['title'],
        '@@SCOPE@@': c['scope'],
        '@@QUESTION@@': c['question'],
        '@@GENESIS_TABLE@@': genesis_table(c['genesis']),
        '@@TOPICS@@': bullets(c['topics']),
        '@@PROVISIONS@@': bullets(c['articles']),
        '@@JUDGMENTS@@': '\n'.join(f'- ***{n}*** ({y})' for n, y in c['judgments']),
        '@@FACTS@@': bullets(c['facts']),
        '@@CA@@': bullets(c['ca']),
        '@@MP@@': bullets(c['mp']),
        '@@QUERIES@@': queries(c),
    }
    for k, v in subs.items():
        tpl = tpl.replace(k, v)
    left = [t for t in subs if t in tpl]
    if left:
        raise SystemExit(f'placeholder not substituted: {left}')
    return tpl


def main():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for c in chapter_data_a.C:
        body = build(c)
        path = os.path.join(OUT, f"{c['key']}-{c['slug']}.md")
        open(path, 'w', encoding='utf-8').write(body)
        total += 1
        print(f"wrote {os.path.basename(path):48s} {len(body.split()):>5} words")
    print(f'\n{total} prompts')


if __name__ == '__main__':
    main()
