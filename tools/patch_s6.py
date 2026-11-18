# tools/patch_s6.py
# Applies F1, F2, F3, F4 to S6-treaty-and-annexation.md and normalises to LF. Pure ASCII.

import re

s6_path = 'work/topics/history-modern/h16/manuscripts/S6-treaty-and-annexation.md'
with open(s6_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Fix F1: Prose attribution of Sobraon hardest-fought to Krishna Reddy
old_f1_prose = 'At Sobraon on 10 February 1846 they were defeated again, and the Spectrum history calls Sobraon one of the hardest fought battles in Indian history.'
new_f1_prose = 'At Sobraon on 10 February 1846 they were defeated again, and Krishna Reddy calls Sobraon one of the hardest fought battles in Indian history.'
assert old_f1_prose in text, 'F1 prose failed to match'
text = text.replace(old_f1_prose, new_f1_prose)

old_f1_row = '| S6-40 | The Sikhs were defeated at Aliwal on 28 January 1846 and at Sobraon on 10 February 1846, the second being among the hardest fought battles in Indian history | Spectrum 2020; Krishna Reddy | 148; 1668 | 117 | Stated as supported |'
new_f1_row = '| S6-40 | The Sikhs were defeated at Aliwal on 28 January 1846 and at Sobraon on 10 February 1846, the second characterized by Krishna Reddy as among the hardest fought battles in Indian history | Spectrum 2020; Krishna Reddy | 148; 1668 | 117 | Stated as supported; dates from Spectrum, hardest-fought characterization from Krishna Reddy |'
assert old_f1_row in text, 'F1 row S6-40 failed to match'
text = text.replace(old_f1_row, new_f1_row)

# Fix F2: S6-35 and S6-36 cause handling
old_f2_35 = '| S6-35 | The causes of the first war were the anarchy after Ranjit Singh, the suspicions raised in the Sikh army by the Company\'s campaigns and the annexation of Sindh, and the increase of English troops near the border | Spectrum 2020 | 148 | 117 | Stated as supported |'
new_f2_35 = '| S6-35 | The causes of the first war were the anarchy after Ranjit Singh, the suspicions raised in the Sikh army by the Company\'s campaigns and the annexation of Sindh, and the increase of English troops near the border | Spectrum 2020; Krishna Reddy | 148; 1668 | 117 | Stated as supported; Spectrum gives causes, Krishna Reddy corroborates Sindh 1843 |'
assert old_f2_35 in text, 'F2 row S6-35 failed to match'
text = text.replace(old_f2_35, new_f2_35)

old_f2_36 = '| S6-36 | Spectrum traces the suspicions of the Sikh army to the Company\'s military campaigns of that period, which it dates to 1841, the year it also prints for the annexation of Sindh; the same book dates the annexation of Sindh to 1843 | Spectrum 2020 | 148, 144 | 117, 113 | Source conflict internal to one book: the station names Sindh alone and gives no year for it in this list |'
new_f2_36 = '| S6-36 | Spectrum traces the suspicions of the Sikh army to the Company\'s military campaigns of that period, which it dates to 1841, the year it also prints for the annexation of Sindh; the same book dates the annexation of Sindh to 1843 | Spectrum 2020 | 148, 144 | 117, 113 | Source conflict internal to one book: the station follows the same book\'s 1843 date for Sindh and drops Gwalior, uncarried here |'
assert old_f2_36 in text, 'F2 row S6-36 failed to match'
text = text.replace(old_f2_36, new_f2_36)

# Fix F3: Preamble wording
old_f3 = 'Krishna Reddy\'s printed page numbers are not visible in the extracted text and are left blank, as are those of the Tamil Nadu board and Udaan.'
new_f3 = 'Krishna Reddy\'s printed page numbers are not visible in the extracted text and are left blank. Tamil Nadu Board carries two-up printed page 53 and Udaan carries printed page 97.'
assert old_f3 in text, 'F3 preamble failed to match'
text = text.replace(old_f3, new_f3)

# Fix F4: S6-01 locator refinement
old_f4 = '| S6-01 | In 1807 Lord Minto sent Metcalfe to Lahore, Elphinstone to Kabul and Malcolm to Teheran; Metcalfe\'s alliance offer failed over the cis-Sutlej question | Spectrum 2020 | 146 | 115 | Stated as supported |'
new_f4 = '| S6-01 | In 1807 Lord Minto sent Metcalfe to Lahore, Elphinstone to Kabul and Malcolm to Teheran; Metcalfe\'s alliance offer failed over the cis-Sutlej question | Spectrum 2020 | 141, 146 | 110, 115 | Stated as supported; Metcalfe at p146, Kabul and Teheran missions at p141 |'
assert old_f4 in text, 'F4 row S6-01 failed to match'
text = text.replace(old_f4, new_f4)

# Zero bad dashes check
bad = re.findall('[\u2014\u2013]', text)
assert len(bad) == 0, f"Bad dashes found: {len(bad)}"

# Normalise LF
text = text.replace('\r\n', '\n')

with open(s6_path, 'wb') as f:
    f.write(text.encode('utf-8'))

print("S6 successfully patched with F1-F4 and normalised to LF.")
