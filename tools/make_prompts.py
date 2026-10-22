#!/usr/bin/env python3
"""Generate one self-contained research brief per chapter.

The protocol (how to answer) lives in polity/prompts/_TEMPLATE.md.
The briefs (what to research) live in tools/chapter_data_{a,b,c}.py.
This script stitches them into one standalone file per chapter that assumes
the reader has never seen this repository.

    python3 tools/make_prompts.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import chapter_data_a  # noqa: E402
import chapter_data_b  # noqa: F401,E402  (registers 11-20)
import chapter_data_c  # noqa: F401,E402  (registers 21-27)

OUT = os.path.join(HERE, '..', 'polity', 'prompts')
TEMPLATE = os.path.join(OUT, '_TEMPLATE.md')


def brief(c):
    L = ['## PART A — WHAT TO RESEARCH FOR THIS CHAPTER', '']

    L += ['### A1 · The genesis chain (start here)', '',
          'These are the instruments in this chapter and the problems that produced them. '
          'They are **seeds, not a complete list** — add every instrument you find, and correct '
          'any row you believe is wrong. Your expanded version becomes output section 2.', '',
          '| Year | The problem | The instrument | What it changed, and what it broke |',
          '|---|---|---|---|']
    for y, p, i, e in c['genesis']:
        L.append(f'| {y} | {p} | **{i}** | {e} |')
    L.append('')

    L += ['### A2 · Topics and subtopics to cover', '',
          'Cover these at minimum. You may add subtopics; do not drop one without saying why in GAPS.', '']
    L += [f'- {t}' for t in c['topics']]
    L.append('')

    L += ['### A3 · Provisions to quote', '',
          'Quote the operative words exactly, and name the amendment that last changed each.', '']
    L += [f'- {a}' for a in c['articles']]
    L.append('')

    L += ['### A4 · Judgments to dossier', '',
          "For each, use the nine-part structure in Part B §B3 (facts, the arguments on **both** sides, "
          "issues, holding, ratio, dissent, later treatment). Add any case you think is missing — "
          "particularly any case decided in 2024-26.", '']
    L += [f'- ***{n}*** ({y})' for n, y in c['judgments']]
    L.append('')

    L += ['### A5 · Facts to verify or correct', '']
    L += [f'- {f}' for f in c['facts']]
    L.append('')

    L += ['### A6 · Current affairs to search', '',
          'Two windows: **2020–2024 (settled)** and **2024 to today (live)**. These are starting '
          'points; search forward from each, and place every item in the correct window yourself.', '']
    L += [f'- {x}' for x in c['ca']]
    L.append('')

    L += ['### A7 · Madhya Pradesh', '']
    L += [f'- {x}' for x in c['mp']]
    L += ['', 'Then fill the fixed eight-slot MP panel described in Part B §B5, output section 7.', '']

    L += ['### A8 · The question this chapter must be able to answer', '',
          f'> {c["question"]}', '',
          'Every section of your answer should serve that question. If a fact does not, leave it out.', '',
          '---', '']
    return '\n'.join(L)


def main():
    tpl = open(TEMPLATE, encoding='utf-8').read()
    tpl = re.sub(r'\A# .*?\n', '', tpl, count=1)          # drop the template H1
    tpl = re.sub(r'^## ', '### ', tpl, flags=re.M)         # demote
    tpl = re.sub(r'^### (\d)\. ', r'### B\1. ', tpl, flags=re.M)
    tpl = re.sub(r'^### (\d+)\. ', r'### B\1. ', tpl, flags=re.M)
    tpl = tpl.replace('§3 below', '§B3 below').replace('§5, section 7', '§B5, section 7')

    os.makedirs(OUT, exist_ok=True)
    for c in chapter_data_a.C:
        head = [
            f'# RESEARCH BRIEF — {c["key"]} · {c["title"]}', '',
            '**Hand this whole file to a researcher or to an AI with web access.** '
            'It is self-contained: it never refers to a document you cannot see.', '',
            '**Send back:** one Markdown file following the eleven output sections in Part B §B5, '
            f'saved as `polity/prompts/responses/{c["key"]}-{c["slug"]}.md`.', '',
            '**Expected effort:** 15–30 sources, 4,000–7,000 words, 2–4 SVG figures.', '',
            '---', '']
        body = '\n'.join(head) + brief(c) + '\n\n# PART B — HOW TO ANSWER\n\n' + tpl
        path = os.path.join(OUT, f'{c["key"]}-{c["slug"]}.md')
        open(path, 'w', encoding='utf-8').write(body)
        print(f'wrote {os.path.basename(path)}  ({len(body.split())} words)')
    print(f'\n{len(chapter_data_a.C)} briefs in {OUT}')


if __name__ == '__main__':
    main()
