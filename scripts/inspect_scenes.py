with open('scenes.html', 'r', encoding='utf-8') as f:
    text = f.read()

print('scenes.html length:', len(text))
import re
figs = re.findall(r'<figure.*?</figure>', text, re.DOTALL)
print('Total figures in scenes.html:', len(figs))
if figs:
    print('First figure in scenes.html:\n', figs[0][:800])

