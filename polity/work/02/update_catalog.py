import re

# 1. Update scenes.html
with open('polity/scenes.html', 'r', encoding='utf-8') as f:
    scenes_html = f.read()

if '02-making-of-constitution.html' not in scenes_html and 'The Constituent Assembly Convenes' not in scenes_html:
    new_scene_entry = '''<h2 id="ch02"><span class="num">02</span>Making of the Constitution, 1946-1950</h2>
<figure class="fig scene" id="02-i1"><img src="assets/img/08b-i1-constituent-assembly.webp" alt="The Constituent Assembly Convenes, 9 December 1946" loading="lazy"><figcaption><span class="fignum">02-I1</span><b>The Constituent Assembly Convenes, 9 December 1946</b><span class="what"><b>9 Dec 1946</b> : Dr. Sachchidananda Sinha presides as temporary Chairman with Frank Anthony as Deputy; 211 members assemble while the Muslim League boycotts, initiating the constitutional journey.</span></figcaption></figure>
'''
    # Insert before <h2 id="ch08b">
    scenes_html = scenes_html.replace('<h2 id="ch08b">', new_scene_entry + '<h2 id="ch08b">')
    # Add sidebar link
    scenes_html = scenes_html.replace('<a href="#ch01">01</a><a href="#ch08b">08b</a>', '<a href="#ch01">01</a><a href="#ch02">02</a><a href="#ch08b">08b</a>')
    
    with open('polity/scenes.html', 'w', encoding='utf-8') as f:
        f.write(scenes_html)
    print("scenes.html updated successfully with Chapter 02 Plate!")

# 2. Extract SVGs from 02-making-of-constitution.html and append to figures.html
with open('polity/02-making-of-constitution.html', 'r', encoding='utf-8') as f:
    ch2_html = f.read()

with open('polity/figures.html', 'r', encoding='utf-8') as f:
    figs_html = f.read()

if 'id="making-of-constitution"' not in figs_html:
    # Find all figures in Chapter 2
    figs = re.findall(r'<figure id="making-of-constitution-fig-[^"]*" class="fig">[\s\S]*?</figure>', ch2_html)
    print(f"Extracted {len(figs)} figures from Chapter 2")
    
    ch2_figs_block = '\n<h2 id="making-of-constitution"><span class="num">02</span><a href="02-making-of-constitution.html">Making of the Constitution, 1946-50</a></h2>\n'
    ch2_figs_block += '\n'.join(figs) + '\n'
    
    # Locate where to insert: before the first h2 that is > 02 or at suitable place
    # Let's find '<h2 id=' after historical-background
    h2_matches = [m.start() for m in re.finditer(r'<h2 id="', figs_html)]
    if len(h2_matches) > 1:
        insert_pos = h2_matches[1] # right before the second chapter in figures.html
        figs_html = figs_html[:insert_pos] + ch2_figs_block + figs_html[insert_pos:]
    else:
        # insert before footer/closing
        figs_html = figs_html.replace('<div class="footer">', ch2_figs_block + '<div class="footer">')
        
    with open('polity/figures.html', 'w', encoding='utf-8') as f:
        f.write(figs_html)
    print("figures.html updated successfully with Chapter 02 figures!")
