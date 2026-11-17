"""TR-04 frozen tests for chronology, dispute disclosure and radial-card geometry."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / 'history/book/src'
BOOK = ROOT / 'history/book'


def chapter(n):
    return next(SRC.glob(n + '-*.html')).read_text(encoding='utf-8')


def card_boxes(text):
    svg = re.search(r'<svg\b.*?</svg>', text, re.S).group()
    return [(*map(int, m.groups()), 50) for m in re.finditer(
        r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="50" rx="8"', svg)]


class HistoryAuditTests(unittest.TestCase):
    def test_h07_tradition_and_chronology_visible_and_twin(self):
        s = chapter('07')
        svg, rest = s.split('</svg>', 1)
        self.assertTrue('TRADITION' in svg, 'tradition label absent')
        self.assertTrue('sixth century' in svg, 'chronology missing in SVG')
        self.assertTrue('not a verified contemporary court' in rest, 'chronology missing from twin')
        self.assertTrue('Varahamihira' in rest)
        self.assertNotIn('where these nine gems flourished', s)

    def test_h11_fig_and_twin_flag_folklore(self):
        s = chapter('11')
        svg, rest = s.split('</svg>', 1)
        self.assertTrue('folklore' in svg.lower(), 'folklore label missing from SVG')
        self.assertTrue('historicity is unverified' in rest, 'historicity missing from caption/twin')
        self.assertNotIn('Internal Affairs &amp; Satirical Counterpart to Birbal', s)

    def test_h26_discloses_both_pib_dates_everywhere(self):
        s = chapter('26')
        self.assertTrue('PRID=1756123' in s, '2021 PIB citation missing')
        self.assertTrue('PRID=2189915' in s, '2025 PIB citation missing')
        self.assertTrue('1857 or 1858' in s, 'conflicting years not disclosed')
        self.assertNotIn('18 September 1858</strong> (per official', s)
        self.assertNotIn('cannon martyrdom 18 September 1858,', s)
        self.assertNotIn('18 Sept 1858 · Purwa', s)
        self.assertNotIn('Jabalpur (18 September 1858)', s)

    def test_cards_do_not_overlap(self):
        for n in ('07', '11'):
            cards = card_boxes(chapter(n))
            self.assertEqual(len(cards), 9, n)
            for i, (x,y,w,h) in enumerate(cards):
                for a,b,c,d in cards[i+1:]:
                    self.assertFalse(x < a+c and a < x+w and y < b+d and b < y+h,
                                     f'{n}: overlapping cards {(x,y,w,h)} and {(a,b,c,d)}')

    def test_source_and_distribution_parity(self):
        for n in ('07', '11', '13', '25', '26', '27', '28'):
            p = next(SRC.glob(n+'-*.html'))
            self.assertEqual(p.read_bytes(), (BOOK / p.name).read_bytes())


if __name__ == '__main__':
    unittest.main()
