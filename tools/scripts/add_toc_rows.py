import hashlib

TAB = '\t'
NL = '\n'

toc_path = 'economy/research/BOOK-TOC-COVERAGE-LEDGER-01.tsv'
toc_lines = open(toc_path, encoding='utf-8').read().split(NL)
headers = toc_lines[0].split(TAB)
hdr_idx = {h: i for i, h in enumerate(headers)}

# Add ER-15 through ER-18 rows
new_rows = [
    ('BK-SLOT-15', 'BOOK_SLOT', 'ER-15', 'DEPOSITED', 'economy/resource/Indian Economy (Vivek Singh) (z-library.sk, 1lib.sk, z-lib.sk).pdf',
     'cf918e7e600789cac608601927509c5975148341220a95cfcd72046fabc54d34', 'Indian Economy', 'Vivek Singh', 'NOT_ASSESSED', 'NOT_ASSESSED', '', '', '',
     '', '', '', 'NOT_ASSESSED', 'PENDING', 'Added per Decision D4 supplementary books. TOC extraction pending.'),
    ('BK-SLOT-16', 'BOOK_SLOT', 'ER-16', 'DEPOSITED', 'economy/resource/PMF IAS Economic Geography \u2013 Mineral Resources (PMF IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf',
     'c1f237b4c91a7a0c0b09691fe36350133b081bbb9009d46fe6de1fcc50730c2a', 'PMF IAS Economic Geography \u2013 Mineral Resources', 'PMF IAS', 'NOT_ASSESSED', 'NOT_ASSESSED', '', '', '',
     '', '', '', 'NOT_ASSESSED', 'PENDING', 'Added per Decision D4 supplementary books. TOC extraction pending.'),
    ('BK-SLOT-17', 'BOOK_SLOT', 'ER-17', 'DEPOSITED', 'economy/resource/UPSC Wallah Economics-I (UPSC Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf',
     '5138343c8eab667c70c28ffab900ce16247825b381632d009dad58e011f420ca', 'UPSC Wallah Economics-I', 'UPSC Wallah', 'NOT_ASSESSED', 'NOT_ASSESSED', '', '', '',
     '', '', '', 'NOT_ASSESSED', 'PENDING', 'Added per Decision D4 supplementary books. TOC extraction pending.'),
    ('BK-SLOT-18', 'BOOK_SLOT', 'ER-18', 'DEPOSITED', 'economy/resource/UPSC Wallah Economics-II (UPSC Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf',
     'd91e8b3eb112a2715205c754b1b4810ead03adaf0c18655fd0e0067b73aed4f6', 'UPSC Wallah Economics-II', 'UPSC Wallah', 'NOT_ASSESSED', 'NOT_ASSESSED', '', '', '',
     '', '', '', 'NOT_ASSESSED', 'PENDING', 'Added per Decision D4 supplementary books. TOC extraction pending.'),
]

for row in new_rows:
    toc_lines.append(TAB.join(row))

open(toc_path, 'w', encoding='utf-8').write(NL.join(toc_lines) + NL)
print('TOC ledger updated. Total rows:', len(toc_lines) - 1)
