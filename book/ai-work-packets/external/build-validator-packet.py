#!/usr/bin/env python3
"""Build a standalone, content-bearing external audit packet from tracked HTML."""
from pathlib import Path
import hashlib
import subprocess

ROOT = Path(__file__).resolve().parents[3]
DIR = ROOT / 'book/ai-work-packets/external'
OUTPUT = DIR / 'INDEPENDENT-VALIDATOR-FULL-PACKET.md'
INSTRUCTIONS = DIR / 'VALIDATOR-PACKET-INSTRUCTIONS.md'
REPORT = ROOT / 'economy/work/AUDITOR2-KILO-COMPREHENSIVE-RETURN-D887BAF-01.md'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fence(text):
    # Longer than every run of backticks in input, so original source remains intact.
    import re
    longest = max((len(m.group()) for m in re.finditer(r'`+', text)), default=0)
    return '`' * max(3, longest + 1)


def main():
    files = sorted((ROOT / 'economy/book/src').glob('*.html'))
    files += sorted((ROOT / 'language/english/book/src').glob('*.html'))
    if not files or not REPORT.is_file():
        raise SystemExit('Missing source HTML or prior report; refusing incomplete packet')
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    status = subprocess.check_output(['git', 'status', '--porcelain', '--'] +
                                     [str(p.relative_to(ROOT)) for p in files + [REPORT, INSTRUCTIONS]],
                                     cwd=ROOT, text=True).strip()
    result = [INSTRUCTIONS.read_text(encoding='utf-8'),
              '\n# Snapshot manifest\n\n',
              f'Baseline repository revision: `{revision}`.\n\n',
              'The byte hashes below identify actual included files, including any local modifications; '
              'the revision alone does not establish their content. Original source is quoted verbatim '
              'in fenced blocks. The audit report is historical and may describe an earlier revision. '
              'This packet does not contain the external books, official syllabus, source pages, '
              'exam papers, keys, browser renders or PDF proofs.\n\n',
              f'Source-file working-tree status at generation: `{status or "clean"}`.\n\n',
              '| File | Bytes | SHA-256 |\n|---|---:|---|\n']
    for path in files + [REPORT]:
        data = path.read_bytes()
        result.append(f'| `{path.relative_to(ROOT).as_posix()}` | {len(data)} | `{digest(data)}` |\n')
    result.append('\n# Supplied teaching content\n\n')
    for path in files:
        data = path.read_text(encoding='utf-8')
        marker = fence(data)
        result.append(f'\n## File: `{path.relative_to(ROOT).as_posix()}`\n\n'
                      f'{marker}html\n{data}' + ('' if data.endswith('\n') else '\n') + f'{marker}\n')
    text = REPORT.read_text(encoding='utf-8')
    marker = fence(text)
    result.append(f'\n# Historical independent Economy audit, for verification\n\n'
                  f'Path: `{REPORT.relative_to(ROOT).as_posix()}`\n\n'
                  f'{marker}text\n{text}' + ('' if text.endswith('\n') else '\n') + f'{marker}\n')
    OUTPUT.write_text(''.join(result), encoding='utf-8')
    print(f'Wrote {OUTPUT.relative_to(ROOT)} with {len(files)} HTML files; {OUTPUT.stat().st_size} bytes')


if __name__ == '__main__':
    main()
