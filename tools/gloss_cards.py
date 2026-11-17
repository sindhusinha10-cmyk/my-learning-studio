#!/usr/bin/env python3
"""SPENT, 26 October 2026. the gloss patcher was written against the pre-split section ids
(s1-2, s1-3 and so on) and has already been applied. The chapter was recut into three parts
and those ids are now aliases, so this script is kept as a record of what it did and not as
a tool. The old to new map is polity/work/01/36-section-map.csv.
"""
"""Put a Hindi gloss line on each of the fourteen cards.

The body of the chapter is English with Hindi for the key term, which is what a
Hindi medium candidate reads and what a Hindi paper expects to see spelled. The
cards were the one place without it. This writes one line into every card,
keyed by its data-card attribute, and is idempotent: a card that already carries
class="hi" is skipped.
"""
import os
import os
import re
import sys

if not os.path.exists('polity/book/src/01b-company-rule.html'):
    sys.exit('run this from the repository root, and note that it is spent: see the header')

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, '..', 'polity', 'book', 'src')
FILES = ['01a-historical-background.html', '01b-crown-rule.html']

GLOSS = {
    's1-2': 'नियंत्रक अधिनियम · गवर्नर जनरल · परिषद · उच्चतम न्यायालय · निजी व्यापार',
    's1-3': 'समझौता अधिनियम · अपीलीय क्षेत्राधिकार · राजस्व · न्यायिक व्यवस्था',
    's1-4': 'बोर्ड ऑफ कंट्रोल · संयुक्त शासन · गुप्त परिषद · व्यापारिक एकाधिकार',
    's1-5': 'चार्टर नवीनीकरण · राजस्व प्रशासन · व्यय पर नियंत्रण · स्थायी निपटान',
    's1-7': 'एकाधिकार की समाप्ति · धार्मिक तटस्थता · शिक्षा अनुदान · मिशनरी',
    's1-8': 'केंद्रीयकरण · भारत का गवर्नर जनरल · विधान परिषद · खुली प्रतिस्पर्धा',
    's1-9': 'विधायी कार्य का पृथक्करण · खुली प्रतियोगिता · स्थायी सेवा · परीक्षा',
    's1-10': 'सत्ता हस्तांतरण · भारत सचिव · वायसराय · देशी रियासतें · महाभियोग',
    's1-11': 'गैर-सरकारी सदस्य · पोर्टफोलियो प्रणाली · कानून बनाने की शक्ति · बजट',
    's1-12': 'बजट पर चर्चा · प्रश्न पूछने का अधिकार · अप्रत्यक्ष चुनाव · नामांकन',
    's1-13': 'पृथक निर्वाचन · सांप्रदायिक प्रतिनिधित्व · साम्प्रदायिकता · सुरक्षा',
    's1-14': 'द्वैध शासन · हस्तांतरित विषय · आरक्षित विषय · केंद्रीय विधानमंडल',
    's1-17': 'प्रांतीय स्वायत्तता · संघीय संरचना · तीन सूचियाँ · मताधिकार · अल्पसंख्यक',
    's1-18': 'स्वतंत्रता · विभाजन · प्रभुत्व · सीमा आयोग · संविधान सभा',
}


def patch(path):
    s = open(path, encoding='utf-8').read()
    n = 0
    for sid, gloss in GLOSS.items():
        m = re.search(r'data-card="%s"' % re.escape(sid), s)
        if not m:
            continue
        close = s.find('</div>', m.end())
        if close < 0:
            continue
        block = s[m.end():close]
        if 'class="hi"' in block:
            continue
        line = f'\n<p class="hi"><b>हिंदी में</b> · {gloss}</p>\n'
        s = s[:close] + line + s[close:]
        n += 1
    open(path, 'w', encoding='utf-8').write(s)
    return n


if __name__ == '__main__':
    for f in FILES:
        print(f, patch(os.path.join(BASE, f)), 'cards glossed')
