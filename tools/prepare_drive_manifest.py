"""Generate a deterministic local manifest of all staged files ready for one-batch Drive sync.

Read-only with respect to Google Drive: writes MANIFEST-STAGED-CHANGES.md locally
inside staged/ so the Owner can review exact file counts, sizes, and SHA-256 hashes
before approving a single-batch upload.
"""

import hashlib
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGED = HERE.parent
OUT = STAGED / 'MANIFEST-STAGED-CHANGES.md'

SKIP_PARTS = {'__pycache__', 'allure-results', 'allure-report', '.pytest_cache'}


def _sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    files = []
    for p in sorted(STAGED.rglob('*')):
        if not p.is_file():
            continue
        rel = p.relative_to(STAGED)
        if any(part in SKIP_PARTS for part in rel.parts):
            continue
        if rel.name == OUT.name or rel.suffix == '.pyc':
            continue
        files.append((rel.as_posix(), p.stat().st_size, _sha256(p)))

    by_group = {}
    for rel, size, digest in files:
        parts = rel.split('/')
        group = '/'.join(parts[:2]) if len(parts) > 2 else parts[0]
        by_group.setdefault(group, []).append((rel, size, digest))

    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
    total_bytes = sum(s for _, s, _ in files)
    lines = [
        '# Staged Local Changes Manifest',
        '',
        f'- Generated (UTC): `{now}`',
        f'- Total staged files: `{len(files)}`',
        f'- Total size: `{total_bytes:,}` bytes',
        '- Drive upload status: `LOCAL_ONLY_PENDING_OWNER_GO_AHEAD`',
        '',
        '## Summary by Directory Group',
        '',
        '| Group | Files | Bytes |',
        '| --- | ---: | ---: |',
    ]
    for grp in sorted(by_group):
        items = by_group[grp]
        lines.append(f'| `{grp}` | {len(items)} | {sum(s for _, s, _ in items):,} |')

    lines.extend(['', '## File Inventory (SHA-256)', ''])
    for grp in sorted(by_group):
        lines.append(f'### `{grp}`')
        lines.append('')
        for rel, size, digest in by_group[grp]:
            lines.append(f'- `{rel}` ({size:,} bytes, sha256 `{digest[:12]}`)')
        lines.append('')

    OUT.write_text('\n'.join(lines), encoding='utf-8')
    print(f'Wrote {OUT.name}: {len(files)} files across {len(by_group)} groups ({total_bytes:,} bytes)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
