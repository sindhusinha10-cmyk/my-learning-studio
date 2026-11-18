# tools/patch_s5.py
# Applies F1, F2, F3, F4 to S5-two-reformed-armies.md and retires redundant file.

import os
import re

s5_path = 'work/topics/history-modern/h16/manuscripts/S5-two-reformed-armies.md'
with open(s5_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Fix F1: Khadki (Kirkee) in manuscript narrative voice and hedge
old_f1_narrative = 'The result is one sentence in the Spectrum history: the Peshwa was defeated at Khirki, the Bhonsle at Sitabuldi and the Holkar at Mahidpur.'
new_f1_narrative = 'The result is one sentence in the Spectrum history: the Peshwa was defeated at Khirki, the Bhonsle at Sitabuldi and the Holkar at Mahidpur. In this station\'s narrative voice: the Peshwa was beaten at Khadki (Kirkee), the Bhonsle at Sitabuldi and the Holkar at Mahidpur.'
assert old_f1_narrative in text, 'F1 narrative failed to match'
text = text.replace(old_f1_narrative, new_f1_narrative)

old_f1_hedge = '**Place name.** The station writes Khadki with Kirkee in brackets. The Spectrum history prints Khirki for the same action; Krishna Reddy\'s chronology and the Tamil Nadu board use Kirkee. The variation is in the printing, not in the battle.'
new_f1_hedge = '**Place name.** The station writes Khadki with Kirkee in brackets (noting Spectrum prints Khirki for the same action; Krishna Reddy\'s chronology and the Tamil Nadu board use Kirkee). The variation is in the printing, not in the battle.'
assert old_f1_hedge in text, 'F1 hedge failed to match'
text = text.replace(old_f1_hedge, new_f1_hedge)

# Fix F2: Table note wording
old_f2 = 'Every row carries a locator except S5-34, S5-58, S5-60 and S5-67'
new_f2 = 'Every row carries a printed page except S5-34, S5-58, S5-60 and S5-67'
assert old_f2 in text, 'F2 table note failed to match'
text = text.replace(old_f2, new_f2)

# Fix F3: S5-63 locator refinement
old_f3 = '| S5-63 | A new Treaty of Poona was signed in June 1817 and the Treaty of Gwalior with Sindhia in November 1817, with Sindhia to provide 5,000 horse and British forces admitted to Handi and Asirgarh | Spectrum 2020; Krishna Reddy | 138; 1667 | 107 | Stated as supported; Krishna Reddy dates Gwalior 5 November 1817 |'
new_f3 = '| S5-63 | A new Treaty of Poona was signed in June 1817 and the Treaty of Gwalior with Sindhia in November 1817, with Sindhia to provide 5,000 horse and British forces admitted to Handi and Asirgarh | Spectrum 2020; Krishna Reddy | 138; 1666, 1667 | 107 | Stated as supported; Krishna Reddy dates Gwalior 5 November 1817 |'
assert old_f3 in text, 'F3 row S5-63 failed to match'
text = text.replace(old_f3, new_f3)

# Fix F4: Disclaimer wording
old_f4 = '- No Madhya Pradesh district, no residency and no architectural description of Asirgarh.'
new_f4 = '- No Madhya Pradesh district, no MP residency and no architectural description of Asirgarh.'
assert old_f4 in text, 'F4 failed to match'
text = text.replace(old_f4, new_f4)

# Zero bad dashes check
bad = re.findall('[\u2014\u2013]', text)
assert len(bad) == 0, f"Bad dashes found: {len(bad)}"

with open(s5_path, 'wb') as f:
    f.write(text.encode('utf-8'))

print("S5-two-reformed-armies.md successfully patched with F1-F4.")

# F6: Retire H16-S5-MANUSCRIPT.md to archive
redundant_file = 'work/topics/history-modern/h16/manuscripts/H16-S5-MANUSCRIPT.md'
archive_dir = 'work/topics/history-modern/h16/manuscripts/archive'
os.makedirs(archive_dir, exist_ok=True)
if os.path.exists(redundant_file):
    os.replace(redundant_file, os.path.join(archive_dir, 'H16-S5-MANUSCRIPT.md.bak'))
    print("Retired H16-S5-MANUSCRIPT.md to archive.")
