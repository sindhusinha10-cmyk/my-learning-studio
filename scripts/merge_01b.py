import re
import os

with open('subjects/polity/02-production/_temp/01b-station-1-2.html', 'r', encoding='utf-8') as f:
    s12 = f.read()

with open('subjects/polity/02-production/_temp/01b-station-3-4.html', 'r', encoding='utf-8') as f:
    s34 = f.read()

with open('subjects/polity/02-production/_temp/01b-station-5-6.html', 'r', encoding='utf-8') as f:
    s56 = f.read()

# Extract styles from s12 and s56
style_s12 = re.search(r'<style>(.*?)</style>', s12, re.DOTALL).group(1)
style_s56 = re.search(r'<style>(.*?)</style>', s56, re.DOTALL).group(1)

# Combined unified CSS
combined_css = style_s12 + "\n" + style_s56

# Extract Header from s12
header_match = re.search(r'(<header>.*?</header>)', s12, re.DOTALL)
header = header_match.group(1) if header_match else ""

# Extract Stations 1 & 2 from s12
st1_match = re.search(r'(<!-- STATION 1 -->.*?<!-- STATION 2 -->)', s12, re.DOTALL)
st1 = st1_match.group(1).replace('<!-- STATION 2 -->', '').strip()

st2_match = re.search(r'(<!-- STATION 2 -->.*?)</div>\s*</body>', s12, re.DOTALL)
st2 = st2_match.group(1).strip()

# Extract Stations 3 & 4 from s34
# starts at <div class="station" id="station-3">
idx3 = s34.find('<div class="station" id="station-3">')
st34 = s34[idx3:].strip()

# Extract Stations 5 & 6 and Master Matrix from s56
idx5 = s56.find('<section class="station" id="station-5"')
idx_end56 = s56.rfind('</section>')
if idx_end56 != -1:
    st56 = s56[idx5:idx_end56 + len('</section>')].strip()
else:
    st56 = s56[idx5:].strip()

master_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 01B: Company Rule and Parliamentary Control (1765 to 1853)</title>
<style>
{combined_css}
</style>
</head>
<body>

<div class="container">

{header}

{st1}

{st2}

{st34}

{st56}

</div>

</body>
</html>
"""

output_path = 'subjects/polity/02-production/01b-company-rule.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(master_html)

print("Merged successfully into:", output_path)
