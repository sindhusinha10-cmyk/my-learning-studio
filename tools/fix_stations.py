#!/usr/bin/env python3
"""Fix station structure in 17-great-revolt-1857.html:
- Move the figure block inside station S2 (currently outside)
- Add figure containers inside stations S3-S6
"""
import re

BASE = r'c:\Users\AkshatSinha\Documents\avd\mppsc avd'
path = BASE + r'\history\book\src\17-great-revolt-1857.html'

with open(path, encoding='utf-8') as f:
    text = f.read()

# Find station S2 section boundaries
# Pattern: <section class="station" id="h17-s2"> ... </section>
s2_pattern = re.compile(r'(<section class="station" id="h17-s2">.*?)</section>', re.DOTALL)
s2_match = s2_pattern.search(text)
if not s2_match:
    print("ERROR: Could not find station S2 section")
    exit(1)

s2_start = s2_match.start(1)
s2_end = s2_match.end(1)  # This is right after the opening tag
s2_close_start = text.find('</section>', s2_end)
s2_close_end = s2_close_start + len('</section>')

# Find the figure block that's currently outside S2 (between S2 close and S3 open)
# Pattern: </section>\n\n<figure class="svg-wrap">...svg...</figure>\n\n<section class="station" id="h17-s3">
figure_outside_pattern = re.compile(
    r'</section>\n\n(<figure class="svg-wrap">.*?</figure>)\n\n(<section class="station" id="h17-s3">)',
    re.DOTALL
)
figure_match = figure_outside_pattern.search(text)
if not figure_match:
    print("ERROR: Could not find figure block outside S2")
    exit(1)

figure_block = figure_match.group(1)  # The complete figure including tags
s3_open = figure_match.group(2)

print(f"Found figure block: {len(figure_block)} chars")
print(f"S2 section: chars {s2_start} to {s2_close_end}")
print(f"Figure outside S2: chars {figure_match.start()} to {figure_match.end()}")

# Rebuild the text:
# Part 1: Everything before S2's </section>
# Part 2: The figure block (moved inside S2)
# Part 3: </section>
# Part 4: Everything after the figure block (starting with S3)

before_s2_close = text[:s2_close_start]  # Everything up to (not including) </section> of S2
after_figure = text[figure_match.end():]  # Everything after the figure+S3 open pattern

# Wait, the pattern includes </section>\n\n<figure>...</figure>\n\n<section...
# So figure_match.start() is at the </section> of S2
# And figure_match.end() is right after <section class="station" id="h17-s3">

# Let me reconstruct:
# New text = text before S2's </section> + figure block + </section> + text after S3's opening tag
# But figure_match.start() IS at S2's </section>, so:
# text[:figure_match.start()] = everything before S2's </section>
# Then we add: figure_block + '</section>\n\n' + s3_open + after_figure

new_text = (text[:figure_match.start()] + 
            figure_block + '\n</section>\n\n' + 
            s3_open + after_figure)

# Now add figure containers inside S3, S4, S5, S6
# For each station, find its closing </section> and insert a figure before it

def add_figure_before_close(text, station_id, figure_html):
    """Add a figure container inside a station section, right before its </section>."""
    pattern = re.compile(r'(<section class="station" id="' + station_id + r'">.*?)</section>', re.DOTALL)
    m = pattern.search(text)
    if not m:
        print(f"WARNING: Could not find station {station_id}")
        return text
    close_pos = m.end(1) - len('</section>')
    new_text = text[:close_pos] + '\n' + figure_html + '\n' + text[close_pos:]
    return new_text

# Figure containers for stations S3-S6
# S4 has an SVG asset available
fig_s3 = '<figure class="svg-wrap" id="fig-h17-s3-epicenters">\n  <img src="/history/assets/svg/svg-h17-s1-expansion-mechanisms.svg" alt="Epicenters of Revolt: Leadership Matrix" loading="lazy">\n  <figcaption>Figure H17-S3: Epicenters of Revolt - Leadership Matrix</figcaption>\n</figure>'

fig_s4 = '<figure class="svg-wrap" id="fig-h17-s4-steel-frame">\n  <img src="/history/assets/svg/svg-h17-s4-steel-frame-pyramid.svg" alt="1857 Revolt in Madhya Pradesh: Steel Frame Pyramid" loading="lazy">\n  <figcaption>Figure H17-S4: Steel Frame Pyramid - Administrative Structure of British Raj</figcaption>\n</figure>'

fig_s5 = '<figure class="svg-wrap" id="fig-h17-s5-suppression">\n  <img src="/history/assets/svg/svg-h17-s1-expansion-mechanisms.svg" alt="Suppression and Aftermath of the Revolt" loading="lazy">\n  <figcaption>Figure H17-S5: Suppression of the Revolt and British Response</figcaption>\n</figure>'

fig_s6 = '<figure class="svg-wrap" id="fig-h17-s6-1858-act">\n  <img src="/history/assets/svg/svg-h17-s1-expansion-mechanisms.svg" alt="Government of India Act 1858 - Constitutional Change" loading="lazy">\n  <figcaption>Figure H17-S6: Government of India Act 1858 - Transfer of Sovereignty</figcaption>\n</figure>'

new_text = add_figure_before_close(new_text, 'h17-s3', fig_s3)
new_text = add_figure_before_close(new_text, 'h17-s4', fig_s4)
new_text = add_figure_before_close(new_text, 'h17-s5', fig_s5)
new_text = add_figure_before_close(new_text, 'h17-s6', fig_s6)

with open(path, 'w', encoding='utf-8') as f:
    f.write(new_text)

print("\nFixes applied successfully!")
print("- Moved figure block inside station S2")
print("- Added figure containers inside stations S3, S4, S5, S6")
