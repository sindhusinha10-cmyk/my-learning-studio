import re

with open('history/book/src/17-great-revolt-1857.html', encoding='utf-8') as f:
    content = f.read()

figure_count = len(re.findall(r'<figure class="svg-wrap"', content))
div_svgwrap_count = len(re.findall(r'<div class="svg-wrap"', content))
station_count = len(re.findall(r'<section class="station"', content))
figure_close_count = len(re.findall(r'</figure>', content))
pbi_present = 'page-break-inside: avoid' in content

print(f'figure.svg-wrap count: {figure_count}')
print(f'div.svg-wrap count: {div_svgwrap_count}')
print(f'section.station count: {station_count}')
print(f'</figure> count: {figure_close_count}')
print(f'page-break-inside: avoid present: {pbi_present}')

# Check file 16
with open('history/book/src/16-advent-europeans-expansion-v2.html', encoding='utf-8') as f:
    content16 = f.read()
station_block_count = len(re.findall(r'<section class="station-block"', content16))
station_count16 = len(re.findall(r'<section class="station"', content16))
figure_count16 = len(re.findall(r'<figure class="svg-wrap"', content16))
print(f'\nFile 16:')
print(f'  section.station-block count: {station_block_count}')
print(f'  section.station count: {station_count16}')
print(f'  figure.svg-wrap count: {figure_count16}')