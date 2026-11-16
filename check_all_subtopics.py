import re, os

base = 'subjects/polity/01-blueprints/canonical/part-01/'
subtopics = [
    'ch-01a/subtopics/subtopic-01A.1.md',
    'ch-01a/subtopics/subtopic-01A.2.md',
    'ch-01a/subtopics/subtopic-01A.3.md',
    'ch-01a/subtopics/subtopic-01A.4.md',
    'ch-01a/subtopics/subtopic-01A.5.md',
    'ch-01b/subtopics/subtopic-01B.1.md',
    'ch-01b/subtopics/subtopic-01B.2.md',
    'ch-01b/subtopics/subtopic-01B.3.md',
    'ch-01c/subtopics/subtopic-01C.1.md',
    'ch-01c/subtopics/subtopic-01C.2.md',
    'ch-01c/subtopics/subtopic-01C.3.md'
]

for f in [base + s for s in subtopics]:
    full_path = os.path.join(base, f)
    if not os.path.exists(full_path):
        print(f'MISSING: {f}')
        continue
    with open(full_path, 'r', encoding='utf-8') as fh:
        content = fh.read()
    em = content.count('\u2014')
    en = content.count('\u2013')
    verify = len(re.findall(r'\[VERIFY:[^\]]*\]', content))
    status = re.findall(r'\[STATUS:[^\]]*\]', content)
    title = re.search(r'# Subtopic Atom Blueprint: \[(.*?)\]', content)
    t = title.group(1) if title else 'unknown'
    print(f'{f.split("/")[-1]}: em={em}, en={en}, VERIFY={len(verify)}, STATUS={len(status)} | {t[:60]}')