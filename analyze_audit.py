with open(r'C:\Users\Aksha\AppData\Local\Temp\audit_out.txt', 'r') as f:
    content = f.read()
lines = content.split('\n')
failures = [l for l in lines if 'STRUCTURAL FAILURE' in l or 'AUDIT FAILURE' in l]
print(f'Total failures: {len(failures)}')
from collections import Counter
types = Counter()
other_examples = []
for f in failures:
    if 'number_id does not follow' in f:
        types['bad_number_id_format'] += 1
    elif 'number station does not resolve' in f:
        types['station_does_not_resolve'] += 1
    elif 'VERIFIED number lacks' in f:
        types['verified_lacks_field'] += 1
    elif 'lacks denominator_label' in f:
        types['missing_denominator'] += 1
    elif 'unknown series_break_status' in f:
        types['bad_series_break'] += 1
    elif 'built asset lacks alt text' in f:
        types['asset_lacks_alt'] += 1
    elif 'D2 locked representation lacks' in f:
        types['rep_lacks_difference'] += 1
    elif 'scene requirement uses' in f:
        types['scene_override'] += 1
    elif 'research ingestion incomplete' in f:
        types['research_incomplete'] += 1
    elif 'user story acceptance incomplete' in f:
        types['stories_incomplete'] += 1
    elif 'register rate' in f:
        types['register_rate'] += 1
    elif 'renders at' in f:
        types['svg_font_size'] += 1
    elif 'sentence has' in f:
        types['sentence_length'] += 1
    else:
        types['other'] += 1
        other_examples.append(f[:150])
for t, c in types.most_common():
    print(f'  {t}: {c}')
if other_examples:
    print('  Other examples:')
    for ex in other_examples[:5]:
        print(f'    {ex}')
