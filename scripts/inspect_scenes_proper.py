with open('polity/scenes.html', 'r', encoding='utf-8') as f:
    text = f.read()

print('polity/scenes.html length:', len(text))
import re
figs = re.findall(r'<figure.*?</figure>', text, re.DOTALL)
print('Total figures in polity/scenes.html:', len(figs))
if figs:
    print('First figure in polity/scenes.html (first 1000 chars):\n', figs[0][:1000])

