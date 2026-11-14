with open('polity/figures.html', 'r', encoding='utf-8') as f:
    text = f.read()

print('polity/figures.html length:', len(text))
import re
figs = re.findall(r'<figure.*?</figure>', text, re.DOTALL)
print('Total figures in polity/figures.html:', len(figs))
if figs:
    print('First figure in polity/figures.html (first 1000 chars):\n', figs[0][:1000])

