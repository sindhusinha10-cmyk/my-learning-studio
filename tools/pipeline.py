#!/usr/bin/env python3
"""The chapter production line, stage by stage — the StudyForge flow, applied.

    S0 input      the PDFs in polity/resource/
    S1 extract    tools/corpus.py        -> polity/corpus/NN-laxmikanth.txt
    S2 analyse    this script            -> polity/work/NN/01-analysis.md
    S3 split      this script            -> polity/work/NN/02-parts.md
    S4 blueprint  this script            -> polity/work/NN/03-blueprint.md
    S5 approve    you, by running        -> polity/work/NN/approvals.json
    S6 generate   the writer, one part at a time, only for approved parts
    S7 validate   this script            -> polity/work/NN/04-validation.md
    S8 export     tools/build_polity.py

Nothing downstream of S5 can start until S5 is complete; `gate` enforces it.
That is the whole point: the blueprint is cheap to change and the prose is not.

    python3 tools/pipeline.py analyze 08b
    python3 tools/pipeline.py split 08b
    python3 tools/pipeline.py blueprint 08b
    python3 tools/pipeline.py approve 08b --part 1 2 3        # or --all
    python3 tools/pipeline.py status 08b
    python3 tools/pipeline.py validate 08b
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'polity')
WORK = os.path.join(ROOT, 'work')
CORP = os.path.join(ROOT, 'corpus')
sys.path.insert(0, HERE)
import chapter_data_a  # noqa: E402

CHAPTERS = {c['key']: c for c in chapter_data_a.C}

# how many parts a chapter of a given length is split into
PART_SIZE = 550          # target prose words per part


def wdir(key):
    d = os.path.join(WORK, key)
    os.makedirs(d, exist_ok=True)
    return d


def corpus(key):
    src = '08' if key.startswith('08') else key
    p = os.path.join(CORP, f'{src}-laxmikanth.txt')
    if not os.path.exists(p):
        raise SystemExit(f'no corpus for {key}: run python3 tools/corpus.py {src} first')
    return open(p, encoding='utf-8').read()


# ------------------------------------------------------------------ S2
ART = re.compile(r'\bArt(?:icle)?\.?\s*(\d{1,3}[A-Z]?)')
CASE = re.compile(r"\b([A-Z][A-Za-z.']*(?:\s+(?:[A-Z][A-Za-z.']*|of|and)){0,3})\s+case\b")
YEAR = re.compile(r'\b(19[5-9]\d|20[0-2]\d)\b')
NUM = re.compile(r'(\d[\d,.]*)\s*(per cent|percent|years?|months?|days?|members?|seats?)')


def analyse(key):
    c = CHAPTERS[key]
    text = corpus(key)
    words = len(text.split())
    arts = sorted({a for a in ART.findall(text)}, key=lambda x: (int(re.sub(r'\D', '', x)), x))
    cases = sorted({m.group(1) for m in CASE.finditer(text)})[:60]
    years = sorted(set(YEAR.findall(text)))
    nums = NUM.findall(text)

    parts = max(4, round(words / 1200))
    lines = [f'# {key} {c["title"]} — Stage 2, analysis', '',
             '| | |', '|---|---|',
             f'| Source words | {words:,} |',
             f'| Topic budget | {len(c["topics"])} topics from the plan |',
             f'| Articles named in the source | {len(arts)} |',
             f'| Cases named in the source | {len(cases)} |',
             f'| Years | {len(years)} |',
             f'| Quantified statements | {len(nums)} |',
             f'| Suggested parts | {parts} |', '',
             '## Articles detected', '', ', '.join(f'Art {a}' for a in arts) or '_none_', '',
             '## Cases detected', '']
    lines += [f'- {x}' for x in cases] or ['_none_']
    lines += ['', '## Dates detected', '', ', '.join(years) or '_none_', '',
              '## Quantified statements (sample of 40)', '']
    seen = set()
    for n, unit in nums[:200]:
        k = (n, unit)
        if k in seen:
            continue
        seen.add(k)
        lines.append(f'- {n} {unit}')
        if len(seen) >= 40:
            break
    open(os.path.join(wdir(key), '01-analysis.md'), 'w', encoding='utf-8').write('\n'.join(lines))
    return words, parts


# ------------------------------------------------------------------ S3
def split(key):
    c = CHAPTERS[key]
    topics = list(c['topics'])
    n_parts = max(4, min(8, round(len(topics) / 1.7)))
    per = max(1, len(topics) // n_parts)
    chunks = []
    for i in range(n_parts):
        lo = i * per
        hi = len(topics) if i == n_parts - 1 else (i + 1) * per
        chunks.append(topics[lo:hi])
    open(os.path.join(wdir(key), '02-parts.json'), 'w', encoding='utf-8').write(
        json.dumps(chunks, indent=1))
    lines = [f'# {key} {c["title"]} — Stage 3, the split', '',
             f'{len(chunks)} parts, each ~{PART_SIZE} words of prose, each ending at a '
             'natural boundary rather than mid-mechanism.', '',
             '| Part | Scope | Words | Figures |', '|---|---|---:|---|']
    for i, ch in enumerate(chunks, 1):
        lines.append(f'| {i} | ' + '; '.join(ch).replace('|', '/') + f' | {PART_SIZE} | 1–2 |')
    open(os.path.join(wdir(key), '03-parts.md'), 'w', encoding='utf-8').write('\n'.join(lines))
    return chunks


# ------------------------------------------------------------------ S4
FIG_FOR = [
    ('14', 'ladder', 'the two-gate Article 14 test, drawn as a decision path'),
    ('15', 'stack', "Article 15's enabling clauses widening downward"),
    ('16', 'matrix', 'reservation: ceiling against sub-classification'),
    ('19', 'actors', 'the eight freedoms and the six restriction clauses'),
    ('21', 'ladder', 'Article 21 climbing from Gopalan to Puttaswamy'),
    ('22', 'flow', 'ordinary arrest against preventive detention'),
]


FIG_RULES = [
    ('company rule', 'actors', 'the Company machine in London and India, before 1773'),
    ('regulating act', 'actors', 'the structure the Regulating Act walked into'),
    ('charter act', 'timeline', 'six Charter Acts, each handing over one more function'),
    ('pitt', 'delta', 'the Company before 1784 and after: a board of control'),
    ('1858', 'delta', 'the same government, a different owner'),
    ('dyarchy', 'flow', 'how dyarchy worked in a province, and where it leaked'),
    ('provincial autonomy', 'delta', '1919 dyarchy against 1935 autonomy'),
    ('1935', 'timeline', '1773 to 1935 as one transfer of power'),
    ('montagu', 'actors', 'the two levels of government the report proposed'),
    ('simon', 'matrix', 'the three defects the Simon Commission named'),
    ('independence act', 'flow', '1947: dominion status, partition, and the lapse of paramountcy'),
    ('article 14', 'ladder', 'the two-gate Article 14 test, as a decision path'),
    ('classification', 'ladder', 'intelligible differentia → rational nexus, case by case'),
    ('article 15', 'stack', "Article 15's enabling clauses widening downward"),
    ('15(4)', 'stack', 'the clause that reversed Champakam'),
    ('article 16', 'matrix', 'reservation: the ceiling against sub-classification'),
    ('creamy layer', 'matrix', 'who is inside the class and who is creamed off'),
    ('article 17', 'actors', 'a right that binds private persons, not just the State'),
    ('article 19', 'actors', 'eight freedoms and the six restriction clauses'),
    ('article 21', 'ladder', 'Gopalan to Puttaswamy, one rung per case'),
    ('preventive detention', 'flow', 'ordinary arrest against preventive detention'),
    ('article 22', 'flow', 'the advisory board and the ten-day clock'),
    ('article 20', 'tree', 'ex post facto, double jeopardy, self-incrimination'),
]


DEFAULT_FIG = {
    '01': [('timeline', 'the Acts of 1773-1947 as one transfer of power'),
           ('actors', 'who held power before and after each transfer')],
    '02': [('timeline', 'the Assembly from the Cabinet Mission to 26 January 1950'),
           ('tree', 'the committees and what each one settled')],
}


def pages_for(text, topic, limit=8):
    """Printed pages of the corpus that discuss a topic."""
    keys = [w for w in re.findall(r"[A-Za-z][A-Za-z'()-]{3,}", topic.lower())
            if w not in {'with', 'from', 'that', 'this', 'their', 'which', 'article'}]
    hits = []
    for m in re.finditer(r'\[\[page (\d+)\]\]', text):
        start = m.end()
        nxt = text.find('[[page', start)
        body = text[start:nxt if nxt > 0 else len(text)].lower()
        score = sum(body.count(k) for k in keys)
        if score >= 3:
            hits.append((score, m.group(1)))
    hits.sort(reverse=True)
    return [p for _s, p in hits[:limit]]


def facts_on_pages(text, pages, limit=7):
    """The fact-shaped sentences on the pages assigned to a part."""
    want = set(pages)
    out = []
    for m in re.finditer(r'\[\[page (\d+)\]\](.*?)(?=\[\[page |\Z)', text, re.S):
        if m.group(1) not in want:
            continue
        body = re.sub(r'\s+', ' ', m.group(2)).strip()
        body = re.sub(r'INDIAN POL[IY]+ BY M LAXMIKANTH 8TH EDITION', '', body)
        body = re.sub(r'^\s*\d{1,3}\s+', '', body)
        for sent in re.split(r'(?<=[.;])\s+(?=[A-Z(])', body):
            sent = sent.strip()
            if not (40 < len(sent) < 230):
                continue
            if not re.search(r'\b(1[6-9]\d\d|20[0-4]\d)\b', sent):
                continue
            if re.search(r'\b(as follows|are explained|viz)\W*$|\s\d+\.$|\ufffd', sent):
                continue
            if len(sent.split()) < 7:
                continue
            if sent not in out:
                out.append(sent)
    return out[:limit]


def assign(genesis, chunks):
    """Give each genesis row to the part whose topics it actually concerns."""
    buckets = [[] for _ in chunks]
    for row in genesis:
        blob = (row[1] + ' ' + row[2]).lower()
        best, best_score = 0, -1
        for i, ch in enumerate(chunks):
            score = sum(len(set(re.findall(r'[a-z]{4,}', t.lower())) &
                            set(re.findall(r'[a-z]{4,}', blob))) for t in ch)
            if score > best_score:
                best, best_score = i, score
        buckets[best].append(row)
    return buckets


def blueprint(key):
    c = CHAPTERS[key]
    chunks = json.load(open(os.path.join(wdir(key), '02-parts.json')))
    out = [f'# {key} {c["title"]} — Stage 4, blueprint', '',
           f'**Governing question:** {c["question"]}', '',
           f'**Scope:** {c["scope"]}', '',
           'Every part below is a plan, not prose. Generate only an approved part, and',
           'generate it against this plan — if the plan is wrong, change the plan.', '']
    text = corpus(key)
    gen = assign(c['genesis'], chunks)
    for i, ch in enumerate(chunks, 1):
        out += [f'## Part {i} — {ch[0][:60]}', '',
                '**Covers:** ' + '; '.join(ch), '',
                '**Blocks** — Hook · Genesis · Verbatim and Decode · Mechanism · Ladder · '
                'Argument · Exam · Figures · Lexicon', '',
                '**Genesis rows for this part:**']
        for y, pb, instr, _e in gen[i - 1]:
            out.append(f'- {y} · {pb} → **{instr}**')
        if not gen[i - 1]:
            out.append('- _none — this part carries mechanism, not new instruments_')
        figs = []
        for t in ch:
            for kw, layout, why in FIG_RULES:
                if kw in t.lower() and layout not in [f[0] for f in figs]:
                    figs.append((layout, why))
        if not figs:
            figs = DEFAULT_FIG.get(key, [('timeline', 'the instruments on one axis, in order')])
        out += ['', '**Figures** (use the layout named; content comes from the source):']
        for layout, why in figs[:2]:
            out.append(f'- `{layout}` — {why}')
        pgs = sorted(set(sum((pages_for(text, t) for t in ch), [])), key=int)[:8]
        if not pgs:                       # topic wording does not occur verbatim; widen
            pgs = sorted({m.group(1) for m in
                          re.finditer(r'\[\[page (\d+)\]\]', text)}, key=int)[:10]
        facts = facts_on_pages(text, pgs) if pgs else []
        if facts:
            out += ['', '**Facts this part must state** (lifted from the pages above; the writer '
                    'keeps the number and the year, and cites the page):']
            for f in facts:
                out.append(f'- {f}')
        out += ['', '**Read first — source pages for this part:** '
                + (', '.join('p. ' + p for p in pgs) if pgs else 'none matched; widen the search'),
                '', '**Gate before this part is written:** approved at S5, and every claim '
                'traceable to one of the pages above.', '']
    out += ['## What the writer must not do', '',
            '- write a part whose blueprint is not approved',
            '- assert a fact that is not in `corpus/` or an official source',
            '- draw a figure that is not one of the nine layouts',
            '- paraphrase a provision and present it as a quotation', '']
    open(os.path.join(wdir(key), '04-blueprint.md'), 'w', encoding='utf-8').write('\n'.join(out))
    return len(chunks)


# ------------------------------------------------------------------ S5
def approve(key, parts):
    d = wdir(key)
    p = os.path.join(d, 'approvals.json')
    cur = json.load(open(p)) if os.path.exists(p) else {}
    n = len(json.load(open(os.path.join(d, '02-parts.json'))))
    if parts == 'all':
        parts = list(range(1, n + 1))
    for i in parts:
        cur[str(i)] = True
    json.dump(cur, open(p, 'w'), indent=1)
    return cur, n


def status(key):
    d = wdir(key)
    have = [f for f in ('01-analysis.md', '03-parts.md', '04-blueprint.md')
            if os.path.exists(os.path.join(d, f))]
    n = 0
    try:
        n = len(json.load(open(os.path.join(d, '02-parts.json'))))
    except Exception:
        pass
    ap = {}
    p = os.path.join(d, 'approvals.json')
    if os.path.exists(p):
        ap = json.load(open(p))
    print(f'{key}: ' + (', '.join(have) if have else 'no artifacts yet'))
    print(f'  parts {len([k for k in ap if ap[k]])}/{n} approved')
    return len([k for k in ap if ap[k]]), n


def gate(key):
    ap, n = status(key)
    if n == 0:
        raise SystemExit('run split first')
    if ap < n:
        raise SystemExit(f'GATE: {n - ap} part(s) still unapproved — generation may not start')
    print('GATE OPEN: every part approved, generation may start')


# ------------------------------------------------------------------ S7
def find_response(key):
    """The answer file the user dropped: responses/KEY*.md, newest first."""
    d = os.path.join(ROOT, 'prompts', 'responses')
    if not os.path.isdir(d):
        return None
    hits = [os.path.join(d, f) for f in os.listdir(d)
            if f.startswith(key) and f.lower().endswith(('.md', '.txt'))
            and f.lower() != 'readme.md']
    hits.sort(key=os.path.getmtime, reverse=True)
    return hits[0] if hits else None


def research(key, path=None):
    """Ingest the answer for this chapter, then report what came back."""
    d = os.path.join(ROOT, 'prompts', 'responses')
    path = path or find_response(key)
    if not path:
        present = sorted(f for f in os.listdir(d) if f.lower() != 'readme.md') if os.path.isdir(d) else []
        raise SystemExit(
            f'no answer file for {key} in polity/prompts/responses/\n'
            f'  expected something starting with "{key}-"\n'
            f'  present: {present or "nothing but README.md"}')
    print(f'ingesting {os.path.relpath(path, os.path.dirname(ROOT))}')
    rc = os.system(f'"{sys.executable}" "{os.path.join(HERE, "ingest_research.py")}" '
                   f'"{path}" --chapter {key}')
    return rc


def check(key):
    """Is the blueprint complete enough to generate from?"""
    d = wdir(key)
    bp = os.path.join(d, '04-blueprint.md')
    if not os.path.exists(bp):
        raise SystemExit(f'{key}: no blueprint yet — run blueprint {key}')
    text = open(bp, encoding='utf-8').read()
    parts = re.split(r'\n## Part ', text)[1:]
    problems = []
    for i, part in enumerate(parts, 1):
        if '**Covers:**' not in part:
            problems.append(f'part {i}: no scope')
        figs = re.findall(r'- `(\w+)` —', part)
        if not figs:
            problems.append(f'part {i}: no figure planned')
        if 'source pages for this part:** none' in part:
            problems.append(f'part {i}: no source pages found')
        if '**Genesis rows for this part:**' not in part:
            problems.append(f'part {i}: genesis rows not assigned')
    print(f'{key}: {len(parts)} part(s)')
    for i, part in enumerate(parts, 1):
        figs = re.findall(r'- `(\w+)` —', part)
        pages = re.search(r'source pages for this part:\*\* (p\. .+?)\n', part)
        gen = len(re.findall(r'^- \d', part, re.M))
        title = part.split('\n')[0][:46]
        pg = pages.group(1) if pages else '-'
        print(f'  {i}. {title:48s} figs={",".join(figs) or "-":20s} gen={gen:<2} {pg[:44]}')
    if problems:
        print('\nISSUES')
        for p in problems:
            print('  - ' + p)
    else:
        print('\nblueprint complete — ready for S5 approval')
    return problems


def validate(key):
    rows = []
    html = None
    for f in os.listdir(ROOT):
        if f.startswith(key) and f.endswith('.html'):
            html = open(os.path.join(ROOT, f), encoding='utf-8').read()
            break
    if html is None:
        print(f'{key}: not built yet')
        return
    words = len(re.sub(r'<[^>]+>', ' ', html).split())
    figs = html.count('<figure')
    rows.append(('words', words))
    rows.append(('figures', figs))
    for name, v in rows:
        print(f'  {name}: {v}')


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__)
    cmd, key = argv[0], argv[1]
    if cmd == 'analyze':
        w, parts = analyse(key)
        print(f'{key}: {w:,} source words, ~{parts} parts')
    elif cmd == 'split':
        ch = split(key)
        print(f'{key}: {len(ch)} parts — see work/{key}/03-parts.md')
    elif cmd == 'blueprint':
        n = blueprint(key)
        print(f'{key}: blueprint for {n} parts — work/{key}/04-blueprint.md')
    elif cmd == 'approve':
        rest = argv[2:]
        parts = 'all' if '--all' in rest else [int(x) for x in rest if x.isdigit()]
        cur, n = approve(key, parts)
        print(f'{key}: {len([k for k in cur if cur[k]])}/{n} approved')
    elif cmd == 'status':
        status(key)
    elif cmd == 'gate':
        gate(key)
    elif cmd == 'research':
        research(key, argv[2] if len(argv) > 2 else None)
    elif cmd == 'check':
        check(key)
    elif cmd == 'validate':
        validate(key)
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
