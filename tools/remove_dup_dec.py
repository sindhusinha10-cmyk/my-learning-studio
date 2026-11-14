with open('subjects/polity/app.py', 'r', encoding='utf-8') as f:
    text = f.read()

target = '@app.get("/blueprint", response_class=HTMLResponse)\n\ndef get_blueprint_client_js() -> str:'
replacement = 'def get_blueprint_client_js() -> str:'

if target in text:
    text = text.replace(target, replacement)
    with open('subjects/polity/app.py', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Removed duplicate decorator successfully.')
else:
    print('Target not found!')
