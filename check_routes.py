import re
with open('C:/Users/AkshatSinha/Documents/avd/mppsc avd/mppsc new nov/step0/server.py', 'r', encoding='utf-8') as f:
    content = f.read()

ai_routes = re.findall(r"url\.path == '(/api/[^']+)'", content)
print('Existing routes:')
for r in ai_routes:
    print(f'  {r}')

checks = [
    '/api/ai/', '/api/vault/', '/api/ai/status', '/api/vault/init',
    '/api/ai/config', '/api/reports/validation', '/api/tests/run',
    '/api/tests/report', '/api/ide/master-prompt', '/api/score/explanation'
]
for check in checks:
    if check in content:
        print(f'Has {check}')