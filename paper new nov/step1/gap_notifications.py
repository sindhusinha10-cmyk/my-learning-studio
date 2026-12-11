"""Subject-specific missing-content notifications and ready-to-use research prompts.

Works for any subject in the webapp (technical books, non-technical books,
competitive exam / PSC syllabi, or custom curricula). Missing books or topics
never block a subject: if local books and internet research do not cover some
topics yet, this module writes a plain-language note telling the user what was
not found, reminding them they can continue as-is or add books later, and
providing a ready-to-copy prompt if they want an AI to research and draft the
missing sections instead of doing it manually.
"""

from datetime import datetime, timezone

SCHEMA = 'step1.gap_notification.v1'


def _utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def _clean_subject_label(subject):
    raw = str(subject or 'this subject').strip().replace('_', ' ').replace('-', ' ')
    return ' '.join(w.capitalize() for w in raw.split()) or 'This Subject'


def _extract_topic_and_unit(row):
    topic = (
        row.get('topic')
        or row.get('topic_title')
        or row.get('part')
        or row.get('part_title')
        or 'General Topics'
    )
    unit = (
        row.get('subtopic')
        or row.get('subtopic_title')
        or row.get('unit')
        or row.get('title')
        or row.get('unit_id')
        or ''
    )
    return str(topic).strip(), str(unit).strip()


import re as _re

_EXAM_RE = _re.compile(r'\b(?:psc|mppsc|upsc|uppsc|mpsc|madhya pradesh|civil services|state service)\b', _re.I)
_TECH_RE = _re.compile(r'\b(?:python|java|javascript|system design|network|algorithms?|databases?|software|engineering|cloud|kubernetes|docker|ai|ml|devops|programming)\b', _re.I)


def _detect_domain_context(subject, syllabus_title, grouped_topics):
    haystack = ' '.join([
        str(subject or '').replace('_', ' ').replace('-', ' '),
        str(syllabus_title or ''),
        ' '.join(grouped_topics.keys()),
    ])
    if _EXAM_RE.search(haystack):
        return 'exam_psc'
    if _TECH_RE.search(haystack):
        return 'technical'
    return 'general'


def build_gap_notification(subject, coverage=None, generated_at=None):
    """Build a non-blocking, plain-language missing-content notice for one subject."""
    subj = str(subject or '').strip().lower() or 'unknown'
    label = _clean_subject_label(subj)
    cov = coverage if isinstance(coverage, dict) else {}
    totals = cov.get('totals') if isinstance(cov.get('totals'), dict) else {}
    rows = cov.get('rows') if isinstance(cov.get('rows'), list) else []

    syllabus_meta = cov.get('syllabus')
    syllabus_title = ''
    if isinstance(syllabus_meta, dict):
        syllabus_title = str(syllabus_meta.get('title') or '')
    elif isinstance(syllabus_meta, str):
        syllabus_title = syllabus_meta

    grouped = {}
    gap_count = 0
    partial_count = 0
    for row in rows:
        if not isinstance(row, dict):
            continue
        status = str(row.get('status') or '').strip().upper()
        if status not in ('GAP', 'PARTIAL'):
            continue
        topic, unit = _extract_topic_and_unit(row)
        bucket = grouped.setdefault(topic, {'topic': topic, 'gap_units': [], 'partial_units': []})
        if status == 'GAP':
            gap_count += 1
            if unit and unit not in bucket['gap_units']:
                bucket['gap_units'].append(unit)
        else:
            partial_count += 1
            if unit and unit not in bucket['partial_units']:
                bucket['partial_units'].append(unit)

    missing_topics = list(grouped.values())
    has_gaps = (gap_count > 0) or (partial_count > 0)
    domain_type = _detect_domain_context(subj, syllabus_title, grouped)

    if not has_gaps:
        return {
            'schema': SCHEMA,
            'subject': subj,
            'subject_label': label,
            'domain_type': domain_type,
            'generated_at': generated_at or cov.get('generated_at') or _utc_now(),
            'has_gaps': False,
            'blocking': False,
            'summary_counts': {
                'units': totals.get('units') or 0,
                'covered_real': totals.get('covered_real') or 0,
                'partial': 0,
                'gap': 0,
                'topic_coverage_pct': totals.get('topic_coverage_pct'),
            },
            'missing_topics': [],
            'headline': f'{label}: No missing topics detected',
            'user_message': (
                f'Everything tracked for {label} currently has source coverage. '
                'If you add new books or notes later, you can amend this subject anytime.'
            ),
            'assisted_research_prompt': '',
        }

    top_names = [item['topic'] for item in missing_topics[:4]]
    top_preview = ', '.join(top_names)
    if len(missing_topics) > 4:
        top_preview += f', and {len(missing_topics) - 4} more area(s)'

    parts_desc = []
    if gap_count:
        parts_desc.append(f'{gap_count} missing topic(s)')
    if partial_count:
        parts_desc.append(f'{partial_count} thin/partial topic(s)')
    count_phrase = ' and '.join(parts_desc)

    if domain_type == 'exam_psc':
        domain_note = (
            'If this subject includes state-specific or exam-specific sections (like regional or PSC topics) '
            'and you do not have those books right now, that is completely fine.'
        )
    elif domain_type == 'technical':
        domain_note = (
            'If some technical chapters, specifications, or reference manuals are not in your library yet, '
            'that is completely fine.'
        )
    else:
        domain_note = (
            'If some reference books or chapters for this subject are not in your library yet, '
            'that is completely fine.'
        )

    user_message = (
        f'Heads up for {label}: I could not find full source material for {count_phrase} '
        f'(including {top_preview}). {domain_note} '
        'You can continue working with what we already have, upload a PDF or Markdown file later to amend '
        'just this subject, or copy the ready-made prompt below if you would rather let an AI search '
        'authoritative sources on the internet and draft these sections for you.'
    )

    bullet_lines = []
    for item in missing_topics:
        if item['gap_units']:
            bullet_lines.append(f"- [Missing] {item['topic']}: " + '; '.join(item['gap_units']))
        if item['partial_units']:
            bullet_lines.append(f"- [Needs Deeper Coverage] {item['topic']}: " + '; '.join(item['partial_units']))

    assisted_prompt = (
        f'Research and create clean, well-sourced Markdown reference material for the subject "{subj}" ({label}) '
        'to fill the topics that are currently missing or thin in my library:\n\n'
        + '\n'.join(bullet_lines)
        + '\n\nInstructions:\n'
        '1. Search authoritative, primary, or official sources on the internet for each listed topic (include dates, '
        'exact figures, context, real-world impact, and source URLs or document editions; never invent facts or citations).\n'
        f'2. Save the output as one or more structured Markdown books under work/subjects/{subj}/books/<book_id>/ '
        'with book.md (using clean # and ## headings and <!-- page: N --> markers), pages.json, and step0_meta.json.\n'
        '3. Use plain ASCII hyphens instead of en-dash or em-dash characters.\n'
        f'4. After saving, run incremental Step 0 amend and Step 1 rebuild for "{subj}" only '
        '(POST /api/step0/amend-subject or tools/amend_step0_and_step1.py --subject ' + subj + '), '
        'and leave final TOC acceptance for my manual review.'
    )

    return {
        'schema': SCHEMA,
        'subject': subj,
        'subject_label': label,
        'domain_type': domain_type,
        'generated_at': generated_at or cov.get('generated_at') or _utc_now(),
        'has_gaps': True,
        'blocking': False,
        'summary_counts': {
            'units': totals.get('units') or 0,
            'covered_real': totals.get('covered_real') or 0,
            'partial': partial_count,
            'gap': gap_count,
            'topic_coverage_pct': totals.get('topic_coverage_pct'),
        },
        'missing_topics': missing_topics,
        'headline': f'{label}: {count_phrase} not found in current books (optional to fill)',
        'user_message': user_message,
        'assisted_research_prompt': assisted_prompt,
    }
