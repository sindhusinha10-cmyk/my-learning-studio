with open('polity/book/01b-company-rule.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('01-i9-treaty-allahabad.webp')
if idx != -1:
    print(text[idx-200:idx+400])
else:
    print('Not found')

