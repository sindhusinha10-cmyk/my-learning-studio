#!/usr/bin/env python3
"""Fail-closed byte/record gate. Does not authenticate reviewers or certify facts."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re

BOX = {'phase-trigger', 'phase-mech', 'phase-mechanism', 'phase-outcome', 'phase-trap'}
PHASES = ['TRACK_A', 'P0', 'P1', 'P1.5', 'P2', 'P2.5', 'P3', 'P4', 'P5',
          'P6', 'P7', 'P7.5', 'P8', 'P9', 'P10', 'P10.5', 'P11', 'P12',
          'P13', 'P14', 'P15', 'P16']

class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []
        self.heading = None
        self.text = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if BOX.intersection(a.get('class', '').split()):
            self.errors.append('prohibited phase-box element')
        if tag == 'script':
            self.errors.append('script dependency in static reader artifact')
        if re.fullmatch('h[1-6]', tag):
            self.heading, self.text = tag, []
    def handle_data(self, text):
        if self.heading:
            self.text.append(text)
    def handle_endtag(self, tag):
        if tag == self.heading:
            text = ' '.join(''.join(self.text).split()).lower()
            if re.fullmatch(r'(phase\s*\d+\s*[:.-]?\s*)?(trigger|mechanism|outcome|exam trap)', text):
                self.errors.append('template phase heading: ' + text)
            self.heading = None

def check(root, manifest):
    root = Path(root).resolve()
    errors = []
    def need(condition, message):
        if not condition:
            errors.append(message)
    def bound(item):
        if not isinstance(item, dict):
            errors.append('invalid bound-file record')
            return b''
        try:
            path = (root / item['path']).resolve()
            if not path.is_relative_to(root):
                raise ValueError('outside repository')
            data = path.read_bytes()
            need(hashlib.sha256(data).hexdigest() == item.get('sha256'),
                 'stale/missing hash: ' + item['path'])
            return data
        except (KeyError, OSError, ValueError):
            errors.append('missing/unsafe evidence file')
            return b''
    need(manifest.get('schema_version') == 1, 'unsupported schema')
    need(bool(manifest.get('chapter_id')), 'chapter_id required')
    need(bool(manifest.get('author')), 'author identity required')
    artifact = manifest.get('artifact', {})
    data = bound(artifact)
    try:
        text = data.decode('utf-8')
        need(not any(c in text for c in ['\u2013', '\u2014']), 'prohibited dash')
        parser = Reader()
        parser.feed(text)
        errors.extend(parser.errors)
    except (UnicodeError, ValueError):
        errors.append('invalid reader UTF8/HTML')
    for key in ['source_map', 'coverage_map', 'blueprint', 'revision_companion',
                'rubric', 'promotion_decision']:
        bound(manifest.get(key))
    stages = manifest.get('pipeline', {})
    for name in ['extraction', 'gap_research', 'blueprint_review', 'assembly', 'forensic_audit']:
        stage = stages.get(name, {})
        need(stage.get('status') == 'COMPLETE', 'pipeline incomplete: ' + name)
        need(bool(stage.get('actor')), 'pipeline actor missing: ' + name)
        bound(stage.get('evidence'))
    phase_records = manifest.get('phases', {})
    for phase in PHASES:
        record = phase_records.get(phase, {})
        status = record.get('status')
        deferred = phase in {'P15', 'P16'} and status == 'PENDING_POST_RELEASE'
        need(status == 'PASS' or deferred, 'phase unresolved: ' + phase)
        need(bool(record.get('question_refs')), 'phase questions missing: ' + phase)
        bound(record.get('evidence'))
        if deferred:
            need(bool(record.get('reason')), 'future phase needs explicit limit')
    reviews = manifest.get('reviews', [])
    for lane in ['source', 'teaching', 'technical', 'forensic']:
        matches = [r for r in reviews if r.get('lane') == lane]
        need(len(matches) == 1, 'one current review required: ' + lane)
        for review in matches:
            need(review.get('verdict') == 'PASS', 'review not passing: ' + lane)
            need(bool(review.get('reviewer')) and review.get('reviewer') != manifest.get('author'),
                 'author self-review/missing reviewer: ' + lane)
            need(review.get('artifact_sha256') == artifact.get('sha256'),
                 'stale reviewed artifact: ' + lane)
            need(bool(review.get('inputs')), 'review input bindings missing: ' + lane)
            for item in review.get('inputs', []):
                bound(item)
            bound(review.get('evidence'))
    need(isinstance(manifest.get('open_essential_defects'), list) and
         not manifest['open_essential_defects'], 'essential defects open/unspecified')
    need(manifest.get('progression') == 'APPROVE_PROMOTION', 'no promotion decision')
    for name in ['source', 'teaching_transfer', 'rendering', 'accessibility', 'print', 'build']:
        item = manifest.get('tests', {}).get(name, {})
        need(item.get('status') == 'PASS', 'required test not passing: ' + name)
        need(item.get('artifact_sha256') == artifact.get('sha256'), 'stale test: ' + name)
        bound(item.get('evidence'))
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', type=Path, default=Path.cwd())
    p.add_argument('--manifest', type=Path, required=True)
    a = p.parse_args()
    try:
        result = check(a.repo, json.loads(a.manifest.read_text(encoding='utf-8')))
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        result = ['invalid manifest: ' + type(exc).__name__]
    print(json.dumps({'status': 'FAIL' if result else 'EVIDENCE_RECORD_CHECK_PASS',
                      'findings': result,
                      'limit': 'No reviewer authentication, scholarly or publication certification.'}, indent=2))
    raise SystemExit(bool(result))

if __name__ == '__main__':
    main()
