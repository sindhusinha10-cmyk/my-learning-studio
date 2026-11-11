import re, os

def get_svg(prototype_filename):
    p = os.path.join('language/english/assets/prototypes', prototype_filename)
    if os.path.exists(p):
        with open(p, 'r', encoding='utf-8') as f:
            svg = f.read()
            # remove xml declaration if present
            svg = re.sub(r'<\?xml[^>]*\?>', '', svg).strip()
            return svg
    return ''

# 1. Embed P00 into 00-primer-sentence-anatomy.html
p00_path = 'language/english/book/src/00-primer-sentence-anatomy.html'
with open(p00_path, 'r', encoding='utf-8') as f:
    text = f.read()
if '<svg' not in text:
    svg = get_svg('P00-sentence-anatomy-prototype.svg')
    fig = f'\n<figure class="station-figure" id="fig-p00">\n{svg}\n<figcaption>Figure P00: Sentence Anatomy and Functional Components</figcaption>\n</figure>\n'
    text = text.replace('<h2>0.1 Sentence Anatomy and Cognitive Mechanics</h2>', '<h2>0.1 Sentence Anatomy and Cognitive Mechanics</h2>\n' + fig)
    with open(p00_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Embedded SVG into 00-primer.')

# 2. Embed G07, G08, G09 into 08-sentence-correction.html
p08_path = 'language/english/book/src/08-sentence-correction.html'
with open(p08_path, 'r', encoding='utf-8') as f:
    text = f.read()
if '<svg' not in text:
    svg_g07 = get_svg('G07-error-diagnosis-prototype.svg')
    svg_g08 = get_svg('G08-sentence-transformation-prototype.svg')
    svg_g09 = get_svg('G09-conjunctions-parallelism-prototype.svg')
    
    fig_g07 = f'\n<figure class="station-figure" id="fig-g07">\n{svg_g07}\n<figcaption>Figure G07: Error Diagnosis Architecture</figcaption>\n</figure>\n'
    fig_g08 = f'\n<figure class="station-figure" id="fig-g08">\n{svg_g08}\n<figcaption>Figure G08: Sentence Transformation Coordinate Matrix</figcaption>\n</figure>\n'
    fig_g09 = f'\n<figure class="station-figure" id="fig-g09">\n{svg_g09}\n<figcaption>Figure G09: Conjunction and Parallelism Balance</figcaption>\n</figure>\n'
    
    text = re.sub(r'(<section class="station"[^>]*id="g07"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g07, text, count=1, flags=re.S)
    text = re.sub(r'(<section class="station"[^>]*id="g08"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g08, text, count=1, flags=re.S)
    text = re.sub(r'(<section class="station"[^>]*id="g09"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g09, text, count=1, flags=re.S)
    
    with open(p08_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Embedded SVGs into 08-sentence-correction.')

# 3. Embed G10, G11, G12 into 09-vocabulary-comprehension.html
p09_path = 'language/english/book/src/09-vocabulary-comprehension.html'
with open(p09_path, 'r', encoding='utf-8') as f:
    text = f.read()
if '<svg' not in text:
    svg_g10 = get_svg('G10-synonyms-antonyms-context-prototype.svg')
    svg_g11 = get_svg('G11-one-word-substitution-prototype.svg')
    svg_g12 = get_svg('G12-idioms-literal-intended-prototype.svg')
    
    fig_g10 = f'\n<figure class="station-figure" id="fig-g10">\n{svg_g10}\n<figcaption>Figure G10: Synonym-Antonym Contextual Polarity</figcaption>\n</figure>\n'
    fig_g11 = f'\n<figure class="station-figure" id="fig-g11">\n{svg_g11}\n<figcaption>Figure G11: One-Word Substitution Derivation</figcaption>\n</figure>\n'
    fig_g12 = f'\n<figure class="station-figure" id="fig-g12">\n{svg_g12}\n<figcaption>Figure G12: Idiomatic Meaning Semantic Divergence</figcaption>\n</figure>\n'
    
    text = re.sub(r'(<section class="station"[^>]*id="g10"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g10, text, count=1, flags=re.S)
    text = re.sub(r'(<section class="station"[^>]*id="g11"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g11, text, count=1, flags=re.S)
    text = re.sub(r'(<section class="station"[^>]*id="g12"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g12, text, count=1, flags=re.S)
    
    with open(p09_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Embedded SVGs into 09-vocabulary.')

# 4. Embed G13, G14, G15 into 10-composition-translation.html
p10_path = 'language/english/book/src/10-composition-translation.html'
with open(p10_path, 'r', encoding='utf-8') as f:
    text = f.read()
if '<svg' not in text:
    svg_g13 = get_svg('G13-confusing-words-prototype.svg')
    svg_g14 = get_svg('G14-comprehension-precis-prototype.svg')
    svg_g15 = get_svg('G15-translation-meaning-bridge-prototype.svg')
    
    fig_g13 = f'\n<figure class="station-figure" id="fig-g13">\n{svg_g13}\n<figcaption>Figure G13: Confusing Words Differentiation Matrix</figcaption>\n</figure>\n'
    fig_g14 = f'\n<figure class="station-figure" id="fig-g14">\n{svg_g14}\n<figcaption>Figure G14: Precis Writing Condensation Architecture</figcaption>\n</figure>\n'
    fig_g15 = f'\n<figure class="station-figure" id="fig-g15">\n{svg_g15}\n<figcaption>Figure G15: Administrative Translation Semantic Bridge</figcaption>\n</figure>\n'
    
    text = re.sub(r'(<section class="station"[^>]*id="g13"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g13, text, count=1, flags=re.S)
    text = re.sub(r'(<section class="station"[^>]*id="g14"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g14, text, count=1, flags=re.S)
    text = re.sub(r'(<section class="station"[^>]*id="g15"[^>]*>.*?<h2>.*?</h2>)', r'\1\n' + fig_g15, text, count=1, flags=re.S)
    
    with open(p10_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Embedded SVGs into 10-composition.')

