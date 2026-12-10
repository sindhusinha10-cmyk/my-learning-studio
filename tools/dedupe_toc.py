"""Merge duplicate TOC topics and subtopics in the Step 1 artifacts of a subject.

The extraction merges copies when it builds a TOC, and the skeleton builder
merges copies when it builds nodes. This tool applies the same rule to
artifacts already on disk, so an old artifact is repaired without a full
rebuild. It never accepts a gate and never drops a locator.

Usage:
    python tools/dedupe_toc.py --subject polity [--subject economy ...]
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STEP1 = ROOT / 'paper new nov' / 'step1'
sys.path.insert(0, str(STEP1))

import topic_dedup  # noqa: E402


def _canonical(payload):
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _relabel(payload):
    payload.pop('evidence_sha256', None)
    payload['evidence_sha256'] = hashlib.sha256(_canonical(payload).encode('utf-8')).hexdigest()
    return payload


def _load(path):
    with path.open('r', encoding='utf-8-sig') as handle:
        return json.load(handle)


def _save(path, payload):
    with path.open('w', encoding='utf-8', newline='\n') as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write('\n')


def dedupe_subject(subject):
    root = ROOT / 'paper new nov' / 'runtime' / 'step1' / subject
    report = dict(subject=subject, toc=None, skeleton=None)
    toc_path = root / 'toc.json'
    if toc_path.is_file():
        toc = _load(toc_path)
        toc['toc'], stats = topic_dedup.dedupe_rows(toc.get('toc') or [])
        toc['dedupe'] = stats
        _save(toc_path, _relabel(toc))
        report['toc'] = stats
    skeleton_path = root / 'skeleton.json'
    if skeleton_path.is_file():
        skeleton = _load(skeleton_path)
        skeleton['nodes'], stats = topic_dedup.dedupe_nodes(skeleton.get('nodes') or [])
        _save(skeleton_path, _relabel(skeleton))
        report['skeleton'] = stats
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description='Merge duplicate Step 1 topics and subtopics.')
    parser.add_argument('--subject', action='append', default=[])
    args = parser.parse_args(argv)
    subjects = args.subject or ['polity']
    for subject in subjects:
        print(json.dumps(dedupe_subject(subject), sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
