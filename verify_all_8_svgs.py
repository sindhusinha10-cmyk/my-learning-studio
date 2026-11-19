import xml.etree.ElementTree as ET
import os

svg_dir = r'C:\Users\AkshatSinha\Documents\avd\mppsc avd\history\assets\svg'
files = [
    'svg-h17-img-01-shankar-shah.svg',
    'svg-h17-img-02-rani-avantibai.svg',
    'svg-h17-img-03-saadat-khan-indore.svg',
    'svg-h17-img-04-tatya-tope.svg',
    'svg-h17-img-05-gwalior-fort.svg',
    'svg-h20-img-01-jhanda-satyagraha.svg',
    'svg-h20-img-02-charan-paduka.svg',
    'svg-h20-img-03-jungle-satyagraha.svg'
]

for name in files:
    path = os.path.join(svg_dir, name)
    if not os.path.exists(path):
        print(name + ': NOT FOUND')
        continue
    with open(path, 'rb') as fp:
        content = fp.read()
    xml_decl = b'<?xml version="1.0" encoding="UTF-8"?>'
    has_decl = content.startswith(xml_decl)
    text = content.decode('utf-8')
    em = text.count('\u2014')
    en = text.count('\u2013')
    has_twin = '<table>' in text and '<!--' in text
    size = os.path.getsize(path)
    print(name + ':')
    print('  XML Decl: ' + str(has_decl))
    print('  Zero-Dash: em=' + str(em) + ' en=' + str(en))
    print('  Twin: ' + str(has_twin))
    print('  Size: ' + str(size) + ' bytes')
    try:
        ET.parse(path)
        print('  XML: VALID')
    except Exception as e:
        print('  XML Error: ' + str(e))
    print()