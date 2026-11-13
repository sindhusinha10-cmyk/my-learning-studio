#!/usr/bin/env python3
"""Validate a pilot chapter source map's structure, not its factual truth.

The catalog is JSON, a YAML 1.2 subset, so no third-party parser is required.
"""
import argparse
import csv
import json
from pathlib import Path
import sys

REQUIRED = {'atom_id', 'concept', 'source_id', 'location', 'status',
            'observed_contribution', 'next_action'}
STATUSES = {'covered', 'partial', 'not examined', 'absent in examined range', 'not applicable'}


def validate(catalog_path, matrix_path, root):
    errors = []
    try:
        catalog = json.loads(Path(catalog_path).read_text(encoding='utf-8'))
        sources = catalog['sources']
        if not isinstance(sources, list) or not sources:
            raise ValueError('sources must be a nonempty list')
        ids = set()
        for source in sources:
            sid = source.get('id', '').strip()
            if not sid or sid in ids:
                errors.append(f'missing or duplicate source ID: {sid}')
            ids.add(sid)
            if not source.get('title') or not source.get('access'):
                errors.append(f'{sid}: title and access are required')
            local = source.get('path')
            if not local and not source.get('url'):
                errors.append(f'{sid}: path or URL required')
            if local and not (Path(root) / local).is_file():
                errors.append(f'{sid}: local source does not exist: {local}')
        with Path(matrix_path).open(encoding='utf-8', newline='') as stream:
            reader = csv.DictReader(stream)
            if not reader.fieldnames or not REQUIRED.issubset(reader.fieldnames):
                return errors + ['missing required matrix headers']
            rows = list(reader)
        if not rows:
            errors.append('matrix has no data rows')
        seen = set()
        for number, row in enumerate(rows, start=2):
            if any(not (row.get(key) or '').strip() for key in REQUIRED):
                errors.append(f'row {number}: every required field must be nonempty')
            if row.get('source_id') not in ids:
                errors.append(f'row {number}: unknown source ID')
            if row.get('status') not in STATUSES:
                errors.append(f'row {number}: invalid status')
            key = (row.get('atom_id'), row.get('concept'), row.get('source_id'), row.get('location'))
            if key in seen:
                errors.append(f'row {number}: duplicate coverage record')
            seen.add(key)
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        errors.append(f'cannot read source map: {exc}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('catalog')
    parser.add_argument('matrix')
    parser.add_argument('--root', default='.')
    args = parser.parse_args()
    errors = validate(args.catalog, args.matrix, args.root)
    if errors:
        for error in errors:
            print('ERROR:', error, file=sys.stderr)
        return 1
    print('PASS: structure only; source claims and coverage still require independent review')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
