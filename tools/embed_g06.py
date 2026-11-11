with open('language/english/assets/prototypes/G06-articles-reference-modifiers-prototype.svg', 'r', encoding='utf-8') as f:
    svg_content = f.read()

with open('language/english/book/src/07-articles-determiners-modifiers.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

fig_markup = f'\n<figure class="station-figure" id="fig-g06-articles">\n{svg_content}\n<figcaption>Figure G06: Article Choice and Reference Architecture</figcaption>\n</figure>\n'

if '</header>' in html_content:
    html_content = html_content.replace('</header>', '</header>\n' + fig_markup, 1)
else:
    html_content = html_content.replace('<body>', '<body>\n' + fig_markup, 1)

with open('language/english/book/src/07-articles-determiners-modifiers.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Embedded successfully.")
