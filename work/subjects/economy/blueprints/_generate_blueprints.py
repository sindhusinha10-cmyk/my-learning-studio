"""Generate the economy blueprint pack (current-affairs, svg-diagrams, images,
writing-storytelling) from real economy artifacts.

Reads the economy syllabus, the Step 1 coverage record and the current-affairs
plan so every binding names a real topic, a real evidence book and a real
current-affairs file. Writes four blueprint JSON files beside this script.

Stdlib only. Run with:  py -3 _generate_blueprints.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
NOV = REPO / 'paper new nov'
SYLLABUS = NOV / 'step1' / 'syllabus' / 'economy.json'
COVERAGE = NOV / 'runtime' / 'step1' / 'economy' / 'coverage.json'
CURRENT_DIR = HERE.parent / 'current'
GENERATED_AT = '2026-12-12T00:00:00Z'


def _load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def _syllabus_topics():
    data = _load(SYLLABUS)
    topics = []
    for part in data['parts']:
        for topic in part.get('topics') or []:
            topics.append({
                'id': topic['id'],
                'title': topic['title'],
                'part': part['title'],
                'subtopics': [dict(id=s['id'], title=s['title']) for s in topic.get('subtopics') or []],
            })
    return topics


def _coverage_by_topic():
    rows = _load(COVERAGE)['rows']
    by_topic = {}
    for row in rows:
        entry = by_topic.setdefault(row['topic_id'], {'evidence': [], 'matched': [], 'credited': 0, 'units': 0})
        entry['units'] += 1
        if row.get('counts_as_coverage'):
            entry['credited'] += 1
        if row.get('matched_row_title'):
            entry['matched'].append(row['matched_row_title'])
        for ev in row.get('evidence') or []:
            item = (ev['book_id'], ev['sheet_start'], ev['sheet_end'])
            if item not in entry['evidence']:
                entry['evidence'].append(item)
    return by_topic


def _book_titles():
    index = _load(NOV / 'runtime' / 'step0' / 'book_md_index.json')
    return {b['book_id']: b.get('title') or b['book_id'] for b in index['books'] if isinstance(b, dict)}


def _ca_files():
    files = sorted(p.name for p in CURRENT_DIR.glob('ca_*.md'))
    return files


def _ca_topic_map():
    """Read the TOC mapping table from the current affairs plan (File -> T-xx)."""
    plan = (CURRENT_DIR / 'CURRENT-AFFAIRS-PLAN.md').read_text(encoding='utf-8')
    mapping = {}
    for line in plan.splitlines():
        m = re.match(r'\|\s*`(ca_[0-9]{2}_[a-z0-9_]+\.md)`\s*\|\s*`(T-[0-9]{2})`', line)
        if m:
            mapping[m.group(1)] = 't-%d' % int(m.group(2).split('-')[1])
            continue
        # Cross-cutting files list several topics, e.g. Cross-Cutting (`T-03`, `T-13`, ...).
        multi = re.match(r'\|\s*`(ca_[0-9]{2}_[a-z0-9_]+\.md)`\s*\|\s*Cross-Cutting\s*\(([^)]*)\)', line)
        if multi:
            ids = re.findall(r'T-([0-9]{2})', multi.group(2))
            mapping[multi.group(1)] = ['t-%d' % int(i) for i in ids]
    return mapping


def build_current_affairs(topics, coverage, titles, ca_files, ca_map):
    topic_by_id = {t['id']: t for t in topics}
    bindings = []
    for name in ca_files:
        mapped = ca_map.get(name)
        topic_ids = mapped if isinstance(mapped, list) else ([mapped] if mapped else [])
        topic = topic_by_id.get(topic_ids[0]) if topic_ids else None
        evidence = []
        units = credited = 0
        for tid in topic_ids:
            cov = coverage.get(tid, {})
            units += cov.get('units', 0)
            credited += cov.get('credited', 0)
            for bid, s, e in cov.get('evidence') or []:
                item = {'book_id': bid, 'title': titles.get(bid, bid), 'sheet_start': s, 'sheet_end': e}
                if item not in evidence and len(evidence) < 4:
                    evidence.append(item)
        bindings.append({
            'file': name,
            'syllabus_topics': topic_ids,
            'syllabus_topic_title': topic['title'] if topic else '',
            'syllabus_subtopics': [s['id'] for t in topic_ids for s in topic_by_id[t]['subtopics']] if topic_ids else [],
            'textbook_evidence': evidence,
            'coverage_units': units,
            'coverage_units_credited': credited,
        })
    bound = sum(1 for b in bindings if b['syllabus_topics'])
    return {
        'schema_version': 'blueprint.v1',
        'blueprint_type': 'current-affairs',
        'subject': 'economy',
        'generated_at': GENERATED_AT,
        'description': 'Current affairs data bindings: each economy current file bound to its syllabus topic and the textbook evidence that already covers that topic.',
        'source_dir': 'work/subjects/economy/current',
        'summary': {
            'current_files': len(bindings),
            'bound_to_syllabus': bound,
            'unbound': [b['file'] for b in bindings if not b['syllabus_topics']],
        },
        'data_bindings': bindings,
    }


DIAGRAM_SPECS = [
    {
        'id': 'dd-01', 'topic': 't-1', 'name': 'Circular Flow and National Income Aggregates',
        'description': 'Households, firms, government and the external sector with the GDP/GNP/NNP/NDP identity chain.',
        'components': ['Households', 'Firms', 'Government', 'External sector', 'GDP', 'GNP', 'NNP', 'NDP'],
        'relationship': 'flow',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
    {
        'id': 'dd-02', 'topic': 't-9', 'name': 'Irrigation Sources and Cropping Seasons',
        'description': 'Kharif, rabi and zaid seasons against surface, groundwater and micro-irrigation sources.',
        'components': ['Kharif', 'Rabi', 'Zaid', 'Surface canals', 'Groundwater', 'Micro-irrigation'],
        'relationship': 'matrix',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
    {
        'id': 'dd-03', 'topic': 't-10', 'name': 'Farm Credit to Price to Market Chain',
        'description': 'Credit (institutional and non-institutional) to MSP procurement to mandi marketing, with NABARD, cooperatives and e-NAM.',
        'components': ['Rural credit', 'NABARD', 'Cooperatives', 'Commercial banks', 'MSP', 'Procurement', 'Mandi', 'e-NAM'],
        'relationship': 'chain',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
    {
        'id': 'dd-04', 'topic': 't-15', 'name': 'Monetary Transmission and Inflation Targeting',
        'description': 'RBI MPC repo decision through banks to credit, investment and CPI, with the 4 percent target band.',
        'components': ['RBI MPC', 'Repo rate', 'Banks', 'Credit', 'Investment', 'CPI', 'Target band 2 to 6 percent'],
        'relationship': 'mechanism',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
    {
        'id': 'dd-05', 'topic': 't-18', 'name': 'Budget Receipts, Expenditure and the Deficit Chain',
        'description': 'Revenue and capital receipts against revenue and capital expenditure, resolving into fiscal, revenue and primary deficits.',
        'components': ['Tax receipts', 'Non-tax receipts', 'Borrowing', 'Revenue expenditure', 'Capital expenditure', 'Fiscal deficit', 'Revenue deficit', 'Primary deficit'],
        'relationship': 'flow',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
    {
        'id': 'dd-06', 'topic': 't-20', 'name': 'Balance of Payments Structure',
        'description': 'Current account (trade, services, transfers) and capital and financial account with reserves movement.',
        'components': ['Current account', 'Trade balance', 'Services', 'Remittances', 'Capital account', 'Financial account', 'Reserves'],
        'relationship': 'structure',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
    {
        'id': 'dd-07', 'topic': 't-22', 'name': 'Madhya Pradesh Land Use and Irrigation Balance',
        'description': 'Net sown area, forest, fallow and non-agricultural use against surface and groundwater irrigation in MP.',
        'components': ['Net sown area', 'Forest', 'Fallow', 'Non-agricultural', 'Surface irrigation', 'Groundwater'],
        'relationship': 'matrix',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
    {
        'id': 'dd-08', 'topic': 't-23', 'name': 'Madhya Pradesh Mineral Belt and Industrial Regions',
        'description': 'Mineral deposits by region against industrial parks and investment zones in MP.',
        'components': ['Mineral deposits', 'Mining', 'Industrial regions', 'Industrial parks', 'Investment zones', 'Power discoms'],
        'relationship': 'map',
        'svg_contract': {'min_stroke_px': 12, 'min_font_pt': 9, 'viewbox': '0 0 800 480', 'print_safe': True, 'greyscale_safe': True},
    },
]


def build_svg(topics, coverage, titles):
    topic_by_id = {t['id']: t for t in topics}
    categories = {}
    for spec in DIAGRAM_SPECS:
        topic = topic_by_id.get(spec['topic'], {})
        cov = coverage.get(spec['topic'], {})
        evidence = [
            {'book_id': bid, 'title': titles.get(bid, bid), 'sheet_start': s, 'sheet_end': e}
            for bid, s, e in (cov.get('evidence') or [])[:3]
        ]
        categories[spec['id']] = {
            'id': spec['id'],
            'name': spec['name'],
            'description': spec['description'],
            'syllabus_topic': spec['topic'],
            'syllabus_topic_title': topic.get('title', ''),
            'relationship': spec['relationship'],
            'components': spec['components'],
            'text_evidence': evidence,
            'text_equivalent': '%s: %s' % (spec['name'], ', '.join(spec['components'])),
            'svg_contract': spec['svg_contract'],
        }
    return {
        'schema_version': 'blueprint.v1',
        'blueprint_type': 'svg-diagrams',
        'subject': 'economy',
        'generated_at': GENERATED_AT,
        'description': 'SVG diagram specifications for economy chapters. Every diagram names a syllabus topic and the textbook pages that carry its content.',
        'diagram_categories': categories,
    }


IMAGE_SPECS = [
    {'id': 'img-01', 'topic': 't-12', 'title': 'Steel and Cement Plants in MP', 'description': 'Industrial plant exterior, source: government portal public domain', 'placement': 'Industrial Policy and Public Sector'},
    {'id': 'img-02', 'topic': 't-14', 'title': 'Metro and Port Infrastructure', 'description': 'Metro rail and port dock photograph, source: government portal public domain', 'placement': 'Transport and Urban Infrastructure'},
    {'id': 'img-03', 'topic': 't-22', 'title': 'Irrigation Canal and Rabi Fields', 'description': 'Canal irrigation and wheat fields in MP, source: government portal public domain', 'placement': 'Agriculture and Irrigation in MP'},
    {'id': 'img-04', 'topic': 't-23', 'title': 'Mineral Mining Site', 'description': 'Open-cast mining in MP, source: government portal public domain', 'placement': 'Industry, Minerals and Energy in MP'},
    {'id': 'img-05', 'topic': 't-11', 'title': 'Dairy and Livestock Cooperative', 'description': 'Milk cooperative and livestock, source: government portal public domain', 'placement': 'Food Security and Animal Husbandry'},
    {'id': 'img-06', 'topic': 't-16', 'title': 'Bank Branch and Digital Payment', 'description': 'Bank branch and UPI terminal, source: government portal public domain', 'placement': 'Banking and Financial Inclusion'},
]


def build_images(topics):
    topic_by_id = {t['id']: t for t in topics}
    specs = []
    for spec in IMAGE_SPECS:
        topic = topic_by_id.get(spec['topic'], {})
        specs.append({
            'id': spec['id'],
            'title': spec['title'],
            'description': spec['description'],
            'syllabus_topic': spec['topic'],
            'syllabus_topic_title': topic.get('title', ''),
            'source_suggestion': 'government_portal_public_domain',
            'license': 'public_domain_government_work',
            'alt_text': spec['title'],
            'dimensions': {'width_px': 1200, 'height_px': 800, 'aspect_ratio': '3:2'},
            'placement_chapter': spec['placement'],
            'caption_template': spec['title'],
        })
    return {
        'schema_version': 'blueprint.v1',
        'blueprint_type': 'image-assets',
        'subject': 'economy',
        'generated_at': GENERATED_AT,
        'description': 'Image asset specifications for economy chapters. Each asset names its syllabus topic, license and accessible alt text.',
        'image_categories': {
            'photographs': {
                'id': 'img-cat-01',
                'name': 'Photographic References',
                'specifications': specs,
            },
        },
    }


def build_writing(topics):
    return {
        'schema_version': 'blueprint.v1',
        'blueprint_type': 'writing-storytelling',
        'subject': 'economy',
        'generated_at': GENERATED_AT,
        'description': 'Writing style, narrative structure and pedagogical storytelling guidelines for economy chapters, following TEACHING-STANDARD-02 (freedom in form, rigor in outcomes).',
        'narrative_framework': {
            'approach': 'mechanism_first_economic_storytelling',
            'core_principle': 'Each chapter explains what happens, how it happens, why it matters and how the facts relate, grounded in a real mechanism rather than a list of facts.',
            'form_rule': 'The eight-beat pattern is available, not mandated. Form follows evidence and the learner goal for each topic.',
            'story_arc_template': {
                'act_1': {
                    'name': 'The Economic Question',
                    'purpose': 'Present the problem, the measurement or the institutional setting, and define the terms a learner needs before the mechanism.',
                    'length_ratio': 0.25,
                    'elements': ['context', 'definitions', 'the_measure_or_institution', 'first_evidence'],
                },
                'act_2': {
                    'name': 'The Mechanism',
                    'purpose': 'Explain how the pieces interact: the chain, the feedback, the trade-off, with a worked example and a visual where the relation is hard to hold in the head.',
                    'length_ratio': 0.45,
                    'elements': ['mechanism', 'worked_example', 'visual_relation', 'data_table'],
                },
                'act_3': {
                    'name': 'Current Position and Application',
                    'purpose': 'Bring the mechanism to 2024-2026 with a sourced and dated current development, then test the learner on an unseen question.',
                    'length_ratio': 0.3,
                    'elements': ['current_development', 'mp_linkage', 'exam_angle', 'transfer_test'],
                },
            },
            'evidence_rules': ['Every consequential figure carries a source and an as-of date.', 'Established fact, consensus, interpretation and uncertainty are visibly distinct.', 'Where good sources disagree, the chapter says so.'],
            'dash_rule': 'Zero U+2013 and zero U+2014. Plain ASCII hyphen only.',
        },
        'topic_style_map': [
            {'topic': t['id'], 'topic_title': t['title'], 'part': t['part'], 'recommended_form': _form_for(t['id'])}
            for t in topics
        ],
    }


def _form_for(topic_id):
    n = int(topic_id.split('-')[1])
    if n in (1, 15, 18, 20):
        return 'identity_or_flow_explanation_with_one_diagram'
    if n in (9, 10, 22, 23):
        return 'state_or_sector_narrative_with_season_matrix'
    if n in (2, 5, 6, 7, 11, 13, 14, 16, 17, 19, 21, 24):
        return 'institutions_and_indicators_narrative'
    if n in (3, 4, 8, 12):
        return 'policy_and_history_narrative'
    return 'concept_then_application'


def _dump(path, payload):
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def main():
    topics = _syllabus_topics()
    coverage = _coverage_by_topic()
    titles = _book_titles()
    ca_files = _ca_files()
    ca_map = _ca_topic_map()
    _dump(HERE / 'blueprint-current-affairs.json', build_current_affairs(topics, coverage, titles, ca_files, ca_map))
    _dump(HERE / 'blueprint-svg-diagrams.json', build_svg(topics, coverage, titles))
    _dump(HERE / 'blueprint-images.json', build_images(topics))
    _dump(HERE / 'blueprint-writing-storytelling.json', build_writing(topics))
    ca = build_current_affairs(topics, coverage, titles, ca_files, ca_map)
    print('current affairs files:', ca['summary']['current_files'], 'bound:', ca['summary']['bound_to_syllabus'])
    print('svg diagrams:', len(DIAGRAM_SPECS))
    print('images:', len(IMAGE_SPECS))
    print('topics styled:', len(topics))


if __name__ == '__main__':
    main()
