#!/usr/bin/env python3
"""Inspect and update a local chapter work plan. Statuses are human assertions, not certification."""
import argparse
import json
from pathlib import Path
import sys
import tempfile
import os
from chapter_handoff import HandoffError, inside

STATUSES = {'todo', 'active', 'waiting', 'blocked', 'done'}


def load(root, file):
    path = inside(root, file, must_exist=True)
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        if data['version'] != 1 or not data['subject'] or not data['chapter'] or not data['owner']:
            raise ValueError('invalid plan identity')
        steps = data['steps']
        if not isinstance(steps, list) or not steps:
            raise ValueError('steps must be a nonempty list')
        ids = set()
        for step in steps:
            if not all(isinstance(step.get(k), str) and step[k].strip() for k in ('id', 'action', 'status')):
                raise ValueError('step requires id, action and status')
            if step['id'] in ids or step['status'] not in STATUSES:
                raise ValueError('duplicate step ID or invalid status')
            ids.add(step['id'])
            note = step.get('note', '')
            if not isinstance(note, str):
                raise ValueError('step note must be a string')
            if step['status'] in {'done', 'waiting', 'blocked'} and not note.strip():
                raise ValueError('done, waiting and blocked steps require a note')
            evidence = step.get('evidence', [])
            if not isinstance(evidence, list) or any(not isinstance(x, str) for x in evidence):
                raise ValueError('evidence must be a list of paths')
            if step['status'] == 'done' and not evidence:
                raise ValueError('done requires at least one evidence file')
            for item in evidence:
                inside(root, item, must_exist=True)
        validate_dependencies(data)
        return path, data
    except (KeyError, TypeError, ValueError, OSError) as exc:
        raise HandoffError(f'invalid plan: {exc}') from exc


def validate_dependencies(data):
    steps = {step['id']: step for step in data['steps']}
    graph = {}
    for step in data['steps']:
        dependencies = step.get('depends_on', [])
        if (not isinstance(dependencies, list) or
                any(not isinstance(d, str) or not d for d in dependencies) or
                len(set(dependencies)) != len(dependencies)):
            raise HandoffError('dependencies must be a list of unique step IDs')
        if any(d not in steps for d in dependencies):
            raise HandoffError(f"unknown dependency for {step['id']}")
        graph[step['id']] = dependencies
    visiting, visited = set(), set()
    def visit(node):
        if node in visiting:
            raise HandoffError('dependency cycle')
        if node in visited:
            return
        visiting.add(node)
        for dependency in graph[node]:
            visit(dependency)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)
    for step in data['steps']:
        if step['status'] == 'done' and any(steps[d]['status'] != 'done' for d in graph[step['id']]):
            raise HandoffError(f"done step {step['id']} has an unfinished dependency")


def unmet_dependencies(data, step):
    statuses = {item['id']: item['status'] for item in data['steps']}
    return [d for d in step.get('depends_on', []) if statuses[d] != 'done']


def next_actions(data):
    ready = [s for s in data['steps'] if s['status'] in {'active', 'todo'} and not unmet_dependencies(data, s)]
    paused = [s for s in data['steps'] if s['status'] in {'waiting', 'blocked'}]
    return ready, paused


def deferred_actions(data):
    return [(s, unmet_dependencies(data, s)) for s in data['steps']
            if s['status'] in {'active', 'todo'} and unmet_dependencies(data, s)]


def update(root, file, step_id, status, note, evidence):
    path, data = load(root, file)
    if status not in STATUSES:
        raise HandoffError('invalid status')
    step = next((s for s in data['steps'] if s['id'] == step_id), None)
    if step is None:
        raise HandoffError('step not found')
    if status in {'done', 'waiting', 'blocked'} and not note.strip():
        raise HandoffError('this status requires a note')
    if status == 'done' and not evidence:
        raise HandoffError('done requires evidence files')
    for item in evidence:
        inside(root, item, must_exist=True)
    step.update(status=status, note=note, evidence=evidence)
    validate_dependencies(data)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as out:
        temporary = out.name
        json.dump(data, out, indent=2, ensure_ascii=False)
        out.write('\n')
    try:
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.')
    sub = parser.add_subparsers(dest='command', required=True)
    for command in ('next', 'validate', 'set'):
        sub.add_parser(command).add_argument('plan')
    change = sub.choices['set']
    change.add_argument('--step', required=True)
    change.add_argument('--status', required=True, choices=sorted(STATUSES))
    change.add_argument('--note', default='')
    change.add_argument('--evidence', action='append', default=[])
    args = parser.parse_args(argv)
    try:
        if args.command == 'set':
            update(args.root, args.plan, args.step, args.status, args.note, args.evidence)
            print('Recorded. A status is an owner assertion, not independent verification.')
        else:
            _, data = load(args.root, args.plan)
            if args.command == 'validate':
                print('Plan structure and referenced evidence files are valid; content is not verified.')
            else:
                ready, paused = next_actions(data)
                print(f"{data['subject']} / {data['chapter']} / owner: {data['owner']}")
                print('Ready work (declared dependencies only):')
                for s in ready:
                    print(f"- [{s['status']}] {s['id']}: {s['action']}")
                if not ready:
                    print('- none')
                print('Deferred by unfinished dependencies:')
                deferred = deferred_actions(data)
                for s, dependencies in deferred:
                    print(f"- {s['id']}: {', '.join(dependencies)}")
                if not deferred:
                    print('- none')
                print('Waiting or blocked:')
                for s in paused:
                    print(f"- [{s['status']}] {s['id']}: {s['note']}")
                if not paused:
                    print('- none')
        return 0
    except (HandoffError, OSError, ValueError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
