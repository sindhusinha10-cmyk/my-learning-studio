with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Live Textbook Files:')
if idx != -1:
    print(text[idx-50:idx+800])
else:
    print('Not found')

