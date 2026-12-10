"""Step 2 fact level amendment layer for an accepted book tree.

An amendment takes raw note content (pasted text or the markdown stored by
step0.notes_ingest), splits it into candidate facts, matches each fact to one
node of the accepted tree, and appends only facts that are still missing. The
original placements, claims and node text are never edited, so an accepted
primary revision cannot be silently replaced by coaching material.

Provenance is stored per entry: primary, secondary or coaching. For secondary
and coaching entries the same node is also checked for a contradicting
primary claim (the accepted leaf text plus earlier primary amendments) and the
entry is flagged when one is suspected. Contradiction detection is deliberately
simple and advisory. It catches a differing number set when at least two other
content tokens are shared, and it catches a negation that appears on only one
side when token overlap is high. It does not understand paraphrase, units,
date formats, quantifiers, attribution or scope, so a missing flag is not
proof of agreement and a flag is not proof of error. A human must review.

No network call, no OCR and no PDF rendering happen here. The only file this
module writes is <book_dir>/amendments.json, through the service module atomic
writer when one is available. A corrupt amendments file is refused instead of
being overwritten, so earlier history cannot be lost.

Only ASCII hyphens are used in this file; no en dash (U+2013) or em dash
(U+2014) appears anywhere.
"""

import difflib
import hashlib
import json
import os
import re
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 'step2.amend.v1'
AMENDMENTS_FILE = 'amendments.json'
PROVENANCE_KINDS = ('primary', 'secondary', 'coaching')

BOOK_ID_RE = re.compile('^[A-Za-z0-9._-]+$')
MAX_BOOK_ID_LEN = 120
MIN_FACT_WORDS = 6
MIN_MATCH_SCORE = 0.25
MIN_MATCH_MARGIN = 0.10
MIN_TOKEN_HITS = 2
DUP_RATIO = 0.9
MAX_FACTS = 500
MAX_NODE_TEXTS = 200
MAX_CONFLICT_REFS = 10

STOPWORDS = frozenset('''
a about above after again against all also am an and any are as at be because
been before being below between both but by can could did do does doing down
during each few for from further had has have having he her here hers herself
him himself his how i if in into is it its itself just like made make many me
might more most much must my myself no nor not now of off on once only or
other our ours ourselves out over own same shall she should since so some such
than that the their theirs them themselves then there these they this those
through to too under until up upon us very was we were what when where which
while who whom why will with within without would you your yours yourself
yourselves
'''.split())

ATX_HEADING_RE = re.compile('^(#{1,6}) +(.*)$')
SETEXT_RE = re.compile('^(=+|-+)$')
BOLD_LINE_RE = re.compile('^[*][*](.*?)[*][*]$')
BULLET_RE = re.compile('^(?:[-*+]|[0-9]{1,2}[.)]|[a-z][.)]) +')
RULE_RE = re.compile('^(?:[-*_=]){3,}$')
SENTENCE_SPLIT_RE = re.compile('(?<=[.!?]) +')
WORD_RE = re.compile('[a-z0-9]+')
NUMBER_RE = re.compile('[0-9]+(?:[.,][0-9]+)*')
NEGATION_RE = re.compile('(?:not|never|none|neither|nor|no longer)')
MARKUP_RE = re.compile('[*][*]|__|`+')
PAGE_LINE_RE = re.compile('^(?:page|pages|pg|p)[.]? *[0-9]{1,4}(?: *(?:of|/|-) *[0-9]{1,4})?$')
PAGE_OF_RE = re.compile('^[0-9]{1,4} *(?:of|/) *[0-9]{1,4}$')
BARE_NUMBER_RE = re.compile('^[0-9]{1,4}$')
URL_ONLY_RE = re.compile('^(?:https?://|www[.])[^ ]+$')
CREDIT_RE = re.compile('^(?:downloaded|printed|scanned) +(?:from|by) ', re.IGNORECASE)
COPYRIGHT_RE = re.compile('^(?:copyright|all rights reserved)', re.IGNORECASE)
CONTENTS_RE = re.compile('^(?:table of )?contents$', re.IGNORECASE)
INDEX_RE = re.compile('^(?:index|answer key)$', re.IGNORECASE)

DASH_CHARS = chr(0x2013) + chr(0x2014)
BULLET_CHAR = chr(0x2022)
COPYRIGHT_CHAR = chr(0xa9)
QUOTE_CHARS = '"' + "'"


def _fail(reason):
    return {'ok': False, 'error': reason}


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def normalize_text(value):
    """Collapse every whitespace run to one space and trim the ends."""
    return ' '.join(str(value or '').split())


def tokenize(text):
    """Lower case content tokens: no stopwords, no one and two letter words."""
    tokens = set()
    for raw in WORD_RE.findall(str(text or '').lower()):
        if raw in STOPWORDS:
            continue
        if any(char.isdigit() for char in raw):
            if len(raw) >= 2:
                tokens.add(raw)
        elif len(raw) >= 3:
            tokens.add(raw)
    return tokens


def _word_count(value):
    return len([word for word in str(value or '').split()
                if any(char.isalnum() for char in word)])


def _push_heading(stack, level, title):
    if not title:
        return
    while stack and stack[-1][0] >= level:
        stack.pop()
    stack.append((level, title))


def _is_furniture(line):
    """True for page furniture: numbers, page marks, urls, rules, credits."""
    value = line.strip()
    if not value:
        return True
    if not any(char.isalpha() for char in value):
        return True
    if PAGE_LINE_RE.match(value) or PAGE_OF_RE.match(value):
        return True
    if BARE_NUMBER_RE.match(value):
        return True
    if URL_ONLY_RE.match(value):
        return True
    if CREDIT_RE.match(value):
        return True
    if value.startswith(COPYRIGHT_CHAR) or COPYRIGHT_RE.match(value):
        return True
    if CONTENTS_RE.match(value) or INDEX_RE.match(value):
        return True
    if RULE_RE.match(value):
        return True
    if len(value) < 80 and len(value.split()) < 6:
        alnum = sum(1 for char in value if char.isalnum())
        if alnum and (alnum / len(value)) < 0.4:
            return True
    return False


def _clean_fact(value):
    text = MARKUP_RE.sub('', str(value or ''))
    text = text.replace(BULLET_CHAR, ' ')
    for dash in DASH_CHARS:
        text = text.replace(dash, '-')
    text = normalize_text(text)
    text = text.strip(QUOTE_CHARS).strip()
    return text


def split_facts(text):
    """Split raw note text into candidate facts with their heading context.

    Markdown headings (# and setext), a bold stand alone line, and the heading
    stack around each line give the topic context. Each remaining line is split
    into sentences and a sentence needs at least 6 words to become a candidate.
    Page furniture is dropped: page marks, bare numbers, url only lines, rules,
    download credits, copyright, contents and index lines, symbol rows and
    markdown table rows. A heading never becomes a fact. Repeated sentences are
    kept once. Returns a list of {text, context, line, words} dicts and stops
    after 500 facts, which is a bounded guard, not a completeness claim.
    """
    lines = str(text or '').splitlines()
    stack = []
    facts = []
    seen = set()
    index = 0
    while index < len(lines):
        line = lines[index].expandtabs(1)
        stripped = line.strip()
        if not stripped:
            index += 1
            continue
        atx = ATX_HEADING_RE.match(stripped)
        if atx:
            _push_heading(stack, len(atx.group(1)), normalize_text(atx.group(2)))
            index += 1
            continue
        if index + 1 < len(lines):
            underline = lines[index + 1].strip()
            if SETEXT_RE.match(underline) and not SETEXT_RE.match(stripped):
                level = 1 if underline.startswith('=') else 2
                _push_heading(stack, level, normalize_text(stripped))
                index += 2
                continue
        bold = BOLD_LINE_RE.match(stripped)
        if bold and _word_count(bold.group(1)) <= 12:
            _push_heading(stack, 4, normalize_text(bold.group(1)))
            index += 1
            continue
        if stripped.startswith('|'):
            index += 1
            continue
        if _is_furniture(stripped):
            index += 1
            continue
        body = BULLET_RE.sub('', stripped)
        context = [title for level, title in stack]
        for sentence in SENTENCE_SPLIT_RE.split(body):
            candidate = _clean_fact(sentence)
            if not candidate or _word_count(candidate) < MIN_FACT_WORDS:
                continue
            key = normalize_text(candidate).lower()
            if key in seen:
                continue
            seen.add(key)
            facts.append({'text': candidate,
                          'context': list(context),
                          'line': index + 1,
                          'words': _word_count(candidate)})
            if len(facts) >= MAX_FACTS:
                return facts
        index += 1
    return facts


def _as_int(value, default=0):
    if isinstance(value, bool):
        return default
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _detail_texts(detail):
    """Ordered {text, claim_id, placement_id} leaf texts for one node."""
    entries = []
    if not isinstance(detail, dict):
        return entries
    for field, keys in (('claims', ('text_span', 'text', 'claim_text', 'quote')),
                        ('placements', ('source_text', 'text', 'excerpt'))):
        for item in detail.get(field) or []:
            if not isinstance(item, dict):
                continue
            chosen = ''
            for key in keys:
                value = item.get(key)
                if isinstance(value, str) and value.strip():
                    chosen = value
                    break
            if not chosen:
                continue
            entries.append({'text': chosen,
                            'claim_id': str(item.get('claim_id') or ''),
                            'placement_id': str(item.get('placement_id') or '')})
            if len(entries) >= MAX_NODE_TEXTS:
                return entries
    return entries


def _summary_texts(raw):
    texts = []
    for key in ('text', 'summary', 'note', 'description'):
        value = raw.get(key)
        if isinstance(value, str) and value.strip():
            texts.append(value)
    return texts


def flatten_tree(service, book_id):
    """Flatten the service tree into nodes with a breadcrumb and token sets.

    The breadcrumb follows parent_id when the parent already appeared earlier,
    otherwise the level order. Node leaf text comes from service.get_node, so a
    service error on one node only costs that node its text, not the call.
    """
    tree = service.get_tree(book_id)
    raw_nodes = None
    if isinstance(tree, dict):
        raw_nodes = tree.get('nodes')
        if raw_nodes is None:
            raw_nodes = tree.get('tree')
    elif isinstance(tree, list):
        raw_nodes = tree
    if not isinstance(raw_nodes, list):
        return []
    prepared = []
    for order, node in enumerate(raw_nodes):
        if not isinstance(node, dict):
            continue
        node_id = str(node.get('node_id') or node.get('id') or '').strip()
        if not node_id:
            continue
        title = normalize_text(node.get('title') or node.get('label') or node.get('name') or '')
        prepared.append({'node_id': node_id,
                         'title': title,
                         'level': _as_int(node.get('level'), 0),
                         'parent_id': str(node.get('parent_id') or ''),
                         'order': order,
                         'raw': node,
                         'breadcrumb': [title] if title else [node_id]})
    by_id = {item['node_id']: item for item in prepared}
    stack = []
    for item in prepared:
        if item['parent_id'] and item['parent_id'] in by_id:
            parent = by_id[item['parent_id']]
            item['breadcrumb'] = list(parent['breadcrumb']) + ([item['title']] if item['title'] else [])
            continue
        while stack and stack[-1]['level'] >= item['level']:
            stack.pop()
        chain = [entry['title'] for entry in stack]
        if item['title']:
            chain.append(item['title'])
        item['breadcrumb'] = chain or [item['node_id']]
        stack.append(item)
    for item in prepared:
        try:
            detail = service.get_node(book_id, item['node_id'])
        except Exception:
            detail = {}
        item['leaf_texts'] = _detail_texts(detail)
        token_bag = set()
        for entry in item['leaf_texts']:
            token_bag |= tokenize(entry['text'])
        for summary in _summary_texts(item['raw']):
            token_bag |= tokenize(summary)
        item['text_tokens'] = token_bag
        item['title_tokens'] = tokenize(item['title'])
    return prepared


def match_node(fact_tokens, nodes):
    """Score every node by weighted token overlap and pick the best one.

    A title token is worth 2 and a text token 1, divided by the number of fact
    tokens and capped at 1. The result is
    (node, best_score, hits, second_score) with second_score None when only one
    node scored. No placement is forced: the caller decides from these numbers.
    """
    scored = []
    for node in nodes:
        weighted = 0
        hits = 0
        for token in fact_tokens:
            if token in node['title_tokens']:
                weighted += 2
                hits += 1
            elif token in node['text_tokens']:
                weighted += 1
                hits += 1
        if hits:
            score = min(1.0, weighted / max(1, len(fact_tokens)))
            scored.append((score, hits, node['order'], node))
    if not scored:
        return None, 0.0, 0, None
    scored.sort(key=lambda row: (-row[0], -row[1], row[2]))
    second = scored[1][0] if len(scored) > 1 else None
    return scored[0][3], scored[0][0], scored[0][1], second


def find_duplicate(fact_text, existing):
    """Return (True, entry) when the fact is already present, else (False, None).

    A duplicate is an exact normalized match, a token-set containment (every
    fact token already appears in the leaf text) or a difflib ratio of at least
    0.9. existing may hold strings or dicts with a text key.
    """
    fact_norm = normalize_text(fact_text).lower()
    fact_tokens = tokenize(fact_text)
    if not fact_tokens:
        return False, None
    for entry in existing or []:
        value = entry.get('text') if isinstance(entry, dict) else entry
        if not isinstance(value, str):
            continue
        leaf_norm = normalize_text(value).lower()
        if leaf_norm == fact_norm:
            return True, entry
        leaf_tokens = tokenize(value)
        if leaf_tokens and fact_tokens <= leaf_tokens:
            return True, entry
        if difflib.SequenceMatcher(None, fact_norm, leaf_norm).ratio() >= DUP_RATIO:
            return True, entry
    return False, None


def _jaccard(left, right):
    if not left or not right:
        return 0.0
    union = left | right
    return len(left & right) / len(union)


def detect_conflict(primary_text, fact_text):
    """Return {reason, ...} when the pair may contradict, else {}.

    Two simple checks only. Number mismatch: both sides carry numbers, the
    number sets differ, and at least two non numeric content tokens are shared.
    Negation mismatch: exactly one side carries a negation marker and token
    overlap is at least 0.5. Limits are listed in the module docstring.
    """
    left = normalize_text(primary_text).lower()
    right = normalize_text(fact_text).lower()
    if not left or not right:
        return {}
    left_tokens = tokenize(primary_text)
    right_tokens = tokenize(fact_text)
    shared = left_tokens & right_tokens
    left_numbers = set(NUMBER_RE.findall(left))
    right_numbers = set(NUMBER_RE.findall(right))
    if left_numbers and right_numbers and left_numbers != right_numbers:
        literal = left_numbers | right_numbers
        if len(shared - literal) >= 2:
            return {'reason': 'number_mismatch',
                    'primary_numbers': sorted(left_numbers),
                    'fact_numbers': sorted(right_numbers)}
    left_negative = bool(NEGATION_RE.search(left)) or "n't" in left
    right_negative = bool(NEGATION_RE.search(right)) or "n't" in right
    if left_negative != right_negative and _jaccard(left_tokens, right_tokens) >= 0.5:
        return {'reason': 'negation_mismatch'}
    return {}


def _normalize_source(source_meta):
    """Keep only the five documented provenance fields, all as strings."""
    if not isinstance(source_meta, dict):
        return None
    kind = str(source_meta.get('kind') or '').strip().lower()
    if kind not in PROVENANCE_KINDS:
        return None
    normalized = {'kind': kind}
    for field in ('title', 'path', 'sha256', 'subject'):
        value = source_meta.get(field)
        normalized[field] = str(value).strip() if value is not None else ''
    return normalized


def _book_dir(service, book_id):
    """Resolve the book directory from documented service helpers only."""
    helper = getattr(service, '_book_dir', None)
    if callable(helper):
        try:
            return Path(helper(book_id))
        except Exception:
            pass
    books_dir = getattr(service, 'books_dir', None)
    if books_dir:
        return Path(books_dir) / book_id
    root = getattr(service, 'root', None)
    if root:
        return Path(root) / 'runtime' / 'step2' / 'books' / book_id
    raise ValueError('service does not expose a book directory')


def _service_writer(service):
    module = sys.modules.get(type(service).__module__)
    writer = getattr(module, 'atomic_write_json', None)
    return writer if callable(writer) else None


def _local_atomic_write_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(payload, ensure_ascii=False, sort_keys=True,
                       separators=(',', ':')) + '\n').encode('utf-8')
    descriptor, temp_name = tempfile.mkstemp(prefix='.amend-', suffix='.tmp',
                                             dir=str(path.parent))
    temp_path = Path(temp_name)
    try:
        with os.fdopen(descriptor, 'wb') as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, path)
    finally:
        try:
            if temp_path.exists():
                temp_path.unlink()
        except OSError:
            pass


def _read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def _load_store(path):
    """Return (store, error). A damaged file is an error, never a reset."""
    if not path.exists():
        return {'schema_version': SCHEMA_VERSION, 'book_id': '', 'updated_at': '',
                'entries': [], 'runs': []}, ''
    payload = _read_json(path)
    if not isinstance(payload, dict):
        return None, 'amendments.json is unreadable; refusing to overwrite it'
    if not isinstance(payload.get('entries', []), list):
        return None, 'amendments.json has an unexpected shape; refusing to overwrite it'
    store = dict(payload)
    store.setdefault('entries', [])
    if not isinstance(store.get('runs'), list):
        store['runs'] = []
    return store, ''


def _conflict_refs(node, prior_entries, fact_text):
    """Primary claims on this node that may contradict the new fact.

    Returns a list of refs, capped at 10, plus a sorted reason string. Each ref
    points at a claim, a placement or an earlier amendment so a reviewer can
    open the exact evidence instead of trusting the flag.
    """
    primary = []
    for leaf in node['leaf_texts']:
        primary.append({'text': leaf['text'],
                        'claim_id': leaf.get('claim_id', ''),
                        'placement_id': leaf.get('placement_id', ''),
                        'amendment_id': ''})
    for entry in prior_entries:
        if not isinstance(entry, dict):
            continue
        if str(entry.get('node_id') or '') != node['node_id']:
            continue
        if str(entry.get('provenance') or '').lower() != 'primary':
            continue
        fact = entry.get('fact')
        if isinstance(fact, str) and fact.strip():
            primary.append({'text': fact,
                            'claim_id': '',
                            'placement_id': '',
                            'amendment_id': str(entry.get('amendment_id') or '')})
    refs = []
    reasons = set()
    for item in primary:
        hit = detect_conflict(item['text'], fact_text)
        if not hit:
            continue
        reasons.add(hit['reason'])
        ref = {'reason': hit['reason']}
        for field in ('claim_id', 'placement_id', 'amendment_id'):
            if item.get(field):
                ref[field] = item[field]
        refs.append(ref)
        if len(refs) >= MAX_CONFLICT_REFS:
            break
    return refs, ','.join(sorted(reasons))


def _amendment_id(book_id, node_id, fact, kind, when):
    payload = '|'.join([book_id, node_id, fact, kind, when])
    return 'amd_' + hashlib.sha256(payload.encode('utf-8')).hexdigest()[:16]


def _candidates(node, prior_entries):
    """Leaf texts plus earlier amendments on this node, tagged by origin."""
    candidates = []
    for leaf in node['leaf_texts']:
        candidates.append({'text': leaf['text'], 'origin': 'leaf',
                           'claim_id': leaf.get('claim_id', '')})
    for entry in prior_entries:
        if not isinstance(entry, dict):
            continue
        if str(entry.get('node_id') or '') != node['node_id']:
            continue
        fact = entry.get('fact')
        if isinstance(fact, str) and fact.strip():
            candidates.append({'text': fact, 'origin': 'amendment',
                               'amendment_id': str(entry.get('amendment_id') or '')})
    return candidates


def amend_from_text(service, book_id, text, source_meta):
    """Amend the accepted tree for book_id with facts from raw note text.

    Facts are matched, duplicates are skipped and only missing facts are
    appended. Every appended entry carries its provenance and its source meta.
    The whole amendment is computed first and written once to
    <book_dir>/amendments.json, so a failure leaves the file untouched.

    Returns {ok, book_id, added, skipped, unmatched, counts, source,
    amended_at}. added holds {node_id, breadcrumb, fact, provenance, context,
    conflict} and adds conflict_with and conflict_reason when a conflict is
    suspected. skipped and unmatched hold a reason each and never a forced
    placement.
    """
    if not isinstance(book_id, str) or not book_id:
        return _fail('book_id is required')
    if len(book_id) > MAX_BOOK_ID_LEN or not BOOK_ID_RE.match(book_id):
        return _fail('book_id is invalid')
    if not isinstance(text, str) or not text.strip():
        return _fail('text is required')
    meta = _normalize_source(source_meta)
    if meta is None:
        return _fail('source_meta.kind must be one of primary, secondary, coaching')
    try:
        book_dir = _book_dir(service, book_id)
    except ValueError:
        return _fail('service does not expose a book directory')
    store, error = _load_store(book_dir / AMENDMENTS_FILE)
    if error:
        return _fail(error)
    try:
        nodes = flatten_tree(service, book_id)
    except Exception:
        return _fail('service tree could not be loaded')
    prior_entries = [entry for entry in store.get('entries') or []
                     if isinstance(entry, dict)]
    facts = split_facts(text)
    amended_at = utc_now()
    added = []
    added_entries = []
    skipped = []
    unmatched = []
    seen = set()
    for fact in facts:
        fact_text = fact['text']
        fact_tokens = tokenize(fact_text)
        if not fact_tokens:
            unmatched.append({'fact': fact_text, 'reason': 'no_content_tokens'})
            continue
        node, score, hits, second = match_node(fact_tokens, nodes)
        if node is None:
            unmatched.append({'fact': fact_text, 'reason': 'no_token_match'})
            continue
        if score < MIN_MATCH_SCORE:
            unmatched.append({'fact': fact_text, 'reason': 'below_minimum_score'})
            continue
        if hits < MIN_TOKEN_HITS:
            unmatched.append({'fact': fact_text, 'reason': 'insufficient_token_overlap'})
            continue
        if second is not None and (score - second) < MIN_MATCH_MARGIN:
            unmatched.append({'fact': fact_text, 'reason': 'ambiguous_margin'})
            continue
        duplicate, matched = find_duplicate(fact_text, _candidates(node, prior_entries))
        if duplicate:
            origin = matched.get('origin') if isinstance(matched, dict) else ''
            reason = 'duplicate_prior_amendment' if origin == 'amendment' else 'duplicate_existing_text'
            skipped.append({'fact': fact_text, 'reason': reason,
                            'node_id': node['node_id']})
            continue
        key = normalize_text(fact_text).lower()
        if key in seen:
            skipped.append({'fact': fact_text, 'reason': 'duplicate_in_source',
                            'node_id': node['node_id']})
            continue
        seen.add(key)
        entry = {'amendment_id': _amendment_id(book_id, node['node_id'], fact_text,
                                               meta['kind'], amended_at),
                 'node_id': node['node_id'],
                 'breadcrumb': list(node['breadcrumb']),
                 'fact': fact_text,
                 'provenance': meta['kind'],
                 'context': list(fact['context']),
                 'source': dict(meta),
                 'added_at': amended_at,
                 'conflict': False}
        if meta['kind'] != 'primary':
            refs, reason = _conflict_refs(node, prior_entries, fact_text)
            if refs:
                entry['conflict'] = True
                entry['conflict_with'] = refs
                entry['conflict_reason'] = reason
        added_entries.append(entry)
        view = {'node_id': entry['node_id'],
                'breadcrumb': entry['breadcrumb'],
                'fact': entry['fact'],
                'provenance': entry['provenance'],
                'context': entry['context'],
                'conflict': entry['conflict']}
        if entry['conflict']:
            view['conflict_with'] = entry['conflict_with']
            view['conflict_reason'] = entry['conflict_reason']
        added.append(view)
    counts = {'facts': len(facts),
              'added': len(added_entries),
              'skipped': len(skipped),
              'unmatched': len(unmatched),
              'conflicts': len([item for item in added_entries if item['conflict']]),
              'nodes_considered': len(nodes)}
    store['schema_version'] = SCHEMA_VERSION
    store['book_id'] = book_id
    store['updated_at'] = amended_at
    store['entries'] = prior_entries + added_entries
    store.setdefault('runs', [])
    store['runs'].append({'run_id': 'run_' + uuid.uuid4().hex,
                          'amended_at': amended_at,
                          'source': dict(meta),
                          'counts': dict(counts)})
    writer = _service_writer(service)
    try:
        if writer is not None:
            writer(book_dir / AMENDMENTS_FILE, store)
        else:
            _local_atomic_write_json(book_dir / AMENDMENTS_FILE, store)
    except OSError:
        return _fail('could not write amendments.json')
    return {'ok': True,
            'book_id': book_id,
            'added': added,
            'skipped': skipped,
            'unmatched': unmatched,
            'counts': counts,
            'source': dict(meta),
            'amended_at': amended_at}
