with open('subjects/polity/blueprint-studio.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('LOWER TRACK: Nawab of Bengal')
print(text[idx:idx+1500])
