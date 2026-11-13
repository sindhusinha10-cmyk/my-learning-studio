import re

c = open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8').read()
titles = re.findall(r'<div class="nav-group-title">([^<]+)</div>', c)
print('Nav group titles:', titles)
