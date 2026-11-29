import re
with open('C:/Users/AkshatSinha/Documents/avd/mppsc avd/mppsc new nov/step0/server.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find do_POST method
do_post_match = re.search(r'def do_POST\(self\):.*?(?=\ndef |\nclass |\Z)', content, re.DOTALL)
if do_post_match:
    text = do_post_match.group(0)
    paths = re.findall(r"url\.path == '([^']+)'", text)
    print('do_POST routes:')
    for p in paths:
        print(f'  {p}')
    
    # Find do_GET routes too
    do_get_match = re.search(r'def do_GET\(self\):.*?(?=\ndef |\nclass |\Z)', content, re.DOTALL)
    if do_get_match:
        text2 = do_get_match.group(0)
        paths2 = re.findall(r"url\.path == '([^']+)'", text2)
        print()
        print('do_GET routes:')
        for p in paths2:
            print(f'  {p}')
