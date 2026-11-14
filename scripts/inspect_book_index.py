for f in ['polity/book/read.html', 'polity/book/index.html']:
    try:
        with open(f, 'r', encoding='utf-8') as fp:
            txt = fp.read()
            print(f"{f}: size {len(txt)}, preview: {txt[:200]}")
    except Exception as e:
        print(f"{f}: error {e}")

