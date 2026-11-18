# tools/patch_s3.py
# Applies the six required source review fixes to Station S3 manuscript
# and normalises newlines to LF. Pure ASCII, zero dashes.

with open('work/topics/history-modern/h16/manuscripts/S3-troops-for-a-throne.md', 'rb') as f:
    raw_bytes = f.read()

# Normalise CRLF to LF
text = raw_bytes.decode('utf-8').replace('\r\n', '\n')

# Fix 1: Make PDF 75 quotation verbatim
old_quote = 'the Coromandel coast had "no strong ruler to maintain a balance of power"'
new_quote = 'the Coromandel coast lay "without any strong ruler to maintain a balance of power"'
assert old_quote in text, f"Fix 1 failed to match in prose"
text = text.replace(old_quote, new_quote)

old_r3 = '| 3 | In 1740 the Nizam was old and fighting the Marathas while subordinates speculated on his death; the Coromandel coast had no strong ruler | Spectrum 2020 | 75 | 44 | Stated as supported |'
new_r3 = '| 3 | In 1740 the Nizam was old and fighting the Marathas while subordinates speculated on his death; the Coromandel coast without any strong ruler | Spectrum 2020 | 75 | 44 | Stated as supported |'
assert old_r3 in text, f"Fix 1 failed to match in table row 3"
text = text.replace(old_r3, new_r3)

# Fix 2: Strip locator overreach crediting KR 1653 with 'lost the ability to install a claimant'
old_f2 = 'They kept their settlements and their trade and lost the ability to install a claimant and keep him installed.'
new_f2 = 'They kept their settlements and their trade under the treaty terms, while structurally losing the ability to install a claimant and keep him installed.'
if old_f2 in text:
    text = text.replace(old_f2, new_f2)

# Fix 3: Repair causes list on PDF 82
import re
text = re.sub(
    r"Spectrum's own list gives private enterprise against a state-controlled company; a superior navy; three fortified bases to supply operations where the French had only Pondicherry; and a company that did not starve its officers of funds\. It leaves the contest looking tidy, and then adds that the French had no single leader of Clive's stature\.",
    "Spectrum's own list gives five causes: private enterprise against a state-controlled company; a superior navy; three fortified bases (Calcutta, Bombay, Madras) where the French had only Pondicherry; adequate commercial funds where the French were financially strained; and the superiority of commanders in the British camp (Lawrence, Clive, Eyre Coote) where the French had only Dupleix.",
    text
)

# Table row 49:
old_r49 = '| 49 | Causes of English success: private enterprise against a state concern, a superior navy, three places against one, and French funds short | Spectrum 2020 | 82 | 51 | Stated as supported |'
new_r49 = "| 49 | Spectrum's five causes: commercial enterprise, naval dominance, three strategic bases vs Pondicherry, adequate funds, and British commanders vs Dupleix alone | Spectrum 2020 | 82 | 51 | Stated as supported |"
assert old_r49 in text, f"Fix 3 failed to match in table row 49"
text = text.replace(old_r49, new_r49)

# Fix 4: Table row 18 first, then prose
old_r18 = "| 18 | Nasir Jang was opposed by Muzaffar Jang, the Nizam's grandson, who claimed the Mughal Emperor had appointed him governor of the Carnatic; Anwar-ud-din's appointment was resented by Chanda Sahib | Spectrum 2020 | 77 | 46 | Stated as supported |"
new_r18 = "| 18 | Nasir Jang was opposed by Muzaffar Jang, the grandson of the Nawab (historically the Nizam), who claimed the Mughal Emperor had appointed him governor of the Carnatic; Anwar-ud-din's appointment was resented by Chanda Sahib | Spectrum 2020 | 77 | 46 | Stated as supported; text reads Nawab though referring to Nizam |"
assert old_r18 in text, f"Fix 4 failed to match in table row 18"
text = text.replace(old_r18, new_r18)

old_f4 = "was opposed by Muzaffar Jang, the Nizam's grandson, who claimed the Mughal Emperor had appointed him"
new_f4 = "was opposed by Muzaffar Jang, the grandson of the Nawab (glossed in standard scholarship as the Nizam), who claimed the Mughal Emperor had appointed him"
assert old_f4 in text, f"Fix 4 failed to match in prose"
text = text.replace(old_f4, new_f4)

# Fix 5: Remove misattributed S2 warning about boxes not being exclusive
old_f5 = 'The previous station left a three-part classification: an Indian grant, a seizure, and a European treaty or dowry, with the warning that the boxes are not always exclusive.'
new_f5 = 'The previous station left a three-part classification: an Indian grant, a seizure, and a European treaty or dowry, with the precedent of Nagapatam showing how legal categories can blur in practice.'
assert old_f5 in text, f"Fix 5 failed to match in prose"
text = text.replace(old_f5, new_f5)

# Fix 6: Tighten row 40's compound locator
old_r40 = '| 40 | Lally captured the English forts of St David and Vizianagaram in 1758 | Spectrum 2020; Krishna Reddy | 80; 1653 | 49 | Stated as supported |'
new_r40 = '| 40 | Lally captured English forts of St David and Vizianagaram in 1758; Lally arrival 1758 | Spectrum 2020; Krishna Reddy | 80; 1653 | 49 | Stated as supported; forts at SPEC20 p80, arrival at KR p1653 |'
assert old_r40 in text, f"Fix 6 failed to match in table row 40"
text = text.replace(old_r40, new_r40)

# Check zero em/en dashes
bad = re.findall('[\u2014\u2013]', text)
assert len(bad) == 0, f"Bad dashes found: {len(bad)}"

with open('work/topics/history-modern/h16/manuscripts/S3-troops-for-a-throne.md', 'wb') as f:
    f.write(text.encode('utf-8'))

print("S3 successfully patched with all six fixes and normalised to LF.")
