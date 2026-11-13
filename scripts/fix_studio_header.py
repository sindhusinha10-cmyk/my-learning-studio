# Fix subjects/polity/blueprint-studio.html header

path = 'subjects/polity/blueprint-studio.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

header = '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<title>Polity Master Blueprint Studio</title>\n<style>\n'

if not content.startswith('<!DOCTYPE'):
    content = header + content
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Prepend successful. File starts with DOCTYPE.")
else:
    print("Already has DOCTYPE.")

