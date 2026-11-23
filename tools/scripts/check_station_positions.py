f = open('language/english/book/src/08-sentence-correction.html', 'r', encoding='utf-8', errors='replace')
c = f.read()
f.close()

# Find all station positions
for st in ['G07', 'G08', 'G09']:
    idx = c.find('data-station="' + st + '"')
    if idx >= 0:
        # Find the nearest section tag before this
        section_start = c.rfind('<section', 0, idx)
        section_end = c.find('</section>', idx)
        print(f'{st}: section from {section_start} to {section_end}, length {section_end-section_start}')
        # Print the section header
        print(c[section_start:section_start+100].encode('ascii', errors='replace').decode('ascii'))
        print('...')
    else:
        print(f'{st}: NOT FOUND')