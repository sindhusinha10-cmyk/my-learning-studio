"""Validate a small append-only work-item register; identity is not authenticated."""
import json
from pathlib import Path
import sys

ALLOWED = {
    None: {'ACKNOWLEDGED'},
    'ACKNOWLEDGED': {'IN_PROGRESS', 'BLOCKED', 'HANDOFF_PENDING'},
    'IN_PROGRESS': {'BLOCKED', 'RESULT_SUBMITTED', 'HANDOFF_PENDING'},
    'BLOCKED': {'IN_PROGRESS', 'HANDOFF_PENDING'},
    'RESULT_SUBMITTED': {'CHANGES_REQUESTED', 'ACCEPTED', 'HANDOFF_PENDING'},
    'CHANGES_REQUESTED': {'IN_PROGRESS', 'HANDOFF_PENDING'},
    'HANDOFF_PENDING': {'IN_PROGRESS', 'CLOSED_HANDOVER', 'BLOCKED'},
    'ACCEPTED': {'CLOSED'},
    'CLOSED': set(), 'CLOSED_HANDOVER': set(),
}

def validate(data):
    errors = []; ids = set()
    for item in data.get('items', []):
        key = item.get('id')
        if not key or key in ids: errors.append('missing or duplicate id')
        ids.add(key)
        if not item.get('owner') or not item.get('source_message_id') or not item.get('input_ref'):
            errors.append(f'{key}: missing ownership/input/message')
        previous = None
        if not item.get('events'): errors.append(f'{key}: missing events')
        for event in item.get('events', []):
            state = event.get('state')
            if state not in ALLOWED.get(previous, set()): errors.append(f'{key}: invalid transition {previous}->{state}')
            if not event.get('actor') or not event.get('evidence'): errors.append(f'{key}: missing actor/evidence')
            if state == 'RESULT_SUBMITTED' and not event.get('artifacts'): errors.append(f'{key}: result missing artifacts')
            if state in ('ACCEPTED', 'CHANGES_REQUESTED', 'CLOSED'):
                if not event.get('decision_ref'): errors.append(f'{key}: review/closure needs decision')
                if state != 'CLOSED' and event.get('actor') == item.get('owner'): errors.append(f'{key}: self-review')
            if state == 'CLOSED_HANDOVER':
                if not item.get('successor_ids') or not event.get('receiver_ack_ref'):
                    errors.append(f'{key}: handover lacks successor or receiver ACK')
            previous = state
    return errors

if __name__ == '__main__':
    errors = validate(json.loads(Path(sys.argv[1]).read_text()))
    print(json.dumps({'status': 'STRUCTURE_VALID_NOT_AUTHENTICATED' if not errors else 'INVALID', 'errors': errors}, indent=2))
    sys.exit(bool(errors))
