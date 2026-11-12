#!/usr/bin/env python3
"""The chapter production line, stage by stage : the StudyForge flow, applied.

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
import events as events_mod  # noqa: E402
import events_curated as curated  # noqa: E402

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
YEAR = re.compile(r'\b(1[6-9]\d\d|20[0-4]\d)\b')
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
    lines = [f'# {key} {c["title"]} : Stage 2, analysis', '',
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
MAX_TOPICS_PER_PART = 2


def split(key):
    """Balanced contiguous parts: no part carries more than two topics.

    The first version divided by an integer quotient and pushed the remainder
    into the last part, which gave 08b a part holding six topics : a chapter
    masquerading as a section.
    """
    c = CHAPTERS[key]
    topics = list(c['topics'])
    n_parts = max(4, min(8, -(-len(topics) // MAX_TOPICS_PER_PART)))
    base, extra = divmod(len(topics), n_parts)
    chunks, i = [], 0
    for p in range(n_parts):
        size = base + (1 if p < extra else 0)
        chunks.append(topics[i:i + size])
        i += size
    chunks = [ch for ch in chunks if ch]
    json.dump(chunks, open(os.path.join(wdir(key), '02-parts.json'), 'w'), indent=1)
    lines = [f'# {key} {c["title"]} : Stage 3, the split', '',
             f'{len(chunks)} parts, each ~{PART_SIZE} words of prose, no part carrying '
             f'more than {MAX_TOPICS_PER_PART} topics.', '',
             '| Part | Scope | Words | Visuals |', '|---|---|---:|---|']
    for i, ch in enumerate(chunks, 1):
        lines.append(f'| {i} | ' + '; '.join(ch).replace('|', '/')
                     + f' | {PART_SIZE} | 1 diagram + 1 visual as needed |')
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


STOP = set((
    "the company act acts india indian british parliament government council "
    "committee commission court constitution state states power powers provision "
    "provisions introduced passed made became first second three two"
).split())


def assign(genesis, chunks, text, part_pages):
    """Send each genesis row to the part whose scope actually covers it.

    Keyword overlap alone put eleven rows into part 1, because every row says
    "Company". So the instrument's own name is matched against the part's topic
    first; only then do distinctive words count; rows with no signal at all are
    distributed in chronological order.
    """
    buckets = [[] for _ in chunks]
    unplaced = []
    for row in genesis:
        name = re.split(r"[;,()]", row[2])[0].strip()
        words = {w for w in re.findall(r"[a-z]{4,}", (row[1] + " " + row[2]).lower())
                 if w not in STOP}
        best, best_score = None, 0.0
        for i, ch in enumerate(chunks):
            topic = " ".join(ch).lower()
            score = 0.0
            if name.lower() in topic:
                score += 6
            score += 1.5 * sum(1 for w in words if w in topic)
            if score > best_score:
                best, best_score = i, score
        if best is None:
            unplaced.append(row)
        else:
            buckets[best].append(row)
    for j, row in enumerate(sorted(unplaced, key=lambda r: str(r[0]))):
        buckets[min(j * len(chunks) // max(len(unplaced), 1), len(chunks) - 1)].append(row)
    for b in buckets:
        b.sort(key=lambda r: str(r[0]))
    return buckets


def blueprint(key):
    c = CHAPTERS[key]
    chunks = json.load(open(os.path.join(wdir(key), '02-parts.json')))
    out = [f'# {key} {c["title"]} : Stage 4, blueprint', '',
           f'**Governing question:** {c["question"]}', '',
           f'**Scope:** {c["scope"]}', '',
           'Every part below is a plan, not prose. Generate only an approved part, and',
           'generate it against this plan : if the plan is wrong, change the plan.', '']
    text = corpus(key)
    part_pages = []
    for ch in chunks:
        pgs = sorted(set(sum((pages_for(text, t) for t in ch), [])), key=int)[:8]
        if not pgs:
            pgs = sorted({m.group(1) for m in re.finditer(r'\[\[page (\d+)\]\]', text)},
                         key=int)[:10]
        part_pages.append(pgs)
    gen = assign(c['genesis'], chunks, text, part_pages)
    for i, ch in enumerate(chunks, 1):
        out += [f'## Part {i} : {ch[0][:60]}', '',
                '**Covers:** ' + '; '.join(ch), '',
                '**Blocks** : Hook · Genesis · Verbatim and Decode · Mechanism · Ladder · '
                'Argument · Exam · Figures · Lexicon', '',
                '**Genesis rows for this part:**']
        for y, pb, instr, _e in gen[i - 1]:
            out.append(f'- {y} · {pb} → **{instr}**')
        if not gen[i - 1]:
            out.append('- _none : this part carries mechanism, not new instruments_')
        figs = []
        for t in ch:
            for kw, layout, why in FIG_RULES:
                if kw in t.lower() and layout not in [f[0] for f in figs]:
                    figs.append((layout, why))
        if not figs:
            figs = DEFAULT_FIG.get(key, [('timeline', 'the instruments on one axis, in order')])
        out += ['', '**Figures** (use the layout named; content comes from the source):']
        for layout, why in figs[:2]:
            out.append(f'- `{layout}` : {why}')
        pgs = part_pages[i - 1]
        facts = facts_on_pages(text, pgs) if pgs else []
        if facts:
            out += ['', '**Facts this part must state** (lifted from the pages above; the writer '
                    'keeps the number and the year, and cites the page):']
            for f in facts:
                out.append(f'- {f}')
        out += ['', '**Read first : source pages for this part:** '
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
        raise SystemExit(f'GATE: {n - ap} part(s) still unapproved : generation may not start')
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
        raise SystemExit(f'{key}: no blueprint yet : run blueprint {key}')
    text = open(bp, encoding='utf-8').read()
    parts = re.split(r'\n## Part ', text)[1:]
    problems = []
    for i, part in enumerate(parts, 1):
        if '**Covers:**' not in part:
            problems.append(f'part {i}: no scope')
        figs = re.findall(r'- `(\w+)`  - ', part)
        if not figs:
            problems.append(f'part {i}: no figure planned')
        if 'source pages for this part:** none' in part:
            problems.append(f'part {i}: no source pages found')
        if '**Genesis rows for this part:**' not in part:
            problems.append(f'part {i}: genesis rows not assigned')
    print(f'{key}: {len(parts)} part(s)')
    for i, part in enumerate(parts, 1):
        figs = re.findall(r'- `(\w+)`  - ', part)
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
        print('\nblueprint complete : ready for S5 approval')
    return problems


# ------------------------------------------------------------------ visuals
STYLE = ("editorial history illustration, flat vector shapes with soft grain, "
         "warm paper background #fbfaf7, palette of saffron #c2410c, indigo #3b3b98, "
         "green #14684f, crimson #a51d2d and gold #8a6d1f, muted and restrained, "
         "no text, no lettering, no flags with invented symbols, 16:9")

SCENE_KIND = {'battle', 'revolt', 'movement', 'procession', 'gathering', 'violence', 'partition'}

MAPS = {
    '07': ('India in 1947 and after: the provinces, the princely states and the '
           'three phases of integration (1947-50, 1950-56, 1956)'),
    '22': ('The Sixth Schedule areas of Assam, Meghalaya, Tripura and Mizoram, '
           'district by district'),
    '19': ('The five Zonal Councils and the North Eastern Council, with their member States'),
    '21': ('Panchayat tiers: district, block and village, against the 73rd Schedule'),
}


def image_prompt(scene):
    return f'{STYLE}. Scene: {scene}'


def visuals(key):
    """The visual plan: diagrams, story figure, map and scenes, per part."""
    c = CHAPTERS[key]
    chunks = json.load(open(os.path.join(wdir(key), '02-parts.json')))
    text = corpus(key)
    ev = events_mod.events(text, limit=60)
    cur = curated.CURATED.get(key, [])
    scenes = curated.SCENES.get(key, [])

    rows = []                                   # (id, kind, layout, what, part)
    rows.append((f'{key}-S1', 'SVG · story', 'story',
                 'the chapter argument, revealed in five to seven steps : ' + c['question'], 1))

    by_part = {}
    for e in cur:
        by_part.setdefault(e[4], []).append(e)

    for i, ch in enumerate(chunks, 1):
        figs = []
        for t in ch:
            for kw, layout, why in FIG_RULES:
                if kw in t.lower() and layout not in [f[0] for f in figs]:
                    figs.append((layout, why))
        if not figs:
            figs = DEFAULT_FIG.get(key, [('tree', 'the parts of this provision at a glance')])
        rows.append((f'{key}-D{i}', 'SVG · diagram', figs[0][0], figs[0][1], i))
        for layout, why in figs[1:2]:
            rows.append((f'{key}-D{i}b', 'SVG · diagram', layout, why, i))
        # one more diagram if this part carries three or more curated events
        if len(by_part.get(i, [])) >= 3:
            extra = ('timeline', 'the instruments of this part on one axis, in order')
            rows.append((f'{key}-D{i}c', 'SVG · diagram', extra[0], extra[1], i))

    if key in MAPS:
        rows.append((f'{key}-M1', 'SVG · map', 'map', MAPS[key], 2))

    for sid, title, prompt, part in scenes:
        rows.append((sid, 'IMAGE · scene', title, prompt, part))

    out = [f'# {key} {c["title"]} : the visual plan', '',
           'Every visual is one of five kinds, and the choice is a rule, not a mood:', '',
           '| Kind | Use it when | It cannot do |', '|---|---|---|',
           '| **SVG · diagram** | the point is a *relation* : order, layers, a fork, a trade-off | show a place, a person or a crowd |',
           '| **SVG · story** | the argument has a sequence that must be watched | carry a fact by itself |',
           '| **SVG · map** | the point is *where* | stay accurate without data |',
           '| **IMAGE · scene** | the point is an *event* : a battle, a gathering, a movement | carry a date, a name or a number |',
           '| **CHART · bars** | the point is a *comparison of numbers* | explain why the numbers are what they are |', '',
           '## The plan', '',
           '| ID | Kind | Layout / scene | What it must carry | Part |', '|---|---|---|---|---:|']
    for rid, kind, layout, why, part in rows:
        out.append(f'| {rid} | {kind} | `{layout}` | {why.replace("|", "/")} | {part} |')

    out += ['', f'**{sum(1 for r in rows if r[1].startswith("SVG"))} SVG, '
            f'{len(scenes)} generated image(s).** One story figure per chapter; a diagram '
            'in every part; a scene only where an event has to be seen.', '',
            '## Images to generate', '',
            'Copy-paste prompts. A generated image **never carries a fact** : no date, no '
            'number, no name inside the picture. The caption underneath carries the fact, '
            'and we write the caption.', '']
    for sid, title, prompt, part in scenes:
        imgdir = os.path.join(ROOT, 'assets', 'img')
        hits = sorted(f for f in os.listdir(imgdir)) if os.path.isdir(imgdir) else []
        hits = [f for f in hits if f.lower().startswith(sid.lower()) and f.endswith(('.png', '.webp'))]
        out += [f'### {sid} · {title} · part {part}', '']
        if hits:
            out += [f'![{title}](../assets/img/{hits[0]})', '',
                    '_Generated. The caption under the figure in the chapter carries the '
                    'fact; the picture carries only the scene._', '']
        out += ['```', image_prompt(prompt), '```', '']

    out += ['## Event register', '',
            'The rule: an event that changed an instrument, or that a question can be set '
            'on, is named in the chapter and appears in a visual. Local and small events '
            'qualify when they altered a provision, a demand or a party position. Each row '
            'below is carried or is dropped on the record.', '',
            '| Year | Event | What it changed | Visual | Part |', '|---|---|---|---|---:|']
    for e in cur:
        out.append(f'| {e[0]} | {e[1]} | {e[2].replace("|", "/")} | {e[3]} | {e[4]} |')

    out += ['', '### Detected in the source, not curated', '',
            'These carry an event word : a battle, a gathering, an act : but did not make '
            'the curated register. Each is either redundant with a curated row, or is an '
            'instrument already in the blueprint. Check the list; if one belongs above, '
            'move it.', '',
            '| Year | Sentence | p. | Kind |', '|---|---|---:|---|']
    for y, pg, k, v, sent in ev:
        out.append(f'| {y or " - "} | {sent[:104].replace("|", "/")} | {pg} | {k} |')

    open(os.path.join(wdir(key), '05-visuals.md'), 'w', encoding='utf-8').write('\n'.join(out))
    print(f'{key}: {len(rows)} visuals : '
          f'{sum(1 for r in rows if r[1].startswith("SVG"))} SVG, {len(scenes)} image(s) · '
          f'{len(cur)} curated events, {len(ev)} detected')
    return rows


# ------------------------------------------------------------------ combine
def _section(text, heading, level=2):
    """Body of one markdown section, without its heading."""
    pat = re.compile(r'^' + '#' * level + r'\s*' + re.escape(heading) + r'.*?$', re.M)
    m = pat.search(text)
    if not m:
        return ''
    nxt = re.compile(r'^#{1,' + str(level) + r'\s', re.M)
    after = nxt.search(text, m.end())
    return text[m.end():after.start() if after else len(text)].strip()


def combine(key):
    """One master blueprint from the three that actually exist.

    1. polity/blueprints/NN-*.md   the chapter card, the thesis, the twelve blocks
    2. work/NN/04-blueprint.md     the parts, with genesis, facts and pages
    3. work/NN/05-visuals.md       the visual plan and the event register
    """
    c = CHAPTERS[key]
    d = wdir(key)
    cards = [f for f in os.listdir(os.path.join(ROOT, 'blueprints'))
             if f.startswith(key) and f.endswith('.md')] if os.path.isdir(
                 os.path.join(ROOT, 'blueprints')) else []
    card = open(os.path.join(ROOT, 'blueprints', cards[0]), encoding='utf-8').read() if cards else ''
    bp = open(os.path.join(d, '04-blueprint.md'), encoding='utf-8').read() \
        if os.path.exists(os.path.join(d, '04-blueprint.md')) else ''
    vis = open(os.path.join(d, '05-visuals.md'), encoding='utf-8').read() \
        if os.path.exists(os.path.join(d, '05-visuals.md')) else ''
    ana = open(os.path.join(d, '01-analysis.md'), encoding='utf-8').read() \
        if os.path.exists(os.path.join(d, '01-analysis.md')) else ''

    out = [f'# MASTER BLUEPRINT · {key} : {c["title"]}', '',
           '> One document, assembled from three: the chapter card and thesis, the part '
           'plan, and the visual plan. **Nothing is written until this is approved.**',
           '',
           '## 0. What this chapter is', '',
           f'**Governing question.** {c["question"]}', '',
           f'**Scope.** {c["scope"]}', '']

    thesis = _section(card, 'The one-sentence thesis')
    if thesis:
        out += ['**Thesis.** ' + thesis.strip('> ').strip(), '']
    out = ['\n'.join(out)]

    out += ['### Measured size', '',
            '| | |', '|---|---|']
    for name in ('Source words', 'Articles named in the source', 'Cases named in the source',
                 'Years', 'Quantified statements', 'Suggested parts'):
        row = re.search(r'\|\s*' + name + r'\s*\|\s*([^|]+)\|', ana)
        if row:
            out.append(f'| {name} | {row.group(1).strip()} |')
    out.append('')

    canvas = _section(card, 'The answer canvas')
    if canvas:
        out += ['## 1. The answer this chapter must be able to produce', '', canvas, '']
    blocks = _section(card, 'S4 · The twelve blocks')
    if blocks:
        out += ['## 2. The blocks', '', blocks, '']
    handover = _section(card, 'S4 · Handover') or ''
    keep = re.search(r'## The figure sheet.*?(?=\n## )', card, re.S)
    if keep:
        out += ['## 3. The figure sheet (chapter card)', '', keep.group(0).replace('## The figure sheet', '').strip(), '']

    parts = bp.split('\n## Part ')[1:] if bp else []
    out += ['## 4. The parts', '',
            f'{len(parts)} parts. Generate one, review it, then the next. The order of the '
            'gates is the order of the list.', '']
    for part in parts:
        title, _, body = part.partition('\n')
        out += [f'### Part {title.strip()}', body.strip(), '']

    if vis:
        plan = _section(vis, 'The plan', 2)
        plan = re.split(r'\n###? ', plan)[0].strip()   # the table only
        imgs = _section(vis, 'Images to generate', 2)
        reg = _section(vis, 'Event register', 2)
        if plan:
            out += ['## 5. The visual plan', '', plan, '']
        if imgs:
            out += ['## 6. Images to generate', '', imgs, '']
        if reg:
            out += ['## 7. Event register : every event, and how it is carried', '', reg, '']

    out += ['## 8. Approval', '',
            '- [ ] Thesis and governing question accepted',
            '- [ ] The parts, and their order, accepted',
            '- [ ] The visual plan accepted : the diagrams, the story figure, the scenes',
            '- [ ] The event register accepted : nothing important left out, nothing '
            'irrelevant left in',
            '- [ ] Proceed: approve the parts and start generation at part 1', '']
    text = '\n'.join(out)
    path = os.path.join(d, '00-MASTER.md')
    open(path, 'w', encoding='utf-8').write(text)
    print(f'{path} : {len(text.split())} words, {len(parts)} parts')
    return path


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
        print(f'{key}: {len(ch)} parts : see work/{key}/03-parts.md')
    elif cmd == 'blueprint':
        n = blueprint(key)
        print(f'{key}: blueprint for {n} parts : work/{key}/04-blueprint.md')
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
    elif cmd == 'events':
        src = '08' if key.startswith('08') else key
        rows = events_mod.events(open(os.path.join(CORP, f'{src}-laxmikanth.txt'),
                                      encoding='utf-8').read())
        for y, pg, k, v, sent in rows:
            print(f'{y or "----"}  p.{pg:<4} {k:<11} {v:<8} {sent[:88]}')
    elif cmd == 'visuals':
        visuals(key)
    elif cmd == 'combine':
        combine(key)
    elif cmd == 'check':
        check(key)
    elif cmd == 'validate':
        validate(key)
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
