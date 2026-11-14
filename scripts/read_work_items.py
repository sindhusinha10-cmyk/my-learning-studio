with open('polity/work/ORDER-IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-01.md', 'r', encoding='utf-8') as f:
    text = f.read()

idx5 = text.find('## 5. Work items')
idx6 = text.find('## 6. The commands')
print(text[idx5:idx6])

