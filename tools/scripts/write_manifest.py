import hashlib

headers = [
    'resource_id','deposit_status','file_path','file_sha256','title','author',
    'publisher','edition','publication_year','isbn','page_count','ocr_status',
    'ocr_sample_pages','chapter_map_status','permitted_use','primary_display_range',
    'source_class','reviewer','last_verified','notes'
]

TAB = '\t'
NL = '\n'

books = [
    ('ER-01', 'economy/resource/1. Drishti_Indian_Economy.pdf', 'Drishti IAS Indian Economy', 'Drishti IAS', 'Drishti IAS Publications', '274'),
    ('ER-02', 'economy/resource/EF7_HDT_MicroEconomics_PCB9.pdf', 'MicroEconomics Handout (PCB9)', 'Mrunal', 'Mrunal', '29'),
    ('ER-03', 'economy/resource/Economics By Afreen Ma\'am.pdf', 'Economics', "Afreen Ma'am", 'NOT_ASSESSED', '89'),
    ('ER-04', 'economy/resource/Economics_NCERT_Class_X__Economics_Understanding_Economic_Development_with_anno.pdf', 'NCERT Class X: Understanding Economic Development', 'NCERT', 'NCERT', '44'),
    ('ER-05', 'economy/resource/Economics_Updated_Notes_by_Afreen Mam(@yoursmahboob).pdf', 'Economics Study Notes (Afreen Mam, updated series)', 'Afreen Mam', 'NOT_ASSESSED', '89'),
    ('ER-06', 'economy/resource/FAQ_MASTERFILE_PCB5_Mrunal_Economy.pdf', 'Mrunal Economy FAQ Masterfile (PCB5)', 'Mrunal', 'Mrunal', '321'),
    ('ER-07', 'economy/resource/General Studies for Civil Services Preliminary Examination Vol II Indian Polity and Economy by Edgar Thorpe, Showick Thorpe (z-lib.org).pdf', 'Thorpe & Thorpe: Indian Polity and Economy', 'Edgar Thorpe, Showick Thorpe', 'Pearson', '505'),
    ('ER-08', 'economy/resource/Indian Economy for Civil Services, Universities and Other Examinations by Ramesh Singh (z-lib.org).pdf', 'Indian Economy for Civil Services', 'Ramesh Singh', 'McGraw Hill', '800'),
    ('ER-09', 'economy/resource/Indian Economy Principles, Policies and Progress by Srirangam Sri Ram (z-lib.org).pdf', 'Indian Economy: Principles, Policies and Progress', 'Srirangam Sri Ram', 'NOT_ASSESSED', '528'),
    ('ER-10', 'economy/resource/Indian Economy Quick Revision (for Competitive Exams) (AKS IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf', 'AKS IAS Indian Economy Quick Revision', 'AKS IAS', 'AKS IAS', '46'),
    ('ER-11', 'economy/resource/OnlyIAS - PRAHAAR - Economy.pdf', 'OnlyIAS PRAHAAR: Economy', 'OnlyIAS', 'OnlyIAS', '188'),
    ('ER-12', 'economy/resource/Sankarganesh - Indian Economy - Key Concepts.pdf', 'Indian Economy: Key Concepts', 'Sankarganesh Karuppiah', 'NOT_ASSESSED', '102'),
    ('ER-13', 'economy/resource/The Indian Economy by Sanjiv Verma (z-lib.org).pdf', 'The Indian Economy', 'Sanjiv Verma', 'Unique Publishers', '350'),
    ('ER-14', 'economy/resource/VISION IAS MAINS 365 ECONOMY 2020.pdf', 'Vision IAS Mains 365 Economy', 'Vision IAS', 'Vision IAS', '149'),
]

lines = [TAB.join(headers)]
for bid, path, title, author, pub, pages in books:
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    row = [
        bid, 'DEPOSITED', path, sha, title, author, pub,
        'NOT_ASSESSED', 'NOT_ASSESSED', 'NOT_ASSESSED', pages,
        'COMPLETED', 'NOT_ASSESSED', 'NOT_STARTED', 'EDUCATIONAL_RESEARCH',
        '01-04', 'CANONICAL_TEXTBOOK', 'UNASSIGNED', '2026-11-02',
        'Deposited from source lock WU-E0'
    ]
    lines.append(TAB.join(row))

open('economy/research/RESOURCE-MANIFEST-01.tsv', 'w', encoding='utf-8').write(NL.join(lines) + NL)
print('Manifest written. Rows:', len(lines) - 1)
